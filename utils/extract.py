import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_fashion_data(base_url="https://fashion-studio.dicoding.dev", max_pages=50):
    all_data = []
    session = requests.Session()
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    print("Memulai proses scraping 50 halaman...")
    
    for page in range(1, max_pages + 1):
        try:
            if page == 1:
                url = base_url
            else:
                url = f"{base_url}/page{page}/"
            
            response = session.get(url, headers=headers, timeout=10)
            
            if response.status_code != 200:
                url = f"{base_url}/?page={page}"
                response = session.get(url, headers=headers, timeout=10)
                
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')

            cards = soup.find_all('div', class_='collection-card')
            if not cards:
                cards = soup.find_all('div', class_='card')
            if not cards:
                cards = soup.find_all('div', class_='product-card')
            
            for card in cards:
                title_tag = card.find(class_=['product-title', 'card-title', 'title'])
                if not title_tag:
                    title_tag = card.find(['h3', 'h4', 'h5'])
                title = title_tag.text.strip() if title_tag else "Unknown"

                price_tag = card.find(class_='price')
                price = price_tag.text.strip() if price_tag else "None"

                rating, colors, size, gender = "None", "None", "Unknown", "Unknown"
                
                for p in card.find_all(['p', 'span']):
                    text = p.text.strip()
                    if "Rating" in text or "/" in text:
                        rating = text.replace("Rating:", "").replace("⭐", "").strip()
                    elif "Color" in text:
                        colors = text
                    elif "Size" in text:
                        size = text.replace("Size:", "").strip()
                    elif "Gender" in text:
                        gender = text.replace("Gender:", "").strip()

                all_data.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender
                })

        except Exception as e:
            print(f"Error scraping page {page}: {e}")

    return pd.DataFrame(all_data)
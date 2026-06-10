import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import re

def scrape_fashion_data(base_url="https://fashion-studio.dicoding.dev", max_pages=50):
    all_data = []
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    session = requests.Session()
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print("Memulai proses scanning web...")

    for page in range(1, max_pages + 1):
        url = f"{base_url}/?page={page}"
        try:
            response = session.get(url, headers=headers, timeout=15)
            response.raise_for_status() 
            soup = BeautifulSoup(response.content, 'html.parser')
            
            containers = soup.find_all(['tr', 'div'])
            
            page_items = 0
            for container in containers:
                text_content = container.get_text()
                
                if "Size:" in text_content and "Gender:" in text_content:
                    lines = [el.text.strip() for el in container.find_all(text=True) if el.text.strip()]
                    
                    title, price, rating, colors, size, gender = "Unknown", "0", "0", "0", "Unknown", "Unknown"
                    
                    for line in lines:
                        if "$" in line:
                            price = line
                        elif "Colors" in line or "Color" in line:
                            colors = line
                        elif "Size:" in line:
                            size = line
                        elif "Gender:" in line:
                            gender = line
                        elif "/" in line and any(char.isdigit() for char in line):
                            rating = line
                        elif len(line) > 3 and line not in ["Size:", "Gender:", "Colors", "Rating"] and not line.startswith("$"):
                            if title == "Unknown":
                                title = line

                    if title != "Unknown" and size != "Unknown":
                        all_data.append({
                            "Title": title,
                            "Price": price,
                            "Rating": rating,
                            "Colors": colors,
                            "Size": size,
                            "Gender": gender,
                            "timestamp": current_time
                        })
                        page_items += 1
            
            if page_items == 0:
                for row in soup.find_all('tr'):
                    cols = [td.text.strip() for td in row.find_all('td')]
                    if len(cols) >= 6:
                        if 'title' in cols[0].lower() or 'price' in cols[1].lower():
                            continue
                        all_data.append({
                            "Title": cols[0], "Price": cols[1], "Rating": cols[2],
                            "Colors": cols[3], "Size": cols[4], "Gender": cols[5],
                            "timestamp": current_time
                        })

        except requests.exceptions.RequestException as e:
            print(f"Error scraping page {page}: {e}")
            continue

    df = pd.DataFrame(all_data)
    if not df.empty:
        df = df.drop_duplicates(subset=["Title", "Price", "Size", "Gender"])
    
    return df
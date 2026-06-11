from utils.extract import scrape_fashion_data
from utils.transform import clean_and_transform_data
from utils.load import load_data_to_csv

def run_etl_pipeline():
    print("--- Starting ETL Pipeline ---")
    
    print("1. Extracting data...")
    raw_data = scrape_fashion_data(max_pages=50)
    print(f"Extracted {len(raw_data)} rows.")

    print("2. Transforming data...")
    clean_data = clean_and_transform_data(raw_data)
    print(f"Transformed data. {len(clean_data)} rows remaining.")
    
    print("\n--- Verifikasi Tipe Data Akhir ---")
    print(clean_data.info())
    print("----------------------------------\n")

    print("3. Loading data to CSV...")
    load_data_to_csv(clean_data, "products.csv")
    
    print("--- ETL Pipeline Completed ---")

if __name__ == "__main__":
    run_etl_pipeline()
    
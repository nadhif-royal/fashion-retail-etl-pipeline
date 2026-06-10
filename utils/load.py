import pandas as pd
import os

def load_data_to_csv(df, filename="products.csv"):
    try:
        if not df.empty:
            df.to_csv(filename, index=False)
            print(f"Data successfully saved to {filename}")
            return True
        else:
            print("DataFrame is empty. Nothing to save.")
            return False
    except Exception as e:
        print(f"Error saving to CSV: {e}")
        return False
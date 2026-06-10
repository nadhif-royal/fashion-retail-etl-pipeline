import pandas as pd
import re

def clean_and_transform_data(df):
    if df.empty:
        return df

    # 1. Hapus nilai yang invalid atau "Unknown Product"
    df = df[df['Title'] != 'Unknown Product']
    df = df.dropna()
    df = df.drop_duplicates()

    try:
        # 2. Transformasi Price (Hapus $, ubah ke float, kalikan 16000)
        df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False)
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000
        df['Price'] = df['Price'].astype(int, errors='ignore') # Ubah ke integer jika tidak ada NaN

        # 3. Transformasi Rating (Ambil angka depannya saja, misal dari "4.8 / 5" jadi 4.8)
        # Hapus teks "Invalid Rating"
        df = df[df['Rating'] != 'Invalid Rating']
        df['Rating'] = df['Rating'].astype(str).str.extract(r'([\d\.]+)')[0]
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')

        # 4. Transformasi Colors (Ambil angkanya saja)
        df['Colors'] = df['Colors'].astype(str).str.extract(r'(\d+)')[0]
        df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce').astype('Int64')

        # 5. Transformasi Size (Hapus "Size: ")
        df['Size'] = df['Size'].astype(str).str.replace('Size: ', '', regex=False).str.strip()

        # 6. Transformasi Gender (Hapus "Gender: ")
        df['Gender'] = df['Gender'].astype(str).str.replace('Gender: ', '', regex=False).str.strip()

        # Final drop NaN setelah konversi (untuk membuang data yang gagal diparse)
        df = df.dropna()
        df = df.drop_duplicates()

    except Exception as e:
        print(f"Error during transformation: {e}")

    return df
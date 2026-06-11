import pandas as pd

def clean_and_transform_data(df):
    if df.empty:
        return df

    df = df.copy()

    df = df[~df['Title'].str.contains('Unknown Product', case=False, na=False)]
    df = df[~df['Rating'].str.contains('Invalid Rating|Not Rated', case=False, na=False)]
    df = df[~df['Price'].str.contains('Price Unavailable|None', case=False, na=False)]

    df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False)
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000.0

    df['Rating'] = df['Rating'].astype(str).str.replace(' / 5', '', regex=False)
    df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')

    df['Colors'] = df['Colors'].astype(str).str.extract(r'(\d+)')[0]
    df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce')

    df['Size'] = df['Size'].astype(str).str.replace('Size:', '', regex=False).str.strip()
    df['Gender'] = df['Gender'].astype(str).str.replace('Gender:', '', regex=False).str.strip()

    df = df.dropna()

    df['Price'] = df['Price'].astype('float64')
    df['Rating'] = df['Rating'].astype('float64')
    df['Colors'] = df['Colors'].astype('int64')

    df = df.drop_duplicates()

    return df
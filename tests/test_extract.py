import pandas as pd
from utils.extract import scrape_fashion_data

def test_extract_returns_dataframe():
    df = scrape_fashion_data(max_pages=0)
    assert isinstance(df, pd.DataFrame)
    assert df.empty == True
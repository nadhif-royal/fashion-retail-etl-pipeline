import pandas as pd
from utils.transform import clean_and_transform_data

def test_transform_price_and_strings():
    data = {
        "Title": ["T-Shirt A", "Unknown Product"],
        "Price": ["$10.00", "$20.50"],
        "Rating": ["4.8 / 5", "Invalid Rating"],
        "Colors": ["3 Colors", "4 Colors"],
        "Size": ["Size: M", "Size: L"],
        "Gender": ["Gender: Men", "Gender: Women"]
    }
    df_raw = pd.DataFrame(data)
    df_clean = clean_and_transform_data(df_raw)
    
    assert len(df_clean) == 1
    assert df_clean.iloc[0]['Price'] == 160000.0  
    assert df_clean.iloc[0]['Rating'] == 4.8
    assert df_clean.iloc[0]['Colors'] == 3
    assert df_clean.iloc[0]['Size'] == "M"
    assert df_clean.iloc[0]['Gender'] == "Men"
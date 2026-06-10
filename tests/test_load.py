import pandas as pd
from utils.load import load_data_to_csv
import os

def test_load_data():
    df = pd.DataFrame({"Title": ["Test"], "Price": [10000]})
    test_filename = "test_products.csv"
    
    result = load_data_to_csv(df, test_filename)
    
    assert result == True
    assert os.path.exists(test_filename) == True
    
    if os.path.exists(test_filename):
        os.remove(test_filename)
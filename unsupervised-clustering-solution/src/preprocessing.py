import pandas as pd

def load_data():
    try:
        df = pd.read_csv("data/mall_customers(1).csv")
        return df 
    except FileNotFoundError:
        print("File not found")
        raise
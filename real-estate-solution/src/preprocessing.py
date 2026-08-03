import pandas as pd
from sklearn.model_selection import train_test_split

# Setting methods for loading data, splitting features for target variable of price, and splitting for train/test
def load_data():
    try: 
     df = pd.read_csv("data/final.csv")
     return df
    except FileNotFoundError:
        print("File not found")
        raise

def split_features(df):
    x = df.drop('price', axis=1) 
    y = df['price']
    return x, y

def split_train_test(x, y):
    return train_test_split(x, y, test_size=0.2, stratify=x.property_type_Condo)



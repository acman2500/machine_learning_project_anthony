import pandas as pd
from sklearn.model_selection import train_test_split

def load_data():
    try: 
     df = pd.read_csv('data/Processed_Credit_Dataset (1).csv')
     return df
    except FileNotFoundError:
      print("File not found")
      raise

def split_features(df):
    x = df.drop('Loan_Approved',axis=1)
    y = df.Loan_Approved
    return x, y
    
def split_train_test(x, y):
    return train_test_split(x,y, test_size=0.2, stratify=y)


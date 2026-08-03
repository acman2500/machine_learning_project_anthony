import pandas as pd
from sklearn.model_selection import train_test_split
# Setting up relevant data just like in notebook
def load_data():
    try:
        data = pd.read_csv("data/Admission(1).csv")
        data["Admit_Chance"] = (data["Admit_Chance"] >= 0.8).astype(int)
        data = data.drop("Serial_No", axis=1)
        data["University_Rating"] = data["University_Rating"].astype("object")
        data["Research"] = data["Research"].astype("object")
        data = pd.get_dummies(data, columns=['University_Rating','Research'],dtype='int')
        return data 
    except FileNotFoundError:
        print("File not found")
        raise

def split_data(data):
    x = data.drop(['Admit_Chance'], axis=1)
    y = data['Admit_Chance']
    return x, y

def split_train_test(x, y):
    return train_test_split(x, y, test_size=0.2, random_state=123, stratify=y)
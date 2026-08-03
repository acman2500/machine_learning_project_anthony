import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from preprocessing import load_data, split_features, split_train_test
from sklearn.metrics import mean_absolute_error
import joblib
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import KFold
from sklearn.model_selection import StratifiedKFold

try:
    
 df = load_data()
 x, y = split_features(df)
 x_train, x_test, y_train, y_test = split_train_test(x, y)
 scale = MinMaxScaler()
 xtrain_scaled = scale.fit_transform(x_train)
 xtest_scaled = scale.transform(x_test)
 
 rfmodel = RandomForestClassifier(n_estimators=100, random_state = 42)
 rfmodel.fit(x_train, y_train)
 joblib.dump(rfmodel, "models/model.pkl")

except Exception as e:
    print("Training failed")








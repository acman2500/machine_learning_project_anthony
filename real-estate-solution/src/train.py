import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from preprocessing import load_data, split_features, split_train_test
from sklearn.metrics import mean_absolute_error
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

try:
    
    # Methods from preprocessing are called and random forest regressor is used for predictions just like in the notebook
    df = load_data()
    x, y = split_features(df)
    x_train, x_test, y_train, y_test = split_train_test(x, y)
   
    model = RandomForestRegressor(n_estimators=200, criterion='absolute_error')
    model.fit(x_train, y_train)
    
    train_pred = model.predict(x_train)
    test_pred = model.predict(x_test)
    train_mae = mean_absolute_error(train_pred, y_train)
    test_mae = mean_absolute_error(test_pred, y_test)
   
    # Joblib is used to dump the model into a pkl file for later use. 
    # Chosen over Pickle for its better efficency with large models
    joblib.dump(model, "models/model.pkl")
    
except Exception as e:
    print("Training failed")

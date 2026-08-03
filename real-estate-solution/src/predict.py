import joblib
import numpy as np

# Model is loaded and method for predicting price is declared
model = joblib.load("models/model.pkl")

# Data is reshaped, with row being 1, and -1 being declared for any number of columns to work
def predict_price(input_data):
    try:
        input_data = np.array(input_data).reshape(1, -1)
        return model.predict(input_data)[0]
    except Exception as e:
        print("Prediction failed")
        return None
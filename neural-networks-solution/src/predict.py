import joblib
import numpy as np

MLP = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")

def predict_admission(input_data):
    try:
        input_data = np.array(input_data).reshape(1, -1)
        input_data = scaler.transform(input_data)
        return MLP.predict(input_data)[0]
    except Exception as e:
            print("Prediction failed")
            return None
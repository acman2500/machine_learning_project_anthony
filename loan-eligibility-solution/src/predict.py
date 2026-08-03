import joblib
import numpy as np

model = joblib.load("models/model.pkl")

def predict_approval(input_data):
    try:
        input_data = np.array(input_data).reshape(1, -1)
        return model.predict(input_data)[0]
    
    except Exception as e:
            print("Prediction failed")
            return None
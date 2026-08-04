import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from preprocessing import load_data
from sklearn.cluster import KMeans
import joblib

try:
    df = load_data()
    kmodel = KMeans(n_clusters=5, init='k-means++', n_init='auto', max_iter=200, random_state=123)
    kmodel.fit(df[['Age','Annual_Income','Spending_Score',]])
    joblib.dump(kmodel, "models/model.pkl")
except Exception as e:
    print("Training failed")

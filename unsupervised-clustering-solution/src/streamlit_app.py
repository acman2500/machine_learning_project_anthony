import streamlit as st
import predict

age = st.number_input("Age")
annual_income = st.number_input("Annual Income")
spending_score = st.number_input("Spending Score")

input_data = [age, annual_income, spending_score]

if st.button("Predict Cluster"):
    cluster = predict.predict_cluster(input_data)
    st.success(f"Customer belongs to Cluster {cluster}")

import streamlit as st
from predict import predict_admission

st.title("UCLA Admission Predictor")

gre_score = st.number_input("GRE Score", min_value=0, max_value=340)
toefl_score = st.number_input("TOEFL Score", min_value=0, max_value=120)
sop = st.number_input("SOP Rating", min_value=1.0, max_value=5.0, step=0.5)
lor = st.number_input("LOR Rating", min_value=1.0, max_value=5.0, step=0.5)
cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.01)

university_rating = st.selectbox("University Rating", [1, 2, 3, 4, 5])

research = st.selectbox("Research Experience", ["Yes", "No"])

input_data = [gre_score, toefl_score, sop, lor, cgpa,

    1 if university_rating == 1 else 0,
    1 if university_rating == 2 else 0,
    1 if university_rating == 3 else 0,
    1 if university_rating == 4 else 0,
    1 if university_rating == 5 else 0,

    1 if research == "No" else 0,
    1 if research == "Yes" else 0
]

if st.button("Predict Admission"):

    result = predict_admission(input_data)

    if result == 1:
        st.success("High Chance of Admission")
    else:
        st.error("Low Chance of Admission")
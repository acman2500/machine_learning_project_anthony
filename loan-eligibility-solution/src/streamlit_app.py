import streamlit as st
from predict import predict_approval

st.title("Loan Eligibility Predictor")

# Number input used for numeric and 0/1 columns
applicant_income = st.number_input("Applicant Income")
coapplicant_income = st.number_input("Coapplicant Income")
loan_amount = st.number_input("Loan Amount")
loan_amount_term = st.number_input("Loan Amount Term")
credit_history = st.number_input("Credit History (0 or 1)")

# Select boxes used for dummy variables
gender = st.selectbox("Gender", ["Male", "Female"])

married = st.selectbox("Married", ["Yes", "No"])

dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])

education = st.selectbox("Education", ["Graduate", "Not Graduate"])

self_employed = st.selectbox("Self Employed", ["Yes", "No"])

property_area = st.selectbox("Property Area", ["Rural", "Semiurban", "Urban"])
 
#Input data list declared based on values
input_data = [applicant_income, coapplicant_income, loan_amount, loan_amount_term, credit_history,

# Values declared based on option chosen from each of the select boxes
# Gender
1 if gender == "Female" else 0,
1 if gender == "Male" else 0,

# Married
1 if married == "No" else 0,
1 if married == "Yes" else 0,

# Dependents
1 if dependents == "0" else 0,
1 if dependents == "1" else 0,
1 if dependents == "2" else 0,
1 if dependents == "3+" else 0,

# Education
1 if education == "Graduate" else 0,
1 if education == "Not Graduate" else 0,

# Self Employed
1 if self_employed == "No" else 0,
1 if self_employed == "Yes" else 0,

# Property Area
1 if property_area == "Rural" else 0,
1 if property_area == "Semiurban" else 0,
1 if property_area == "Urban" else 0
]

if st.button("Predict Eligibility"):
    result = predict_approval(input_data)
    
    if result == 1:
        st.success("Loan Approved")

    else:
        st.error("Loan Not Approved")
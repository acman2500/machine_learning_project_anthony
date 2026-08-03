import streamlit as st
from predict import predict_price

# Streamlist app is set up with inputs ready to enter, and then predict price method is called

st.title("Real Estate Price Predictor")

year_sold = st.number_input("Year Sold")
property_tax = st.number_input("Property Tax")
insurance = st.number_input("Insurance")
beds = st.number_input("Beds")
baths = st.number_input("Baths")
sqft = st.number_input("Square Feet")
year_built = st.number_input("Year Built")
lot_size = st.number_input("Lot Size")
basement = st.number_input("Basement (0 or 1)")
popular = st.number_input("Popular (0 or 1)")
recession = st.number_input("Recession (0 or 1)")
property_age = st.number_input("Property Age")
property_type_condo = st.number_input("Is Condo (0 or 1)")

if st.button("Predict Price"):
    input_data = [year_sold, property_tax, insurance, beds, baths, sqft, year_built, lot_size, 
                  basement, popular, recession, property_age, property_type_condo]
    result = predict_price(input_data)
    st.success(f"Predicted Price: ${result:,.2f}")
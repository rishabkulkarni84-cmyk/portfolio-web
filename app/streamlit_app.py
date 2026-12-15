import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("House Price Prediction System")

area = st.number_input("House Area", 100, 10000, 1500)
bedrooms = st.number_input("Bedrooms", 1, 10, 3)
age = st.number_input("House Age", 0, 100, 5)

if st.button("Predict House Price"):
    data = pd.DataFrame({
        "area": [area],
        "bedrooms": [bedrooms],
        "age": [age]
    })

    price = model.predict(data)[0]
    st.success(f"Predicted Price: Rs. {price:,.2f}")
from pathlib import Path

import streamlit as st
from joblib import dump, load
from sklearn.linear_model import LinearRegression

from car_data import df


MODEL_PATH = Path(__file__).resolve().parent / 'car_price_model.joblib'


def get_model():
    if MODEL_PATH.exists():
        return load(MODEL_PATH)

    X = df[['car_age', 'km_driven', 'engine_cc']]
    y = df['price']
    model = LinearRegression()
    model.fit(X, y)
    dump(model, MODEL_PATH)
    return model


st.set_page_config(page_title='Car Price Predictor')
st.title('Car Price Predictor')
st.write('Enter the car details to estimate its price.')

car_age = st.number_input('Car age (years)', min_value=0, max_value=30)
km_driven = st.number_input('Kilometers driven', min_value=0, value=60000,)
engine_cc = st.number_input('Engine capacity (cc)', min_value=600, max_value=6000)

if st.button('Predict Price'):
    model = get_model()
    predicted_price = model.predict([[car_age, km_driven, engine_cc]])[0]
    st.success(f'Estimated price: Rs. {predicted_price:,.0f}')    
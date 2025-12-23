import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("insurance_model.pkl")

st.title("Insurance Premium Prediction App 💰")
st.write("Enter customer details to predict insurance premium")

age = st.number_input("Age", 1, 100, 30)
sex = st.selectbox("Sex", ["male", "female"])
bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
children = st.number_input("Number of Children", 0, 5, 0)
smoker = st.selectbox("Smoker", ["yes", "no"])
region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])

input_data = pd.DataFrame({
    "age": [age],
    "sex": [sex],
    "bmi": [bmi],
    "children": [children],
    "smoker": [smoker],
    "region": [region]
})

if st.button("Predict Premium"):
    prediction = model.predict(input_data)
    st.success(f"Predicted Insurance Premium: ₹ {prediction[0]:,.2f}")

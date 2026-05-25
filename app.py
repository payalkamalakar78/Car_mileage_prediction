import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

st.title("Car Mileage Prediction")

engine = st.number_input("Enter Engine CC")
horsepower = st.number_input("Enter Horsepower")
weight = st.number_input("Enter Weight")

if st.button("Predict Mileage"):

    prediction = model.predict([[engine, horsepower, weight]])

    st.success(f"Predicted Mileage: {prediction[0]:.2f} km/l")
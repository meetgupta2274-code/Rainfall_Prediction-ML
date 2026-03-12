import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("models/rainfall_model.pkl", "rb"))

st.set_page_config(
    page_title="Rainfall Prediction",
    page_icon="🌧️",
    layout="centered"
)

st.title("🌧️ Rainfall Prediction System")
st.write("Predict whether rainfall will occur based on weather conditions.")

st.sidebar.header("About")
st.sidebar.write("""
Machine Learning model for rainfall prediction.

Algorithm Used:
• Random Forest Classifier

Input weather parameters to predict rainfall.
""")

pressure = st.number_input("Pressure")
max_temp = st.number_input("Maximum Temperature")
temperature = st.number_input("Average Temperature")
min_temp = st.number_input("Minimum Temperature")
dewpoint = st.number_input("Dew Point")
humidity = st.number_input("Humidity")
cloud = st.number_input("Cloud Cover")
sunshine = st.number_input("Sunshine Hours")
wind_direction = st.number_input("Wind Direction")
wind_speed = st.number_input("Wind Speed")

if st.button("Predict Rainfall"):

    input_data = np.array([
        pressure,
        max_temp,
        temperature,
        min_temp,
        dewpoint,
        humidity,
        cloud,
        sunshine,
        wind_direction,
        wind_speed
    ]).reshape(1, -1)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("🌧️ Rainfall Expected")
    else:
        st.success("☀️ No Rainfall Expected")

st.markdown("---")
st.caption("Machine Learning Weather Prediction System")
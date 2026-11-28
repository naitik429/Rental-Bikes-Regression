import streamlit as st
import pandas as pd
import joblib

# Load the saved LightGBM model
model = joblib.load('Bikes_rental_lgbm.pkl')

st.set_page_config(page_title="Bike Rental Demand Predictor", layout="centered")
st.title("🚲 Bike Rental Demand Prediction")
st.write("Enter the date, time, and weather details below to predict hourly bike rentals.")

col1, col2 = st.columns(2)

with col1:
    yr = st.selectbox("Year", [2011,2012,2013, 2014], index=1)
    mnth = st.slider("Month", 1, 12, 6)
    hr = st.slider("Hour of Day (0-23)", 0, 23, 8)
    weekday = st.selectbox(
        "Day of Week (0=Sun, 6=Sat)",
        options=[0, 1, 2, 3, 4, 5, 6],
        index=1
    )
    holiday = st.selectbox("Holiday?", ["No", "Yes"])
    workingday = st.selectbox("Working Day?", ["Working Day", "No work"])

with col2:
    season = st.selectbox("Season", ["spring", "summer", "fall", "winter"])
    weathersit = st.selectbox(
        "Weather Situation",
        ["Clear", "Mist", "Light Snow", "Heavy Rain"]
    )
    temp = st.slider("Normalized Temperature (0 to 1)", 0.0, 1.0, 0.50)
    atemp = st.slider("Normalized Feeling Temp (0 to 1)", 0.0, 1.0, 0.50)
    hum = st.slider("Normalized Humidity (0 to 1)", 0.0, 1.0, 0.60)
    windspeed = st.slider("Normalized Windspeed (0 to 1)", 0.0, 1.0, 0.15)

# Feature engineering matching your notebook (cells 32-35)
holiday_num = 1 if holiday == "Yes" else 0
workingday_num = 1 if workingday == "Working Day" else 0
temp_diff = atemp - temp
is_rush_hour = 1 if hr in [7, 8, 9, 17, 18, 19] else 0

# Build input DataFrame with exact column names & order from xx
input_data = pd.DataFrame([{
    'yr': yr,
    'mnth': mnth,
    'hr': hr,
    'holiday': holiday_num,
    'weekday': weekday,
    'workingday': workingday_num,
    'temp': temp,
    'atemp': atemp,
    'hum': hum,
    'windspeed': windspeed,
    'season_spring': 1 if season == 'spring' else 0,
    'season_summer': 1 if season == 'summer' else 0,
    'season_winter': 1 if season == 'winter' else 0,
    'weathersit_Heavy Rain': 1 if weathersit == 'Heavy Rain' else 0,
    'weathersit_Light Snow': 1 if weathersit == 'Light Snow' else 0,
    'weathersit_Mist': 1 if weathersit == 'Mist' else 0,
    'temp_diff': temp_diff,
    'is_rush_hour': is_rush_hour
}])

if st.button("Predict Bike Rentals", type="primary"):
    prediction = model.predict(input_data)[0]
    st.success(f"Estimated Hourly Rentals: **{max(0, round(prediction))} bikes**")

import streamlit as st
import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

# Load data and train model
df = pd.read_csv('regenerated_landslide_risk_dataset.csv')
X = df[['Temperature (°C)', 'Humidity (%)', 
        'Precipitation (mm)', 'Soil Moisture (%)', 
        'Elevation (m)']]
y = df['Landslide Risk Prediction']

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# App title
st.title("Landslide Prediction System")
st.subheader("Gilgit Baltistan — ML Based Risk Predictor")

# Input fields
st.sidebar.header("Enter Weather Data")
temp = st.sidebar.slider("Temperature (°C)", 15, 35, 25)
humidity = st.sidebar.slider("Humidity (%)", 30, 95, 60)
rainfall = st.sidebar.slider("Precipitation (mm)", 0, 250, 120)
soil = st.sidebar.slider("Soil Moisture (%)", 20, 90, 55)
elevation = st.sidebar.slider("Elevation (m)", 20, 1000, 500)

# Predict
if st.button("Predict Landslide Risk"):
    input_data = pd.DataFrame([[temp, humidity, rainfall, soil, elevation]],
                    columns=['Temperature (°C)', 'Humidity (%)',
                             'Precipitation (mm)', 'Soil Moisture (%)',
                             'Elevation (m)'])
    prediction = model.predict(input_data)[0]

    if prediction == 'High':
        st.error("HIGH RISK — Landslide likely!")
    elif prediction == 'Medium':
        st.warning("MEDIUM RISK — Stay alert!")
    else:
        st.success("LOW RISK — Safe conditions!")
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "house_price_model.pkl"

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Load trained model
model = joblib.load(MODEL_PATH)

# Application title
st.title("🏠 House Price Predictor")
st.write("Predict an estimated house price using Machine Learning.")

st.divider()

# User inputs
st.subheader("Enter House Details")

area = st.number_input(
    "Area (sq. ft.)",
    min_value=500,
    max_value=2000,
    value=1000,
    step=100
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=4,
    value=2
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=4,
    value=2
)

# Prediction
if st.button("Predict House Price"):
    
    input_data = pd.DataFrame(
        [[area, bedrooms, bathrooms]],
        columns=["area", "bedrooms", "bathrooms"]
    )

    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed!")

    st.metric(
        label="Estimated House Price",
        value=f"₹{prediction:,.2f}"
    )

st.caption(
    "Educational demonstration using a small synthetic dataset. "
    "Not suitable for actual property valuation."
)

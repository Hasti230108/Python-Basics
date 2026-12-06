import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# File paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "house_price_model.pkl"
DATA_PATH = BASE_DIR / "data" / "house_data.csv"

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Load trained model
model = joblib.load(MODEL_PATH)
data = pd.read_csv(DATA_PATH)

# Prepare features and target
X = data[["area", "bedrooms", "bathrooms"]]
y = data["price"]

# Recreate the same train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Evaluate model
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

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
    
st.divider()

# Model performance section
st.subheader("📊 Model Performance")

col1, col2 = st.columns(2)

with col1:
    st.metric("Mean Absolute Error", f"₹{mae:,.2f}")

with col2:
    st.metric("R² Score", f"{r2:.4f}")

st.divider()

# Actual vs Predicted graph
st.subheader("Actual vs Predicted Prices")

fig1, ax1 = plt.subplots(figsize=(8, 5))

ax1.scatter(y_test, y_pred, label="Predictions")

ax1.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--",
    label="Perfect Prediction"
)

ax1.set_xlabel("Actual Price (Rs.)")
ax1.set_ylabel("Predicted Price (Rs.)")
ax1.legend()
ax1.grid(True)

st.pyplot(fig1)
plt.close(fig1)

st.divider()

# Area vs Price graph
st.subheader("House Area vs House Price")

fig2, ax2 = plt.subplots(figsize=(8, 5))

ax2.scatter(data["area"], data["price"], label="House Data")

ax2.set_xlabel("Area (sq. ft.)")
ax2.set_ylabel("House Price (Rs.)")
ax2.legend()
ax2.grid(True)

st.pyplot(fig2)
plt.close(fig2)

st.caption(
    "Educational demonstration using a small synthetic dataset. "
    "Not suitable for actual property valuation."
)

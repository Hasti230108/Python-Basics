import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

import joblib

# Load dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "house_data.csv"
data = pd.read_csv(DATA_PATH)

# Display dataset
print(data.head())

# Dataset information
print("\nDataset Information:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Separate features and target
X = data[["area", "bedrooms", "bathrooms"]]
y = data["price"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())


# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display dataset sizes
print("\nDataset Split:")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
print("Training target:", y_train.shape)
print("Testing target:", y_test.shape)


# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed!")

# Display model parameters
print("\nModel Coefficients:")
print(model.coef_)

print("\nModel Intercept:")
print(model.intercept_)

# Make predictions on test data
y_pred = model.predict(X_test)

# Compare actual and predicted prices
comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nActual vs Predicted Prices:")
print(comparison)


# Model Evaluation
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")
print("-----------------")

print(f"Mean Absolute Error: Rs. {mae:,.2f}")
print(f"R2 Score: {r2:.4f}")


# Visualization: Actual vs Predicted Prices
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred, label="Predictions")

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--",
    label="Perfect Prediction"
)

plt.xlabel("Actual House Price (Rs.)")
plt.ylabel("Predicted House Price (Rs.)")
plt.title("Actual vs Predicted House Prices")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


# Visualization: Area vs House Price
plt.figure(figsize=(8, 5))
plt.scatter(
    data["area"],
    data["price"],
    label="House Data"
)

plt.xlabel("Area (sq. ft.)")
plt.ylabel("House Price (Rs.)")
plt.title("House Area vs House Price")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Save trained model
MODEL_PATH = BASE_DIR / "house_price_model.pkl"

joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
import pandas as pd
import joblib
import numpy as np

# Load model and scaler
model = joblib.load('car_price_model.joblib')
scaler = joblib.load('scaler.joblib')

print("=== MODEL DIAGNOSIS ===")
print(f"Model expects {scaler.n_features_in_} features")

# Load a few samples from original data to see the exact preprocessing
df_original = pd.read_csv('car_sales_data.csv', nrows=5)
print("\nOriginal data sample:")
print(df_original[['Manufacturer', 'Model', 'Engine size', 'Fuel type', 'Year of manufacture', 'Mileage', 'Price']])

# Apply exact same preprocessing as training
current_year = 2025
df_original["Age"] = current_year - df_original["Year of manufacture"]

# One-hot encode (same as training)
df_encoded = pd.get_dummies(df_original, columns=["Manufacturer", "Model", "Fuel type"], drop_first=True)

# Drop columns (same as training)
df_encoded.drop(columns=['ID', 'VIN', 'Year of manufacture'], errors='ignore', inplace=True)

# Get features (excluding Price)
X = df_encoded.drop('Price', axis=1)
y = df_encoded['Price']

print(f"\nProcessed features shape: {X.shape}")
print(f"Feature columns: {X.columns.tolist()}")

# Scale and predict on original data
X_scaled = scaler.transform(X)
predictions = model.predict(X_scaled)

print(f"\nActual prices: {y.tolist()}")
print(f"Predicted prices: {predictions.tolist()}")
print(f"Prediction errors: {abs(predictions - y).tolist()}")

# Test with a single realistic example
print("\n=== SINGLE TEST ===")
test_data = pd.DataFrame({
    'Manufacturer': ['Ford'],
    'Model': ['Focus'],
    'Engine size': [1.6],
    'Fuel type': ['Petrol'],
    'Year of manufacture': [2018],
    'Mileage': [45000],
    'Price': [0]  # Dummy
})

# Same preprocessing
test_data["Age"] = current_year - test_data["Year of manufacture"]
test_encoded = pd.get_dummies(test_data, columns=["Manufacturer", "Model", "Fuel type"], drop_first=True)
test_encoded.drop(columns=['Year of manufacture', 'Price'], errors='ignore', inplace=True)

# Ensure all columns exist
for col in X.columns:
    if col not in test_encoded.columns:
        test_encoded[col] = 0

# Reorder columns
test_encoded = test_encoded[X.columns]

print(f"Test data shape: {test_encoded.shape}")
print(f"Test data values: {test_encoded.iloc[0].tolist()}")

# Scale and predict
test_scaled = scaler.transform(test_encoded)
test_prediction = model.predict(test_scaled)[0]

print(f"Test prediction: {test_prediction}")
print(f"Expected range: $2,000 - $50,000 for a 2018 Ford Focus")

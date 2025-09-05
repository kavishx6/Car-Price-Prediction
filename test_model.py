import joblib
import pandas as pd
import numpy as np

# Load the model and scaler
model = joblib.load('car_price_model.joblib')
scaler = joblib.load('scaler.joblib')

print("Model type:", type(model))
print("Scaler type:", type(scaler))

# Check number of features expected
print("Scaler expects", scaler.n_features_in_, "features")

# Check if we can get feature names from the scaler
if hasattr(scaler, 'feature_names_in_') and scaler.feature_names_in_ is not None:
    print("Features expected by scaler:")
    for i, name in enumerate(scaler.feature_names_in_):
        print(f"{i}: {name}")
else:
    print("No feature names available in scaler")

# Check model coefficients
if hasattr(model, 'coef_'):
    print("Model coefficient shape:", model.coef_.shape)
    print("Model expects", len(model.coef_), "features")
    print("Model intercept:", model.intercept_)

# Test with sample data to understand structure
sample_features = np.zeros((1, 23))  # Create array with 23 features
try:
    scaled = scaler.transform(sample_features)
    prediction = model.predict(scaled)
    print("Sample prediction with 23 zeros:", prediction[0])
except Exception as e:
    print("Error with 23 features:", e)

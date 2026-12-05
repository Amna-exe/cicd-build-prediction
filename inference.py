import pandas as pd
import joblib
import os

# Load trained model
model = joblib.load("model.pkl")

# Read test data
input_file = "/input/data/cicd_build_test_data.csv"

data = pd.read_csv(input_file)

features = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors"
]

# Exclude target variable from input
X = data[features]

# Make predictions
predictions = model.predict(X)

# Save results
data["predicted_build_status"] = predictions

os.makedirs("/output", exist_ok=True)

data.to_csv(
    "/output/predictions.csv",
    index=False
)

print("Predictions generated successfully!")
print(data[["predicted_build_status"]])

import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier

# Load training dataset
data = pd.read_csv("cicd_build_training_dataset.csv")

# Input features
features = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors"
]

# Separate input and output
X = data[features]
y = data["build_status"]

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save trained model
joblib.dump(model, "model.pkl")

print("Model trained successfully!")
print("Model saved as model.pkl")

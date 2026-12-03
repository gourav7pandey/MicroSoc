import pandas as pd
import joblib
from pathlib import Path

# Project paths
project = Path(__file__).resolve().parent.parent
dataset = project / "dataset"

# Find saved model
model_files = list(
    (project / "ml model").rglob("binary_detector.joblib")
)

if not model_files:
    raise FileNotFoundError("binary_detector.joblib not found!")

saved = joblib.load(model_files[0])
model = saved["model"]
features = saved["features"]

# Load only 5 records from each dataset
attack = pd.read_excel(
    dataset / "attack_samples_1sec.csv.xlsx",
    nrows=5
)

benign = pd.read_csv(
    dataset / "benign_samples_1sec.csv",
    nrows=5
)

# Combine sample records
samples = pd.concat(
    [benign, attack],
    ignore_index=True
)

# Prepare exactly the features used during training
X_demo = samples.reindex(columns=features)

for col in X_demo.columns:
    X_demo[col] = pd.to_numeric(
        X_demo[col], errors="coerce"
    )

# Predict
predictions = model.predict(X_demo)

print("\nMICROSOC - LIVE PREDICTION DEMO")
print("--------------------------------")

for i, prediction in enumerate(predictions):
    actual = samples.iloc[i]["label1"]

    predicted = "attack" if prediction == 1 else "benign"

    print(
        f"Record {i+1}: "
        f"Actual = {actual} | Predicted = {predicted}"
    )
print("\nDemo completed successfully!")
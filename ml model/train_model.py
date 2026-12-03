
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib

base = Path(__file__).resolve().parent.parent
folder = base / "dataset"
output = base / "ml model"

print("Loading datasets...")

attack = pd.read_excel(
    folder / "attack_samples_1sec.csv.xlsx"
)

benign = pd.read_csv(
    folder / "benign_samples_1sec.csv"
)

print("Combining datasets...")

attack["target"] = 1
benign["target"] = 0

data = pd.concat([attack, benign], ignore_index=True)

# Select only numeric features

# Remove constant and infinite-value features
exclude = {
    "device_name", "device_mac",
    "label_full", "label1", "label2", "label3", "label4",
    "timestamp", "timestamp_start", "timestamp_end",
    "target"
}

# Create input features
X = data.drop(
    columns=[col for col in exclude if col in data.columns]
)

X = X.select_dtypes(include="number").copy()

# Create target variable
y = data["target"].copy()

# Verify target leakage
assert "target" not in X.columns

print("Target leakage check passed!")
X = X.replace([float("inf"), float("-inf")], float("nan"))
X = X.loc[:, X.nunique(dropna=True) > 1]

print("Records:", len(X))
print("Features:", len(X.columns))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# Save unseen test records for live demonstration
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    ))
])

print("Training model...")
model.fit(X_train, y_train)
predictions = model.predict(X_test)
# Save 5 benign and 5 attack test records with model predictions
demo_data = X_test.copy()
demo_data["actual_target"] = y_test
demo_data["predicted_target"] = predictions

benign_demo = demo_data[
    demo_data["actual_target"] == 0
].sample(n=5, random_state=42)

attack_demo = demo_data[
    demo_data["actual_target"] == 1
].sample(n=5, random_state=42)

demo_samples = pd.concat(
    [benign_demo, attack_demo]
).sample(frac=1, random_state=42)

demo_path = Path(__file__).resolve().parent / "demo_test_samples.csv"
demo_samples.to_csv(demo_path, index=False)

print("Demo test samples saved:", demo_path)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))
print("\nAccuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(
    y_test, predictions,
    target_names=["Benign", "Attack"]
))

joblib.dump(
    {"model": model, "features": list(X.columns)},
    output / "binary_detector.joblib"
)

print("\nModel saved successfully!")
# Select only numeric features

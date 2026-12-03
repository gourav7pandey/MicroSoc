from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="MicroSOC Prediction API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "ml model"
    / "binary_detector.joblib"
)

saved = joblib.load(MODEL_PATH)
model = saved["model"]
features = saved["features"]


class PredictionRequest(BaseModel):
    features: dict[str, float]


@app.get("/")
def home():
    return {"message": "MicroSOC API is running"}


@app.post("/predict")
def predict(request: PredictionRequest):
    missing_features = [
        feature for feature in features
        if feature not in request.features
    ]

    if missing_features:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Missing required features",
                "missing_features": missing_features
            }
        )

    row = {feature: request.features[feature] for feature in features}
    input_data = pd.DataFrame([row], columns=features)
    prediction = int(model.predict(input_data)[0])

    return {
        "prediction": "ATTACK" if prediction == 1 else "BENIGN",
        "prediction_code": prediction
    }
@app.get("/demo-predict")
def demo_predict():
    csv_path = (
        Path(__file__).resolve().parent.parent
        / "ml model"
        / "demo_test_samples.csv"
    )

    samples = pd.read_csv(csv_path)
    label_columns = ["actual_target", "predicted_target"]

    X_demo = samples.drop(
        columns=[col for col in label_columns if col in samples.columns]
    )
    X_demo = X_demo.reindex(columns=features)

    predictions = model.predict(X_demo)

    results = []

    for i, prediction in enumerate(predictions):
        actual_code = int(samples.iloc[i]["actual_target"])
        actual = "ATTACK" if actual_code == 1 else "BENIGN"
        predicted = "ATTACK" if prediction == 1 else "BENIGN"

        results.append({
            "record": i + 1,
            "actual": actual,
            "prediction": predicted
        })

    return {"results": results}

import json
import pandas as pd
from urllib.request import Request, urlopen
from pathlib import Path

project_folder = Path(__file__).resolve().parent
csv_path = project_folder / "ml model" / "demo_test_samples.csv"

samples = pd.read_csv(csv_path)

label_columns = ["actual_target", "predicted_target"]
feature_data = samples.drop(
    columns=[col for col in label_columns if col in samples.columns]
)

for i, row in feature_data.iterrows():
    payload = {"features": row.to_dict()}

    request = Request(
        "http://127.0.0.1:8000/predict",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urlopen(request) as response:
            result = json.loads(response.read().decode("utf-8"))

        actual_code = int(samples.iloc[i]["actual_target"])
        saved_code = int(samples.iloc[i]["predicted_target"])

        actual = "ATTACK" if actual_code == 1 else "BENIGN"
        saved_prediction = "ATTACK" if saved_code == 1 else "BENIGN"

        print(
            f"Record {i+1}: Actual={actual} | "
            f"Saved prediction={saved_prediction} | "
            f"API prediction={result['prediction']}"
        )

    except Exception as error:
        print(f"Record {i+1} failed: {error}")

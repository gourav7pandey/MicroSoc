
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent.parent
dataset = base / "dataset"

files = {
    "ATTACK": dataset / "attack_samples_1sec.csv.xlsx",
    "BENIGN": dataset / "benign_samples_1sec.csv"
}

for name, path in files.items():
    print(f"\n--- {name} DATASET ---")

    if not path.exists():
        print("File not found:", path)
        continue

    try:
        if path.suffix == ".xlsx":
            df = pd.read_excel(path, nrows=5)
        else:
            df = pd.read_csv(path, nrows=5)

        print("File read successfully!")
        print("Columns:", len(df.columns))
        print("First 5 rows:")
        print(df.head())

    except Exception as e:
        print("Error:", e)

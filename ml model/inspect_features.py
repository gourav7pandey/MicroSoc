
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent.parent
folder = base / "dataset"

files = {
    "ATTACK": folder / "attack_samples_1sec.csv.xlsx",
    "BENIGN": folder / "benign_samples_1sec.csv"
}

for name, path in files.items():
    print(f"\n========== {name} ==========")

    if path.suffix == ".xlsx":
        df = pd.read_excel(path, nrows=1000)
    else:
        df = pd.read_csv(path, nrows=1000)

    print("\nTOTAL COLUMNS:", len(df.columns))

    print("\nALL COLUMN NAMES:")
    for i, col in enumerate(df.columns, 1):
        print(i, col)

    print("\nDATA TYPES:")
    print(df.dtypes.value_counts())

    print("\nMISSING VALUES:")
    missing = df.isnull().sum()
    print(missing[missing > 0])

    print("\nDUPLICATE ROWS IN SAMPLE:", df.duplicated().sum())

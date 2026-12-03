
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent.parent
folder = base / "dataset"

attack_file = folder / "attack_samples_1sec.csv.xlsx"
benign_file = folder / "benign_samples_1sec.csv"

# Check column names only
attack_columns = pd.read_excel(attack_file, nrows=0).columns
benign_columns = pd.read_csv(benign_file, nrows=0).columns

print("ATTACK columns:", len(attack_columns))
print("BENIGN columns:", len(benign_columns))

print("\nColumns present only in ATTACK:")
print(sorted(set(attack_columns) - set(benign_columns)))

print("\nColumns present only in BENIGN:")
print(sorted(set(benign_columns) - set(attack_columns)))

# Read only label columns from Attack
attack_labels = pd.read_excel(
    attack_file,
    usecols=["label1", "label2"]
)

print("\nFULL ATTACK LABEL COUNTS")
print(attack_labels["label1"].value_counts())
print(attack_labels["label2"].value_counts())

# Read Benign CSV in smaller chunks
benign_counts = {"label1": {}, "label2": {}}
total_benign = 0

for chunk in pd.read_csv(
    benign_file,
    usecols=["label1", "label2"],
    chunksize=10000
):
    total_benign += len(chunk)

    for col in ["label1", "label2"]:
        counts = chunk[col].value_counts().to_dict()
        for label, count in counts.items():
            benign_counts[col][label] = (
                benign_counts[col].get(label, 0) + count
            )

print("\nFULL BENIGN ROWS:", total_benign)
print("FULL BENIGN LABEL COUNTS:", benign_counts)


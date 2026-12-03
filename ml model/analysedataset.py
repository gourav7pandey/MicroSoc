
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent.parent
dataset = base / "dataset"

attack = pd.read_excel(
    dataset / "attack_samples_1sec.csv.xlsx",
    nrows=1000
)

benign = pd.read_csv(
    dataset / "benign_samples_1sec.csv",
    nrows=1000
)

print("ATTACK DATA")
print("Shape:", attack.shape)
print("Columns:", attack.columns.tolist())

print("\nBENIGN DATA")
print("Shape:", benign.shape)
print("Columns:", benign.columns.tolist())

print("\nATTACK LABELS")
for col in ["label1", "label2", "label3", "label4"]:
    if col in attack.columns:
        print(col, attack[col].value_counts().head(10))

print("\nBENIGN LABELS")
for col in ["label1", "label2", "label3", "label4"]:
    if col in benign.columns:
        print(col, benign[col].value_counts().head(10))

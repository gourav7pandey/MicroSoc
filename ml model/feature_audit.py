
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent.parent
folder = base / "dataset"

attack = pd.read_excel(
    folder / "attack_samples_1sec.csv.xlsx",
    nrows=5000
)

benign = pd.read_csv(
    folder / "benign_samples_1sec.csv",
    nrows=5000
)

# Columns that must never be used as model inputs
exclude = {
    "device_name", "device_mac",
    "label_full", "label1", "label2", "label3", "label4",
    "timestamp", "timestamp_start", "timestamp_end"
}

attack_numeric = set(
    attack.select_dtypes(include="number").columns
) - exclude

benign_numeric = set(
    benign.select_dtypes(include="number").columns
) - exclude

common = sorted(attack_numeric & benign_numeric)

print("COMMON NUMERIC FEATURES:", len(common))
print("\nFEATURE NAMES:")
for col in common:
    print(col)

print("\nCONSTANT FEATURES IN ATTACK SAMPLE:")
print([
    col for col in common
    if attack[col].nunique(dropna=False) <= 1
])

print("\nCONSTANT FEATURES IN BENIGN SAMPLE:")
print([
    col for col in common
    if benign[col].nunique(dropna=False) <= 1
])

print("\nNON-NUMERIC COLUMNS:")
print([
    col for col in attack.columns
    if col not in common and col not in exclude
])

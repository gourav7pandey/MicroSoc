import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "dataset" / "attack_samples_1sec.csv.xlsx"

print("MICROSOC - COMPLETE LABEL ANALYSIS")

df = pd.read_excel(
    file_path,
    engine="openpyxl",
    usecols=["label_full", "label1", "label2", "label3", "label4"]
)

print("\nTOTAL DATASET ROWS:", len(df))

for col in df.columns:
    print("\n==============================")
    print("LABEL COLUMN:", col)
    print("==============================")
    print(df[col].value_counts(dropna=False).to_string())

print("\nLABEL ANALYSIS COMPLETE")
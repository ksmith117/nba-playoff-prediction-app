import pandas as pd

files = [
    "nba_2021_full_dataset.csv",
    "nba_2022_full_dataset.csv",
    "nba_2023_full_dataset.csv",
    "nba_2024_full_dataset.csv",
    "nba_2025_full_dataset.csv",
]

dfs = [pd.read_csv(f) for f in files]
combined = pd.concat(dfs, ignore_index=True)

combined.to_csv("nba_full_dataset.csv", index=False)

print("\nNBA FULL DATASET:")
print(combined.head(10))
print("\nRows:", len(combined))
print("Saved file: nba_full_dataset.csv")
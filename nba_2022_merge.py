import pandas as pd
from nba_build_season import get_regular_season

regular = get_regular_season(2022)
targets = pd.read_csv("nba_2022_targets.csv")

final = regular.merge(targets, on="team", how="left")

target_cols = [
    "play_in_flag",
    "playoff_qualification",
    "second_round_flag",
    "conference_finals_flag",
    "finals_flag",
    "won_title",
    "playoff_success_score",
]

for col in target_cols:
    final[col] = final[col].fillna(0).astype(int)

final.to_csv("nba_2022_full_dataset.csv", index=False)

print("\nNBA 2021-22 FULL DATASET (first 10 rows):")
print(final.head(10))
print("\nSaved file: nba_2022_full_dataset.csv")
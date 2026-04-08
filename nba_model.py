import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    mean_absolute_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

# -----------------------
# LOAD DATA
# -----------------------
df = pd.read_csv("nba_full_dataset.csv")

# -----------------------
# FEATURES / TARGETS
# -----------------------
feature_cols = [
    "wins",
    "losses",
    "win_pct",
    "ppg",
    "oppg",
    "srs",
    "point_diff",
    "seed",
]

main_target = "playoff_success_score"

binary_targets = [
    "play_in_flag",
    "playoff_qualification",
    "second_round_flag",
    "conference_finals_flag",
    "finals_flag",
    "won_title",
]

required_cols = feature_cols + [main_target] + binary_targets + ["season", "team", "conference"]
missing_cols = [c for c in required_cols if c not in df.columns]

if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

df = df.dropna(subset=feature_cols + [main_target]).copy()

X = df[feature_cols].copy()
y_main = df[main_target].astype(int)

# -----------------------
# TRAIN / TEST SPLIT
# -----------------------
X_train, X_test, y_train, y_test, train_idx, test_idx = train_test_split(
    X,
    y_main,
    df.index,
    test_size=0.2,
    random_state=42,
)

# -----------------------
# MAIN MODEL
# -----------------------
score_model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    max_depth=8,
    min_samples_leaf=2,
)
score_model.fit(X_train, y_train)

score_preds = score_model.predict(X_test)
score_preds_round = score_preds.round().clip(0, 6).astype(int)

mae = mean_absolute_error(y_test, score_preds)
r2 = r2_score(y_test, score_preds)

print("\n=== PLAYOFF SUCCESS SCORE MODEL ===")
print("MAE:", round(mae, 4))
print("R2:", round(r2, 4))

importance = pd.Series(score_model.feature_importances_, index=feature_cols).sort_values(ascending=False)
print("\nFeature Importance:")
print(importance)

# -----------------------
# BINARY MODELS
# -----------------------
binary_models = {}
print("\n=== BINARY TARGET MODELS ===")

for target in binary_targets:
    y_bin = df[target].astype(int)

    X_train_b, X_test_b, y_train_b, y_test_b = train_test_split(
        X,
        y_bin,
        test_size=0.2,
        random_state=42,
        stratify=y_bin if y_bin.nunique() > 1 else None,
    )

    clf = RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        max_depth=8,
        min_samples_leaf=2,
    )
    clf.fit(X_train_b, y_train_b)

    preds_b = clf.predict(X_test_b)
    acc = accuracy_score(y_test_b, preds_b)

    binary_models[target] = clf

    print(f"\n{target}")
    print("Accuracy:", round(acc, 4))
    print(classification_report(y_test_b, preds_b, zero_division=0))

# -----------------------
# SIMILAR TEAM ENGINE
# -----------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[feature_cols])

nn_model = NearestNeighbors(n_neighbors=3, metric="euclidean")
nn_model.fit(X_scaled)

print("\n=== SAMPLE SIMILAR TEAM LOOKUP ===")
sample_input = {
    "wins": 52,
    "losses": 30,
    "win_pct": 0.634,
    "ppg": 115.0,
    "oppg": 110.0,
    "srs": 4.5,
    "point_diff": 5.0,
    "seed": 3,
}

sample_df = pd.DataFrame([sample_input])
sample_scaled = scaler.transform(sample_df)

distances, indices = nn_model.kneighbors(sample_scaled)

for rank, idx in enumerate(indices[0], start=1):
    row = df.iloc[idx]
    print(
        f"{rank}. {row['season']} {row['team']} | "
        f"Score={row['playoff_success_score']} | "
        f"Playoffs={row['playoff_qualification']} | "
        f"Finals={row['finals_flag']} | "
        f"Title={row['won_title']}"
    )

# -----------------------
# SAVE TEST OUTPUTS
# -----------------------
results = df.loc[test_idx, ["season", "team", "conference"]].copy()
results["actual_score"] = y_test.values
results["predicted_score"] = score_preds
results["predicted_score_round"] = score_preds_round
results.to_csv("nba_model_test_results.csv", index=False)

print("\nSaved file: nba_model_test_results.csv")
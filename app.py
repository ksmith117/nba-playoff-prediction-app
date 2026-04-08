import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors

st.set_page_config(page_title="NBA Playoff Prediction App", layout="wide")


# -------------------------
# LOAD DATA
# -------------------------
@st.cache_data
def load_data():
    return pd.read_csv("nba_full_dataset.csv")


df = load_data()

feature_cols = ["win_pct", "seed", "ppg", "oppg", "srs", "point_diff"]


# -------------------------
# CUSTOM STYLING
# -------------------------
st.markdown("""
<style>
.main-title {
    font-size: 2.4rem;
    font-weight: 800;
    margin-bottom: 0.25rem;
}
.subtitle {
    font-size: 1rem;
    color: #666666;
    margin-bottom: 1.5rem;
}
.section-card {
    background-color: #f8f9fa;
    padding: 1rem 1.2rem;
    border-radius: 14px;
    margin-bottom: 1rem;
    border: 1px solid #e9ecef;
}
.badge {
    display: inline-block;
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.9rem;
}
.badge-elite {background:#d4edda; color:#155724;}
.badge-strong {background:#d1ecf1; color:#0c5460;}
.badge-mid {background:#fff3cd; color:#856404;}
.badge-low {background:#f8d7da; color:#721c24;}
.small-note {
    color:#666666;
    font-size:0.9rem;
}
</style>
""", unsafe_allow_html=True)


# -------------------------
# HELPERS
# -------------------------
def build_models(dataframe):
    X = dataframe[feature_cols]

    y_score = dataframe["playoff_success_score"]
    y_playoffs = dataframe["playoff_qualification"]
    y_second = dataframe["second_round_flag"]
    y_conf = dataframe["conference_finals_flag"]
    y_finals = dataframe["finals_flag"]
    y_title = dataframe["won_title"]

    score_model = RandomForestRegressor(n_estimators=200, random_state=42)
    score_model.fit(X, y_score)

    playoff_model = RandomForestClassifier(n_estimators=200, random_state=42)
    playoff_model.fit(X, y_playoffs)

    second_model = RandomForestClassifier(n_estimators=200, random_state=42)
    second_model.fit(X, y_second)

    conf_model = RandomForestClassifier(n_estimators=200, random_state=42)
    conf_model.fit(X, y_conf)

    finals_model = RandomForestClassifier(n_estimators=200, random_state=42)
    finals_model.fit(X, y_finals)

    title_model = RandomForestClassifier(n_estimators=200, random_state=42)
    title_model.fit(X, y_title)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    nn = NearestNeighbors(n_neighbors=3)
    nn.fit(X_scaled)

    return {
        "score_model": score_model,
        "playoff_model": playoff_model,
        "second_model": second_model,
        "conf_model": conf_model,
        "finals_model": finals_model,
        "title_model": title_model,
        "scaler": scaler,
        "nn": nn,
    }


def score_label(score):
    if score < 0.5:
        return "Likely misses playoffs"
    elif score < 1.5:
        return "Play-in level"
    elif score < 2.5:
        return "First-round level"
    elif score < 3.5:
        return "Second-round level"
    elif score < 4.5:
        return "Conference finals level"
    elif score < 5.5:
        return "NBA Finals level"
    return "Title level"


def score_badge(score):
    if score >= 5.5:
        return '<span class="badge badge-elite">Title-Level Profile</span>'
    elif score >= 3.5:
        return '<span class="badge badge-strong">Deep Playoff Profile</span>'
    elif score >= 2.0:
        return '<span class="badge badge-mid">Playoff Team Profile</span>'
    return '<span class="badge badge-low">Low-End Profile</span>'


def outcome_min_score(label):
    mapping = {
        "Make Playoffs": 2,
        "Reach Second Round": 3,
        "Reach Conference Finals": 4,
        "Reach NBA Finals": 5,
        "Win Title": 6,
    }
    return mapping[label]


# -------------------------
# HEADER
# -------------------------
st.markdown('<div class="main-title">🏀 NBA Playoff Prediction App</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Estimate playoff success from a team’s regular-season profile using historical NBA data from the play-in era.</div>',
    unsafe_allow_html=True
)

mode = st.sidebar.radio("Select Mode", ["Forward Prediction", "Reverse Prediction"])
conference_options = ["Overall"] + sorted(df["conference"].dropna().unique().tolist())
selected_conf = st.sidebar.selectbox("Conference Scope", conference_options)

if selected_conf == "Overall":
    filtered_df = df.copy()
else:
    filtered_df = df[df["conference"] == selected_conf].copy()

models = build_models(filtered_df)

score_model = models["score_model"]
playoff_model = models["playoff_model"]
second_model = models["second_model"]
conf_model = models["conf_model"]
finals_model = models["finals_model"]
title_model = models["title_model"]
scaler = models["scaler"]
nn = models["nn"]


# =========================
# FORWARD MODE
# =========================
if mode == "Forward Prediction":
    st.markdown('<div class="section-card"><h3>Forward Prediction</h3><div class="small-note">Enter a team profile, then run the model.</div></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        input_type = st.radio("Enter team record as:", ["Win %", "Wins & Losses"])

        if input_type == "Win %":
            win_pct_percent = st.number_input(
                "Win %",
                min_value=0,
                max_value=100,
                value=60,
                step=1,
                help="Whole-number win percentage. Example: 60 means 60%."
            )
            win_pct = win_pct_percent / 100.0
        else:
            wins = st.number_input("Wins", min_value=0, max_value=82, value=50, step=1)
            losses = st.number_input("Losses", min_value=0, max_value=82, value=32, step=1)
            total_games = wins + losses
            win_pct = wins / total_games if total_games > 0 else 0.0
            win_pct_percent = round(win_pct * 100)

        seed = st.number_input("Seed", min_value=1, max_value=15, value=4, step=1)
        ppg = st.number_input("Points Per Game (PPG)", min_value=90.0, max_value=130.0, value=112.0, step=0.1)

    with col2:
        oppg = st.number_input("Opponent Points Per Game (OPPG)", min_value=90.0, max_value=130.0, value=108.0, step=0.1)
        srs = st.number_input("SRS", min_value=-15.0, max_value=15.0, value=3.0, step=0.1)
        point_diff = st.number_input("Point Differential", min_value=-20.0, max_value=20.0, value=4.0, step=0.1)

        st.markdown("**Recommended ranges**")
        st.caption("Win %: 35–75 | Seed: 1–10 | PPG: 105–122 | OPPG: 102–118 | SRS: -8 to 10 | Point Differential: -10 to 12")

    if st.button("Run Prediction", use_container_width=True):
        input_df = pd.DataFrame([[win_pct, seed, ppg, oppg, srs, point_diff]], columns=feature_cols)

        score_pred = float(score_model.predict(input_df)[0])
        playoff_prob = float(playoff_model.predict_proba(input_df)[0][1])
        second_prob = float(second_model.predict_proba(input_df)[0][1])
        conf_prob = float(conf_model.predict_proba(input_df)[0][1])
        finals_prob = float(finals_model.predict_proba(input_df)[0][1])
        title_prob = float(title_model.predict_proba(input_df)[0][1])

        makes_playoffs = "Yes" if playoff_prob >= 0.5 else "No"

        st.markdown("### Prediction Results")
        st.markdown(score_badge(score_pred), unsafe_allow_html=True)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Makes Playoffs", makes_playoffs)
        m2.metric("Playoff Probability", f"{round(playoff_prob * 100, 1)}%")
        m3.metric("Success Score", f"{round(score_pred, 2)}")
        m4.metric("Conference Scope", selected_conf)

        m5, m6, m7, m8 = st.columns(4)
        m5.metric("Second Round", f"{round(second_prob * 100, 1)}%")
        m6.metric("Conference Finals", f"{round(conf_prob * 100, 1)}%")
        m7.metric("NBA Finals", f"{round(finals_prob * 100, 1)}%")
        m8.metric("Title", f"{round(title_prob * 100, 1)}%")

        st.markdown("### What This Means")
        st.info(
            f"This team profile looks like a **{score_label(score_pred).lower()}**. "
            f"With a **{win_pct_percent}% win rate**, **seed {seed}**, **{ppg:.1f} PPG**, **{oppg:.1f} OPPG**, "
            f"**SRS {srs:.1f}**, and **point differential {point_diff:.1f}**, the model estimates a "
            f"**{round(playoff_prob * 100, 1)}% chance** of making the playoffs."
        )

        st.markdown("### Most Similar Historical Teams")
        scaled_input = scaler.transform(input_df)
        distances, indices = nn.kneighbors(scaled_input)

        similar_rows = []
        for rank, idx in enumerate(indices[0], start=1):
            row = filtered_df.iloc[idx]
            similar_rows.append({
                "Rank": rank,
                "Season": row["season"],
                "Team": row["team"],
                "Seed": row["seed"],
                "Score": row["playoff_success_score"],
                "Made Playoffs": row["playoff_qualification"],
                "Conf Finals": row["conference_finals_flag"],
                "Finals": row["finals_flag"],
                "Title": row["won_title"],
            })

        st.dataframe(pd.DataFrame(similar_rows), use_container_width=True)

# =========================
# REVERSE MODE
# =========================
else:
    st.markdown('<div class="section-card"><h3>Reverse Prediction</h3><div class="small-note">Choose a target playoff outcome and estimate the profile usually needed.</div></div>', unsafe_allow_html=True)

    desired_outcome = st.selectbox(
        "Choose a playoff goal",
        [
            "Make Playoffs",
            "Reach Second Round",
            "Reach Conference Finals",
            "Reach NBA Finals",
            "Win Title",
        ],
    )

    if st.button("Run Reverse Prediction", use_container_width=True):
        min_score = outcome_min_score(desired_outcome)
        similar = filtered_df[filtered_df["playoff_success_score"] >= min_score].copy()

        if len(similar) == 0:
            st.warning("Not enough historical teams in this conference scope for that outcome.")
        else:
            avg_win_pct = similar["win_pct"].mean()
            avg_seed = similar["seed"].mean()
            avg_ppg = similar["ppg"].mean()
            avg_oppg = similar["oppg"].mean()
            avg_srs = similar["srs"].mean()
            avg_point_diff = similar["point_diff"].mean()

            st.markdown("### Estimated Profile Needed")

            r1, r2, r3 = st.columns(3)
            r1.metric("Estimated Win %", f"{round(avg_win_pct * 100, 1)}%")
            r2.metric("Estimated Seed", f"{round(avg_seed, 1)}")
            r3.metric("Estimated SRS", f"{round(avg_srs, 2)}")

            r4, r5, r6 = st.columns(3)
            r4.metric("Estimated PPG", f"{round(avg_ppg, 1)}")
            r5.metric("Estimated OPPG", f"{round(avg_oppg, 1)}")
            r6.metric("Point Differential", f"{round(avg_point_diff, 2)}")

            st.markdown("### What This Means")
            st.info(
                f"To **{desired_outcome.lower()}** in the **{selected_conf}** scope, teams have typically had "
                f"about a **{round(avg_win_pct * 100, 1)}% win rate**, around a **{round(avg_seed, 1)} seed**, "
                f"roughly **{round(avg_ppg, 1)} PPG**, **{round(avg_oppg, 1)} OPPG**, **SRS {round(avg_srs, 2)}**, "
                f"and **point differential {round(avg_point_diff, 2)}**."
            )

            st.markdown("### Example Teams That Reached This Level")
            example_cols = [
                "season", "team", "seed", "win_pct", "ppg", "oppg", "srs", "point_diff", "playoff_success_score"
            ]
            st.dataframe(
                similar[example_cols].sort_values(["season", "team"]).reset_index(drop=True),
                use_container_width=True,
            )

# -------------------------
# EXPLANATIONS
# -------------------------
st.markdown("---")

with st.expander("Metric Explanations"):
    st.markdown("""
**SRS (Simple Rating System)**  
SRS combines scoring margin and strength of schedule. Higher SRS usually means a stronger team.

**Point Differential**  
Average scoring margin: points scored minus points allowed. Positive is better.

**Win %**  
Regular-season win percentage. Higher values usually improve playoff chances.

**Seed**  
Conference playoff position. Lower numbers are better.
""")

with st.expander("Quick Range Guide"):
    st.markdown("""
**Win %**
- 70–100% → elite
- 60–69% → strong contender
- 50–59% → solid playoff team
- 40–49% → fringe playoff / play-in
- below 40% → below-average profile

**SRS**
- 8+ → elite
- 4 to 7.9 → strong contender
- 1 to 3.9 → solid playoff team
- 0 to 0.9 → fringe playoff team
- below 0 → below-average team

**Point Differential**
- 8+ → dominant
- 4 to 7.9 → strong
- 1 to 3.9 → competitive
- 0 to 0.9 → borderline positive
- below 0 → being outscored

**Playoff Success Score**
- 0 → missed playoffs
- 1 → lost in play-in
- 2 → lost in first round
- 3 → lost in second round
- 4 → lost in conference finals
- 5 → lost in NBA Finals
- 6 → won title
""")
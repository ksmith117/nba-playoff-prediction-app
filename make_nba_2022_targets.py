import pandas as pd

rows = [
    ["Miami Heat", 0, 1, 1, 1, 0, 0, 4],
    ["Boston Celtics", 0, 1, 1, 1, 1, 0, 5],
    ["Milwaukee Bucks", 0, 1, 1, 0, 0, 0, 3],
    ["Philadelphia 76ers", 0, 1, 1, 0, 0, 0, 3],
    ["Toronto Raptors", 0, 1, 0, 0, 0, 0, 2],
    ["Chicago Bulls", 0, 1, 0, 0, 0, 0, 2],
    ["Brooklyn Nets", 1, 1, 0, 0, 0, 0, 2],
    ["Cleveland Cavaliers", 1, 0, 0, 0, 0, 0, 1],
    ["Atlanta Hawks", 1, 1, 0, 0, 0, 0, 2],
    ["Charlotte Hornets", 1, 0, 0, 0, 0, 0, 1],
    ["New York Knicks", 0, 0, 0, 0, 0, 0, 0],
    ["Washington Wizards", 0, 0, 0, 0, 0, 0, 0],
    ["Indiana Pacers", 0, 0, 0, 0, 0, 0, 0],
    ["Detroit Pistons", 0, 0, 0, 0, 0, 0, 0],
    ["Orlando Magic", 0, 0, 0, 0, 0, 0, 0],
    ["Phoenix Suns", 0, 1, 1, 1, 1, 0, 5],
    ["Memphis Grizzlies", 0, 1, 1, 0, 0, 0, 3],
    ["Golden State Warriors", 0, 1, 1, 1, 1, 1, 6],
    ["Dallas Mavericks", 0, 1, 1, 1, 0, 0, 4],
    ["Utah Jazz", 0, 1, 0, 0, 0, 0, 2],
    ["Denver Nuggets", 0, 1, 0, 0, 0, 0, 2],
    ["Minnesota Timberwolves", 1, 1, 0, 0, 0, 0, 2],
    ["Los Angeles Clippers", 1, 1, 0, 0, 0, 0, 2],
    ["New Orleans Pelicans", 1, 1, 0, 0, 0, 0, 2],
    ["San Antonio Spurs", 1, 0, 0, 0, 0, 0, 1],
    ["Los Angeles Lakers", 0, 0, 0, 0, 0, 0, 0],
    ["Sacramento Kings", 0, 0, 0, 0, 0, 0, 0],
    ["Portland Trail Blazers", 0, 0, 0, 0, 0, 0, 0],
    ["Oklahoma City Thunder", 0, 0, 0, 0, 0, 0, 0],
    ["Houston Rockets", 0, 0, 0, 0, 0, 0, 0],
]

df = pd.DataFrame(rows, columns=[
    "team",
    "play_in_flag",
    "playoff_qualification",
    "second_round_flag",
    "conference_finals_flag",
    "finals_flag",
    "won_title",
    "playoff_success_score",
])

df.to_csv("nba_2022_targets.csv", index=False)

print(df.head(10))
print("\nSaved file: nba_2022_targets.csv")
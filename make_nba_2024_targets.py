import pandas as pd

rows = [
    # EAST
    ["Milwaukee Bucks", 0, 1, 0, 0, 0, 0, 2],
    ["Boston Celtics", 0, 1, 1, 1, 1, 1, 6],
    ["Philadelphia 76ers", 1, 1, 0, 0, 0, 0, 2],
    ["Cleveland Cavaliers", 0, 1, 1, 0, 0, 0, 3],
    ["New York Knicks", 0, 1, 1, 0, 0, 0, 3],
    ["Brooklyn Nets", 0, 0, 0, 0, 0, 0, 0],
    ["Atlanta Hawks", 1, 0, 0, 0, 0, 0, 1],
    ["Miami Heat", 1, 1, 0, 0, 0, 0, 2],
    ["Toronto Raptors", 0, 0, 0, 0, 0, 0, 0],
    ["Chicago Bulls", 1, 0, 0, 0, 0, 0, 1],
    ["Indiana Pacers", 0, 1, 1, 1, 0, 0, 4],
    ["Washington Wizards", 0, 0, 0, 0, 0, 0, 0],
    ["Orlando Magic", 0, 1, 0, 0, 0, 0, 2],
    ["Charlotte Hornets", 0, 0, 0, 0, 0, 0, 0],
    ["Detroit Pistons", 0, 0, 0, 0, 0, 0, 0],

    # WEST
    ["Denver Nuggets", 0, 1, 1, 0, 0, 0, 3],
    ["Memphis Grizzlies", 0, 0, 0, 0, 0, 0, 0],
    ["Sacramento Kings", 1, 0, 0, 0, 0, 0, 1],
    ["Phoenix Suns", 0, 1, 0, 0, 0, 0, 2],
    ["Los Angeles Clippers", 0, 0, 0, 0, 0, 0, 0],
    ["Golden State Warriors", 1, 0, 0, 0, 0, 0, 1],
    ["Los Angeles Lakers", 1, 1, 0, 0, 0, 0, 2],
    ["Minnesota Timberwolves", 0, 1, 1, 1, 0, 0, 4],
    ["New Orleans Pelicans", 1, 1, 0, 0, 0, 0, 2],
    ["Oklahoma City Thunder", 0, 1, 1, 0, 0, 0, 3],
    ["Dallas Mavericks", 0, 1, 1, 1, 1, 0, 5],
    ["Utah Jazz", 0, 0, 0, 0, 0, 0, 0],
    ["Portland Trail Blazers", 0, 0, 0, 0, 0, 0, 0],
    ["Houston Rockets", 0, 0, 0, 0, 0, 0, 0],
    ["San Antonio Spurs", 0, 0, 0, 0, 0, 0, 0],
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

df.to_csv("nba_2024_targets.csv", index=False)

print(df.head(10))
print("\nSaved file: nba_2024_targets.csv")
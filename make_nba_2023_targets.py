import pandas as pd

rows = [
    # EAST
    ["Milwaukee Bucks", 0, 1, 0, 0, 0, 0, 2],
    ["Boston Celtics", 0, 1, 1, 1, 0, 0, 4],
    ["Philadelphia 76ers", 0, 1, 1, 0, 0, 0, 3],
    ["Cleveland Cavaliers", 0, 1, 0, 0, 0, 0, 2],
    ["New York Knicks", 0, 1, 1, 0, 0, 0, 3],
    ["Brooklyn Nets", 0, 1, 0, 0, 0, 0, 2],
    ["Atlanta Hawks", 1, 1, 0, 0, 0, 0, 2],
    ["Miami Heat", 1, 1, 1, 1, 1, 0, 5],
    ["Toronto Raptors", 1, 0, 0, 0, 0, 0, 1],
    ["Chicago Bulls", 1, 0, 0, 0, 0, 0, 1],
    ["Indiana Pacers", 0, 0, 0, 0, 0, 0, 0],
    ["Washington Wizards", 0, 0, 0, 0, 0, 0, 0],
    ["Orlando Magic", 0, 0, 0, 0, 0, 0, 0],
    ["Charlotte Hornets", 0, 0, 0, 0, 0, 0, 0],
    ["Detroit Pistons", 0, 0, 0, 0, 0, 0, 0],

    # WEST
    ["Denver Nuggets", 0, 1, 1, 1, 1, 1, 6],
    ["Memphis Grizzlies", 0, 1, 0, 0, 0, 0, 2],
    ["Sacramento Kings", 0, 1, 0, 0, 0, 0, 2],
    ["Phoenix Suns", 0, 1, 1, 0, 0, 0, 3],
    ["Los Angeles Clippers", 0, 1, 0, 0, 0, 0, 2],
    ["Golden State Warriors", 0, 1, 1, 0, 0, 0, 3],
    ["Los Angeles Lakers", 1, 1, 1, 1, 0, 0, 4],
    ["Minnesota Timberwolves", 1, 1, 0, 0, 0, 0, 2],
    ["New Orleans Pelicans", 1, 0, 0, 0, 0, 0, 1],
    ["Oklahoma City Thunder", 1, 0, 0, 0, 0, 0, 1],
    ["Dallas Mavericks", 0, 0, 0, 0, 0, 0, 0],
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

df.to_csv("nba_2023_targets.csv", index=False)

print(df.head(10))
print("\nSaved file: nba_2023_targets.csv")
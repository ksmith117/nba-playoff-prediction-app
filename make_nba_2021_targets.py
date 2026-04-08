import pandas as pd

rows = [
    ["Philadelphia 76ers",0,1,1,0,0,0,3],
    ["Brooklyn Nets",0,1,1,0,0,0,3],
    ["Milwaukee Bucks",0,1,1,1,1,1,6],
    ["New York Knicks",0,1,0,0,0,0,2],
    ["Atlanta Hawks",0,1,1,1,0,0,4],
    ["Miami Heat",0,1,0,0,0,0,2],
    ["Boston Celtics",1,1,0,0,0,0,2],
    ["Washington Wizards",1,1,0,0,0,0,2],
    ["Indiana Pacers",1,0,0,0,0,0,1],
    ["Charlotte Hornets",1,0,0,0,0,0,1],
    ["Toronto Raptors",0,0,0,0,0,0,0],
    ["Chicago Bulls",0,0,0,0,0,0,0],
    ["Cleveland Cavaliers",0,0,0,0,0,0,0],
    ["Orlando Magic",0,0,0,0,0,0,0],
    ["Detroit Pistons",0,0,0,0,0,0,0],
    ["Utah Jazz",0,1,1,0,0,0,3],
    ["Phoenix Suns",0,1,1,1,1,0,5],
    ["Denver Nuggets",0,1,1,0,0,0,3],
    ["Los Angeles Clippers",0,1,1,1,0,0,4],
    ["Dallas Mavericks",0,1,0,0,0,0,2],
    ["Portland Trail Blazers",0,1,0,0,0,0,2],
    ["Los Angeles Lakers",1,1,0,0,0,0,2],
    ["Memphis Grizzlies",1,1,0,0,0,0,2],
    ["Golden State Warriors",1,0,0,0,0,0,1],
    ["San Antonio Spurs",1,0,0,0,0,0,1],
    ["New Orleans Pelicans",0,0,0,0,0,0,0],
    ["Sacramento Kings",0,0,0,0,0,0,0],
    ["Minnesota Timberwolves",0,0,0,0,0,0,0],
    ["Oklahoma City Thunder",0,0,0,0,0,0,0],
    ["Houston Rockets",0,0,0,0,0,0,0],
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

df.to_csv("nba_2021_targets.csv", index=False)

print(df.head(10))
print("\nSaved file: nba_2021_targets.csv")
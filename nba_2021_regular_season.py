import pandas as pd
from io import StringIO
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

SEASON = 2021
STANDINGS_URL = f"https://www.basketball-reference.com/leagues/NBA_{SEASON}_standings.html"
RATINGS_URL = f"https://www.basketball-reference.com/leagues/NBA_{SEASON}_ratings.html"


def fetch_html_selenium(url: str) -> str:
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1400,1000")

    driver = webdriver.Chrome(options=options)
    try:
        driver.get(url)
        time.sleep(4)
        return driver.page_source
    finally:
        driver.quit()


def flatten_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [
            "_".join([str(x).strip() for x in col if str(x).strip() and str(x) != "nan"])
            for col in df.columns
        ]
    else:
        df.columns = [str(c).strip() for c in df.columns]
    return df


def load_table_from_html(html: str, contains_cols: list[str]) -> pd.DataFrame:
    tables = pd.read_html(StringIO(html))
    for df in tables:
        df = flatten_columns(df)
        cols = [str(c) for c in df.columns]
        if all(any(req.lower() in c.lower() for c in cols) for req in contains_cols):
            return df.copy()
    raise ValueError(f"Could not find table with columns like: {contains_cols}")


def find_col(df: pd.DataFrame, keyword: str) -> str:
    for col in df.columns:
        if keyword.lower() in str(col).lower():
            return col
    raise ValueError(f"Could not find column containing '{keyword}'. Columns: {list(df.columns)}")


def clean_team_name(name: str) -> str:
    name = str(name).replace("*", "").strip()
    team_map = {
        "LA Clippers": "Los Angeles Clippers",
        "LA Lakers": "Los Angeles Lakers",
    }
    return team_map.get(name, name)


def main():
    standings_html = fetch_html_selenium(STANDINGS_URL)
    ratings_html = fetch_html_selenium(RATINGS_URL)

    east = load_table_from_html(standings_html, ["Eastern Conference", "W", "L"])
    west = load_table_from_html(standings_html, ["Western Conference", "W", "L"])
    ratings = load_table_from_html(ratings_html, ["Team", "ORtg", "DRtg", "NRtg"])

    east = flatten_columns(east)
    west = flatten_columns(west)
    ratings = flatten_columns(ratings)

    east_team_col = find_col(east, "Eastern Conference")
    west_team_col = find_col(west, "Western Conference")
    w_col_e = find_col(east, "W")
    l_col_e = find_col(east, "L")
    pct_col_e = find_col(east, "W/L%")

    w_col_w = find_col(west, "W")
    l_col_w = find_col(west, "L")
    pct_col_w = find_col(west, "W/L%")

    team_col_r = find_col(ratings, "Team")
    ortg_col = find_col(ratings, "ORtg")
    drtg_col = find_col(ratings, "DRtg")
    nrtg_col = find_col(ratings, "NRtg")

    east = east[[east_team_col, w_col_e, l_col_e, pct_col_e]].copy()
    west = west[[west_team_col, w_col_w, l_col_w, pct_col_w]].copy()

    east.columns = ["team", "wins", "losses", "win_pct"]
    west.columns = ["team", "wins", "losses", "win_pct"]

    east["conference"] = "East"
    west["conference"] = "West"

    standings = pd.concat([east, west], ignore_index=True)
    standings["team"] = standings["team"].apply(clean_team_name)
    standings["seed"] = standings.groupby("conference").cumcount() + 1

    ratings = ratings[[team_col_r, ortg_col, drtg_col, nrtg_col]].copy()
    ratings.columns = ["team", "off_rtg", "def_rtg", "net_rtg"]
    ratings["team"] = ratings["team"].apply(clean_team_name)

    out = standings.merge(ratings, on="team", how="left")
    out.insert(0, "season", "2020-21")

    out["wins"] = pd.to_numeric(out["wins"], errors="coerce").astype("Int64")
    out["losses"] = pd.to_numeric(out["losses"], errors="coerce").astype("Int64")
    out["win_pct"] = pd.to_numeric(out["win_pct"], errors="coerce")
    out["seed"] = pd.to_numeric(out["seed"], errors="coerce").astype("Int64")
    out["off_rtg"] = pd.to_numeric(out["off_rtg"], errors="coerce")
    out["def_rtg"] = pd.to_numeric(out["def_rtg"], errors="coerce")
    out["net_rtg"] = pd.to_numeric(out["net_rtg"], errors="coerce")

    out = out.sort_values(["conference", "seed"]).reset_index(drop=True)

    out.to_csv("nba_2021_regular_season.csv", index=False)

    print("\nNBA 2020-21 REGULAR SEASON (first 10 rows):")
    print(out.head(10))
    print("\nSaved file: nba_2021_regular_season.csv")


if __name__ == "__main__":
    main()
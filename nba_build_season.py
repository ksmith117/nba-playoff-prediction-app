import pandas as pd
from io import StringIO
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time


def fetch_html(url: str) -> str:
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1400,1000")

    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(60)

    try:
        driver.get(url)
        time.sleep(5)
        return driver.page_source
    except Exception as e:
        print(f"Error loading {url}: {e}")
        return ""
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


def clean_team_name(name: str) -> str:
    name = str(name).replace("*", "").strip()
    team_map = {
        "LA Clippers": "Los Angeles Clippers",
        "LA Lakers": "Los Angeles Lakers",
    }
    return team_map.get(name, name)


def remove_division_rows(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df[
        ~df["team"].astype(str).str.contains("Division", case=False, na=False)
    ].copy()
    return df


def pick_conference_table(tables, conference_col):
    candidates = []
    for tbl in tables:
        tbl = flatten_columns(tbl)
        cols = [str(c) for c in tbl.columns]
        if conference_col in cols and "W" in cols and "L" in cols and "W/L%" in cols:
            candidates.append(tbl)

    if not candidates:
        raise ValueError(f"Could not find table for {conference_col}")

    # Prefer the real conference standings table: 15 rows, not 18-row division summary
    candidates = sorted(candidates, key=lambda x: (abs(len(x) - 15), len(x)))
    return candidates[0].copy()


def get_regular_season(season: int) -> pd.DataFrame:
    print(f"\nLoading season {season}...")

    standings_url = f"https://www.basketball-reference.com/leagues/NBA_{season}_standings.html"
    standings_html = fetch_html(standings_url)

    if standings_html == "":
        print("Failed to load standings page.")
        return pd.DataFrame()

    standings_tables = [flatten_columns(t) for t in pd.read_html(StringIO(standings_html))]

    east = pick_conference_table(standings_tables, "Eastern Conference")
    west = pick_conference_table(standings_tables, "Western Conference")

    east = east[["Eastern Conference", "W", "L", "W/L%", "PS/G", "PA/G", "SRS"]].copy()
    west = west[["Western Conference", "W", "L", "W/L%", "PS/G", "PA/G", "SRS"]].copy()

    east.columns = ["team", "wins", "losses", "win_pct", "ppg", "oppg", "srs"]
    west.columns = ["team", "wins", "losses", "win_pct", "ppg", "oppg", "srs"]

    east["team"] = east["team"].apply(clean_team_name)
    west["team"] = west["team"].apply(clean_team_name)

    east = remove_division_rows(east)
    west = remove_division_rows(west)

    east["conference"] = "East"
    west["conference"] = "West"

    east["seed"] = range(1, len(east) + 1)
    west["seed"] = range(1, len(west) + 1)

    df = pd.concat([east, west], ignore_index=True)

    for col in ["wins", "losses", "win_pct", "ppg", "oppg", "srs", "seed"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["point_diff"] = (df["ppg"] - df["oppg"]).round(2)

    df.insert(0, "season", f"{season-1}-{str(season)[-2:]}")
    df = df.sort_values(["conference", "seed"]).reset_index(drop=True)

    print("Season loaded successfully")
    print("Rows:", len(df))
    return df
import json
from pathlib import Path

import numpy as np
import pandas as pd

RAW = Path("data/raw")
WYNIK = Path("data/processed/strzaly.csv")

FLAGI = ["under_pressure", "shot.first_time", "shot.aerial_won",
         "shot.one_on_one", "shot.open_goal", "shot.deflected"]

KOLUMNY = ["match_id", "period", "minute", "second",
           "team.name", "player.name", "position.name",
           "location.x", "location.y", "play_pattern.name",
           "shot.body_part.name", "shot.type.name", "shot.technique.name",
           *FLAGI, "shot.outcome.name", "shot.statsbomb_xg"]


def strzaly_z_meczu(match_id):
    zdarzenia = json.loads((RAW / f"{match_id}.json").read_text(encoding="utf-8"))
    df = pd.json_normalize([z for z in zdarzenia if z["type"]["name"] == "Shot"])
    df["match_id"] = match_id
    df["location.x"] = df["location"].str[0]
    df["location.y"] = df["location"].str[1]
    # flaga jest w pliku tylko wtedy, gdy ma wartość true
    for f in FLAGI:
        df[f] = df[f].notna().astype(int) if f in df else 0
    return df[KOLUMNY]


def main():
    mecze = pd.read_json(RAW / "mecze.json")
    df = pd.concat([strzaly_z_meczu(i) for i in mecze["match_id"]], ignore_index=True)
    print("Wszystkie strzały:", len(df))

    df = df[df["shot.type.name"] != "Penalty"].copy()
    df["goal"] = (df["shot.outcome.name"] == "Goal").astype(int)

    # bramka: x = 120, słupki y = 36 i y = 44
    dx = 120 - df["location.x"]
    dy = df["location.y"] - 40
    df["distance"] = np.hypot(dx, dy)
    df["angle"] = np.degrees(np.arctan2(8 * dx, dx**2 + dy**2 - 16)).clip(lower=0)

    df = df.merge(mecze[["match_id", "competition"]], on="match_id")
    WYNIK.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(WYNIK, index=False)
    print("Po usunięciu karnych:", len(df), "| gole:", df["goal"].sum())


if __name__ == "__main__":
    main()

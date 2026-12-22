import json
from pathlib import Path

import requests

URL = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
RAW = Path("data/raw")

# (competition_id, season_id): nazwa
ROZGRYWKI = {
    (2, 27): "Premier League 2015/16",
    (43, 3): "Mundial 2018",
    (43, 106): "Mundial 2022",
    (55, 43): "Euro 2020",
    (55, 282): "Euro 2024",
}


def pobierz(adres):
    r = requests.get(adres, timeout=120)
    r.raise_for_status()
    return r.json()


def main():
    RAW.mkdir(parents=True, exist_ok=True)

    mecze = []
    for (comp, sezon), nazwa in ROZGRYWKI.items():
        for m in pobierz(f"{URL}/matches/{comp}/{sezon}.json"):
            mecze.append({
                "match_id": m["match_id"],
                "competition": nazwa,
                "match_date": m["match_date"],
                "home_team": m["home_team"]["home_team_name"],
                "away_team": m["away_team"]["away_team_name"],
            })
    (RAW / "mecze.json").write_text(json.dumps(mecze, ensure_ascii=False), encoding="utf-8")

    for i, m in enumerate(mecze, 1):
        plik = RAW / f"{m['match_id']}.json"
        if not plik.exists():
            dane = pobierz(f"{URL}/events/{m['match_id']}.json")
            plik.write_text(json.dumps(dane, ensure_ascii=False), encoding="utf-8")
        print(f"{i}/{len(mecze)}", end="\r")
    print(f"\nPobrano {len(mecze)} meczów")


if __name__ == "__main__":
    main()

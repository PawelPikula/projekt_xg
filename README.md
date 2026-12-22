# Model xG na danych StatsBomb

Projekt z zakresu analizy danych, Politechnika Lubelska, Inżynieria i Analiza Danych

Autorzy: Paweł Pikula, Sebastian Soleme, Olaf Niedziela

Model szacuje prawdopodobieństwo, że strzał zakończy się golem. Porównujemy regresję logistyczną, las losowy, XGBoost, CatBoost i sieć neuronową z xG firmy StatsBomb, a potem sprawdzamy, kto strzela więcej goli, niż wynika z jego sytuacji.

## Wyniki (zbiór testowy, 3034 strzały)

| Model | log loss | Brier | ROC AUC |
|---|---|---|---|
| StatsBomb xG | 0,273 | 0,077 | 0,786 |
| CatBoost | 0,278 | 0,079 | 0,779 |
| XGBoost | 0,279 | 0,079 | 0,775 |
| Sieć neuronowa | 0,281 | 0,080 | 0,772 |
| Las losowy | 0,282 | 0,080 | 0,770 |
| Regresja logistyczna | 0,283 | 0,081 | 0,767 |
| Stała (średnia) | 0,329 | 0,091 | 0,500 |

## Pliki

- `analiza_xg.ipynb` – cała analiza z kodem i opisem
- `raport.pdf` – to samo bez kodu
- `src/pobierz_dane.py` – pobiera 610 meczów do `data/raw` (poza repozytorium)
- `src/przygotuj_dane.py` – tworzy `data/processed/strzaly.csv`
- `wykresy/` – wykresy z notebooka

## Uruchomienie

Potrzebny jest Python 3.12 lub nowszy.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook analiza_xg.ipynb
```

`strzaly.csv` jest w repozytorium. Żeby odtworzyć go od zera:

```bash
python src/pobierz_dane.py
python src/przygotuj_dane.py
```

Na Macu XGBoost wymaga biblioteki OpenMP: `brew install libomp`.

## Dane

[StatsBomb Open Data](https://github.com/statsbomb/open-data): Premier League 2015/16, mundiale 2018 i 2022, Euro 2020 i 2024.

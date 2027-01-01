# Free football results dataset: CSV files for 92 leagues, with half-time scores and goal minutes

**76,805 football (soccer) matches from 92 leagues in 42 countries, as plain CSV files.** Each row holds the full-time score, the half-time score, the kick-off time in UTC and the minute of every goal; the few gaps are listed [below](#good-to-know-before-you-use-it). Three complete seasons per league (2023 to 2026), from the Premier League down to the National League North and South, Serie C, 3. Liga, the Spanish regional groups, and four women's leagues.

No API key, no sign-up. Licence: [CC BY 4.0](LICENSE).

## Download

| What | File |
|---|---|
| All matches in one CSV (9.7 MB) | [`football_results.csv`](football_results.csv) |
| One CSV per league | [`leagues/`](leagues), listed [below](#leagues) |
| List of leagues with seasons and match counts | [`leagues.csv`](leagues.csv) |

```python
import pandas as pd

base = "https://raw.githubusercontent.com/ddevetak/football-results-dataset/main/"
matches = pd.read_csv(base + "football_results.csv")                      # all 92 leagues
premier = pd.read_csv(base + "leagues/england-premier-league.csv")       # one league

print(premier.groupby("season").total_goals.mean().round(2))
```

```r
premier <- read.csv("https://raw.githubusercontent.com/ddevetak/football-results-dataset/main/leagues/england-premier-league.csv")
```

For Excel or Google Sheets, open a league file here and use "Download raw file", or `=IMPORTDATA("...")` with the raw address of a league file.

## Columns

| Column | Meaning |
|---|---|
| `league`, `league_name`, `country` | short code (`premier`), name, country |
| `season` | `2024-2025` for autumn-to-spring leagues, `2025` for calendar-year leagues |
| `match_date`, `time`, `kickoff_utc` | date and kick-off time, all in UTC |
| `home_team`, `away_team` | club names, spelled the same way within a season |
| `ht_result`, `ft_result` | half-time and full-time score, home:away |
| `home_goals`, `away_goals`, `total_goals` | full-time goals |
| `result` | `H` home win, `D` draw, `A` away win |
| `first_goal_time`, `all_goal_times` | minute of the first goal; minutes of all goals (`12,45,78`) |

## What people use it for

**Goal timing.** When the goals fall, over all 92 leagues (206,993 goals with a known minute):

| Minutes | Goals | Share |
|---|---|---|
| 1-15 | 26,805 | 12.9% |
| 16-30 | 28,924 | 14.0% |
| 31-45 | 30,352 | 14.7% |
| 45+ | 5,904 | 2.9% |
| 46-60 | 33,245 | 16.1% |
| 61-75 | 33,332 | 16.1% |
| 76-90 | 33,642 | 16.3% |
| 90+ | 14,789 | 7.1% |

**Machine learning and match prediction.** Results are 43.3% home wins, 25.9% draws and 30.8% away wins. Three seasons per league give two to train on and one to test on.

**A Dixon-Coles model.** [`examples/dixon_coles.py`](examples/dixon_coles.py) fits one league on two seasons and scores the third. For the Premier League it prints:

```text
leagues/england-premier-league.csv: trained on 2023-2024 and 2024-2025, tested on 2025-2026
matches scored: 306, home advantage 0.133, rho -0.021
log loss, Dixon-Coles:          1.0195
log loss, league average H/D/A: 1.0814
```

It is a starting point, not a finished model: in Germany's 3. Liga the same script scores 1.1240, worse than the league average of 1.0706.

## Good to know before you use it

- **Stoppage time.** A goal at 45+2 is stored as 47 and a goal at 90+4 as 94. To split goals by half, use `ht_result`, not "minute up to 45". The table above does that.
- **The goal list does not say which team scored.**
- **Gaps.** 58 matches with goals have no minutes, 43 list a different number of minutes than goals, 77 have no half-time score and 5 have no kick-off time.
- **Play-offs.** Many 2025-2026 files include the league's play-offs, so a club from another division can appear with a few matches. Matches decided after extra time or penalties are left out.
- **Not in here:** betting odds, xG, shots, line-ups, scorers, and the season being played now. The API has xG, shots and the current season: see [below](#xg-data-for-football-matches).

## Leagues

| Country | League | Seasons | Matches | Goals per match | Goal minutes known |
|---|---|---|---|---|---|
| Algeria | [Ligue 1](leagues/algeria-ligue-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 720 | 2.18 | 99.8% |
| Australia | [A-League](leagues/australia-a-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 492 | 3.15 | 100% |
| Austria | [2. Liga](leagues/austria-2-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 703 | 2.88 | 99.5% |
| Austria | [Bundesliga](leagues/austria-bundesliga.csv) | 2023-2024, 2024-2025, 2025-2026 | 459 | 2.68 | 100% |
| Azerbaijan | [Premier League](leagues/azerbaijan-premier-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 559 | 2.54 | 99.8% |
| Belgium | [Jupiler Pro League](leagues/belgium-jupiler-pro-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 799 | 2.72 | 99.9% |
| Belgium | [Super League Women](leagues/belgium-super-league-women.csv) | 2023-2024, 2024-2025, 2025-2026 | 282 | 3.17 | 100% |
| Brazil | [Serie A Betano](leagues/brazil-serie-a-betano.csv) | 2023, 2024, 2025 | 1,135 | 2.48 | 100% |
| Brazil | [Serie B Superbet](leagues/brazil-serie-b-superbet.csv) | 2023, 2024, 2025 | 1,133 | 2.17 | 100% |
| Bulgaria | [Parva liga](leagues/bulgaria-parva-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 773 | 2.38 | 99.9% |
| China | [Super League](leagues/china-super-league.csv) | 2023, 2024, 2025 | 720 | 3.04 | 100% |
| Czech Republic | [3. CFL - Group A](leagues/czech-republic-3-cfl-group-a.csv) | 2023-2024, 2024-2025, 2025-2026 | 752 | 3.21 | 100% |
| Czech Republic | [3. CFL - Group B](leagues/czech-republic-3-cfl-group-b.csv) | 2023-2024, 2024-2025, 2025-2026 | 784 | 3.10 | 99.7% |
| Czech Republic | [ChNL](leagues/czech-republic-chnl.csv) | 2023-2024, 2024-2025, 2025-2026 | 720 | 2.69 | 100% |
| Czech Republic | [Chance Liga](leagues/czech-republic-chance-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 758 | 2.69 | 99.9% |
| Denmark | [1st Division](leagues/denmark-1st-division.csv) | 2023-2024, 2024-2025, 2025-2026 | 456 | 2.88 | 100% |
| Denmark | [Superliga](leagues/denmark-superliga.csv) | 2023-2024, 2024-2025, 2025-2026 | 456 | 2.98 | 100% |
| Egypt | [Premier League](leagues/egypt-premier-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 781 | 2.17 | 99.7% |
| England | [Championship](leagues/england-championship.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,660 | 2.57 | 100% |
| England | [League One](leagues/england-league-one.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,661 | 2.60 | 100% |
| England | [League Two](leagues/england-league-two.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,660 | 2.68 | 100% |
| England | [National League](leagues/england-national-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,657 | 2.85 | 100% |
| England | [National League North](leagues/england-national-league-north.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,661 | 2.77 | 100% |
| England | [National League South](leagues/england-national-league-south.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,654 | 2.81 | 100% |
| England | [Premier League](leagues/england-premier-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.99 | 100% |
| Estonia | [Meistriliiga](leagues/estonia-meistriliiga.csv) | 2023, 2024, 2025 | 540 | 2.91 | 100% |
| Finland | [Veikkausliiga](leagues/finland-veikkausliiga.csv) | 2023, 2024, 2025 | 396 | 2.92 | 100% |
| Finland | [Ykkonen](leagues/finland-ykkonen.csv) | 2023, 2024, 2025 | 402 | 3.06 | 100% |
| France | [Division 1 Women](leagues/france-division-1-women.csv) | 2023-2024, 2024-2025, 2025-2026 | 399 | 3.30 | 98.7% |
| France | [Ligue 1](leagues/france-ligue-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 921 | 2.83 | 100% |
| France | [Ligue 2](leagues/france-ligue-2.csv) | 2023-2024, 2024-2025, 2025-2026 | 995 | 2.52 | 99.9% |
| France | [National](leagues/france-national.csv) | 2023-2024, 2024-2025, 2025-2026 | 850 | 2.46 | 99.9% |
| Germany | [2. Bundesliga](leagues/germany-2-bundesliga.csv) | 2023-2024, 2024-2025, 2025-2026 | 921 | 3.01 | 100% |
| Germany | [3. Liga](leagues/germany-3-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.97 | 100% |
| Germany | [Bundesliga](leagues/germany-bundesliga.csv) | 2023-2024, 2024-2025, 2025-2026 | 919 | 3.19 | 99.9% |
| Germany | [Frauen-Bundesliga](leagues/germany-frauen-bundesliga.csv) | 2023-2024, 2024-2025, 2025-2026 | 446 | 3.27 | 100% |
| Germany | [Regionalliga North](leagues/germany-regionalliga-north.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 3.37 | 99.9% |
| Greece | [Super League](leagues/greece-super-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 600 | 2.65 | 99.6% |
| Greece | [Super League 2](leagues/greece-super-league-2.csv) | 2023-2024, 2024-2025, 2025-2026 | 709 | 2.26 | 100% |
| Hungary | [Merkantil Bank Liga](leagues/hungary-merkantil-bank-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 786 | 2.55 | 100% |
| Hungary | [NB I.](leagues/hungary-nb-i.csv) | 2023-2024, 2024-2025, 2025-2026 | 594 | 2.95 | 100% |
| India | [ISL](leagues/india-isl.csv) | 2023-2024, 2024-2025, 2025-2026 | 379 | 2.72 | 99.7% |
| Ireland | [Division 1](leagues/ireland-division-1.csv) | 2023, 2024, 2025 | 539 | 2.83 | 99.8% |
| Ireland | [Premier Division](leagues/ireland-premier-division.csv) | 2023, 2024, 2025 | 540 | 2.43 | 100% |
| Italy | [Primavera 1](leagues/italy-primavera-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,068 | 2.97 | 98.9% |
| Italy | [Serie A](leagues/italy-serie-a.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.53 | 100% |
| Italy | [Serie B](leagues/italy-serie-b.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,150 | 2.51 | 99.9% |
| Italy | [Serie C - Group A](leagues/italy-serie-c-group-a.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.29 | 100% |
| Italy | [Serie C - Group B](leagues/italy-serie-c-group-b.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,117 | 2.34 | 100% |
| Japan | [J1 League](leagues/japan-j1-league.csv) | 2024, 2025, 2026 | 873 | 2.56 | 100% |
| Japan | [J2 League](leagues/japan-j2-league.csv) | 2023, 2024, 2025 | 1,222 | 2.50 | 100% |
| Kuwait | [Premier League](leagues/kuwait-premier-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 278 | 2.87 | 100% |
| Latvia | [Virsliga](leagues/latvia-virsliga.csv) | 2023, 2024, 2025 | 546 | 2.98 | 100% |
| Lithuania | [A Lyga](leagues/lithuania-a-lyga.csv) | 2023, 2024, 2025 | 540 | 2.47 | 99.6% |
| Morocco | [Botola Pro](leagues/morocco-botola-pro.csv) | 2023-2024, 2024-2025, 2025-2026 | 720 | 2.23 | 100% |
| Netherlands | [Eerste Divisie](leagues/netherlands-eerste-divisie.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,150 | 3.08 | 100% |
| Netherlands | [Eredivisie](leagues/netherlands-eredivisie.csv) | 2023-2024, 2024-2025, 2025-2026 | 930 | 3.13 | 100% |
| Netherlands | [Tweede Divisie](leagues/netherlands-tweede-divisie.csv) | 2023-2024, 2024-2025, 2025-2026 | 932 | 3.27 | 100% |
| Norway | [Eliteserien](leagues/norway-eliteserien.csv) | 2023, 2024, 2025 | 720 | 3.04 | 99.9% |
| Poland | [Division 1](leagues/poland-division-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 920 | 2.79 | 99.8% |
| Poland | [Ekstraklasa](leagues/poland-ekstraklasa.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.73 | 100% |
| Portugal | [Liga Portugal](leagues/portugal-liga-portugal.csv) | 2025-2026 | 308 | 2.67 | 100% |
| Portugal | [Liga Portugal 2](leagues/portugal-liga-portugal-2.csv) | 2023-2024, 2024-2025, 2025-2026 | 922 | 2.46 | 100% |
| Romania | [Liga 1](leagues/romania-liga-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 798 | 2.47 | 100% |
| Russia | [Premier League](leagues/russia-premier-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 724 | 2.62 | 100% |
| Saudi Arabia | [Division 1](leagues/saudi-arabia-division-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 919 | 2.74 | 99.5% |
| Saudi Arabia | [Saudi Professional League](leagues/saudi-arabia-saudi-professional-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.98 | 99.9% |
| Scotland | [Championship](leagues/scotland-championship.csv) | 2023-2024, 2024-2025, 2025-2026 | 549 | 2.57 | 100% |
| Scotland | [League One](leagues/scotland-league-one.csv) | 2023-2024, 2024-2025, 2025-2026 | 550 | 2.84 | 100% |
| Scotland | [League Two](leagues/scotland-league-two.csv) | 2023-2024, 2024-2025, 2025-2026 | 548 | 2.72 | 100% |
| Scotland | [Premiership](leagues/scotland-premiership.csv) | 2023-2024, 2024-2025, 2025-2026 | 630 | 2.78 | 100% |
| Serbia | [Serbia](leagues/serbia.csv) | 2023-2024, 2024-2025, 2025-2026 | 776 | 2.73 | 99.9% |
| Slovenia | [Prva liga](leagues/slovenia-prva-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 524 | 2.87 | 99.4% |
| South Korea | [K League 1](leagues/south-korea-k-league-1.csv) | 2023, 2024, 2025 | 594 | 2.60 | 100% |
| South Korea | [K League 2](leagues/south-korea-k-league-2.csv) | 2023, 2024, 2025 | 741 | 2.57 | 100% |
| Spain | [La Liga](leagues/spain-la-liga.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.65 | 100% |
| Spain | [La Liga2](leagues/spain-la-liga2.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,392 | 2.47 | 100% |
| Spain | [Primera RFEF - Group 1](leagues/spain-primera-rfef-group-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.34 | 99.9% |
| Spain | [Primera RFEF - Group 2](leagues/spain-primera-rfef-group-2.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,140 | 2.30 | 100% |
| Spain | [Segunda Division B - Group 1](leagues/spain-segunda-division-b-group-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.42 | 99.9% |
| Spain | [Segunda Division B - Group 2](leagues/spain-segunda-division-b-group-2.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.39 | 100% |
| Spain | [Segunda Division B - Group 3](leagues/spain-segunda-division-b-group-3.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.41 | 100% |
| Spain | [Segunda Division B - Group 4](leagues/spain-segunda-division-b-group-4.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.13 | 100% |
| Spain | [Segunda Division B - Group 5](leagues/spain-segunda-division-b-group-5.csv) | 2023-2024, 2024-2025, 2025-2026 | 918 | 2.42 | 100% |
| Sweden | [Allsvenskan](leagues/sweden-allsvenskan.csv) | 2023, 2024, 2025 | 720 | 2.82 | 100% |
| Sweden | [Allsvenskan Women](leagues/sweden-allsvenskan-women.csv) | 2023, 2024, 2025 | 546 | 3.17 | 100% |
| Sweden | [Superettan](leagues/sweden-superettan.csv) | 2023, 2024, 2025 | 720 | 2.77 | 100% |
| Switzerland | [Challenge League](leagues/switzerland-challenge-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 540 | 2.98 | 99.8% |
| Switzerland | [Super League](leagues/switzerland-super-league.csv) | 2023-2024, 2024-2025, 2025-2026 | 625 | 3.01 | 100% |
| Thailand | [Thai League 1](leagues/thailand-thai-league-1.csv) | 2023-2024, 2024-2025, 2025-2026 | 720 | 2.93 | 100% |
| Turkey | [1. Lig](leagues/turkey-1-lig.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,070 | 2.67 | 99.8% |
| Turkey | [Super Lig](leagues/turkey-super-lig.csv) | 2023-2024, 2024-2025, 2025-2026 | 1,028 | 2.80 | 99.8% |

## Other free sources, if this is not what you need

- [football-data.co.uk](https://www.football-data.co.uk/): results with betting odds, many more seasons, fewer leagues.
- [StatsBomb Open Data](https://github.com/statsbomb/open-data): every pass and shot, for selected competitions.
- [openfootball](https://github.com/openfootball): fixtures and results in the public domain.

## The current season

This dataset holds finished seasons. For matches being played now, Football Charts, who publish this dataset, also run a [free football API](https://www.football-charts.com/developers?ref=github) for the current and previous seasons. You get 25 requests a day without a key and 200 with a confirmed free key.

**Checking a season before training a model?** The [Football Charts MCP server](https://github.com/ddevetak/footballcharts-mcp) lets you compare standings with results in ChatGPT or Claude. Try asking why Germany’s 2. Bundesliga had 306 regular-season games but 310 results in 2025/26. The four extra matches were playoffs. This example queries the API, so you can leave the CSV on your computer.

## xG data for football matches

This dataset has no xG. The Football Charts API returns xG for both teams of a match, from the 2022-23 season on, in 77 leagues, second and third divisions included. The values come from data providers; we do not calculate them. Coverage differs by league, so check [the match counts per league and season](https://www.football-charts.com/xg-data?ref=github) first.

xG per match needs a paid key (Personal plan, €19 a month). League tables with expected points are free.

```python
import requests

KEY = "YOUR_KEY"
r = requests.get(
    "https://api.football-charts.com/api/v1/leagues/premier/results/",
    params={"season": "2025-2026"},
    headers={"Authorization": f"Bearer {KEY}"},
    timeout=30,
)
for m in r.json()["matches"][:5]:
    stats = m.get("stats") or {}
    print(m["date"], m["homeTeam"], m["score"], m["awayTeam"],
          "xG", stats.get("home", {}).get("xg"), stats.get("away", {}).get("xg"))
```

## Match statistics: shots, corners, cards and possession

The same call returns 17 numbers per team and match: xG, shots (total, on target, off target, blocked, inside and outside the box), possession, passes (total, accurate, accuracy), corners, offsides, fouls, yellow cards, red cards and saves. 155,924 matches in 83 leagues have statistics; [the counts per league are here](https://www.football-charts.com/match-statistics?ref=github). A single field can be empty for a single match.

As CSV, one row per match with columns such as `home_shots`, `away_corners` and `home_xg`:

```bash
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://api.football-charts.com/api/v1/leagues/premier/results/?season=2025-2026&format=csv"
```

A free key returns the same matches without the statistics columns.

## Football data in Google Sheets and Excel

One formula loads a league's results into Google Sheets:

```text
=IMPORTDATA("https://api.football-charts.com/api/v1/leagues/premier/results/?format=csv&key=YOUR_KEY")
```

A [free key](https://www.football-charts.com/developers?ref=github#key) (an e-mail address, no card) covers the current and the previous season. In Excel use Data → From Web with the same address. A key inside a formula is visible to everyone who can open the sheet, so keep that sheet private. A ready-made workbook is on the [Google Sheets and Excel page](https://www.football-charts.com/google-sheets?ref=github).

## What the API costs

| Plan | Price | What it gives |
|---|---|---|
| No key | free | 25 requests a day, current and previous season |
| Free key | free, no card | 200 requests a day, current and previous season, 100 leagues |
| Personal | €19 a month | 5,000 requests a day, every season we hold back to 2015, match statistics, xG and closing odds |
| Commercial | €39 a month | 25,000 requests a day, for an app, site, bot or channel that other people use |

[All plans side by side](https://www.football-charts.com/football-api-pricing?ref=github).

## Citation

Data by [football-charts.com](https://www.football-charts.com/dataset?ref=github). The archived version with a DOI is on Zenodo: [10.5281/zenodo.22295583](https://doi.org/10.5281/zenodo.22295583).

```bibtex
@dataset{devetak_football_results_2026,
  author    = {Devetak, Damir},
  title     = {Football Match Results and Goal Timing, 92 Leagues (2023--2026)},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.22295583}
}
```

## Versions

- **2026.12** (this repository): same leagues and seasons as 2026.10. 178 matches that were stored twice, mostly under two spellings of a club, are now stored once. 8 postponed or abandoned matches that had an extra row next to the real result are gone. Club names are spelled one way within a season, goal minutes are corrected in about 50 matches, and one score is corrected.
- **2026.10** (on Zenodo): kick-off times in UTC.

Compiled by football-charts.com from public match reports, provided as is. Found a mistake? Please open an issue with the league, date and clubs.

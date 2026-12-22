"""Fit a small Dixon-Coles model on two seasons of one league and score the third.

    pip install pandas scipy
    python examples/dixon_coles.py                                  # Premier League
    python examples/dixon_coles.py leagues/germany-3-liga.csv

Attack and defence per club, home advantage and the low-score correction (rho),
fitted by maximum likelihood. Clubs without a match in the training seasons
(promoted clubs) are skipped in the test season.
"""
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson

path = sys.argv[1] if len(sys.argv) > 1 else "leagues/england-premier-league.csv"
df = pd.read_csv(path)
seasons = sorted(df.season.astype(str).unique())
df["season"] = df.season.astype(str)
train, test = df[df.season != seasons[-1]], df[df.season == seasons[-1]]

teams = sorted(set(train.home_team) | set(train.away_team))
index = {t: i for i, t in enumerate(teams)}
n = len(teams)
home, away = train.home_team.map(index).to_numpy(), train.away_team.map(index).to_numpy()
hg, ag = train.home_goals.to_numpy(), train.away_goals.to_numpy()


def low_score(hg, ag, lh, la, rho):
    out = np.ones(len(hg))
    out = np.where((hg == 0) & (ag == 0), 1 - lh * la * rho, out)
    out = np.where((hg == 0) & (ag == 1), 1 + lh * rho, out)
    out = np.where((hg == 1) & (ag == 0), 1 + la * rho, out)
    return np.where((hg == 1) & (ag == 1), 1 - rho, out)


def loss(p):
    attack, defence, adv, rho = p[:n], p[n:2 * n], p[-2], p[-1]
    lh = np.exp(attack[home] - defence[away] + adv)
    la = np.exp(attack[away] - defence[home])
    ll = poisson.logpmf(hg, lh) + poisson.logpmf(ag, la)
    ll += np.log(np.clip(low_score(hg, ag, lh, la, rho), 1e-9, None))
    return -ll.sum() + 100 * attack.mean() ** 2        # the last term fixes the scale


p = minimize(loss, np.r_[np.zeros(2 * n), 0.25, -0.05], method="L-BFGS-B").x
attack, defence, adv, rho = p[:n], p[n:2 * n], p[-2], p[-1]

goals = np.arange(11)
scores = []
for m in test.itertuples():
    if m.home_team not in index or m.away_team not in index:
        continue
    h, a = index[m.home_team], index[m.away_team]
    lh, la = np.exp(attack[h] - defence[a] + adv), np.exp(attack[a] - defence[h])
    grid = np.outer(poisson.pmf(goals, lh), poisson.pmf(goals, la))
    grid[:2, :2] *= [[1 - lh * la * rho, 1 + lh * rho], [1 + la * rho, 1 - rho]]
    grid /= grid.sum()
    prob = {"H": np.tril(grid, -1).sum(), "D": np.trace(grid), "A": np.triu(grid, 1).sum()}
    scores.append(-np.log(prob[m.result]))

base = train.result.value_counts(normalize=True)
known = test[test.home_team.isin(index) & test.away_team.isin(index)]
print(f"{path}: trained on {' and '.join(seasons[:-1])}, tested on {seasons[-1]}")
print(f"matches scored: {len(scores)}, home advantage {adv:.3f}, rho {rho:.3f}")
print(f"log loss, Dixon-Coles:          {np.mean(scores):.4f}")
print(f"log loss, league average H/D/A: {-np.log(known.result.map(base)).mean():.4f}")

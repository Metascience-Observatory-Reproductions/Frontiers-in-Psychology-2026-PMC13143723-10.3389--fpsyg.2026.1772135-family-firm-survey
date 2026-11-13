"""Consistency checks between the supplementary workbook of PMC13143723 and the paper's own
tables (no generator needed).

1. Shape of the data: rows, value range, decimals, the pile-up at 5.
2. Item correlations and Cronbach's alpha, against Table 3 and Table 2.
3. Construct scores (means of the items) against Table 2.
4. Demographics against Table 1 and the multi-group sample sizes.

Run:  python checks.py      (numpy only)
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
items = list(csv.DictReader(open(HERE / "PMC13143723-family-firm-survey.csv", encoding="utf-8")))
demo = list(csv.DictReader(open(HERE / "demographics.csv", encoding="utf-8")))
names = [c for c in items[0] if c != "row"]
D = np.array([[float(r[c]) for c in names] for r in items])


def alpha(X):
    k = X.shape[1]
    return k / (k - 1) * (1 - X.var(0, ddof=1).sum() / X.sum(1).var(ddof=1))


print("1. Shape of the data")
n_cells = D.size
n_int = int((D == np.round(D)).sum())
print(f"   {D.shape[0]} rows x {D.shape[1]} item columns = {n_cells} cells; the paper says N = 454")
print(f"   range {D.min():g} to {D.max():g}; cells with a fractional part: {n_cells - n_int} "
      f"({100 * (n_cells - n_int) / n_cells:.1f}%)")
print(f"   cells equal to 5: {int((D == 5).sum())} ({100 * (D == 5).mean():.1f}%); equal to 1: {int((D == 1).sum())}")
print(f"   per-column share of 5s: min {100 * (D == 5).mean(0).min():.1f}%, max {100 * (D == 5).mean(0).max():.1f}%")

print("\n2. Item correlations (453 rows)")
R = np.corrcoef(D.T)
off = R[np.triu_indices(len(names), 1)]
print(f"   {len(off)} item pairs: mean r = {off.mean():+.3f}, largest |r| = {np.abs(off).max():.3f}, "
      f"pairs with r > 0.30: {int((off > 0.30).sum())}")
dims = {}
for n in names:
    dims.setdefault(n[:3], []).append(names.index(n))
print("   Cronbach's alpha of each construct's items (Table 3 prints 0.80-0.89 for SEW dimensions,")
print("   0.82-0.86 for family governance, 0.85-0.88 for organizational belonging):")
print("   " + ", ".join(f"{d} {alpha(D[:, ix]):+.2f}" for d, ix in dims.items()))

print("\n3. Construct scores vs Table 2")
SEW = [i for d, ix in dims.items() if d not in ("FGO", "SBW") for i in ix]
score = {"SEW (33 items, 10 dimensions)": D[:, SEW].mean(1),
         "FG (FGO1-4)": D[:, dims["FGO"]].mean(1), "OB (SBW1-4)": D[:, dims["SBW"]].mean(1)}
t2 = {"SEW (33 items, 10 dimensions)": (3.87, 0.71), "FG (FGO1-4)": (3.65, 0.76), "OB (SBW1-4)": (3.92, 0.68)}
for k, s in score.items():
    print(f"   {k:<30} workbook mean {s.mean():.2f} SD {s.std(ddof=1):.2f}   Table 2: mean {t2[k][0]:.2f} SD {t2[k][1]:.2f}")
C = np.corrcoef(list(score.values()))
print(f"   correlations SEW-FG {C[0, 1]:+.2f}, SEW-OB {C[0, 2]:+.2f}, FG-OB {C[1, 2]:+.2f}   "
      f"Table 2: 0.46, 0.52, 0.48")
print(f"   the workbook has no Firm age or Generation columns, which Table 2 also reports")

print("\n4. Demographics vs Table 1 (N = 454) and Table 6 (male n = 228, female n = 226)")
for col in demo[0]:
    if col == "row":
        continue
    c = Counter(r[col] for r in demo)
    print(f"   {col}: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))
print("   Table 1: Male 284, Female 170; Age under 30 / 30-39 / 40-49 / 50-59 / 60+ = 82 / 126 / 118 / 84 / 44;")
print("   Education HS or below / Bachelor / Master / Doctorate = 96 / 208 / 114 / 36;")
print("   Role Founder-owner / Next-generation / Non-family executive = 128 / 184 / 142 (no 'Student' role).")

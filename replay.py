"""Regenerate the supplementary workbook of PMC13143723 (Table_1.xlsx) from np.random.seed(42).

Paper: "Socioemotional wealth, family governance, and organizational belonging in multigenerational
family firms: a social identity perspective", Frontiers in Psychology 2026, 1772135.
https://doi.org/10.3389/fpsyg.2026.1772135

The workbook has two data sheets, transcribed here in PMC13143723-family-firm-survey.csv
("Raw Data (Items)": 41 item columns x 453 rows) and demographics.csv ("Demographics": 4 columns
x 453 rows). This script regenerates both:

  1. Items. One program, seeded once, draws the 41 columns in order as
         x = np.random.normal(mean, sd, 454)        # 454 draws per column
         item = round(clip(x, 1, 5), 2)
     The workbook holds the first 453 of each column's 454 draws. (mean, sd) are two-decimal
     numbers (the roundest pair that reproduces every cell of the column).
  2. Demographics. A second program, seeded again with 42, draws Gender with
     np.random.choice(["Male", "Female"], 454) and then Age, Education and Role with
     np.random.choice(options, 454, p=...), continuing the same stream. The workbook holds the
     first 453 of each.

Writes compare.csv (published, generated, diff for every cell; generated is the exact draw,
before rounding; diff = published - generated, blank for text cells) and exits non-zero unless
every cell is reproduced.

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N_DRAWN = 454      # draws per column; the workbook has the first 453 rows

# --- items: (mean, sd) per column, in workbook column order ------------------------------------
ITEM_PARAMS = [
    ("INT1", 3.87, 0.85), ("INT2", 3.82, 0.87), ("INT3", 3.91, 0.83), ("INT4", 3.89, 0.84),
    ("COM1", 3.80, 0.80), ("COM2", 3.85, 0.82), ("COM3", 3.83, 0.79),
    ("SOP1", 3.60, 0.90), ("SOP2", 3.62, 0.88), ("SOP3", 3.64, 0.89),
    ("SHM1", 3.88, 0.86), ("SHM2", 3.91, 0.87), ("SHM3", 3.87, 0.84),
    ("VIS1", 3.92, 0.83), ("VIS2", 3.89, 0.85), ("VIS3", 3.94, 0.82), ("VIS4", 3.93, 0.81),
    ("PUP1", 3.79, 0.88), ("PUP2", 3.82, 0.85), ("PUP3", 3.81, 0.87),
    ("TRT1", 3.71, 0.84), ("TRT2", 3.73, 0.82), ("TRT3", 3.74, 0.81), ("TRT4", 3.72, 0.85),
    ("NOM1", 3.68, 0.83), ("NOM2", 3.70, 0.80), ("NOM3", 3.69, 0.82),
    ("OBL1", 3.75, 0.85), ("OBL2", 3.78, 0.87), ("OBL3", 3.76, 0.86),
    ("IDT1", 4.30, 0.78), ("IDT2", 4.33, 0.79), ("IDT3", 4.36, 0.78),
    ("FGO1", 3.90, 0.84), ("FGO2", 3.87, 0.83), ("FGO3", 3.93, 0.82), ("FGO4", 3.91, 0.85),
    ("SBW1", 4.01, 0.90), ("SBW2", 3.99, 0.88), ("SBW3", 3.98, 0.89), ("SBW4", 3.97, 0.87),
]
LO, HI = 1.0, 5.0

# --- demographics: options in cumulative-probability order, with p ------------------------------
DEMOGRAPHICS = [
    ("Gender", ["Male", "Female"], None),                       # uniform: np.random.choice(a, 454)
    ("Age", ["Over 50", "18–30", "31–40", "41-50"], [0.05, 0.35, 0.40, 0.20]),
    ("Education", ["High School", "Undergraduate", "Graduate+"], [0.10, 0.55, 0.35]),
    ("Role in Family Business", ["Employed", "Student", "Uninvolved", "Other"], [0.60, 0.25, 0.10, 0.05]),
]

# --- generate ------------------------------------------------------------------------------------
np.random.seed(42)
items = {}
for name, mean, sd in ITEM_PARAMS:
    x = np.random.normal(mean, sd, N_DRAWN)
    items[name] = (x, np.round(np.clip(x, LO, HI), 2))

np.random.seed(42)
demo = {}
for name, options, p in DEMOGRAPHICS:
    demo[name] = list(np.random.choice(options, N_DRAWN, p=p))

# --- compare with the published workbook ---------------------------------------------------------
item_rows = list(csv.DictReader(open(HERE / "PMC13143723-family-firm-survey.csv", encoding="utf-8")))
demo_rows = list(csv.DictReader(open(HERE / "demographics.csv", encoding="utf-8")))
n_rows = len(item_rows)
assert n_rows == len(demo_rows) == 453

out = [{"row": r["row"]} for r in item_rows]
n_ok = n_tot = 0
col_ok = {}
for name, _, _ in ITEM_PARAMS:
    x, gen = items[name]
    ok_col = 0
    for i, r in enumerate(item_rows):
        pub = float(r[name])
        d = pub - x[i]
        ok = bool(abs(pub - gen[i]) < 1e-9)
        ok_col += ok
        out[i][f"{name}_published"] = r[name]
        out[i][f"{name}_generated"] = repr(float(x[i]))
        out[i][f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
    col_ok[name] = ok_col
    n_ok += ok_col
    n_tot += n_rows
n_items_ok, n_items = n_ok, n_tot

for name, _, _ in DEMOGRAPHICS:
    ok_col = 0
    for i, r in enumerate(demo_rows):
        ok = r[name] == demo[name][i]
        ok_col += ok
        out[i][f"{name}_published"] = r[name]
        out[i][f"{name}_generated"] = demo[name][i]
        out[i][f"{name}_diff"] = ""
    col_ok[name] = ok_col
    n_ok += ok_col
    n_tot += n_rows

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

# every item cell equal to the printed value; the clipped ones are those at the bounds
n_hi = sum(1 for name, _, _ in ITEM_PARAMS for v in items[name][0][:n_rows] if v >= HI)
n_lo = sum(1 for name, _, _ in ITEM_PARAMS for v in items[name][0][:n_rows] if v <= LO)
bad = [k for k, v in col_ok.items() if v != n_rows]
print(f"items: {n_items_ok} of {n_items} cells reproduced (41 columns x {n_rows} rows; "
      f"{n_hi} drawn above 5 and shown as 5, {n_lo} drawn below 1 and shown as 1)")
print(f"demographics: {n_ok - n_items_ok} of {n_tot - n_items} cells reproduced (4 columns x {n_rows} rows)")
if bad:
    print("columns with mismatches:", ", ".join(f"{k} {col_ok[k]}/{n_rows}" for k in bad))
print(f"\n{n_ok} of {n_tot} published cells reproduced exactly.")
sys.exit(0 if n_ok == n_tot else 1)

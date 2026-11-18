# Reproducing data in "Socioemotional wealth, family governance, and organizational belonging in multigenerational family firms: a social identity perspective" with a random number generator

**Summary**

- All **20,385 cells** of the paper's supplementary workbook `Table_1.xlsx` are reproduced exactly: 18,573 survey-item values (41 columns x 453 rows) and 1,812 demographic labels (4 columns x 453 rows).
- The recipe is NumPy's legacy generator with seed 42: 41 successive `np.random.normal(mean, sd, 454)` columns, clipped to 1-5 and rounded to 2 decimals, and then (re-seeded) `np.random.choice` for the demographics.
- The paper presents the data as answers to "a structured web-based questionnaire" from 454 respondents. It does not say that any values were simulated, and it does not describe the supplementary workbook.
- The workbook does not match the paper's own tables: item correlations are about zero (largest |r| = 0.16, paper's Table 2: 0.46-0.52), and the demographic counts differ from Table 1.

## Paper

Wang Y., Meng K., Karimi Y. M. "Socioemotional wealth, family governance, and organizational belonging in multigenerational family firms: a social identity perspective." *Frontiers in Psychology* 2026; 17: 1772135, published 22 April 2026.
[doi:10.3389/fpsyg.2026.1772135](https://doi.org/10.3389/fpsyg.2026.1772135) · [Europe PMC](https://europepmc.org/article/PMC/PMC13143723).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper's only data file is the supplementary workbook `Table_1.xlsx` (the paper's own Table 1 is a different table, the sample characteristics). The Data availability statement says: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/ Supplementary material." The workbook has three sheets, two of them data:

- **Raw Data (Items)**: 41 columns of values from 1 to 5, mostly with two decimals (89.5% of cells have a fractional part), one row per respondent.
- **Demographics**: Gender, Age, Education and Role in Family Business, one row per respondent.
- **Abbreviations**: explains the item codes (INT, COM, SOP, SHM, VIS, PUP, TRT, NOM, OBL, IDT, FGO, SBW): ten constructs such as "Interactions", "Communication" and "Trust", plus "Family Governance" (FGO) and "Sense of Belonging at Work" (SBW).

The Methods (Sampling strategy) say: "Data were collected through a structured web-based questionnaire administered to members of Chinese family firms between July and September 2024." and "The final sample included 454 respondents affiliated with family-owned firms." The text does not describe the items, the response scale, or the workbook. `PMC13143723-family-firm-survey.csv` and `demographics.csv` are the two data sheets transcribed (workbook sha256 `3db15839...edec6c`, kept in the gitignored `sources/`); `row` is the spreadsheet row.

## Finding

```python
np.random.seed(42)
for name, mean, sd in ITEM_PARAMS:                  # the 41 columns, in workbook order
    x = np.random.normal(mean, sd, 454)             # 454 draws per column
    item = np.round(np.clip(x, 1, 5), 2)            # the workbook keeps the first 453

np.random.seed(42)                                  # a second run
gender = np.random.choice(["Male", "Female"], 454)
age = np.random.choice(["Over 50", "18–30", "31–40", "41-50"], 454, p=[0.05, 0.35, 0.40, 0.20])
education = np.random.choice(["High School", "Undergraduate", "Graduate+"], 454, p=[0.10, 0.55, 0.35])
role = np.random.choice(["Employed", "Student", "Uninvolved", "Other"], 454, p=[0.60, 0.25, 0.10, 0.05])
```

- **Items: 18,573 of 18,573 cells.** Column k starts exactly 454 draws after column k-1, so one program drew all 41 columns in order.
  - Each column has its own two-decimal mean (3.60 to 4.36) and SD (0.78 to 0.90). The three Identity columns have the highest means (4.30-4.36). All 41 pairs are in `replay.py`.
  - Values above 5 or below 1 are held at the bound: 1,768 draws exceed 5 and 8 fall below 1. This is why 9.6% of cells equal exactly 5 (per column 4.0% to 21.9%).
  - The paper reports no item means or SDs, so the parameters cannot be compared with a table.
- **Demographics: 1,812 of 1,812 cells.** The four columns are consecutive blocks of one stream: Gender takes the first 454 draws, then Age, Education and Role follow directly (454 draws each).
  - The probabilities are the roundest values that reproduce every cell of each column (cumulative: 0.05, 0.40, 0.80 for Age; 0.10, 0.65 for Education; 0.60, 0.85, 0.95 for Role).
  - The option lists are written in the order of their cumulative probabilities, which is the order the data fix.
- **Row count.** The workbook has 453 respondents. The draws have 454 per column, and the 454th of each column is not in the workbook. The paper says N = 454.

Run `python replay.py` (NumPy only; it exits non-zero on any mismatch and writes `compare.csv`):

    items: 18573 of 18573 cells reproduced (41 columns x 453 rows; 1768 drawn above 5 and shown as 5, 8 drawn below 1 and shown as 1)
    demographics: 1812 of 1812 cells reproduced (4 columns x 453 rows)

    20385 of 20385 published cells reproduced exactly.

## Published vs generated values

Selected columns and rows; the generated item values are rounded as printed. `compare.csv` has the exact draws and the differences for all cells.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2"></th><th colspan="6">Raw Data (Items)</th><th colspan="4">Demographics</th></tr>
<tr><th>INT1</th><th>COM3</th><th>VIS2</th><th>SOP3</th><th>FGO4</th><th>SBW4</th><th>Gender</th><th>Age</th><th>Education</th><th>Role in Family Business</th></tr>
<tr><td rowspan="2">2</td><td>published</td><td>4.29</td><td>5</td><td>5</td><td>4.41</td><td>3.22</td><td>5</td><td>Male</td><td>18–30</td><td>Undergraduate</td><td>Employed</td></tr>
<tr><td>generated</td><td>4.29</td><td>5</td><td>5</td><td>4.41</td><td>3.22</td><td>5</td><td>Male</td><td>18–30</td><td>Undergraduate</td><td>Employed</td></tr>
<tr><td rowspan="2">3</td><td>published</td><td>3.75</td><td>3.83</td><td>2.58</td><td>3.71</td><td>4.55</td><td>3.47</td><td>Female</td><td>41-50</td><td>Undergraduate</td><td>Uninvolved</td></tr>
<tr><td>generated</td><td>3.75</td><td>3.83</td><td>2.58</td><td>3.71</td><td>4.55</td><td>3.47</td><td>Female</td><td>41-50</td><td>Undergraduate</td><td>Uninvolved</td></tr>
<tr><td rowspan="2">4</td><td>published</td><td>4.42</td><td>4.63</td><td>2.21</td><td>4.65</td><td>3.91</td><td>2.3</td><td>Male</td><td>31–40</td><td>Graduate+</td><td>Employed</td></tr>
<tr><td>generated</td><td>4.42</td><td>4.63</td><td>2.21</td><td>4.65</td><td>3.91</td><td>2.3</td><td>Male</td><td>31–40</td><td>Graduate+</td><td>Employed</td></tr>
<tr><td rowspan="2">453</td><td>published</td><td>4.68</td><td>3.24</td><td>4.48</td><td>3.37</td><td>3.93</td><td>2.82</td><td>Female</td><td>41-50</td><td>High School</td><td>Student</td></tr>
<tr><td>generated</td><td>4.68</td><td>3.24</td><td>4.48</td><td>3.37</td><td>3.93</td><td>2.82</td><td>Female</td><td>41-50</td><td>High School</td><td>Student</td></tr>
<tr><td rowspan="2">454</td><td>published</td><td>3.03</td><td>2.67</td><td>3.57</td><td>3.45</td><td>2.71</td><td>4.09</td><td>Female</td><td>41-50</td><td>Undergraduate</td><td>Employed</td></tr>
<tr><td>generated</td><td>3.03</td><td>2.67</td><td>3.57</td><td>3.45</td><td>2.71</td><td>4.09</td><td>Female</td><td>41-50</td><td>Undergraduate</td><td>Employed</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The items are uncorrelated.** Over the 820 item pairs the mean correlation is -0.001 and the largest is 0.159; no pair exceeds 0.30. Table 2 reports correlations of 0.46, 0.52 and 0.48 between the three constructs.
2. **Reliability is near zero.** The paper's Table 3 prints Cronbach's alpha of 0.80 to 0.89 for the socioemotional-wealth dimensions, 0.82 to 0.86 for family governance and 0.85 to 0.88 for organizational belonging. Alpha over the workbook's own groups is between -0.11 and +0.14 (FGO +0.08, SBW +0.12). With every pair uncorrelated, any other grouping of items would give the same result.
3. **Construct scores do not match Table 2.** Grouping the 33 non-FGO, non-SBW items as socioemotional wealth, FGO as family governance and SBW as organizational belonging, the workbook gives means 3.81 / 3.87 / 3.96 and SDs 0.13 / 0.40 / 0.41. Table 2 gives means 3.87 / 3.65 / 3.92 and SDs 0.71 / 0.76 / 0.68. The grouping is an assumption (the paper's dimension names in Table 3 differ from the workbook's codes).
4. **Demographics differ from Table 1.** The workbook has 219 men and 234 women; Table 1 has 284 and 170, and Table 6 uses 228 men and 226 women. The workbook has no respondent role "Founder/owner"; it has 128 "Student" respondents, a role Table 1 does not list. The workbook has no firm age or generation columns, which Table 2 reports.

## Not explained

- **Row 454 of each column.** The workbook stops at 453 respondents although the stream has a 454th draw for each column and the paper reports N = 454. We cannot tell whether a row was removed.
- **The parameters.** The means and SDs of the 41 columns (and the probabilities of the categories) are regular two-decimal numbers, but nothing in the paper says where they come from. They are not the paper's Table 2 or Table 3 values.
- **The relation to the paper's results.** We did not rerun the structural equation model. Observations 1-3 show that the workbook's correlations, reliabilities and construct scores differ from those the paper reports in Tables 2 and 3.

## Open checks

- Whether the authors hold another version of the data than the supplementary file.
- Whether the Frontiers supplementary file is the dataset the Data availability statement refers to.

## Technical notes

- NumPy's legacy `np.random.normal(size=454)` uses the polar method: 454 values use 454 stream positions with no cached value left, so the next call starts at position 454k.
- `np.random.choice(a, n)` with a two-element list calls `randint`, which consumes one 32-bit word per draw (454 words = 227 doubles). `choice(..., p=...)` takes one double per draw and finds its category from the cumulative probabilities, so Age starts at double 227.
- The generated kit below counts fewer values per column than `replay.py` (for example 412 of 453 for INT1). It sets aside values held at the bound 5 or 1, and its stream index ends at position 16,000, so it covers FGO3 only in part and not FGO4, SBW1-4 or the Demographics sheet. `replay.py` covers all of them.
- The generator is a standard Mersenne Twister, MT19937. The paper says only that the analysis used AMOS, so no MATLAB or R replay is provided.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Raw Data (Items)], column 'SOP3' | `np.random.seed(42)`, then `np.random.normal(3.64, 0.89, 4539)` | — | 4086–4538 | 434 of 434 |
| F1B2 | Table_1.xlsx [Raw Data (Items)], column 'SOP2' | `np.random.seed(42)`, then `np.random.normal(3.62, 0.88, 4085)` | — | 3632–4084 | 431 of 431 |
| F1B3 | Table_1.xlsx [Raw Data (Items)], column 'NOM2' | `np.random.seed(42)`, then `np.random.normal(3.7, 0.8, 11803)` | — | 11350–11802 | 431 of 431 |
| F1B4 | Table_1.xlsx [Raw Data (Items)], column 'TRT2' | `np.random.seed(42)`, then `np.random.normal(3.73, 0.82, 9987)` | — | 9534–9986 | 430 of 430 |
| F1B5 | Table_1.xlsx [Raw Data (Items)], column 'NOM1' | `np.random.seed(42)`, then `np.random.normal(3.68, 0.83, 11349)` | — | 10896–11348 | 430 of 430 |
| F1B6 | Table_1.xlsx [Raw Data (Items)], column 'TRT1' | `np.random.seed(42)`, then `np.random.normal(3.71, 0.84, 9533)` | — | 9080–9532 | 429 of 429 |
| F1B7 | Table_1.xlsx [Raw Data (Items)], column 'COM1' | `np.random.seed(42)`, then `np.random.normal(3.8, 0.8, 2269)` | — | 1816–2268 | 428 of 428 |
| F1B8 | Table_1.xlsx [Raw Data (Items)], column 'TRT3' | `np.random.seed(42)`, then `np.random.normal(3.74, 0.81, 10441)` | — | 9988–10440 | 428 of 428 |
| F1B9 | Table_1.xlsx [Raw Data (Items)], column 'TRT4' | `np.random.seed(42)`, then `np.random.normal(3.72, 0.85, 10895)` | — | 10442–10894 | 428 of 428 |
| F1B10 | Table_1.xlsx [Raw Data (Items)], column 'NOM3' | `np.random.seed(42)`, then `np.random.normal(3.69, 0.82, 12257)` | — | 11804–12256 | 428 of 428 |
| F1B11 | Table_1.xlsx [Raw Data (Items)], column 'OBL3' | `np.random.seed(42)`, then `np.random.normal(3.76, 0.86, 13619)` | — | 13166–13618 | 426 of 426 |
| F1B12 | Table_1.xlsx [Raw Data (Items)], column 'OBL1' | `np.random.seed(42)`, then `np.random.normal(3.75, 0.85, 12711)` | — | 12258–12710 | 425 of 425 |
| F1B13 | Table_1.xlsx [Raw Data (Items)], column 'COM3' | `np.random.seed(42)`, then `np.random.normal(3.83, 0.79, 3177)` | — | 2724–3176 | 421 of 421 |
| F1B14 | Table_1.xlsx [Raw Data (Items)], column 'COM2' | `np.random.seed(42)`, then `np.random.normal(3.85, 0.82, 2723)` | — | 2270–2722 | 418 of 418 |
| F1B15 | Table_1.xlsx [Raw Data (Items)], column 'SHM2' | `np.random.seed(42)`, then `np.random.normal(3.91, 0.87, 5447)` | — | 4994–5446 | 417 of 417 |
| F1B16 | Table_1.xlsx [Raw Data (Items)], column 'FGO1' | `np.random.seed(42)`, then `np.random.normal(3.9, 0.84, 15435)` | — | 14982–15434 | 417 of 417 |
| F1B17 | Table_1.xlsx [Raw Data (Items)], column 'PUP3' | `np.random.seed(42)`, then `np.random.normal(3.81, 0.87, 9079)` | — | 8626–9078 | 414 of 414 |
| F1B18 | Table_1.xlsx [Raw Data (Items)], column 'SHM1' | `np.random.seed(42)`, then `np.random.normal(3.88, 0.86, 4993)` | — | 4540–4992 | 413 of 413 |
| F1B19 | Table_1.xlsx [Raw Data (Items)], column 'SHM3' | `np.random.seed(42)`, then `np.random.normal(3.87, 0.84, 5901)` | — | 5448–5900 | 413 of 413 |
| F1B20 | Table_1.xlsx [Raw Data (Items)], column 'INT1' | `np.random.seed(42)`, then `np.random.normal(3.87, 0.85, 453)` | — | 0–452 | 412 of 412 |
| F1B21 | Table_1.xlsx [Raw Data (Items)], column 'SOP1' | `np.random.seed(42)`, then `np.random.normal(3.6, 0.9, 3631)` | — | 3178–3630 | 412 of 412 |
| F1B22 | Table_1.xlsx [Raw Data (Items)], column 'OBL2' | `np.random.seed(42)`, then `np.random.normal(3.78, 0.87, 13165)` | — | 12712–13164 | 412 of 412 |
| F1B23 | Table_1.xlsx [Raw Data (Items)], column 'PUP1' | `np.random.seed(42)`, then `np.random.normal(3.79, 0.88, 8171)` | — | 7718–8170 | 411 of 411 |
| F1B24 | Table_1.xlsx [Raw Data (Items)], column 'VIS1' | `np.random.seed(42)`, then `np.random.normal(3.92, 0.83, 6355)` | — | 5902–6354 | 409 of 409 |
| F1B25 | Table_1.xlsx [Raw Data (Items)], column 'INT2' | `np.random.seed(42)`, then `np.random.normal(3.82, 0.87, 907)` | — | 454–906 | 408 of 408 |
| F1B26 | Table_1.xlsx [Raw Data (Items)], column 'VIS2' | `np.random.seed(42)`, then `np.random.normal(3.89, 0.85, 6809)` | — | 6356–6808 | 407 of 407 |
| F1B27 | Table_1.xlsx [Raw Data (Items)], column 'VIS4' | `np.random.seed(42)`, then `np.random.normal(3.93, 0.81, 7717)` | — | 7264–7716 | 407 of 407 |
| F1B28 | Table_1.xlsx [Raw Data (Items)], column 'PUP2' | `np.random.seed(42)`, then `np.random.normal(3.82, 0.85, 8625)` | — | 8172–8624 | 407 of 407 |
| F1B29 | Table_1.xlsx [Raw Data (Items)], column 'INT3' | `np.random.seed(42)`, then `np.random.normal(3.91, 0.83, 1361)` | — | 908–1360 | 404 of 404 |
| F1B30 | Table_1.xlsx [Raw Data (Items)], column 'INT4' | `np.random.seed(42)`, then `np.random.normal(3.89, 0.84, 1815)` | — | 1362–1814 | 404 of 404 |
| F1B31 | Table_1.xlsx [Raw Data (Items)], column 'FGO2' | `np.random.seed(42)`, then `np.random.normal(3.87, 0.83, 15889)` | — | 15436–15888 | 403 of 403 |
| F1B32 | Table_1.xlsx [Raw Data (Items)], column 'VIS3' | `np.random.seed(42)`, then `np.random.normal(3.94, 0.82, 7263)` | — | 6810–7262 | 402 of 402 |
| F1B33 | Table_1.xlsx [Raw Data (Items)], column 'IDT1' | `np.random.seed(42)`, then `np.random.normal(4.3, 0.78, 14073)` | — | 13620–14072 | 362 of 362 |
| F1B34 | Table_1.xlsx [Raw Data (Items)], column 'IDT2' | `np.random.seed(42)`, then `np.random.normal(4.33, 0.79, 14527)` | — | 14074–14526 | 359 of 359 |
| F1B35 | Table_1.xlsx [Raw Data (Items)], column 'IDT3' | `np.random.seed(42)`, then `np.random.normal(4.36, 0.78, 14981)` | — | 14528–14980 | 357 of 357 |
| F1B36 | Table_1.xlsx [Raw Data (Items)], column 'FGO3' | `np.random.seed(42)`, then `np.random.normal(3.93, 0.82, 16000)` | — | 15890–15999 | 103 of 103 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC13143723-family-firm-survey.csv` | sheet "Raw Data (Items)" transcribed; `row` is the spreadsheet row |
| `demographics.csv` | sheet "Demographics" transcribed |
| `replay.py` | regenerates every cell with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `checks.py` | consistency checks against the paper's tables, no generator needed |
| `compare.csv` | published, generated and diff for every cell |
| `requirements.txt` | `numpy` |
| `sources/` | the supplementary workbook; gitignored, not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was not received for this work and/or its publication."

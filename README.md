# Reproducing data in "Structural and functional changes of insula subregions in migraine without aura and their relationships with pain perception" with a random number generator

**Summary**

- All 44 values of Supplementary Table S1, column "Headache recur after MRI scan (h)" (subjects 001–044), equal MATLAB's default random stream (`rng(0)`, `randn`) scaled and rounded to whole hours: `round(49 + 4.9·z)`.
- The 44 draws are consecutive, stream positions 88–131 (0-based), in subject order. The 88 draws before them are not used by any published value.
- The supplement presents the column as one measured interval per patient: "sTable1 Time interval between MRI scans and the recurrence of headaches for each participant." The paper does not say the values were generated.
- The table has 44 rows, the number of patients with migraine without aura (MWoA) the paper analyses. The paper reports no summary of this interval to compare with.

## Paper

Xiao Wang, Xiaoyu Gao, Xu Ouyang, Yutong Zhang, Zhiyang Zhang, Wenchuan Qi, Yu Zhao, Xin Mou, Xiangdong Luo, Ziwen Wang, Huaqiang Liao, Lichuan Zeng, Dehua Li, Ling Zhao.
"Structural and functional changes of insula subregions in migraine without aura and their relationships with pain perception". *Scientific Reports* 15, 13342 (2025).
DOI: [10.1038/s41598-025-98193-8](https://doi.org/10.1038/s41598-025-98193-8) · Europe PMC: [PMC12006336](https://europepmc.org/article/PMC/PMC12006336)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's only supplementary file, `41598_2025_98193_MOESM1_ESM.pdf` ("Supplementary Material 1"), from the article page at [doi.org/10.1038/s41598-025-98193-8](https://doi.org/10.1038/s41598-025-98193-8) (section "Electronic supplementary material") or from [Europe PMC](https://europepmc.org/article/PMC/PMC12006336). It holds one table, "sTable1", with columns "Subject ID" and "Headache recur after MRI scan (h)". Subjects 001–039 are on page 1 and subjects 040–044 on page 2. `sTable1_headache_recurrence.csv` in this repository is a transcription of all 44 rows, so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2025-PMC12006336-10.1038--s41598-025-98193-8-headache-recurrence-hours.git
   cd Scientific-Reports-2025-PMC12006336-10.1038--s41598-025-98193-8-headache-recurrence-hours
   ```
3. **Install.** You need Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   `replay.py` rebuilds MATLAB's `randn` from the raw output of the Mersenne Twister, which it takes from NumPy's legacy `RandomState` (seed 5489, the generator behind MATLAB's `rng(0)`; this stream has not changed between NumPy versions). For `replay.m` you need MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   MATLAB rng(0); randn: first draws 0.5377 1.8339 -2.2588 0.8622 (MATLAB documents 0.5377 1.8339 -2.2588 0.8622)
   subjects 001-044: hours = round(49 + 4.9 * z), z at stream positions 88-131
   largest |published - generated| before rounding: 0.490 h (tolerance 0.5)
   44 of 44 cells reproduced.
   ```
   Success is the last line `44 of 44 cells reproduced.` with exit status 0. The script writes `compare.csv`, with the published value, the exact generated value and their difference for every row.
5. **Check it by hand, without this repository's code.** In MATLAB:
   ```matlab
   rng(0);
   z = randn(132, 1);
   round(49 + 4.9 * z(89:93))'
   ```
   MATLAB prints `50    43    43    50    53` (these are the draws the `rngdetect` replay kit exported from MATLAB itself; `replay.py` and `replay.m` give the same five values). They equal the first five cells of sTable1:

   | sTable1 cell | published | MATLAB |
   |---|---|---|
   | Subject 001 | 50 | 50 |
   | Subject 002 | 43 | 43 |
   | Subject 003 | 43 | 43 |
   | Subject 004 | 50 | 50 |
   | Subject 005 | 53 | 53 |

   GNU Octave's own `randn` is a different algorithm, so this snippet gives other numbers in Octave; use `replay.m` there.
6. **The other language.** `octave --no-gui --quiet replay.m` (or `replay` in MATLAB) prints as its last line `44 of 44 cells reproduced.`

## Table

Supplementary Table S1 is the only content of the supplementary PDF. Its caption reads: "sTable1 Time interval between MRI scans and the recurrence of headaches for each participant." (`41598_2025_98193_MOESM1_ESM.pdf`). It has one row per subject ID, 001 to 044, and one value column, "Headache recur after MRI scan (h)", in whole hours from 39 to 63.

What the article says about these patients and this interval:

- Cohort: "Overall, 95 participants (51 in the HC group and 44 in the MWoA group) were included in the final analysis" (Results).
- Timing of the scan: "Patients with MWoA in this study were in their interval of migraine period and had been migraine-free for at least 24 h before the MRI scan. After scanning, all participants reported being awake and free of any headaches or migraine." (Methods, Magnetic resonance imaging data acquisition).
- Clinical data: "Before the magnetic resonance imaging (MRI) scan, it was confirmed that the recruited participants would complete a one-month headache diary, which included the pain perception items such as the frequency of migraine, the duration of each attack (hours) and the Visual Analogue Scale (VAS: 0 cm to 10 cm)." (Methods, Clinical data collection).
- Data availability: "The data and summary statistics of migraine are available by contacting the authors of the corresponding author."

The main text does not cite sTable1 or report the interval it lists. The only uses of "random" in the article are "Gaussian random field" corrections of the imaging statistics; the article does not mention simulated, synthetic or example values, MATLAB or a random seed.

## Finding

```matlab
rng(0);                                % = rng('default'): Mersenne Twister, seed 5489
z = randn(132, 1);                     % draws 1-88 are not used by any published value
subject_id = (1:44)';                  % Supplementary Table S1, subjects 001-044
hours = round(49 + 4.9 * z(89:132));   % "Headache recur after MRI scan (h)"
```

- **Distribution.** Normal draws with mean 49 h and standard deviation 4.9 h, rounded to whole hours. No value is clipped or capped.
- **Stream positions.** Subjects 001–044 take draws 88–131 (0-based; `z(89:132)` in MATLAB), one draw per subject in subject order, with no gap.
- **The rows the screen did not report.** The screen matched subjects 001–039 (page 1 of the PDF). Subjects 040–044 on page 2 continue the same stream (draws 127–131) and reproduce as well.
- **Rounding.** Every generated value rounds to the printed integer; the largest difference before rounding is 0.490 h (subject 004, 49.514 printed as 50).
- The paper does not say these values were simulated or generated.

"How to reproduce" above shows how to run and check this.

## Published vs generated values

Built by `readme_table.py` from `compare.csv`, which has all 44 rows.

| Subject ID | stream position | Headache recur after MRI scan (h), published | generated, rounded | generated, unrounded |
|---|---|---|---|---|
| 001 | 88 | 50 | 50 | 50.057 |
| 002 | 89 | 43 | 43 | 43.287 |
| 003 | 90 | 43 | 43 | 43.375 |
| 004 | 91 | 50 | 50 | 49.514 |
| 005 | 92 | 53 | 53 | 52.539 |
| 006 | 93 | 62 | 62 | 61.669 |
| rows 007-038 | | in `compare.csv` | | |
| 039 | 126 | 54 | 54 | 54.382 |
| 040 | 127 | 48 | 48 | 47.638 |
| 041 | 128 | 52 | 52 | 52.438 |
| 042 | 129 | 39 | 39 | 38.946 |
| 043 | 130 | 47 | 47 | 47.266 |
| 044 | 131 | 45 | 45 | 44.964 |

## Supporting observations (`python checks.py`)

1. **Rows.** 44 rows with consecutive subject IDs 001–044, the same number as the MWoA group (44).
2. **Summary.** Mean 48.66 h, SD 5.73 h, median 48.0 h, range 39–63 h, all whole hours. The paper reports no mean, SD or range for this interval, so there is nothing to check these against.
3. **Shape.** 33 of 44 values lie within one SD of the mean and 42 of 44 within two SD, as expected of normal draws.
4. **Range.** No value is below 24 h. The Methods' 24-hour condition concerns the time before the scan; sTable1 gives the time after it, so the two cannot be compared directly.
5. **The randn re-implementation.** At positions 88–126 the draws of `replay.py` differ from the draws exported from MATLAB (in `rngdetect_replay_kit/`) by at most 4.4e-15.

## No figure comparison

The values appear only in Supplementary Table S1; no figure of the article plots them, so there is no overlay.

## Not explained

- **The 88 draws before subject 001** (positions 0–87). 88 is twice 44, which would fit two other 44-value per-patient variables drawn first from the same stream (for example `randn(44, 3)`, with sTable1 the third column). No published table lists per-patient values, so this could not be tested. Table 1 gives only group means and SDs for the MWoA group.
- **Why the column equals draws.** The values may be a placeholder table, an illustration, or the output of a procedure the paper does not describe. The repository cannot tell these apart.

## Open checks

- Whether the authors' per-patient clinical data (available "by contacting the authors", Data availability) contain a time to headache recurrence after the scan, and whether it agrees with sTable1.
- Whether an earlier version of the work (preprint, thesis) exists. A Europe PMC search for preprints on insula subregions in migraine found none from these authors; theses were not searched.

## Technical notes

- MATLAB's `rng(0)` is the Mersenne Twister initialised with seed 5489, the same generator as `rng('default')` and a fresh MATLAB session. `randn` uses a 256-layer Marsaglia–Tsang ziggurat on 32-bit words: two words per attempt, plus more words in the wedge and tail branches, so the number of words per draw varies.
- MATLAB does not publish its `randn` algorithm. `replay.py` rebuilds it on the words of NumPy's `RandomState(5489)`. Its first four draws equal the values MATLAB documents for `rng('default')`, and at positions 88–126 they differ from the draws exported from MATLAB in `rngdetect_replay_kit/` by at most 4.4e-15 (`checks.py` item 5). `replay.m` uses MATLAB's own `randn`. Under Octave it loads `mt19937_seed5489_state.txt` into `zig_randn_from_state.m`, which implements the same ziggurat.
- The note in "Generator details" that normal draws use NumPy's polar method applies to NumPy streams. This stream is MATLAB's ziggurat, as described above.
- Stream positions are 0-based in `replay.py` and the tables, and 1-based in MATLAB code.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, supplementary PDF, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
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
| F1B1 | 41598_2025_98193_MOESM1_ESM.pdf [page 1], subjects 001–039 | `matlab:normal`, seed 0, value = `49 + 4.9 * draw` | — | 88–126 | 39 of 39 |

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
| `sTable1_headache_recurrence.csv` | transcription of Supplementary Table S1 (44 rows) |
| `replay.py` | NumPy-only regeneration of the 44 cells; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `zig_randn_from_state.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `compare.csv` | published, generated (exact) and difference for every row |
| `checks.py` | the supporting observations above |
| `readme_table.py` | builds the published-vs-generated table above from `compare.csv` |
| `requirements.txt` | `numpy` |
| `sources/` | the supplementary PDF; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by the National Natural Science Foundation of China (Grant No. 82204919, 82430124, 81973962, 82274664), China Postdoctoral Science Foundation (Grant No. 2022MD713681), the Department of Science and Technology of Sichuan Province (2024YFFK0168)."

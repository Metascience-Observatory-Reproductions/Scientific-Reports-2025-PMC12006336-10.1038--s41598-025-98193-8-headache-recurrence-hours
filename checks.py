"""Checks on Supplementary Table S1 that need no random-number generator.

Wang et al., Scientific Reports 15: 13342 (2025), https://doi.org/10.1038/s41598-025-98193-8.
Reads sTable1_headache_recurrence.csv (the transcription) and prints numbered observations.
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COL = "Headache recur after MRI scan (h)"
rows = list(csv.DictReader(open(HERE / "sTable1_headache_recurrence.csv", encoding="utf-8")))
ids = [r["Subject ID"] for r in rows]
h = np.array([float(r[COL]) for r in rows])

print("1. Rows and subject IDs")
print(f"   {len(rows)} rows, subject IDs {ids[0]}-{ids[-1]}, consecutive: "
      f"{ids == [f'{i:03d}' for i in range(1, len(rows) + 1)]}")
print("   The paper analyses 44 patients with MWoA (Abstract; Results, 'Overall, 95 participants (51 in the "
      "HC group and 44 in the MWoA group)').")

print("2. Summary of the 44 intervals (the paper reports none for this variable)")
print(f"   mean {h.mean():.2f} h, SD {h.std(ddof=1):.2f} h, median {np.median(h):.1f} h, "
      f"min {h.min():.0f} h, max {h.max():.0f} h")
print(f"   all values are whole hours: {bool(np.all(h == np.round(h)))}")

print("3. Distribution")
c = Counter(h.astype(int))
print("   value counts: " + ", ".join(f"{k}: {c[k]}" for k in sorted(c)))
print(f"   within mean +/- 1 SD: {int(np.sum(np.abs(h - h.mean()) <= h.std(ddof=1)))} of {len(h)}; "
      f"within +/- 2 SD: {int(np.sum(np.abs(h - h.mean()) <= 2 * h.std(ddof=1)))} of {len(h)}")

print("4. Range against the Methods")
print(f"   shortest interval {h.min():.0f} h, longest {h.max():.0f} h; "
      f"{int(np.sum(h < 24))} values below 24 h. The Methods require patients to have been "
      "'migraine-free for at least 24 h before the MRI scan'; S1 gives the time after the scan.")

print("5. replay.py's randn against draws exported from MATLAB")
EXPORT = HERE / "rngdetect_replay_kit" / "matlab_matlab_normal_seed0_88-126.txt"
if EXPORT.exists():
    from replay import matlab_randn
    m = np.loadtxt(EXPORT)
    z = matlab_randn(127)[88:127]
    print(f"   positions 88-126: largest |replay.py z - MATLAB z| = {np.max(np.abs(z - m)):.1e}; "
          f"on the hours scale (x 4.9) {np.max(np.abs(4.9 * (z - m))):.1e}")
else:
    print("   rngdetect_replay_kit/ not present; skipped")

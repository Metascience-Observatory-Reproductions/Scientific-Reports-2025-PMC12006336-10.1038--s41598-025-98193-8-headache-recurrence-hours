"""Print the README's published-vs-generated table (markdown) from compare.csv."""
import csv
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).resolve().parent / "compare.csv", encoding="utf-8")))
print("| Subject ID | stream position | Headache recur after MRI scan (h), published | generated, rounded | generated, unrounded |")
print("|---|---|---|---|---|")
for i, r in enumerate(rows):
    if 6 <= i < len(rows) - 6:
        if i == 6:
            print(f"| rows {rows[6]['Subject ID']}-{rows[-7]['Subject ID']} | | in `compare.csv` | | |")
        continue
    g = float(r["generated"])
    print(f"| {r['Subject ID']} | {r['stream_position']} | {r['published']} | {round(g)} | {g:.3f} |")

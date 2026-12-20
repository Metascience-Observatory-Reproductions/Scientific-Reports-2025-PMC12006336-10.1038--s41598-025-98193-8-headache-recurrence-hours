"""Regenerate Supplementary Table S1 ("Headache recur after MRI scan (h)") of Wang et al.,
"Structural and functional changes of insula subregions in migraine without aura and their
relationships with pain perception", Scientific Reports 15: 13342 (2025),
https://doi.org/10.1038/s41598-025-98193-8, from MATLAB's default random stream.

    rng(0);  z = randn(132, 1);
    hours(subject 001-044) = round(49 + 4.9 * z(89:132))     (1-based; 0-based positions 88-131)

The table prints whole hours, so a generated value reproduces a cell when it rounds to the
printed integer (|published - generated| <= 0.5).

MATLAB's randn has no public specification, so it is re-implemented below on the raw 32-bit
outputs of the Mersenne Twister (NumPy's legacy RandomState with seed 5489 = MATLAB's rng(0)
supplies those).  replay.m does the same in MATLAB (its own randn) or GNU Octave.

Run:  python replay.py     (needs only numpy; exits non-zero unless every cell reproduces)
Writes compare.csv.
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "sTable1_headache_recurrence.csv"
COL = "Headache recur after MRI scan (h)"
N_DRAWS = 132
START = 88            # 0-based stream position of subject 001
A, B = 49, 4.9        # hours = A + B * z
TOL = 0.5             # half the printed step (whole hours)

R_TAIL = 3.6541528853610088        # start of the tail (Marsaglia & Tsang, 256 layers)


def _ziggurat_tables():
    M = 2.0 ** 52
    v = R_TAIL * math.exp(-R_TAIL ** 2 / 2) + math.sqrt(math.pi / 2) * math.erfc(R_TAIL / math.sqrt(2))
    w, k, f = [0.0] * 256, [0.0] * 256, [0.0] * 256
    x1 = R_TAIL
    w[255], f[255] = x1 / M, math.exp(-0.5 * x1 * x1)
    k[0], w[0], f[0] = int(x1 * f[255] / v * M), v / f[255] / M, 1.0
    for i in range(254, 0, -1):
        x = math.sqrt(-2 * math.log(v / x1 + f[i + 1]))
        k[i + 1], w[i], f[i] = int(x / x1 * M), x / M, math.exp(-0.5 * x * x)
        x1 = x
    k[1] = 0.0
    return w, k, f


def matlab_randn(n, seed=5489):
    """n draws of MATLAB's randn after rng('default') (seed 5489).  Per draw: two 32-bit words a, b;
    layer = (b >> 24) + 1 mod 256; mantissa = ((a >> 3) << 24 | b & 0xFFFFFF) - 2**52 (53 bits,
    signed); accepted when below the layer's bound, else a wedge test with one 53-bit uniform
    (two words) or, in the base layer, the tail algorithm (two uniforms per try)."""
    w, k, f = _ziggurat_tables()
    words = np.random.RandomState(seed).randint(0, 2 ** 32, size=int(n * 2.4) + 400, dtype=np.uint32)
    words = [int(x) for x in words]
    pos = 0

    def nxt():
        nonlocal pos
        pos += 1
        return words[pos - 1]

    def u53():
        a, b = nxt() >> 5, nxt() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0

    out = np.empty(n)
    for j in range(n):
        while True:
            a, b = nxt(), nxt()
            layer = ((b >> 24) + 1) & 255
            q = (((a >> 3) << 24) | (b & 0xFFFFFF)) - 2 ** 52
            x = q * w[layer]
            if abs(q) < k[layer]:
                break
            if layer == 0:                                   # tail
                while True:
                    xx, yy = -math.log(u53()) / R_TAIL, -math.log(u53())
                    if yy + yy >= xx * xx:
                        break
                x = (R_TAIL + xx) if q > 0 else -(R_TAIL + xx)
                break
            if f[layer] + u53() * (f[layer - 1] - f[layer]) < math.exp(-0.5 * x * x):
                break
        out[j] = x
    return out


def main():
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    z = matlab_randn(N_DRAWS)
    out, n_ok = [], 0
    for i, r in enumerate(rows):
        pos = START + i
        g = A + B * float(z[pos])
        p = float(r[COL])
        d = p - g
        ok = abs(d) <= TOL and round(g) == p
        n_ok += ok
        out.append({"Subject ID": r["Subject ID"], "stream_position": pos,
                    "published": r[COL], "generated": repr(g), "diff": "0" if d == 0 else f"{d:.2e}"})
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    worst = max(abs(float(o["published"]) - float(o["generated"])) for o in out)
    print(f"MATLAB rng(0); randn: first draws {z[0]:.4f} {z[1]:.4f} {z[2]:.4f} {z[3]:.4f}"
          " (MATLAB documents 0.5377 1.8339 -2.2588 0.8622)")
    print(f"subjects {rows[0]['Subject ID']}-{rows[-1]['Subject ID']}: hours = round({A} + {B} * z), "
          f"z at stream positions {START}-{START + len(rows) - 1}")
    print(f"largest |published - generated| before rounding: {worst:.3f} h (tolerance {TOL})")
    print(f"{n_ok} of {len(rows)} cells reproduced.")
    sys.exit(0 if n_ok == len(rows) else 1)


if __name__ == "__main__":
    main()

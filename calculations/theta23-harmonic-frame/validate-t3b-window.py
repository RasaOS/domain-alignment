#!/usr/bin/env python3
"""
validate-t3b-window.py -- VALIDATOR (item #29 follow-up): run-2026-10-23-t3b-validate.txt found that the NO IC19 1-sigma
theta_min spread moves by up to 0.12 deg when the window is sampled at 25 instead of 7 theta23 points.  Question: does
denser sampling (7 / 25 / 101 points, endpoints included) change the 1-sigma divisor hits or their look-elsewhere?
The 3-sigma spreads are rerun at 7 and 25 points for the same purpose.  theta_min is this validator's own per-ray
quartic route, loaded from validate-t3b-question.py (definitions only, before its capture parsing; validator code).
Run: files/venv/bin/python calculations/theta23-harmonic-frame/validate-t3b-window.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "validate-t3b-question.py")).read()
src = src.split("# ---------------------------------------------------------------------------------------------- parse capture")[0]
ns = {"__file__": os.path.join(HERE, "validate-t3b-question.py")}
exec(src, ns)
Umat, nvec, theta_min, SMALL, NUFIT, DEG = (ns[k] for k in ("Umat", "nvec", "theta_min", "SMALL", "NUFIT", "DEG"))
DIVS = np.array([360.0 / d for d in range(2, 61)])


def le_exact(hw):
    if hw <= 0:
        return 0.0
    iv = sorted((max(0.0, x - hw), min(180.0, x + hw)) for x in DIVS if x - hw <= 180)
    tot, (a, b) = 0.0, iv[0]
    for c, e in iv[1:]:
        if c <= b:
            b = max(b, e)
        else:
            tot += b - a; a, b = c, e
    return (tot + b - a) / 180.0


def scan(lab, sg, lo, hi, npts):
    t12, t13 = [(row[1], row[2]) for row in NUFIT if row[0] == lab][0]
    out = {}
    for r in SMALL:
        tt = np.linspace(lo, hi, npts)
        v = np.array([theta_min(Umat(t12, t13, x, sg), nvec(r))[0] * DEG for x in tt])
        a, b = v.min(), v.max()
        out[r] = (a, b, [int(round(360 / x)) for x in DIVS if a <= x <= b], le_exact((b - a) / 2),
                  "monotone" if (np.all(np.diff(v) >= 0) or np.all(np.diff(v) <= 0)) else f"non-monotone, extremum at theta23 = {tt[np.argmin(v) if 0 < np.argmin(v) < npts - 1 else np.argmax(v)]:.3f}")
    return out


print("NO IC19, 1-sigma window [47.6, 49.2]")
summary = {}
for sg, d in ((1, 0), (-1, 180)):
    res = {n: scan("NO IC19", sg, 47.6, 49.2, n) for n in (7, 25, 101)}
    for r in SMALL:
        line = " | ".join(f"{n} pts [{res[n][r][0]:.3f},{res[n][r][1]:.3f}] hits {res[n][r][2]} LE {res[n][r][3]:.3f}" for n in (7, 25, 101))
        print(f"  d{d:3d} r={str(r):>5s}: {line} | {res[101][r][4]}")
    for n in (7, 25, 101):
        summary.setdefault(n, []).extend((str(r), d, res[n][r][3]) for r in SMALL if res[n][r][2])
for n in (7, 25, 101):
    h = summary[n]
    print(f"  {n:3d} points: {len(h)} 1-sigma theta_min hits, LE sum {sum(x[2] for x in h):.2f}, below 0.05: {[(r, d, round(le, 3)) for r, d, le in h if le < 0.05]}")
print("\n3-sigma windows, 7 vs 25 points: hit counts and max endpoint change")
mx, nm = 0.0, 0
for row in NUFIT:
    lab, w3 = row[0], row[4]
    for sg, d in ((1, 0), (-1, 180)):
        r7, r25 = scan(lab, sg, *w3, 7), scan(lab, sg, *w3, 25)
        ch = max(max(abs(r7[r][0] - r25[r][0]), abs(r7[r][1] - r25[r][1])) for r in SMALL)
        mx = max(mx, ch); nm += sum("non" in r25[r][4] for r in SMALL)
        print(f"  {lab} d{d:3d}: hits {sum(bool(r7[r][2]) for r in SMALL)}/13 -> {sum(bool(r25[r][2]) for r in SMALL)}/13;"
              f" max endpoint change {ch:.3f} deg; LE range {min(r25[r][3] for r in SMALL):.3f}-{max(r25[r][3] for r in SMALL):.3f} (25 pts)")
print(f"  max endpoint change over all 3-sigma cells {mx:.3f} deg; non-monotone (r, cell) at 25 points: {nm} of 104")

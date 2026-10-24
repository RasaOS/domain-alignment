#!/usr/bin/env python3
"""
t3b_le_null.py -- item #49 (adversary-4 R1-T3b challenge, items 1, 2, 3, 5): look-elsewhere for the 360/d-angle test
recomputed on theta_min's own support and null, for EVERY test (not only hits), with expected counts; a chance rate
for the pattern-angle coincidences; and a rank check of how far the PART 3 within-grid percentile just re-expresses
T3's r*.  theta_min / theta_joint intervals are recomputed exactly as the record defines them (7 data theta23
values across each window), by validator-2's per-ray quartic route, loaded from validate-t3b-question.py
(definitions only, before its capture parsing).  The original captures are not edited.

Measures for LE (the probability that an interval of the test's half-width hw, centred at a null draw, contains some
360/d, d = 2..60):
  U180  uniform on [0, 180] deg: the record's definition (reproduced, for reference);
  SUPP  uniform on the support: [0, max grid theta_min of that cell] for theta_min; [0, arccos(1/sqrt3)] for
        theta_joint (its maximum possible value, min_a arccos|U_a2| <= 54.7356 deg);
  NULL  theta_min: the empirical distribution of theta_min over the 1111-r symmetric-residue grid of the same cell
        (where theta_min values actually fall); theta_joint: Haar data frame, min_a arccos|U_a2| with U Haar SO(3)
        (column 2 uniform on the sphere), 10^6 draws.
Expected count under the null = sum of LE over all tests, hit or not.
Pattern angles (TBM 35.26, 45, GR 31.72, arccos(1/sqrt3) 54.74, arcsin(1/3) 19.47): chance that a 3-sigma interval of
the same width, centred at a NULL draw, contains any of them; summed over the 208 intervals.
Rank check: Spearman rho between theta_min and the projective distance |w - w*| (w = atan r mod 180, w* = atan r*)
over the grid, per cell (T3: everything depends only on w).
Run: files/venv/bin/python calculations/theta23-harmonic-frame/t3b_le_null.py
"""
import os
import sys
import time
from fractions import Fraction

import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "validate-t3b-question.py")).read()
src = src.split("# ---------------------------------------------------------------------------------------------- parse capture")[0]
ns = {"__file__": os.path.join(HERE, "validate-t3b-question.py")}
exec(src, ns)
Umat, nvec, theta_min, SMALL, NUFIT, ONE, DEG = (ns[k] for k in ("Umat", "nvec", "theta_min", "SMALL", "NUFIT", "ONE", "DEG"))
T0 = time.time()
DIVS = np.array([360.0 / d for d in range(2, 61)])
PAT = np.array([np.degrees(np.arcsin(3 ** -0.5)), 45.0, np.degrees(np.arctan(2 / (1 + 5 ** 0.5))), np.degrees(np.arccos(3 ** -0.5)),
                np.degrees(np.arcsin(1 / 3))])
JMAX = np.degrees(np.arccos(3 ** -0.5))


def union_measure(hw, lo, hi, pts):
    iv = sorted((max(lo, x - hw), min(hi, x + hw)) for x in pts if x + hw >= lo and x - hw <= hi)
    if not iv or hw <= 0:
        return 0.0
    tot, (a, b) = 0.0, iv[0]
    for c, e in iv[1:]:
        if c <= b:
            b = max(b, e)
        else:
            tot += b - a; a, b = c, e
    return (tot + b - a) / (hi - lo)


def le_null(hw, sample, pts):
    if hw <= 0:
        return 0.0
    return float(np.mean(np.min(np.abs(sample[:, None] - pts[None, :]), axis=1) <= hw))


# grid of r (symmetric residues, N = 2..60)
rs = set()
for N in range(2, 61):
    L = [m for m in range(-N, N + 1) if -N / 2 < m <= N / 2]
    for a in L:
        for b in L:
            if a != b:
                rs.add("inf" if a == 0 else Fraction(b, a))
grid = sorted(x for x in rs if x != "inf") + ["inf"]
wgrid = np.array([90.0 if r == "inf" else np.degrees(np.arctan(float(r))) % 180 for r in grid])
print(f"# python {sys.version.split()[0]} | numpy {np.__version__}")
print(f"grid: {len(grid)} distinct r")

# theta_joint null: Haar data frame (column 2 uniform on the sphere)
rng = np.random.default_rng(49)
v = rng.normal(size=(1_000_000, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True)
JNULL = np.degrees(np.arccos(np.abs(v).max(1)))
print(f"theta_joint Haar null: 10^6 draws, range {JNULL.min():.3f}-{JNULL.max():.3f} deg (max possible {JMAX:.4f}), median {np.median(JNULL):.3f}")

CELLS = [(row, sg, d) for row in NUFIT for sg, d in ((1, 0), (-1, 180))]
tests = []          # (cell, window, kind, r, a, b, hit, LE_U180, LE_SUPP, LE_NULL, pat_hit, pat_null)
print("\nper cell: grid theta_min null, rank check vs r*")
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    U = Umat(t12, t13, t23, sg)
    tg = np.array([theta_min(U, nvec(r), nax=6000, nstart=3)[0] for r in grid]) * DEG
    rstar = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2])
    ws = np.degrees(np.arctan(rstar)) % 180
    dw = np.abs(wgrid - ws); dw = np.minimum(dw, 180 - dw)
    rho = spearmanr(tg, dw)[0]
    pos = np.array([r != "inf" and r > 0 for r in grid])
    rho_pos = spearmanr(tg[pos], dw[pos])[0]
    print(f"  {lab} d{d:3d}: grid theta_min support [0, {tg.max():.3f}] deg; Spearman rho(theta_min, |w - w*|) all r {rho:.4f},"
          f" r > 0 {rho_pos:.4f}  [{time.time() - T0:.0f} s]")
    wins = [("3sig", w3)] + ([("1sig", ONE[lab])] if lab in ONE else [])
    for wn, (lo, hi) in wins:
        tt = np.linspace(lo, hi, 7)
        jv = [min(np.arccos(abs(Umat(t12, t13, x, sg)[k, 1])) for k in range(3)) * DEG for x in tt]
        for r in SMALL:
            mv = [theta_min(Umat(t12, t13, x, sg), nvec(r))[0] * DEG for x in tt]
            for kind, vals in (("min", mv), ("joint", jv)):
                a, b = min(vals), max(vals); hw = (b - a) / 2
                hit = bool(np.any((DIVS >= a) & (DIVS <= b)))
                supp = (0.0, tg.max()) if kind == "min" else (0.0, JMAX)
                nul = tg if kind == "min" else JNULL
                ph = bool(np.any((PAT >= a) & (PAT <= b)))
                tests.append(((lab, d), wn, kind, r, a, b, hit, union_measure(hw, 0, 180, DIVS), union_measure(hw, *supp, DIVS),
                              le_null(hw, nul, DIVS), ph, le_null(hw, nul, PAT)))

print("\nevery test: interval, hit, LE under U180 / SUPP / NULL")
for t in tests:
    (lab, d), wn, kind, r, a, b, hit, l1, l2, l3, ph, pn = t
    print(f"  {lab} d{d:3d} {wn} theta_{kind:5s} r={str(r):>5s}: [{a:7.3f},{b:7.3f}] hit {'Y' if hit else 'n'} | LE U180 {l1:.3f} SUPP {l2:.3f} NULL {l3:.3f}"
          f" | pattern {'Y' if ph else 'n'} P {pn:.3f}")
print("\nexpected counts (sum of LE over ALL tests) vs observed hits")
for wn, ntest in (("1sig", 52), ("3sig", 208)):
    for kind in ("min", "joint", "both"):
        T = [t for t in tests if t[1] == wn and (kind == "both" or t[2] == kind)]
        obs = sum(t[6] for t in T)
        print(f"  {wn} theta_{kind:5s}: {len(T)} tests; observed {obs}; expected U180 {sum(t[7] for t in T):.2f}, SUPP {sum(t[8] for t in T):.2f},"
              f" NULL {sum(t[9] for t in T):.2f}; tests with LE_NULL < 0.05: {sum(t[9] < 0.05 for t in T)}, of them hits: {sum(t[9] < 0.05 and t[6] for t in T)}")
sel = [t for t in tests if t[0] == ("NO IC19", 180) and t[1] == "1sig" and t[2] == "min" and t[3] == Fraction(3, 2)][0]
print(f"\n  r = 3/2, NO IC19 d180, 1sig theta_min [{sel[4]:.3f}, {sel[5]:.3f}]: LE U180 {sel[7]:.3f}, SUPP {sel[8]:.3f}, NULL {sel[9]:.3f};"
      f" 360/d inside: {[int(round(360 / x)) for x in DIVS if sel[4] <= x <= sel[5]]}")
s3 = [t for t in tests if t[0] == ("NO IC19", 180) and t[1] == "3sig" and t[2] == "min" and t[3] == Fraction(3, 2)][0]
print(f"  same r, 3sig: [{s3[4]:.3f}, {s3[5]:.3f}], 360/d inside: {[int(round(360 / x)) for x in DIVS if s3[4] <= x <= s3[5]]}")
T3s = [t for t in tests if t[1] == "3sig"]
print(f"\npattern angles, 3sig intervals: observed {sum(t[10] for t in T3s)} of {len(T3s)}; expected under NULL {sum(t[11] for t in T3s):.2f}"
      f" (theta_min {sum(t[11] for t in T3s if t[2] == 'min'):.2f} expected vs {sum(t[10] for t in T3s if t[2] == 'min')} observed;"
      f" theta_joint {sum(t[11] for t in T3s if t[2] == 'joint'):.2f} vs {sum(t[10] for t in T3s if t[2] == 'joint')})")
print(f"\nDONE  [{time.time() - T0:.0f} s]")

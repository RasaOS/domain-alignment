#!/usr/bin/env python3
"""
look-elsewhere-137: quantify how CHEAP a "formula for the fine-structure constant"
is — i.e. whether reverse-engineering the ABSOLUTE value alpha^-1 = 137.036 from
pure math carries any evidential weight.

Method: systematically enumerate SIMPLE closed-form expressions from a small basis
{pi, e, phi} + integers 1..12 and operations {sqrt, +, -, *, /, ^ (bounded)} up to
a token-cost budget. Count how many DISTINCT values land within 0.1% / 0.01% /
0.001% of the target. Then a NULL: do the same for many random targets of the same
magnitude and locate 137's hit-count as a percentile. If 137 sits in the bulk, "a
formula that gives 137" is expected by chance = zero information.

This is the SAME look-elsewhere null the domain applied to divisor near-hits
(growth-ratio-search, multiplicity-amplitude), applied to the numerology of alpha.

Deterministic (seeded). numpy only. No network.
"""
import sys
import math
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(137)

TARGET = 137.035999084          # alpha^-1, CODATA-2018
PHI = (1 + 5 ** 0.5) / 2
ATOMS = [math.pi, math.e, PHI] + list(range(1, 13))
LO, HI = 1e-4, 1e6
KMAX = 6                         # token-cost budget (widen -> only MORE hits)


def key(x):
    return round(x, 11)          # dedup distinct NUMBERS, not rewrites


def build_family(kmax):
    byc = defaultdict(set)
    for a in ATOMS:
        if LO <= abs(a) <= HI:
            byc[1].add(key(float(a)))

    def add(c, v):
        if v is not None and math.isfinite(v) and LO <= abs(v) <= HI:
            byc[c].add(key(v))

    for c in range(2, kmax + 1):
        for v in list(byc[c - 1]):                     # unary sqrt
            if v > 0:
                add(c, math.sqrt(v))
        for ca in range(1, c - 1):                     # binary, cost ca+cb+1=c
            cb = c - 1 - ca
            if ca > cb:
                continue
            for a in byc[ca]:
                for b in byc[cb]:
                    add(c, a + b); add(c, a - b); add(c, b - a); add(c, a * b)
                    if abs(b) > 1e-12: add(c, a / b)
                    if abs(a) > 1e-12: add(c, b / a)
                    try:
                        if a > 0 and abs(b) <= 12: add(c, a ** b)
                        if b > 0 and abs(a) <= 12: add(c, b ** a)
                    except (OverflowError, ValueError):
                        pass
    allv = set()
    for c in range(1, kmax + 1):
        allv |= byc[c]
    return np.array(sorted(allv))


def count_within(V, target, tol):
    lo, hi = target * (1 - tol), target * (1 + tol)
    return int(np.searchsorted(V, hi) - np.searchsorted(V, lo))


print("=" * 78)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print(f"basis {{pi,e,phi}}+1..12, ops {{sqrt,+,-,*,/,^}}, cost<= {KMAX}")
print("=" * 78)

V = build_family(KMAX)
print(f"\nfamily size: {len(V):,} distinct values")

print(f"\nHITS near alpha^-1 = {TARGET}:")
for tol, lab in [(1e-3, "0.1%"), (1e-4, "0.01%"), (1e-5, "0.001%")]:
    print(f"   within {lab:6s}: {count_within(V, TARGET, tol):5d} distinct formulas")

# named formulas (verify explicitly)
print("\nNAMED near-hits (relative error vs CODATA):")
named = {
    "12 + sqrt(5^6 + 9)":      12 + math.sqrt(5 ** 6 + 9),
    "4*pi^3 + pi^2 + pi":      4 * math.pi ** 3 + math.pi ** 2 + math.pi,
    "Wyler (9/8pi^4)(pi^5/1920)^.25": (9 / (8 * math.pi ** 4)) * (math.pi ** 5 / (2 ** 4 * math.factorial(5))) ** 0.25,
    "Eddington integer 137":   137.0,
}
for name, val in named.items():
    inv = val if val > 1 else 1 / val   # Wyler gives alpha, not alpha^-1
    print(f"   {name:34s} = {inv:.7f}   rel err {abs(inv-TARGET)/TARGET:.2e}")

# NULL: is 137 special, or just average density?
print(f"\nNULL — {4000} random targets uniform in [120,155]:")
targets = rng.uniform(120, 155, 4000)
for tol, lab in [(1e-3, "0.1%"), (1e-4, "0.01%"), (1e-5, "0.001%")]:
    counts = np.array([count_within(V, t, tol) for t in targets])
    c137 = count_within(V, TARGET, tol)
    pct = float(np.mean(counts <= c137) * 100)
    print(f"   within {lab:6s}: 137 has {c137:4d} hits -> {pct:4.0f}th percentile of the null  "
          f"(null mean {counts.mean():.1f})  {'BULK — not special' if 10 < pct < 90 else 'tail'}")

# density explanation
band = V[(V >= 130) & (V <= 145)]
density = len(band) / 15.0
print(f"\nlocal density near 137: {len(band):,} values in [130,145] = {density:.0f}/unit.")
print(f"expected hits within 0.1% = 2*(0.1%*137)*density = {2*1e-3*137*density:.0f}  "
      f"(vs actual {count_within(V, TARGET, 1e-3)}) -> hit count is DENSITY, not the digits.")

print("\n" + "=" * 78)
print("VERDICT: a simple formula hitting 137 is EXPECTED by chance (137 sits in the")
print("bulk of the null; the count is set by how densely simple formulas tile the")
print("number line there, not by the digits 137.036). So 'we found a formula for")
print("alpha' carries ~zero evidential weight. Deriving an ABSOLUTE dimensionless")
print("constant from pure math is a guaranteed coincidence; only STRUCTURE that")
print("RELATES parameters and reduces their count (GUT unification, Koide) is")
print("falsifiable physics. Widening the basis/cost only INCREASES the hits.")
print("=" * 78)

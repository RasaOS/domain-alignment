#!/usr/bin/env python3
"""
mirror-orientation-null: does mirror-SSB pick out a mixing angle NEAR maximal
(like theta_23 ~ 49 deg), and is that framework-SPECIAL or generic?

mirror-breaking-engine said SSB produces O(1) asymmetry -- the mixing-angle scale.
The cleanest, least-choice test is the 2-state (mu-tau) sector, n=2:
  pair energy E(dphi) = sum_{d|M} cos(d dphi)   [mirror sign]
  symmetric/maximal config = dphi = pi  (antipodal rotors = maximal 2-state mixing).
  SSB ground state dphi* = argmin E.  Deviation from pi is the 'mixing'.
Measured theta_23 ~ 49 deg is NEAR maximal (small deviation from 45).

Pre-registered:
  Q1  is the divisor-lattice dphi* NEAR maximal (pi) -- matching theta_23's near-
      maximality -- or far?
  Q2  NULL: for random harmonic subsets (same size, same range) what is the
      distribution of deviation-from-maximal? Is the divisor value SPECIAL (tail)
      or GENERIC (bulk)? This is the look-elsewhere control.
  Q3  the theta = dphi/2 map to an angle is a CHOICE -- reported, flagged, and NOT
      used to claim a match; the null is the real test.

Pure python+numpy. Deterministic (seeded). No network.
"""
import sys
import numpy as np

rng = np.random.default_rng(20260728)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


GRID = 4000
X = np.linspace(0, 2 * np.pi, GRID, endpoint=False)
DMAX = 360
COS = np.cos(np.outer(np.arange(1, DMAX + 1), X))     # (DMAX, GRID): COS[d-1] = cos(d x)


def dphi_star(harmonics):
    E = COS[np.array(harmonics) - 1, :].sum(axis=0)
    return X[np.argmin(E)]


def dev_from_maximal(dphi):
    # distance to the nearest maximal point pi (mod 2pi); 0 = maximal
    d = abs(dphi - np.pi)
    return min(d, 2 * np.pi - d)


print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("=" * 76)

measured = {'theta23': 49.0, 'theta12': 33.4, 'theta13': 8.6}   # degrees, ~NuFIT
print(f"measured mixing angles (deg): {measured}")
print("maximal 2-state mixing = 45 deg (theta23 is NEAR it: deviation ~4 deg)\n")

# --- Q1: the divisor lattice --------------------------------------------------
print("Q1  divisor-lattice mirror-SSB (n=2):")
for M in [12, 30, 60, 360]:
    D = divisors(M)
    ds = dphi_star(D)
    dev_deg = np.degrees(dev_from_maximal(ds))
    theta_eff = np.degrees(ds / 2.0)                 # the CHOICE map, flagged
    print(f"   M={M:>3}: dphi* = {np.degrees(ds):6.1f} deg | dev-from-maximal = {dev_deg:5.1f} deg "
          f"| theta=dphi*/2 = {theta_eff:5.1f} deg")

# --- Q2: the null -- is the divisor value special? ----------------------------
M = 360
D = divisors(M)
k = len(D)                                            # 24 harmonics
ds_div = dphi_star(D)
dev_div = np.degrees(dev_from_maximal(ds_div))
theta_div = np.degrees(ds_div / 2.0)

Nnull = 20000
devs = np.empty(Nnull)
thetas = np.empty(Nnull)
for i in range(Nnull):
    H = rng.choice(np.arange(1, DMAX + 1), size=k, replace=False)
    ds = dphi_star(H)
    devs[i] = np.degrees(dev_from_maximal(ds))
    thetas[i] = np.degrees(ds / 2.0)

pct_dev = np.mean(devs <= dev_div) * 100             # percentile of divisor dev among nulls
print(f"\nQ2  NULL ({Nnull} random {k}-harmonic subsets of 1..{DMAX}):")
print(f"   divisor dev-from-maximal = {dev_div:.1f} deg")
print(f"   null dev distribution: min {devs.min():.1f}, median {np.median(devs):.1f}, "
      f"max {devs.max():.1f} deg")
print(f"   -> divisor value is at the {pct_dev:.0f}th percentile "
      f"({'SPECIAL (unusually near-maximal)' if pct_dev < 10 else 'unusually far' if pct_dev > 90 else 'GENERIC / bulk'})")

# how cheaply does a random subset land near theta23 (look-elsewhere on the angle)?
near23 = np.mean(np.abs(thetas - measured['theta23']) < 3.0) * 100
print(f"   {near23:.1f}% of random subsets give theta=dphi/2 within 3 deg of theta23=49 "
      f"-> a single-angle 'match' is {'CHEAP (look-elsewhere)' if near23 > 5 else 'not cheap'}")

print("\n" + "=" * 76)
print("READ-OUT:")
print(" Q1/Q2: whether the divisor lattice sits near maximal is judged against the")
print("        null. Bulk percentile = generic (no specific prediction). Tail = a")
print("        real, flagged lead. The theta=dphi/2 angle map is a CHOICE; the")
print("        single-angle match is only meaningful if the null says it's NOT cheap.")
print("=" * 76)

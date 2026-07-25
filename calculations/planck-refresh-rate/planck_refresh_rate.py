#!/usr/bin/env python3
"""
planck-refresh-rate — if c = one cell per tick (c = l/tau), what refresh
rate does a Planck-scale tick imply, and can a fixed position-space tick
survive the Lorentz-invariance-violation (LIV) bounds?

Question: "c is the universal frame rate." Dimensionally c is a speed, so
the frame rate is c/l = 1/tau for a fundamental length l. Take l = Planck
length. What is the rate, and is a naive fixed spatial lattice at that
scale allowed by observation?

Physics:
  - Planck length  l_P = sqrt(hbar G / c^3)
    Planck time    t_P = sqrt(hbar G / c^5) = l_P / c   ->  c = l_P / t_P (exact)
    refresh rate   1 / t_P = c / l_P
    Planck energy  E_P = sqrt(hbar c^5 / G)

  - LIV: a naive fixed spatial lattice at scale l gives energy-dependent
    photon speed (linear-order dispersion at scale E_QG). Fermi-LAT / GRB
    photon time-of-flight bounds push the LINEAR quantum-gravity scale
    E_QG,1 above the Planck energy (GRB 090510: E_QG,1 > ~ 1.2 E_Planck).
    -> a linear-order LIV *at* the Planck scale is DISFAVORED. This is an
    OBSERVATIONAL input (quoted, not derived here); the script computes the
    Planck scale and the comparison horizon only.

Ground truth: computed l_P, t_P, E_P vs published (CODATA/PDG) values.

Stdlib only. CODATA-2018 constants.
"""

import math

c    = 299_792_458.0
h    = 6.626_070_15e-34
hbar = h / (2.0 * math.pi)
G    = 6.674_30e-11               # CODATA 2018 (the least precise input)
eV   = 1.602_176_634e-19
GeV  = 1e9 * eV

l_P = math.sqrt(hbar * G / c**3)
t_P = math.sqrt(hbar * G / c**5)
E_P = math.sqrt(hbar * c**5 / G)

print("=" * 72)
print(" GROUND TRUTH — computed Planck units vs published")
print("=" * 72)
pub = {"l_P (m)": (l_P, 1.616_255e-35),
       "t_P (s)": (t_P, 5.391_247e-44),
       "E_P (J)": (E_P, 1.956_1e9)}
maxrel = 0.0
for k, (val, ref) in pub.items():
    rel = abs(val - ref) / ref
    maxrel = max(maxrel, rel)
    print(f"  {k:10s}: computed = {val:.6e} | published = {ref:.6e} | rel.err = {rel:.2e}")
gate = maxrel < 1e-4      # limited by G's ~2e-5 precision
print(f"\n  max rel.err = {maxrel:.2e}  ->  {'PASS' if gate else 'FAIL'} "
      f"(gate < 1e-4; limited by G)")
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT — the implied universal refresh rate  (c = l_P / t_P)")
print("=" * 72)
print(f"  c from Planck units: l_P / t_P = {l_P/t_P:.6e} m/s"
      f"  (== c = {c:.6e}; exact by construction)")
print(f"  refresh rate 1/t_P = c/l_P = {1.0/t_P:.5e} Hz")
print(f"  Planck energy E_P = {E_P/GeV:.4e} GeV")

print()
print("=" * 72)
print(" THE REAL TEST — does a fixed position-space tick survive LIV?")
print("=" * 72)
E_QG_bound_over_EP = 1.2         # Fermi-LAT GRB 090510, linear order (observational)
print(f"  Observational input (NOT computed here): Fermi-LAT GRB photon")
print(f"  time-of-flight bounds the LINEAR quantum-gravity scale at")
print(f"    E_QG,1  >  ~{E_QG_bound_over_EP} * E_Planck  = "
      f"{E_QG_bound_over_EP*E_P/GeV:.3e} GeV.")
print( "  => A naive fixed spatial lattice producing linear-order LIV *at* the")
print( "     Planck scale is DISFAVORED by current data.")
print( "  => The tick must be either (a) unobservable/gauge via causal")
print( "     invariance, or (b) in MODE space, not position space, to avoid")
print( "     a preferred frame. That discrimination is the open question,")
print( "     NOT settled by this script.")

print()
print("done.")

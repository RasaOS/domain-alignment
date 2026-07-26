#!/usr/bin/env python3
"""
trapped-light-mass — does confined / standing-wave light have rest mass?

Question: A single photon is massless. Is a *standing wave* of light
(counter-propagating photons, or light confined in a box) massive — with
rest mass E/c^2 — so that "a fermion is light tied into a standing wave"
is consistent with special relativity?

Physics (all standard): the invariant mass of a system of particles is
    (M c^2)^2 = E_tot^2 - (p_tot c)^2
a frame-independent (Lorentz-invariant) scalar. For a single photon
E = p c so M = 0. For two photons of energy E at relative angle theta:
    M c^2 = 2 E * sin(theta/2)
    theta = 0   (same direction):     M = 0          (still massless)
    theta = pi  (opposite / standing): M = 2E/c^2    (massive!)

Natural units c = 1 for the algebra; SI for the concrete box example.
numpy for 4-vectors. Metric (+,-,-,-).
"""

import math
import numpy as np

# Minkowski metric (+,-,-,-)
ETA = np.diag([1.0, -1.0, -1.0, -1.0])


def m2(p):
    """Invariant mass-squared of 4-momentum p=(E,px,py,pz), c=1."""
    return float(p @ ETA @ p)


def photon(E, theta):
    """Null 4-momentum, energy E, direction in x-y plane at angle theta."""
    return np.array([E, E * math.cos(theta), E * math.sin(theta), 0.0])


def boost_x(p, beta):
    """Lorentz boost of 4-momentum p along x by velocity beta (c=1)."""
    g = 1.0 / math.sqrt(1.0 - beta * beta)
    E, px, py, pz = p
    return np.array([g * (E - beta * px), g * (px - beta * E), py, pz])


print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)

# (a) a single photon is massless
p1 = photon(1.0, 0.3)
print(f"  single photon M^2 = {m2(p1):.2e}  -> massless "
      f"({'PASS' if abs(m2(p1)) < 1e-12 else 'FAIL'})")

# (b) invariant mass is boost-invariant: two opposite photons, energy E=1
pair = photon(1.0, 0.0) + photon(1.0, math.pi)      # opposite along x
M2_rest = m2(pair)
viol = 0.0
for beta in (0.1, 0.5, 0.9, 0.99):
    M2_boost = m2(boost_x(photon(1.0, 0.0), beta) + boost_x(photon(1.0, math.pi), beta))
    viol = max(viol, abs(M2_boost - M2_rest))
print(f"  two-photon system M^2 = {M2_rest:.6f} (expect (2E)^2 = 4.0);"
      f" max drift over boosts beta=0.1..0.99 = {viol:.2e}  "
      f"-> Lorentz-invariant ({'PASS' if viol < 1e-10 else 'FAIL'})")

gate = abs(m2(p1)) < 1e-12 and abs(M2_rest - 4.0) < 1e-10 and viol < 1e-10
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULTS — invariant mass of two photons (energy E each) vs angle")
print("=" * 72)
print(f"  {'theta [deg]':>11s} {'M c^2 / E':>10s} {'(closed form 2 sin(theta/2))':>30s}")
for deg in (0, 30, 60, 90, 120, 150, 180):
    th = math.radians(deg)
    M = math.sqrt(max(m2(photon(1.0, 0.0) + photon(1.0, th)), 0.0))
    print(f"  {deg:11d} {M:10.5f} {2*math.sin(th/2):30.5f}")

print()
print("  Headline: counter-propagating (theta=180 deg) -> M c^2 = 2E."
      "  A standing wave of light HAS rest mass; a traveling wave does not.")

# ---- SI: a box of trapped light ----
c = 299_792_458.0
print()
print("=" * 72)
print(" SI — a box of trapped light gains rest mass  dM = U / c^2")
print("=" * 72)
for U in (1.0, 1e-3):
    print(f"  U = {U:g} J of confined radiation  ->  dM = {U/c**2:.4e} kg")

# ---- cross-link to compton-clock: electron as a standing-wave pair ----
eV = 1.602_176_634e-19
h = 6.626_070_15e-34
me_c2 = 0.510_998_950_00e6 * eV        # electron rest energy, J
E_ph = me_c2 / 2.0                     # each of two counter-propagating photons
f_ph = E_ph / h                        # its frequency
f_C = me_c2 / h                        # electron Compton frequency (topic compton-clock)
print()
print("=" * 72)
print(" CROSS-LINK — electron rest mass as confined radiation")
print("=" * 72)
print(f"  If m_e c^2 = two counter-propagating photons, each carries "
      f"E = {E_ph/eV/1e3:.3f} keV,")
print(f"  frequency f_photon = {f_ph:.5e} Hz = f_C/2 "
      f"(round-trip standing wave beats at f_C = {f_C:.5e} Hz).")
print("  (Consistency with compton-clock; the electron is not literally two")
print("   photons, but the mass-of-confined-light theorem is the mechanism.)")

print()
print("done.")

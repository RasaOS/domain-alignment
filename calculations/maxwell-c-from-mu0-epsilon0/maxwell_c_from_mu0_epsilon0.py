#!/usr/bin/env python3
"""
maxwell-c-from-mu0-epsilon0  —  Wheeler claims-ledger row J3 (a VALIDATION NODE).

Claim under test (Ken Wheeler, 'Uncovering the Missing Secrets of Magnetism',
3rd ed. 2014): the speed of light is set by the medium, c = 1/sqrt(mu0*eps0),
equivalently mu0*eps0 = 1/c^2. This is one of the places Wheeler states a
relation CORRECTLY, so the row credits him.

Three tests:
  (1) compute 1/sqrt(mu0*eps0) and compare to c            [GATE]
  (2) compute mu0*eps0 and compare to 1/c^2                [GATE]
  (3) dimensional check: "elasticity/density" is a SPEED^2 (= c^2),
      NOT Newton's G. This is the CORRECTED FORM of Wheeler's broken
      "G = elasticity/density" (cross-link: standing-wave-synthesis,
      aether-elasticity-density-G).                        [GATE]

Pure Python. No file I/O. No invented physical constants — only the three
ground-truth values below plus SI unit-exponent vectors (definitional, not
measured).
"""

import math

# ---------------------------------------------------------------------------
# GROUND TRUTH (the only physical constants used; nothing invented)
# ---------------------------------------------------------------------------
MU0  = 1.25663706212e-6    # vacuum magnetic permeability   [N * A^-2]
EPS0 = 8.8541878128e-12    # vacuum electric permittivity   [F * m^-1]
C    = 2.99792458e8        # speed of light (defined)       [m * s^-1]

TOL = 1e-9   # ledger claim: agreement "to ~1e-9" (actual is far tighter)


def rel_err(a, b):
    return abs(a - b) / abs(b)


# ---------------------------------------------------------------------------
# TEST 1 — c = 1/sqrt(mu0*eps0)
# ---------------------------------------------------------------------------
c_calc = 1.0 / math.sqrt(MU0 * EPS0)
err_c  = rel_err(c_calc, C)

print("=" * 70)
print("TEST 1 — light speed from the medium:  c ?= 1/sqrt(mu0*eps0)")
print("=" * 70)
print(f"  mu0                 = {MU0:.12e}  N*A^-2")
print(f"  eps0                = {EPS0:.12e}  F*m^-1")
print(f"  1/sqrt(mu0*eps0)    = {c_calc:.9f}  m/s")
print(f"  c (defined)         = {C:.9f}  m/s")
print(f"  relative error      = {err_c:.3e}   (ledger claim: <= {TOL:.0e})")
print(f"  -> {'AGREE' if err_c < TOL else 'DISAGREE'} with c")

# ---------------------------------------------------------------------------
# TEST 2 — mu0*eps0 = 1/c^2
# ---------------------------------------------------------------------------
prod   = MU0 * EPS0
inv_c2 = 1.0 / (C * C)
err_p  = rel_err(prod, inv_c2)

print()
print("=" * 70)
print("TEST 2 — the same relation inverted:  mu0*eps0 ?= 1/c^2")
print("=" * 70)
print(f"  mu0*eps0            = {prod:.12e}  s^2*m^-2")
print(f"  1/c^2               = {inv_c2:.12e}  s^2*m^-2")
print(f"  relative error      = {err_p:.3e}   (claim: <= {TOL:.0e})")
print(f"  -> {'AGREE' if err_p < TOL else 'DISAGREE'} with 1/c^2")

# ---------------------------------------------------------------------------
# TEST 3 — "elasticity/density" is a SPEED^2 (= c^2), not G.
#          Corrected form of Wheeler's broken "G = elasticity/density".
# ---------------------------------------------------------------------------
# SI dimension vectors.  Mechanical face: [m, kg, s].
#   elasticity (Young's/bulk modulus, Pa = kg*m^-1*s^-2)
#   density    (kg*m^-3)
#   speed^2    ( (m/s)^2 = m^2*s^-2 )
#   Newton G   (m^3*kg^-1*s^-2)
DIM = {                     #  ( m , kg , s )
    "elasticity(Pa)":  (-1,  1, -2),
    "density(kg/m^3)": (-3,  1,  0),
    "speed^2":         ( 2,  0, -2),
    "G(Newton)":       ( 3, -1, -2),
}


def dsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


elast_over_dens = dsub(DIM["elasticity(Pa)"], DIM["density(kg/m^3)"])
is_speed2 = elast_over_dens == DIM["speed^2"]
is_G      = elast_over_dens == DIM["G(Newton)"]

# EM face confirms the SAME shape with A included: (1/eps0)/mu0 = speed^2.
# Dimension vectors [m, kg, s, A]:
#   1/eps0 = kg*m^3*s^-4*A^-2 ;  mu0 = kg*m*s^-2*A^-2
inv_eps0_dim = ( 3,  1, -4, -2)
mu0_dim      = ( 1,  1, -2, -2)
em_ratio     = tuple(x - y for x, y in zip(inv_eps0_dim, mu0_dim))
speed2_A     = ( 2,  0, -2,  0)
em_is_speed2 = em_ratio == speed2_A

print()
print("=" * 70)
print("TEST 3 — 'elasticity/density' -> SPEED^2 (= c^2), NOT G")
print("=" * 70)
print("  Mechanical [m,kg,s]:")
print(f"    elasticity/density = {elast_over_dens}")
print(f"    speed^2            = {DIM['speed^2']}   match: {is_speed2}")
print(f"    G (Newton)         = {DIM['G(Newton)']}   match: {is_G}")
print("  Electromagnetic [m,kg,s,A]:")
print(f"    (1/eps0)/mu0       = {em_ratio}")
print(f"    speed^2            = {speed2_A}   match: {em_is_speed2}")
print("  Reading: stiffness/inertia is always a wave-speed squared.")
print("  Wheeler's medium ontology, done in units, yields c^2 = (1/eps0)/mu0")
print("  = elasticity/density -- a SPEED^2. His 'G = elasticity/density'")
print("  is the SAME ratio mislabeled: it gives c^2, not Newton's G.")

# ---------------------------------------------------------------------------
# GATE  —  all ground-truth checks must pass
# ---------------------------------------------------------------------------
assert err_c < TOL,               f"c disagreement {err_c:.3e} exceeds {TOL:.0e}"
assert err_p < TOL,               f"mu0*eps0 disagreement {err_p:.3e} exceeds {TOL:.0e}"
assert is_speed2,                 "elasticity/density is not speed^2 (dimensional bug)"
assert not is_G,                  "elasticity/density wrongly equals G (dimensional bug)"
assert em_is_speed2,              "(1/eps0)/mu0 is not speed^2 (dimensional bug)"

print()
print("=" * 70)
print("VERDICT")
print("=" * 70)
print("CORRECT -- Wheeler is right here (a validation node).")
print(f"  1/sqrt(mu0*eps0) = {c_calc:.9f} m/s = c   (rel err {err_c:.1e})")
print(f"  mu0*eps0         = {prod:.6e} s^2/m^2 = 1/c^2   (rel err {err_p:.1e})")
print("  This medium-wave-speed relation is the honest core of his 'medium'")
print("  ontology, and the CORRECTED form of his G = elasticity/density:")
print("  stiffness/inertia is a SPEED^2 (yields c^2), never Newton's G.")
print("GATE PASSED.")

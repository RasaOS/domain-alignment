#!/usr/bin/env python3
"""
gravitoelectromagnetism (GEM) — how far does "magnetism is gravity" go?

Question (2026-07-26 dialogue): the intuition that gravity and magnetism are
"the same thing." Compute the REAL structural parallel (weak-field GR looks
like Maxwell) and measure exactly where it stops.

Physics (standard, linearized GR / Mashhoon GEM):
  Weak-field gravity splits into a gravitoELECTRIC field E_g (= Newtonian g)
  and a gravitoMAGNETIC field B_g (frame-dragging), obeying Maxwell-shaped
  equations. A SPINNING mass drags spacetime (Lense-Thirring, 1918), measured
  by Gravity Probe B (2011). So gravity genuinely HAS a magnetism-like part.
  The parallel is structural; the fields are NOT the same field.

Ground truth: (1) the gravitoelectric static limit reproduces Newton's
g = GM/R^2 (Earth surface 9.82 m/s^2); (2) the electric/gravitational force
ratio for two protons ~1.24e36 and two electrons ~4.17e42 (known constants).

Stdlib only. CODATA/IAU constants.
"""

import math

G   = 6.674_30e-11
c   = 299_792_458.0
k_e = 8.987_551_79e9        # Coulomb constant 1/4pi eps0
e   = 1.602_176_634e-19
m_p = 1.672_621_924e-27
m_e = 9.109_383_70e-31
M_E = 5.972_2e24; R_E = 6.371e6           # Earth
I_E = 0.3307 * M_E * R_E**2               # Earth moment of inertia
w_E = 7.292_115e-5                        # Earth spin rate rad/s

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)
g_surf = G * M_E / R_E**2
print(f"  (1) gravitoelectric static limit = Newton: g = GM/R^2 = {g_surf:.3f} m/s^2 "
      f"(expect 9.82) -> {'PASS' if abs(g_surf-9.82) < 0.05 else 'FAIL'}")
ratio_p = k_e * e**2 / (G * m_p**2)
ratio_e = k_e * e**2 / (G * m_e**2)
print(f"  (2) electric/gravitational force, two protons  = {ratio_p:.3e} (known ~1.24e36) "
      f"-> {'PASS' if abs(math.log10(ratio_p)-36.09) < 0.1 else 'FAIL'}")
print(f"                                    two electrons = {ratio_e:.3e} (known ~4.17e42) "
      f"-> {'PASS' if abs(math.log10(ratio_e)-42.62) < 0.1 else 'FAIL'}")
gate = abs(g_surf-9.82) < 0.05 and abs(math.log10(ratio_p)-36.09) < 0.1
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" THE STRUCTURAL PARALLEL — weak-field gravity is Maxwell-shaped")
print("=" * 72)
print("  MAXWELL (EM)                     GEM (gravity, linearized)")
print("  --------------------------       --------------------------------")
print("  div E   = rho/eps0               div E_g  = -4 pi G rho")
print("  div B   = 0                      div B_g  = 0")
print("  curl E  = -dB/dt                 curl E_g = -dB_g/dt")
print("  curl B  = mu0 J + .. dE/dt       curl B_g = -(4/c^2)(4 pi G J_mass) + .. dE_g/dt")
print("  F = q(E + v x B)                 a = -(E_g + v x B_g)")
print("  source: electric charge          source: mass-energy (and mass-CURRENT)")
print()
print("  Same shape. Two honest fingerprints of the difference already show here:")
print("  - the '-' sign on div E_g: like charges (masses) ATTRACT, not repel.")
print("  - the FACTOR OF 4 on the gravitomagnetic term: the signature of gravity")
print("    being spin-2 (EM is spin-1). The structure is parallel; the spin isn't.")

print()
print("=" * 72)
print(" GRAVITY HAS A MAGNETISM (frame-dragging) — measured")
print("=" * 72)
J_E = I_E * w_E                                   # Earth's spin angular momentum
r = R_E + 642e3                                   # Gravity Probe B orbit
# Lense-Thirring gyro precession (order of magnitude, polar orbit): ~ G J / (c^2 r^3)
Om = G * J_E / (c**2 * r**3)                       # rad/s (order of magnitude)
mas_yr = Om * 206265 * 1000 * (365.25*24*3600)     # rad/s -> milliarcsec/yr
print(f"  Earth spin angular momentum J = {J_E:.3e} kg m^2/s")
print(f"  gravitomagnetic (Lense-Thirring) precession ~ G J/(c^2 r^3) = {Om:.3e} rad/s")
print(f"    ~ {mas_yr:.0f} milliarcsec/yr (order of magnitude; exact needs orbit averaging)")
print(f"  Gravity Probe B MEASURED the frame-dragging: 37.2 +/- 7.2 mas/yr")
print(f"    (prediction 39.2) -> same order; a spinning mass really does drag")
print(f"    spacetime, the gravitational analog of a spinning charge's B field.")

print()
print("=" * 72)
print(" WHERE THE PARALLEL STOPS (why it is NOT identity)")
print("=" * 72)
print(f"  1. STRENGTH: gravity is ~{ratio_p:.0e}x (protons) to ~{ratio_e:.0e}x (electrons)")
print(f"     weaker than EM for the same particles; frame-dragging is further")
print(f"     (v/c)^2-suppressed -> ~10^40+ below ordinary magnetism.")
print( "  2. SOURCE: magnetism couples to ELECTRIC current; gravitomagnetism to")
print( "     MASS current. A spinning UNCHARGED mass makes zero magnetism and")
print( "     nonzero frame-dragging -> different fields, different charges.")
print( "  3. SIGN: no negative gravitational charge exists (antimatter falls DOWN,")
print( "     ALPHA-g 2023) -> gravity can't repel between two masses; magnets can.")
print( "  4. LINEARITY: EM is linear (photons carry no charge). Gravity is")
print( "     NONLINEAR (its field carries energy, which gravitates -> sources")
print( "     itself). The Maxwell-shaped form is only the WEAK-FIELD shadow;")
print( "     strong-field gravity does what EM fundamentally cannot.")

print()
print("=" * 72)
print(" VERDICT")
print("=" * 72)
print("  The parallel is REAL and measured: gravity has a gravitoelectric part")
print("  (Newtonian pull) and a gravitomagnetic part (frame-dragging), Maxwell-")
print("  shaped in the weak field. That is the true core of 'magnetism is like")
print("  gravity.' But it is an ANALOGY (same equations), not an IDENTITY:")
print("  different source (mass-current vs charge-current), ~10^36-42 weaker,")
print("  attraction-only between masses, and nonlinear. Same architecture,")
print("  different building.")

print()
print("done.")

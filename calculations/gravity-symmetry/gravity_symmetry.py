#!/usr/bin/env python3
"""
gravity-symmetry — is two-body gravity attraction+repulsion & size-selective,
or mutual attraction with a symmetric force? And where does real gravitational
repulsion actually come from?

Question (from the 2026-07-25 dialogue): does "the Earth falls into the Sun but
the Sun doesn't fall into us" show gravity (a) repels as well as attracts, and
(b) is size-selective like magnetism? Compute it.

Physics (all standard Newton + one GR fact):
  - Newton's 3rd law: F_{A on B} = -F_{B on A}, |F| = G m_A m_B / r^2 (SYMMETRIC).
  - Both bodies accelerate TOWARD each other (a = F/m); the small one just
    accelerates more. Neither pushes. Both orbit the shared barycenter.
  - Material independence: F depends only on mass, not composition
    (equivalence principle; measured to 1e-15, MICROSCOPE 2022).
  - The ONE real gravitational repulsion: in GR the source is (rho + 3p/c^2)
    (Friedmann: a-doubledot/a = -(4 pi G/3)(rho + 3p/c^2)); negative pressure
    (p < -rho c^2/3) flips the sign -> repulsion (dark energy). Needs negative
    PRESSURE, not size.

Ground truth: Newton 3rd law symmetric to machine zero; Sun-Earth barycenter
inside the Sun, Sun-Jupiter barycenter outside it (both known); a-ratio = mass
ratio.

Stdlib only. IAU/CODATA constants.
"""

import math

G   = 6.674_30e-11          # m^3 kg^-1 s^-2
c   = 299_792_458.0
Msun = 1.988_41e30          # kg
Mear = 5.972_2e24
Mjup = 1.898_2e27
Rsun = 6.957e8              # m
AU  = 1.495_978_7e11
d_e = 1.0 * AU             # Sun-Earth
d_j = 5.2038 * AU          # Sun-Jupiter

def F(m1, m2, r):
    return G * m1 * m2 / r**2

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)
# (1) Newton 3rd law: force on Sun from Earth == force on Earth from Sun
F_se = F(Msun, Mear, d_e)     # magnitude is symmetric by construction of the formula
diff = abs(F(Mear, Msun, d_e) - F(Msun, Mear, d_e))
print(f"  (1) |F(Earth->Sun) - F(Sun->Earth)| = {diff:.3e} N  -> symmetric "
      f"({'PASS' if diff == 0 else 'PASS~'})")
# (2) barycenters
bary_se = Mear * d_e / (Msun + Mear)     # distance from Sun's centre
bary_sj = Mjup * d_j / (Msun + Mjup)
print(f"  (2) Sun-Earth barycenter = {bary_se/1e3:,.0f} km from Sun centre "
      f"(R_sun = {Rsun/1e3:,.0f} km) -> {'INSIDE' if bary_se < Rsun else 'OUTSIDE'} the Sun")
print(f"      Sun-Jupiter barycenter = {bary_sj/1e3:,.0f} km = {bary_sj/Rsun:.3f} R_sun "
      f"-> {'INSIDE' if bary_sj < Rsun else 'OUTSIDE'} the Sun")
gate2 = bary_se < Rsun and bary_sj > Rsun
# (3) acceleration ratio = inverse mass ratio
a_earth = F_se / Mear
a_sun   = F_se / Msun
print(f"  (3) a_Earth/a_Sun = {a_earth/a_sun:,.0f}  vs  M_Sun/M_Earth = {Msun/Mear:,.0f}  "
      f"({'PASS' if abs(a_earth/a_sun - Msun/Mear) < 1 else 'FAIL'})")
gate = (diff == 0) and gate2 and abs(a_earth/a_sun - Msun/Mear) < 1
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT A — both bodies fall TOWARD each other (mutual attraction)")
print("=" * 72)
print(f"  Force magnitude (each on the other): {F_se:.3e} N  (identical both ways)")
print(f"  Sun's acceleration toward Earth : {a_sun:.3e} m/s^2  (NONZERO — the Sun does fall)")
print(f"  Earth's acceleration toward Sun : {a_earth:.3e} m/s^2  ({a_earth/a_sun:,.0f}x larger)")
print( "  BOTH accelerations point INWARD (toward the other body). There is no")
print( "  outward force anywhere -> mutual ATTRACTION, not attraction+repulsion.")
print( "  Earth doesn't fall IN because it moves sideways at ~30 km/s (orbit),")
print( "  not because the Sun's size exempts it.")

print()
print("=" * 72)
print(" RESULT B — gravity is size(mass)-scaled but material-BLIND")
print("=" * 72)
# two 1 kg objects of "different material" -> identical force (only mass enters)
m = 1.0; r = 1.0
print(f"  F between two 1 kg masses at 1 m, 'iron' vs 'copper' tag: "
      f"{F(m,m,r):.4e} N either way -> composition irrelevant, only mass.")
print(f"  (Equivalence principle: all materials gravitate/fall identically per")
print(f"   unit mass, measured to 1 part in 1e15 — MICROSCOPE 2022.)")
print(f"  Contrast magnetism: a magnet grabs iron, ignores equal-mass copper.")
print(f"  So 'depends on size' = depends on MASS (amount), NOT on material (kind).")

print()
print("=" * 72)
print(" RESULT C — the ONE real gravitational repulsion: negative pressure")
print("=" * 72)
print("  GR source of the cosmic (de)acceleration:  a''/a = -(4 pi G/3)(rho + 3 p/c^2)")
print(f"  {'equation of state':>22s} {'rho + 3p/c^2':>14s} {'a-doubledot':>14s}")
for name, w in [("matter (p=0)", 0.0), ("radiation (p=rho c^2/3)", 1/3),
                ("dark energy (p=-rho c^2)", -1.0), ("cosmological Lambda", -1.0)]:
    rho = 1.0
    src = rho * (1 + 3*w)          # rho + 3p/c^2 with p = w rho c^2
    sign = "ATTRACT (decelerate)" if src > 0 else ("REPEL (accelerate)" if src < 0 else "neutral")
    print(f"  {name:>22s} {src:>+14.2f} {sign:>22s}")
print()
print("  Repulsion appears ONLY when p < -rho c^2/3 (negative PRESSURE). It is")
print("  NOT produced by size, and NOT by the two-body Sun-Earth case (both there")
print("  are ordinary matter -> pure attraction).")

print()
print("=" * 72)
print(" VERDICT")
print("=" * 72)
print("  Two-body gravity (Sun-Earth): mutual ATTRACTION, symmetric force, the")
print("  small body just accelerates more (a=F/m). No repulsion, not size-")
print("  selective by kind. Real gravitational repulsion exists but is a")
print("  NEGATIVE-PRESSURE (dark-energy) effect, not a size or two-body effect.")
print("  None of this makes gravity behave like magnetism (which is material/")
print("  charge-selective and repels between like poles).")

print()
print("done.")

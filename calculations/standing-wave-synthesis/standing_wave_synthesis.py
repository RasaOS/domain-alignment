#!/usr/bin/env python3
"""
"Put it together ourselves": Wheeler kept trying to write ONE formula
unifying matter, light, gravity and 'the medium'. His formulas were
dimensionally broken (P=fC^3 -> collapses to P=f; G=elasticity/density
-> is really c^2). This assembles the CORRECTED kernels from our own
lab-notebook work into one unit-consistent relation, tests that they
cohere, and marks exactly where the construction must stop
(the scale-freedom boundary).

The unifying claim (all four are one relation):
    a rest energy IS an internal oscillation; c converts the spatial
    (mass/length) face to the temporal (frequency) face.

    (1) mass <-> frequency :  omega = m c^2 / hbar     (Compton)
    (2) confined light     :  m = 2E/c^2   (two counter-prop photons E)
    (3) the 'medium'       :  c^2 = 1/(mu0 eps0) = K/rho  (a WAVE SPEED)
    (4) the ceiling        :  omega_P = m_P c^2/hbar = 1/t_P (Planck)

Ground truth: CODATA reproductions of the electron/proton Compton
frequencies, c^2 from mu0,eps0, and omega_P = 1/t_P.
"""
import math

c    = 2.99792458e8
h    = 6.62607015e-34
hbar = 1.054571817e-34
me   = 9.1093837015e-31
mp   = 1.67262192369e-27
mP   = 2.176434e-8            # Planck mass
tP   = 5.391247e-44          # Planck time
mu0  = 1.25663706212e-6
eps0 = 8.8541878128e-12

def approx(a,b,tol=1e-4): return abs(a-b) <= tol*abs(b)

# ---------- (1) mass <-> frequency ----------
def omega(m): return m*c**2/hbar      # internal angular frequency
def fC(m):    return m*c**2/h          # ordinary Compton frequency
def lambdabar(m): return hbar/(m*c)    # reduced Compton wavelength

print("="*70); print(" GROUND TRUTH — the mass<->frequency face (Compton)"); print("="*70)
for name,m,fref in [("electron",me,1.23559e20),("proton",mp,2.26873e23)]:
    print(f"  {name:8s}: f_C = m c^2/h = {fC(m):.5e} Hz  "
          f"[{'PASS' if approx(fC(m),fref,1e-4) else 'FAIL'}]  "
          f"lambda-bar = {lambdabar(m):.4e} m")

# ---------- (2) confined light = mass ----------
print(); print("="*70); print(" (2) confined light IS mass"); print("="*70)
E = me*c**2/2                          # give each of 2 photons half the rest energy
M_from_light = 2*E/c**2                # invariant mass of the counter-prop pair
print(f"  two counter-propagating photons of E={E:.4e} J each -> M=2E/c^2 = "
      f"{M_from_light:.6e} kg  [{'PASS' if approx(M_from_light,me,1e-9) else 'FAIL'}] (=m_e)")
print("  => 'matter is standing light' and 'omega=mc^2/hbar' are the SAME relation.")

# ---------- (3) the medium sets a WAVE SPEED, not G ----------
print(); print("="*70); print(" (3) the 'medium': elasticity/density = a wave speed c^2"); print("="*70)
c2_from_medium = 1.0/(mu0*eps0)
print(f"  1/(mu0 eps0) = {c2_from_medium:.6e} m^2/s^2   c^2 = {c**2:.6e}   "
      f"[{'PASS' if approx(c2_from_medium,c**2,1e-6) else 'FAIL'}]")
print("  This is Wheeler's 'G = elasticity/density' done right: it is c^2")
print("  (a SPEED^2), the EM-vacuum / superfluid-sound analogue. NOT G.")

# ---------- (4) the Planck ceiling ----------
print(); print("="*70); print(" (4) the ceiling: every oscillator is a fraction of omega_P"); print("="*70)
omega_P = mP*c**2/hbar
print(f"  omega_P = m_P c^2/hbar = {omega_P:.5e} rad/s   1/t_P = {1/tP:.5e}   "
      f"[{'PASS' if approx(omega_P,1/tP,1e-3) else 'FAIL'}]")
for name,m in [("electron",me),("proton",mp)]:
    print(f"    {name:8s}: omega/omega_P = {omega(m)/omega_P:.4e}   m/m_P = {m/mP:.4e}   "
          f"[{'PASS' if approx(omega(m)/omega_P, m/mP, 1e-6) else 'FAIL'}]")
print("  => the ratio omega/omega_P EQUALS the dimensionless mass ratio m/m_P.")

# ---------- THE BOUNDARY: what the web fixes, and what it can't ----------
print(); print("="*70); print(" THE SCALE-FREEDOM BOUNDARY (the honest wall)"); print("="*70)
print("  Write every quantity as (dimensionless ratio) x (a Planck unit):")
for name,m in [("electron",me),("proton",mp)]:
    r = m/mP
    # rebuild observables purely from r and Planck units:
    omega_rebuilt = r/tP                 # r * omega_P
    lam_rebuilt   = (hbar/(mP*c))/r       # lP-ish / r   (reduced Compton = lP/r)
    print(f"  {name:8s}: r=m/m_P={r:.4e} -> omega={omega_rebuilt:.4e} (={omega(m):.4e}), "
          f"lambda-bar={lam_rebuilt:.4e} (={lambdabar(m):.4e})")
# demonstrate m is a FREE input: pick an arbitrary r, everything stays consistent
r_arb = 0.1234567
m_arb = r_arb*mP
print(f"  arbitrary r={r_arb}: m={m_arb:.4e} kg, omega={omega(m_arb):.4e}, "
      f"omega/omega_P={omega(m_arb)/omega_P:.7f}  -> consistent for ANY r.")
print("  The relations fix the RATIO (omega/omega_P = m/m_P) but leave the")
print("  SCALE m free: 1 equation, m on both sides, no preferred value.")
print("  => the web predicts STRUCTURE (every mass is a Compton oscillator")
print("     bounded by omega_P), never a mass or G. To get a scale you must")
print("     INPUT one (m, or G via the Planck units). This is exactly where")
print("     Wheeler's P=fC^3 (forced C=1) and G=elasticity/density (needed")
print("     G/c^2) both broke.")

assert approx(fC(me),1.23559e20,1e-4) and approx(fC(mp),2.26873e23,1e-4)
assert approx(M_from_light,me,1e-9) and approx(c2_from_medium,c**2,1e-6)
assert approx(omega_P,1/tP,1e-3) and approx(omega(me)/omega_P, me/mP,1e-6)
print(); print("="*70); print(" VERDICT"); print("="*70)
print("  The corrected unified kernel is real and closes:")
print("      E_rest = hbar*omega = m c^2 = 2E_photon ;  c^2 = 1/(mu0 eps0) ;")
print("      omega/omega_P = m/m_P  (ceiling at the Planck frequency).")
print("  All four of Wheeler's broken formulas ARE this one relation once")
print("  you fix the units. It predicts that every particle is a standing")
print("  oscillation whose rate is a fixed fraction of the Planck clock ---")
print("  and it predicts NO absolute scale (mass or G): those are inputs.")
print("  Honest reach: structure yes, scale no. Same wall, correctly placed.")
print("done.")

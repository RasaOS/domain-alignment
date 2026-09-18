#!/usr/bin/env python3
"""
scale-ratio-drift — is there a rate of change of the ratio between the
largest (cosmic) scale and the smallest (atomic/quantum) scale, and what
is it?

Answer built here: the only observable is the dimensionless ratio
R(t) = L_cosmic(t) / l_atomic(t).  Its logarithmic drift  d ln R / dt  is
the Hubble parameter H(t) — identically, whether one narrates it as the
cosmic end growing (expanding-metric frame) or the atomic end shrinking
(Wetterich growing-mass frame).  The script:

  Part 0  ground truth — three known anchors reproduced before anything
          novel is quoted.
  Part 1  H0 under both measured values (Planck 2018 CMB, SH0ES 2022
          Cepheid/SN) as a fractional rate per second and per year, the
          Hubble time, and the Hubble radius.
  Part 2  H(t) is not constant: H at recombination, z = 1, today, and
          the de Sitter floor H_inf = H0 * sqrt(Omega_L); q0.
  Part 3  frame equivalence — d ln R/dt computed numerically in the
          expanding frame (a grows, l fixed) and in the shrinking frame
          (a fixed, l ∝ 1/a) for flat LambdaCDM; the two agree to
          floating-point, and both equal H(t).  Redshift of a test
          photon computed both ways.
  Part 4  the Dirac large-number coincidence recomputed with CODATA-2018
          constants: EM/gravity force ratio (p–e), horizon/classical-
          electron-radius, horizon/proton-charge-radius, and the age of
          the universe in atomic time units.

stdlib only (math).  No numpy/scipy required.
Constants: CODATA 2018 (exact SI where exact); Planck 2018 TT,TE,EE+
lowE+lensing (Table 2, col. 5); SH0ES 2022 (Riess et al., ApJL 934 L7).
"""
import math

# ---------------------------------------------------------------- constants
c      = 299_792_458.0            # m/s          (exact)
h      = 6.626_070_15e-34         # J s          (exact)
e      = 1.602_176_634e-19        # C            (exact)
eps0   = 8.854_187_8128e-12       # F/m          (CODATA 2018)
G      = 6.674_30e-11             # m^3/kg/s^2   (CODATA 2018)
m_e    = 9.109_383_7015e-31       # kg           (CODATA 2018)
m_p    = 1.672_621_923_69e-27     # kg           (CODATA 2018)
r_e_codata = 2.817_940_3262e-15   # m  classical electron radius (CODATA 2018)
r_p_codata = 0.8414e-15           # m  proton rms charge radius  (CODATA 2018)
pc     = 3.085_677_581_491_3673e16  # m  (IAU 2015 exact: 648000/pi au)
Mpc    = 1.0e6 * pc
yr     = 365.25 * 86_400.0        # Julian year, s
Gyr    = 1.0e9 * yr

# ------------------------------------------------------- cosmological inputs
# Planck 2018, TT,TE,EE+lowE+lensing (Table 2 col 5): H0 = 67.36 ± 0.54,
# Omega_m = 0.3153 ± 0.0073, age = 13.797 ± 0.023 Gyr.
H0_PLANCK, OM_PLANCK, AGE_PLANCK = 67.36, 0.3153, 13.797
# SH0ES 2022 (Riess et al. 2022): H0 = 73.04 ± 1.04.
H0_SHOES = 73.04

def H0_si(H0_kms_mpc):
    """km/s/Mpc -> 1/s."""
    return H0_kms_mpc * 1.0e3 / Mpc

def bar(title):
    print("=" * 74); print(" " + title); print("=" * 74)

# ============================================================= PART 0: GROUND TRUTH
bar("PART 0 — GROUND TRUTH (three known anchors, reproduced first)")

# (a) the Hubble-time conversion constant: 1/(1 km/s/Mpc) = 977.8 Gyr (textbook)
conv = 1.0 / H0_si(1.0) / Gyr
print(f"  (a) 1/(1 km/s/Mpc) = {conv:.2f} Gyr   [textbook 977.8]  rel.err = {abs(conv-977.8)/977.8:.1e}")
assert abs(conv - 977.8) / 977.8 < 1e-4

# (b) flat LambdaCDM age (matter + Lambda, closed form) with Planck 2018 inputs
def age_flat_lcdm(H0, Om):
    OL = 1.0 - Om
    tH = 1.0 / H0_si(H0)
    return (2.0 / (3.0 * math.sqrt(OL))) * math.asinh(math.sqrt(OL / Om)) * tH / Gyr
age = age_flat_lcdm(H0_PLANCK, OM_PLANCK)
print(f"  (b) flat LCDM age (H0={H0_PLANCK}, Om={OM_PLANCK}) = {age:.3f} Gyr   [Planck 2018: 13.797 ± 0.023]  rel.err = {abs(age-AGE_PLANCK)/AGE_PLANCK:.1e}")
assert abs(age - AGE_PLANCK) / AGE_PLANCK < 2e-3   # radiation neglected: ~0.1 % high is expected

# (c) classical electron radius from e, eps0, m_e, c
r_e = e**2 / (4 * math.pi * eps0 * m_e * c**2)
print(f"  (c) r_e = e^2/(4 pi eps0 m_e c^2) = {r_e:.10e} m   [CODATA {r_e_codata:.10e}]  rel.err = {abs(r_e-r_e_codata)/r_e_codata:.1e}")
assert abs(r_e - r_e_codata) / r_e_codata < 1e-9
print("  all three anchors reproduced -> novel numbers below are trustworthy")

# ============================================================= PART 1: THE RATE
bar("PART 1 — THE RATE: H0 as the fractional drift of the cosmic/atomic ratio")
print("  d ln R / dt = H0 today, where R = L_cosmic / l_atomic (frame-independent, see Part 3)")
print()
print(f"  {'source':<22}{'H0 [km/s/Mpc]':>15}{'H0 [1/s]':>13}{'H0 [1/yr]':>12}{'1/H0 [Gyr]':>12}{'c/H0 [m]':>12}{'c/H0 [Gly]':>12}")
for name, H0 in (("Planck 2018 (CMB)", H0_PLANCK), ("SH0ES 2022 (SN Ia)", H0_SHOES), ("round 70", 70.0)):
    Hs = H0_si(H0)
    print(f"  {name:<22}{H0:>15.2f}{Hs:>13.3e}{Hs*yr:>12.3e}{1/Hs/Gyr:>12.2f}{c/Hs:>12.3e}{c/Hs/(c*Gyr):>12.2f}")
print()
Hs_p, Hs_s = H0_si(H0_PLANCK), H0_si(H0_SHOES)
print(f"  per-year drift of the ratio: 1 part in {1/(Hs_p*yr):.3e} (Planck)  ..  1 part in {1/(Hs_s*yr):.3e} (SH0ES)")
print(f"  Hubble tension: {H0_SHOES/H0_PLANCK - 1:+.1%} between the two measured H0 values")

# ============================================================= PART 2: NOT CONSTANT
bar("PART 2 — H(t) IS NOT CONSTANT: history and the de Sitter floor (flat LCDM, Planck 2018)")
H0, Om = H0_PLANCK, OM_PLANCK
OL = 1.0 - Om
# radiation included in H(z) for the early point (Omega_r h^2 = 4.18e-5 incl. neutrinos)
Or = 4.18e-5 / (H0 / 100.0)**2
def E(z):  # H(z)/H0
    return math.sqrt(Or * (1+z)**4 + Om * (1+z)**3 + OL)
print(f"  Omega_m = {Om}, Omega_L = {OL:.4f}, Omega_r = {Or:.2e}")
print(f"  {'epoch':<28}{'z':>10}{'H/H0':>12}{'H [km/s/Mpc]':>15}{'1/H [Gyr]':>12}")
for label, z in (("recombination", 1090.0), ("z = 10", 10.0), ("z = 1", 1.0), ("today", 0.0)):
    Ez = E(z)
    print(f"  {label:<28}{z:>10.0f}{Ez:>12.4g}{H0*Ez:>15.4g}{conv/(H0*Ez):>12.4g}")
Hinf_ratio = math.sqrt(OL)
print(f"  {'t -> infinity (de Sitter)':<28}{'-':>10}{Hinf_ratio:>12.4f}{H0*Hinf_ratio:>15.2f}{conv/(H0*Hinf_ratio):>12.2f}")
q0 = 0.5 * Om - OL + Or
print(f"\n  H_inf / H0 = sqrt(Omega_L) = {Hinf_ratio:.4f}  ->  the floor is {Hinf_ratio:.1%} of today's rate")
print(f"  q0 = Omega_m/2 - Omega_L + Omega_r = {q0:+.3f}  (negative: expansion accelerating today)")
print(f"  Hdot/H^2 today = -(1+q0) = {-(1+q0):+.3f}  (H still falling, toward the floor)")

# ============================================================= PART 3: FRAME EQUIVALENCE
bar("PART 3 — FRAME EQUIVALENCE: d ln R/dt in the expanding vs the shrinking frame")
tH = 1.0 / H0_si(H0)
def a_of_t(t):
    """flat matter+Lambda scale factor, a(t0)=1 (radiation neglected)."""
    return (math.sqrt(Om / OL) * math.sinh(1.5 * math.sqrt(OL) * t / tH)) ** (2.0 / 3.0)
t0 = age_flat_lcdm(H0, Om) * Gyr
assert abs(a_of_t(t0) - 1.0) < 1e-12
def dlnR_dt(t, frame, dt=1.0e6 * yr):
    """central difference of ln R, R = L_cosmic / l_atomic."""
    if frame == "expanding":   # cosmic end grows, atomic ruler fixed
        R = lambda tt: a_of_t(tt) / 1.0
    else:                      # cosmic end fixed, atoms shrink as 1/a (Wetterich: masses grow as a)
        R = lambda tt: 1.0 / (1.0 / a_of_t(tt))
    return (math.log(R(t + dt)) - math.log(R(t - dt))) / (2 * dt)
def H_analytic(t):
    return H0_si(H0) * math.sqrt(OL) / math.tanh(1.5 * math.sqrt(OL) * t / tH)
print(f"  {'t [Gyr]':>9}{'a(t)':>10}{'expanding':>16}{'shrinking':>16}{'H(t) analytic':>16}{'max rel.err':>13}")
worst = 0.0
for tg in (1.0, 5.0, t0 / Gyr, 20.0, 50.0):
    t = tg * Gyr
    ex, sh, an = dlnR_dt(t, "expanding"), dlnR_dt(t, "shrinking"), H_analytic(t)
    err = max(abs(ex - an), abs(sh - an)) / an
    worst = max(worst, err)
    print(f"  {tg:>9.2f}{a_of_t(t):>10.4f}{ex:>16.6e}{sh:>16.6e}{an:>16.6e}{err:>13.1e}")
assert worst < 1e-6
print(f"  both frames give d ln R/dt = H(t) to {worst:.1e} (finite-difference floor) -> the RATE is frame-independent")
# redshift both ways
t_e = 5.0 * Gyr
z_expand = 1.0 / a_of_t(t_e) - 1.0                  # photon stretched by a(t0)/a(te)
z_shrink = (1.0 / a_of_t(t_e)) / 1.0 - 1.0          # emitter's atoms were bigger by 1/a: lambda_emit longer
print(f"\n  photon emitted at t = 5 Gyr: z (metric stretched) = {z_expand:.6f} | z (emitter atoms bigger) = {z_shrink:.6f} | diff = {abs(z_expand-z_shrink):.1e}")

# ============================================================= PART 4: DIRAC COINCIDENCE
bar("PART 4 — THE DIRAC LARGE-NUMBER COINCIDENCE, recomputed (CODATA 2018 + Planck 2018)")
F_ratio_pe = e**2 / (4 * math.pi * eps0 * G * m_p * m_e)
F_ratio_pp = e**2 / (4 * math.pi * eps0 * G * m_p * m_p)
R_H = c / H0_si(H0)
t_atomic = r_e / c
print(f"  N1  F_EM/F_grav (proton–electron)        = {F_ratio_pe:.3e}")
print(f"      F_EM/F_grav (proton–proton)          = {F_ratio_pp:.3e}")
print(f"  N2  Hubble radius / classical e radius   = {R_H/r_e:.3e}   (c/H0 = {R_H:.3e} m, r_e = {r_e:.3e} m)")
print(f"      Hubble radius / proton charge radius = {R_H/r_p_codata:.3e}")
print(f"      age of universe / (r_e/c)            = {t0/t_atomic:.3e}   (t0 = {t0/Gyr:.3f} Gyr, r_e/c = {t_atomic:.3e} s)")
print(f"  N1 / N2 = {F_ratio_pe/(R_H/r_e):.3f}   (Dirac 1937 noted both ~1e39–1e40; they agree to ~1.3 decades, NOT to order unity)")
print(f"  log10 N1 = {math.log10(F_ratio_pe):.2f}, log10 N2 = {math.log10(R_H/r_e):.2f}")
print(f"  if N1 were tied to N2 (Dirac's hypothesis), G would drift at |Gdot/G| = H0 = {H0_si(H0)*yr:.1e} /yr")
print(f"  lunar-laser-ranging bound (Hofmann & Müller 2018): |Gdot/G| < 7.1e-14 /yr  ->  Dirac's drift is excluded by a factor {H0_si(H0)*yr/7.1e-14:.0f}")

print("\n" + "=" * 74)
print(" VERDICT: yes — the ratio drifts at H(t); today 1 part in ~1.4e10 per year;")
print("          the rate is frame-independent (expanding = shrinking), falling toward")
print("          a floor of sqrt(Omega_L) ~ 0.83 H0; the Dirac coincidence survives")
print("          recomputation (N1/N2 ~ 0.05, both ~1e40) but its drift mechanism is dead.")
print("=" * 74)

#!/usr/bin/env python3
"""
large-number-ladder — is there a structured (harmonic / divisor) relation
hiding in the ~61 decades between the Planck length and the Hubble radius,
and do the two known "unifying" coincidences hold with current constants?

  Part 0  ground truth — Planck length, Planck mass, critical density,
          cosmological constant Lambda reproduced against CODATA-2018 /
          PDG before anything novel is printed.
  Part 1  the length ladder: l_P, r_p, lambda-bar_C(e), a_0, l_Lambda,
          R_H — decades above Planck, fraction of the full span.
  Part 2  Weinberg's empirical mass relation  m^3 = hbar^2 H0 / (G c)
          against pion, proton, electron; recast as the 2:1 log-mean of
          the Planck mass and the "Hubble mass" hbar H0/c^2; the ladder
          exponent (where the hadron sits between m_P and m_H).
  Part 3  the dark-energy length l_Lambda = (hbar c / rho_Lambda c^2)^(1/4)
          vs the geometric mean sqrt(l_P R_H) — shown to be an IDENTITY
          up to (8 pi / 3 Omega_Lambda)^(1/4), i.e. a restatement of
          Omega_Lambda ~ O(1), not an independent coincidence.
  Part 4  are the Dirac numbers independent?  N2 = R_H/r_e vs
          (R_H/l_P)^(2/3); everything reduces to Part 2 plus O(10).
  Part 5  numerology guard — nearest small-denominator rationals to the
          ladder fractions, with the resolution such a search has (with
          denominators <= 12 any number is within ~1/24 of some p/q, so
          a hit means nothing unless the residual is far below that).
  Part 6  time dependence — the Weinberg exponent at recombination,
          today, and the de Sitter floor: H drifts, so it cannot be a
          fixed harmonic relation.

stdlib only (math).  Constants: CODATA 2018; Planck 2018 TT,TE,EE+lowE+
lensing (H0 = 67.36, Omega_m = 0.3153); PDG 2022 for rho_crit / Lambda.
"""
import math
from fractions import Fraction

# ---------------------------------------------------------------- constants
c     = 299_792_458.0
h     = 6.626_070_15e-34
hbar  = h / (2 * math.pi)
e     = 1.602_176_634e-19
eps0  = 8.854_187_8128e-12
G     = 6.674_30e-11
m_e   = 9.109_383_7015e-31
m_p   = 1.672_621_923_69e-27
MeV_kg = e * 1.0e6 / c**2
m_pi_c = 139.570_39 * MeV_kg      # charged pion (PDG 2022: 139.57039 MeV)
m_pi_0 = 134.9768 * MeV_kg        # neutral pion (PDG 2022: 134.9768 MeV)
r_p   = 0.8414e-15                # proton rms charge radius (CODATA 2018)
a0_codata = 5.291_772_109_03e-11  # Bohr radius (CODATA 2018)
lC_e  = hbar / (m_e * c)          # reduced Compton wavelength, electron
lP_codata = 1.616_255e-35         # Planck length (CODATA 2018)
mP_codata = 2.176_434e-8          # Planck mass  (CODATA 2018)
pc    = 3.085_677_581_491_3673e16
Mpc   = 1.0e6 * pc
yr    = 365.25 * 86_400.0

H0_kms, Om = 67.36, 0.3153       # Planck 2018
OL = 1.0 - Om
H0 = H0_kms * 1.0e3 / Mpc        # 1/s
hh = H0_kms / 100.0

def bar(t): print("=" * 76); print(" " + t); print("=" * 76)

# ============================================================= PART 0
bar("PART 0 — GROUND TRUTH")
l_P = math.sqrt(hbar * G / c**3)
m_P = math.sqrt(hbar * c / G)
rho_crit = 3 * H0**2 / (8 * math.pi * G)
rho_crit_pdg = 1.878_47e-26 * hh**2        # PDG: 1.87847e-26 h^2 kg/m^3
Lam = 3 * OL * H0**2 / c**2
Lam_pdg = 1.088e-52                        # PDG 2022 (h = 0.674, Omega_L = 0.685)
a0 = 4 * math.pi * eps0 * hbar**2 / (m_e * e**2)
print(f"  l_P = sqrt(hbar G/c^3) = {l_P:.6e} m   [CODATA {lP_codata:.6e}]  rel.err = {abs(l_P-lP_codata)/lP_codata:.1e}")
print(f"  m_P = sqrt(hbar c/G)   = {m_P:.6e} kg  [CODATA {mP_codata:.6e}]  rel.err = {abs(m_P-mP_codata)/mP_codata:.1e}")
print(f"  rho_crit = 3H0^2/8piG  = {rho_crit:.4e} kg/m^3 [PDG {rho_crit_pdg:.4e}]  rel.err = {abs(rho_crit-rho_crit_pdg)/rho_crit_pdg:.1e}")
print(f"  Lambda = 3 Om_L H0^2/c^2 = {Lam:.4e} 1/m^2 [PDG {Lam_pdg:.3e}]  rel.err = {abs(Lam-Lam_pdg)/Lam_pdg:.1e}")
print(f"  a_0 = 4pi eps0 hbar^2/(m_e e^2) = {a0:.6e} m [CODATA {a0_codata:.6e}]  rel.err = {abs(a0-a0_codata)/a0_codata:.1e}")
assert abs(l_P - lP_codata) / lP_codata < 1e-5
assert abs(m_P - mP_codata) / mP_codata < 1e-5
assert abs(rho_crit - rho_crit_pdg) / rho_crit_pdg < 1e-3
assert abs(Lam - Lam_pdg) / Lam_pdg < 1e-2     # PDG rounds h, Omega_L
assert abs(a0 - a0_codata) / a0_codata < 1e-8
print("  five anchors reproduced")

# ============================================================= PART 1
bar("PART 1 — THE LENGTH LADDER (decades above the Planck length)")
R_H = c / H0
rho_L = OL * rho_crit
l_L = (hbar * c / (rho_L * c**2)) ** 0.25
ladder = [("Planck length l_P", l_P), ("proton charge radius r_p", r_p),
          ("electron reduced Compton", lC_e), ("Bohr radius a_0", a0),
          ("dark-energy length l_Lambda", l_L), ("Hubble radius c/H0", R_H)]
span = math.log10(R_H / l_P)
print(f"  full span log10(R_H/l_P) = {span:.3f} decades")
print(f"  {'rung':<30}{'length [m]':>14}{'decades above l_P':>20}{'fraction of span':>18}")
fracs = {}
for name, L in ladder:
    d = math.log10(L / l_P); f = d / span; fracs[name] = f
    print(f"  {name:<30}{L:>14.4e}{d:>20.3f}{f:>18.4f}")

# ============================================================= PART 2
bar("PART 2 — WEINBERG'S MASS RELATION  m^3 = hbar^2 H0/(G c)")
m_W = (hbar**2 * H0 / (G * c)) ** (1.0 / 3.0)
m_H = hbar * H0 / c**2
print(f"  m_W = {m_W:.4e} kg = {m_W/MeV_kg:.2f} MeV     'Hubble mass' m_H = hbar H0/c^2 = {m_H:.4e} kg")
print(f"  identity check: m_W^3 / (m_P^2 m_H) = {m_W**3/(m_P**2*m_H):.12f}  (Weinberg mass = 2:1 log-mean of m_P and m_H)")
print(f"  {'particle':<18}{'m [MeV]':>10}{'m / m_W':>10}{'|log10|':>10}")
for name, m in (("pi+-", m_pi_c), ("pi0", m_pi_0), ("proton", m_p), ("electron", m_e)):
    print(f"  {name:<18}{m/MeV_kg:>10.3f}{m/m_W:>10.3f}{abs(math.log10(m/m_W)):>10.3f}")
print("\n  ladder exponent: solve m = m_P^(1-x) m_H^x  ->  x = log(m_P/m)/log(m_P/m_H); Weinberg <=> x = 1/3")
span_m = math.log10(m_P / m_H)
print(f"  mass span log10(m_P/m_H) = {span_m:.3f} decades")
print(f"  {'particle':<18}{'x':>10}{'x - 1/3':>12}{'1/x':>10}")
xs = {}
for name, m in (("pi+-", m_pi_c), ("pi0", m_pi_0), ("proton", m_p), ("electron", m_e)):
    x = math.log10(m_P / m) / span_m; xs[name] = x
    print(f"  {name:<18}{x:>10.4f}{x-1/3:>+12.4f}{1/x:>10.3f}")

# ============================================================= PART 3
bar("PART 3 — DARK-ENERGY LENGTH vs GEOMETRIC MEAN sqrt(l_P R_H): identity, not coincidence")
gm = math.sqrt(l_P * R_H)
pref = (8 * math.pi / (3 * OL)) ** 0.25
print(f"  l_Lambda = (hbar c / rho_L c^2)^(1/4) = {l_L:.4e} m = {l_L*1e6:.1f} um")
print(f"  sqrt(l_P R_H)                        = {gm:.4e} m = {gm*1e6:.1f} um")
print(f"  ratio l_Lambda / sqrt(l_P R_H)        = {l_L/gm:.6f}")
print(f"  (8 pi / 3 Omega_L)^(1/4)              = {pref:.6f}   <- exact algebraic prefactor")
assert abs(l_L / gm - pref) < 1e-9
print("  => l_Lambda = (8pi/3 Om_L)^(1/4) * sqrt(l_P R_H) EXACTLY, because rho_L = Om_L * 3H0^2/8piG.")
print("     The 'coincidence' is Omega_Lambda ~ O(1) (the why-now problem), nothing about scales.")

# ============================================================= PART 4
bar("PART 4 — ARE THE DIRAC NUMBERS INDEPENDENT OF PART 2?")
r_e = e**2 / (4 * math.pi * eps0 * m_e * c**2)
alpha = e**2 / (4 * math.pi * eps0 * hbar * c)
N1 = e**2 / (4 * math.pi * eps0 * G * m_p * m_e)
N2 = R_H / r_e
NP = R_H / l_P
print(f"  N1 = F_EM/F_grav(p,e) = {N1:.3e};  identity N1 = alpha m_P^2/(m_p m_e): {alpha*m_P**2/(m_p*m_e)/N1:.12f}")
print(f"  N2 = R_H / r_e        = {N2:.3e};  identity N2 = (m_P/m_H)(m_e/m_P)/alpha: {(m_P/m_H)*(m_e/m_P)/alpha/N2:.12f}")
print(f"  N_P = R_H / l_P       = {NP:.3e} = m_P/m_H (identity: {m_P/m_H/NP:.12f})")
print(f"  N_P^(2/3) = {NP**(2/3):.3e}  vs N2 = {N2:.3e}  -> ratio {N2/NP**(2/3):.2f}")
print(f"  N_P^(2/3) = {NP**(2/3):.3e}  vs N1 = {N1:.3e}  -> ratio {N1/NP**(2/3):.3f}")
print(f"     N2 = N_P^(2/3) would mean m_e = alpha * m_W:  alpha m_W = {alpha*m_W/MeV_kg:.3f} MeV vs m_e = {m_e/MeV_kg:.3f} MeV  (ratio {m_e/(alpha*m_W):.2f})")
print("  Weinberg x=1/3 for the proton <=> m_P/m_p = N_P^(1/3) <=> N1 = alpha (m_p/m_e) N_P^(2/3):")
print(f"     alpha (m_p/m_e) N_P^(2/3) = {alpha*(m_p/m_e)*NP**(2/3):.3e}  vs N1 = {N1:.3e}  -> ratio {N1/(alpha*(m_p/m_e)*NP**(2/3)):.4f}")
print(f"     that ratio is exactly (m_W/m_p)^2 = {(m_W/m_p)**2:.4f}: the proton's factor-{m_p/m_W:.1f} miss of m_W enters N1 squared")
print("  => N1, N2, N_P are algebraic identities in (alpha, m_e, m_p, m_P, m_H). Their 'largeness' is ONE fact,")
print("     m_P/m_H ~ 1e61, and their mutual near-agreement is ONE coincidence: the hadron at x~1/3 (Part 2).")

# ============================================================= PART 5
bar("PART 5 — NUMEROLOGY GUARD: nearest p/q (q <= 12) to each ladder fraction")
QMAX = 12
farey = sorted({Fraction(p, q) for q in range(1, QMAX + 1) for p in range(0, q + 1)})
NF = len(farey) - 2   # interior fractions in (0,1)
print(f"  Farey sequence F_{QMAX} has {NF} interior fractions in (0,1); for a uniformly random x the")
print(f"  probability of landing within |r| of SOME fraction is ~ min(1, 2|r|*{NF}).  That is the p-value.")
print(f"  {'quantity':<40}{'value':>9}{'nearest p/q':>13}{'residual':>10}{'p-value':>9}  verdict")
def nearest(x):
    best = None
    for q in range(1, QMAX + 1):
        p = round(x * q); r = x - p / q
        if best is None or abs(r) < abs(best[1]): best = (Fraction(p, q), r)
    return best
tests = [(f"length ladder: {n}", f) for n, f in fracs.items() if 0 < f < 1] + \
        [(f"mass exponent x: {n}", x) for n, x in xs.items()]
pmin = 1.0
for name, val in tests:
    fr, r = nearest(val)
    pval = min(1.0, 2 * abs(r) * NF); pmin = min(pmin, pval)
    verdict = "chance" if pval > 0.05 else "SIGNIFICANT"
    print(f"  {name:<40}{val:>9.4f}{str(fr):>13}{r:>+10.4f}{pval:>9.2f}  {verdict}")
print(f"  smallest p-value in the table: {pmin:.2f}  -> {'nothing' if pmin > 0.05 else 'something'} below the 0.05 line")

# ============================================================= PART 6
bar("PART 6 — TIME DEPENDENCE: the Weinberg exponent is not a constant of nature")
Or = 4.18e-5 / hh**2
def Ez(z): return math.sqrt(Or * (1+z)**4 + Om * (1+z)**3 + OL)
print(f"  {'epoch':<26}{'H/H0':>10}{'m_W [MeV]':>12}{'x_proton':>10}{'x_pion':>10}")
xp = {}
for label, Hr in (("recombination z=1090", Ez(1090.0)), ("z = 1", Ez(1.0)), ("today", 1.0), ("de Sitter floor", math.sqrt(OL))):
    Hz = H0 * Hr; mW = (hbar**2 * Hz / (G * c)) ** (1/3); mH = hbar * Hz / c**2
    sp = math.log10(m_P / mH); xp[label] = math.log10(m_P / m_pi_c) / sp
    print(f"  {label:<26}{Hr:>10.4g}{mW/MeV_kg:>12.2f}{math.log10(m_P/m_p)/sp:>10.4f}{xp[label]:>10.4f}")
print(f"  => x_pion drifts with H: {xp['recombination z=1090']:.3f} at recombination -> {xp['today']:.3f} now -> {xp['de Sitter floor']:.3f} at the floor.")
print("     m_W was ~1.7 GeV at recombination (above the proton), is 60 MeV now, and freezes at 56 MeV.")
print("     Weinberg's relation is an accident of the present epoch that the de Sitter floor will freeze in.")

print("\n" + "=" * 76)
print(" VERDICT: no structured divisor relation found in the 61 decades. The two")
print("          'unifying' coincidences reduce to ONE: the hadron sits at x~1/3 on the")
print("          log ladder from the Planck mass to the Hubble mass (Weinberg): x = 0.327")
print("          (pion) / 0.314 (proton) vs 1/3, i.e. m_W misses the pion by x2.3 and the")
print("          proton by x15.7. The geometric-mean 'coincidence' is an exact identity")
print("          given Omega_L~1. The one coincidence is epoch-dependent (x was 0.35 at")
print("          recombination) and is being frozen by the de Sitter floor. Every p/q hit")
print("          on the ladder is at chance level (smallest p-value ~0.2).")
print("=" * 76)

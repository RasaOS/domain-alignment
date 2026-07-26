#!/usr/bin/env python3
"""
refresh-rate-ladder — every refresh rate is a Compton clock; the Planck
frequency is the ceiling.

Question: pin the "h, c, G as a harmonic refresh rate" thread into one
object. Claims tested:
  (1) every internal refresh rate is a Compton clock  omega_C = m c^2 / hbar
      (h, c fixed converters; MASS is the dial);
  (2) the Planck frequency is exactly the Compton clock of the Planck mass,
      1/t_P = m_P c^2 / hbar  (G sets the ceiling by picking m_P);
  (3) the ceiling is the black-hole edge: at m_P the reduced Compton
      wavelength equals the Planck length and the Schwarzschild radius is
      2 l_P (quantum "size" = gravitational "size" to a factor of 2).

Ground truth: electron Compton wavelength vs CODATA-2018; Planck
length/time vs published; the identity (2) to machine precision.

Stdlib only. CODATA-2018 constants.
"""

import math

# ---- CODATA-2018 constants (SI) ----
c    = 299_792_458.0          # m/s        (exact)
h    = 6.626_070_15e-34       # J*s        (exact)
hbar = h / (2.0 * math.pi)
eV   = 1.602_176_634e-19      # J          (exact)
MeV  = 1.0e6 * eV
GeV  = 1.0e9 * eV
G    = 6.674_30e-11           # m^3 kg^-1 s^-2 (CODATA; least precise input)

# ---- Planck units from (hbar, c, G) ----
l_P = math.sqrt(hbar * G / c**3)
t_P = math.sqrt(hbar * G / c**5)
m_P = math.sqrt(hbar * c / G)
E_P = m_P * c**2                       # Planck energy

# ---- the ladder: rest energies (MeV); PDG/CODATA central values ----
particles = [
    ("electron", 0.510_998_950_00),
    ("muon",     105.658_3755),
    ("proton",   938.272_088_16),
    ("tau",      1776.86),
    ("W boson",  80_377.0),
    ("Higgs",    125_250.0),
    ("top quark", 172_570.0),
    ("Planck mass", E_P / MeV),         # m_P c^2 in MeV
]


def omega_C(mc2_J):
    return mc2_J / hbar                 # Compton angular frequency, rad/s


print("=" * 74)
print(" GROUND TRUTH")
print("=" * 74)
# (1) electron Compton wavelength vs CODATA
lam_e = h / ((0.510_998_950_00 * MeV) / c**2 * c)     # = h/(m_e c)
lam_codata = 2.426_310_238_67e-12
rel1 = abs(lam_e - lam_codata) / lam_codata
print(f"  (1) electron lambda_C = {lam_e:.6e} m vs CODATA {lam_codata:.6e} m"
      f"  (rel {rel1:.1e})")
# (2) Planck length/time vs published
rel_lP = abs(l_P - 1.616_255e-35) / 1.616_255e-35
rel_tP = abs(t_P - 5.391_247e-44) / 5.391_247e-44
print(f"  (2) l_P = {l_P:.6e} m (rel {rel_lP:.1e}); t_P = {t_P:.6e} s (rel {rel_tP:.1e})")
# (3) the identity 1/t_P == m_P c^2 / hbar
lhs, rhs = 1.0 / t_P, E_P / hbar
rel3 = abs(lhs - rhs) / rhs
print(f"  (3) 1/t_P = {lhs:.6e} s^-1  ==  m_P c^2/hbar = {rhs:.6e} s^-1"
      f"  (rel {rel3:.1e})")
gate = rel1 < 1e-6 and rel_lP < 1e-4 and rel_tP < 1e-4 and rel3 < 1e-12
print(f"\n  ground-truth gate: {'PASS' if gate else 'FAIL'}")
assert gate, "ground-truth gate FAILED"

print()
print("=" * 74)
print(" THE LADDER — omega_C = m c^2 / hbar   (h, c converters; mass = dial)")
print("=" * 74)
print(f"  {'particle':>11s} {'m c^2':>13s} {'omega_C [rad/s]':>16s}"
      f" {'f_C [Hz]':>13s} {'m / m_P':>11s} {'rungs below':>12s}")
for name, mc2_MeV in particles:
    mc2 = mc2_MeV * MeV
    w = omega_C(mc2)
    f = mc2 / h
    ratio = mc2 / E_P                    # = m/m_P
    rungs = math.log10(1.0 / ratio) if ratio < 1 else 0.0
    mc2_disp = (f"{mc2_MeV/1e3:.4g} GeV" if mc2_MeV >= 1e3 and name != "Planck mass"
                else (f"{mc2_MeV:.4g} MeV" if name != "Planck mass"
                      else f"{E_P/GeV:.3e} GeV"))
    print(f"  {name:>11s} {mc2_disp:>13s} {w:16.4e} {f:13.4e} {ratio:11.3e}"
          f" {rungs:11.1f}x")

print()
print("=" * 74)
print(" THE CEILING — the Planck rate IS the Compton clock of m_P")
print("=" * 74)
print(f"  Planck refresh rate 1/t_P = omega_C(m_P) = {1.0/t_P:.4e} rad/s (exact).")
print(f"  m_P  = {m_P:.4e} kg   E_P = {E_P/GeV:.4e} GeV")
# the black-hole edge: reduced Compton wavelength vs Schwarzschild radius at m_P
xbar_mP = hbar / (m_P * c)              # reduced Compton wavelength at m_P
r_s_mP = 2.0 * G * m_P / c**2           # Schwarzschild radius at m_P
print(f"  at m_P: reduced lambda_C = hbar/(m_P c) = {xbar_mP:.4e} m = l_P "
      f"({abs(xbar_mP-l_P)/l_P:.1e} rel)")
print(f"          Schwarzschild r_s = 2 G m_P/c^2 = {r_s_mP:.4e} m = 2 l_P "
      f"({abs(r_s_mP-2*l_P)/(2*l_P):.1e} rel)")
m_cross = m_P / math.sqrt(2.0)
print(f"  exact crossover lambda_C = r_s at m = m_P/sqrt2 = {m_cross:.4e} kg")
print(f"  => the Planck rate is the FASTEST a localized quantum clock can")
print(f"     tick before its Compton size meets its Schwarzschild size")
print(f"     (the black-hole edge). It is the ceiling of the ladder.")

print()
print("=" * 74)
print(" INTERPRETATION (honest)")
print("=" * 74)
print("  One object, one dial: every internal refresh rate is a Compton clock")
print("  omega_C = m c^2/hbar. h and c are the fixed converters (energy<->rate,")
print("  mass<->energy); the MASS is the dial; and G sets the CEILING by")
print("  singling out m_P, whose Compton clock is the Planck frequency 1/t_P.")
print("  h,c alone cannot make a rate (need a 3rd scale); h,c+mass -> per-")
print("  particle rate; h,c+G -> the universal ceiling.")
print()
print("  NOT a new law: this is E=hf and E=mc^2 (de Broglie) plus the Planck-")
print("  unit definitions, assembled. The substrate framing (refresh rate,")
print("  harmonic ladder n*f_C, the ceiling) is the lens; the physics is")
print("  standard. 'Harmonic' overtones would be integer multiples n*f_C.")

print()
print("done.")

"""crystal-graviton-mass: shear-modulus bound on a crystal substrate from
graviton-mass bounds, via m_g^2 = 2 mu / M_Pl^2  <=>  lambda_G = c^2/sqrt(16 pi G mu).

Pre-registered in README.md (gates M0-M3). Bounds are cited source values.
Run from this folder: python3.11 crystal_graviton_mass.py
"""
import numpy as np
import sympy as sp
from scipy import constants as C

c, hbar, h, G, eV = C.c, C.hbar, C.h, C.G, C.e
ly = C.light_year


def report(tag, ok, msg):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} {msg}")
    return ok


# ---------------------------------------------------------------- M0
print("== M0: Planck stiffness ==")
K_P = c**7 / (hbar * G**2)
rho_P = c**5 / (hbar * G**2)
print(f"   rho_P = c^5/(hbar G^2) = {rho_P:.4e} kg/m^3")
print(f"   K_P = rho_P c^2 = c^7/(hbar G^2) = {K_P:.4e} Pa")
report("M0", f"{K_P:.2e}" == "4.63e+113", "K_P matches 4.63e113 Pa (substrate-vacuum-and-lorentz) to 3 s.f.")

# ---------------------------------------------------------------- M1
print("\n== M1: wavelength convention of the sources ==")
# (label, m_g [eV/c^2], quoted lambda_g [km] or None, C.L., regime)
BOUNDS = [
    ("GWTC-3 v3 (2112.06861v3) propagation", 2.42e-23, None, "90%", "a"),
    ("GWTC-3 v1 (superseded, not used)", 1.27e-23, None, "90%", "-"),
    ("Bernus 2019 PRL 123,161103 Yukawa", 6.76e-23, 1.83e13, "90%", "a,b"),
    ("Bernus 2020 PRD 102,021501 Yukawa", 3.62e-23, 3.43e13, "99.7%", "a,b"),
    ("Bernus 2020 PRD 102,021501 Yukawa", 3.16e-23, 3.93e13, "90%", "a,b"),
    ("Mariani 2023 PRD 108,024047 Yukawa", 1.01e-24, 122.48e13, "99.7%", "a,b"),
]
m1_ok = True
for lab, m, lam_km, cl, reg in BOUNDS:
    if lam_km is None:
        continue
    E = m * eV  # m_g c^2 in J
    lam_h = h * c / E / 1e3
    lam_hbar = hbar * c / E / 1e3
    rh, rb = lam_h / lam_km - 1, lam_hbar / lam_km - 1
    print(f"   {lab} ({cl}): quoted {lam_km:.4e} km | h c/(m c^2) = {lam_h:.4e} km (rel {rh:+.2e}) | hbar form {lam_hbar:.4e} km (rel {rb:+.2e})")
    m1_ok &= abs(rh) < 1e-2 and abs(rb) > 1e-2
report("M1", m1_ok, "sources use lambda_g = h/(m_g c); the hbar form does not match")

# ---------------------------------------------------------------- M2
print("\n== M2: unit algebra (sympy) ==")
cs, hb, Gs, mu, mg = sp.symbols("c hbar G mu m_g", positive=True)
MPl2 = hb * cs**5 / (8 * sp.pi * Gs)          # reduced Planck energy^2 [J^2]
mg2c4 = 2 * mu * (hb * cs)**3 / MPl2           # (m_g c^2)^2 [J^2], mu in J/m^3
lam_bar = hb * cs / sp.sqrt(mg2c4)             # hbar/(m_g c)
res1 = sp.simplify(lam_bar - cs**2 / sp.sqrt(16 * sp.pi * Gs * mu))
print(f"   hbar/(m_g c) - c^2/sqrt(16 pi G mu) = {res1}")
report("M2a", res1 == 0, "m_g^2 = 2 mu/M_Pl^2  <=>  lambda_G = c^2/sqrt(16 pi G mu)")
rho, p, cT2, M2 = sp.symbols("rho p c_T2 M2", positive=True)
epsH2 = (rho + p) / (2 * M2)                   # Friedmann: eps H^2 = (rho+p)/(2 M_Pl^2)
mh2 = 4 * epsH2 * cT2
res2 = sp.simplify(mh2.subs(cT2, mu / (rho + p)) - 2 * mu / M2)
print(f"   4 eps H^2 c_T^2 |_(c_T^2 = mu/(rho+p)) - 2 mu/M_Pl^2 = {res2}   [c_T^2 = mu/(rho+p) is an ASSUMPTION]")
report("M2b", res2 == 0, "solid-inflation tensor mass = 2 mu/M_Pl^2 under the stated assumption")

# ---------------------------------------------------------------- helpers
def lam_G(mu_pa):
    return c**2 / np.sqrt(16 * np.pi * G * mu_pa)


def mu_max(m_eV):
    lb = hbar * c / (m_eV * eV)                # reduced Compton length [m]
    return c**4 / (16 * np.pi * G * lb**2), lb


# ---------------------------------------------------------------- M3
print("\n== M3: Zaanen 'steel ~ a lightyear' (order check) ==")
mu_steel = 7.93e10
L = lam_G(mu_steel)
print(f"   lambda_G(mu = 7.93e10 Pa) = {L:.4e} m = {L/ly:.3f} ly")
report("M3", 0.1 < L / ly < 10, "within a factor 10 of 1 ly")

# ---------------------------------------------------------------- results
print("\n== Results: mu_max = c^4/(16 pi G lambda_bar^2), lambda_bar = hbar/(m_g c) ==")
print(f"   {'source':42s} {'C.L.':6s} {'reg':4s} {'m_g [eV]':>10s} {'lambda_bar [m]':>14s} {'mu_max [Pa]':>12s} {'K_P/mu_max':>11s} {'log10':>7s}")
for lab, m, _, cl, reg in BOUNDS:
    mm, lb = mu_max(m)
    print(f"   {lab:42s} {cl:6s} {reg:4s} {m:10.3e} {lb:14.4e} {mm:12.4e} {K_P/mm:11.4e} {np.log10(K_P/mm):7.2f}")

print("\n== What mu = K_P would imply ==")
L_P = lam_G(K_P)
m_P_eV = hbar * c / L_P / eV
l_Planck = np.sqrt(hbar * G / c**3)
print(f"   lambda_G(K_P) = {L_P:.4e} m  (Planck length {l_Planck:.4e} m, ratio {L_P/l_Planck:.4f})")
print(f"   m_g c^2 (K_P) = {m_P_eV:.4e} eV  (reduced Planck energy {np.sqrt(hbar*c**5/(8*np.pi*G))/eV:.4e} eV)")
print(f"   lambda_G(K_P) analytic = l_P/sqrt(16 pi) = {l_Planck/np.sqrt(16*np.pi):.4e} m")

print("\n== Refutation test (pre-registered): survives iff K_P <= mu_max ==")
for reg, labs in (("a", ["GWTC-3 v3 (2112.06861v3) propagation", "Mariani 2023 PRD 108,024047 Yukawa"]),
                  ("b", ["Mariani 2023 PRD 108,024047 Yukawa", "Bernus 2020 PRD 102,021501 Yukawa"])):
    for lab in labs:
        m = next(b[1] for b in BOUNDS if b[0] == lab)
        mm, _ = mu_max(m)
        print(f"   regime ({reg}) {lab}: K_P {'<=' if K_P <= mm else '>'} mu_max -> {'SURVIVES' if K_P <= mm else 'REFUTED'}")

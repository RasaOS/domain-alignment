"""DM-5: what dark-particle mass gives Omega_c/Omega_b under equal particle asymmetry?

Stage 1 (ground truth): Planck 2018 ratio with propagated error, rho_crit/h^2 vs known value.
Stage 2: m_dark = ratio * m_p for n_dark = n_b.
Stage 3: gap to the ultralight wave mass of DM-8, and the number densities each implies.
Model assumption (interpretive, not canon): the dark sector carries the same particle
number density as baryons; baryon mass per particle is taken as m_p.
"""
import numpy as np
from scipy import constants as C

# Planck 2018 VI (arXiv:1807.06209), TT,TE,EE+lowE+lensing, 68% (value, sigma)
OBH2 = (0.02237, 0.00015)
OCH2 = (0.1200, 0.0012)
MP_EV = C.physical_constants["proton mass energy equivalent in MeV"][0] * 1e6  # eV
MPC = 1e6 * C.parsec
RHO_CRIT_H2_KNOWN = 1.87834e-26  # kg/m^3, PDG value of rho_crit/h^2

print("=== Stage 1: ground truth ===")
H100 = 1e5 / MPC  # 100 km/s/Mpc in 1/s
rho_crit_h2 = 3 * H100**2 / (8 * np.pi * C.G)
print(f"rho_crit/h^2 computed = {rho_crit_h2:.5e} kg/m^3 ; known (PDG) = {RHO_CRIT_H2_KNOWN:.5e}")
print(f"relative difference   = {abs(rho_crit_h2 / RHO_CRIT_H2_KNOWN - 1):.2e}")
assert abs(rho_crit_h2 / RHO_CRIT_H2_KNOWN - 1) < 1e-3

r = OCH2[0] / OBH2[0]
sr_lin = r * np.hypot(OCH2[1] / OCH2[0], OBH2[1] / OBH2[0])
rng = np.random.default_rng(0)
N = 1_000_000
rs = rng.normal(*OCH2, N) / rng.normal(*OBH2, N)
print(f"Omega_c/Omega_b = Och2/Obh2 = {r:.4f} +- {sr_lin:.4f} (linear propagation)")
print(f"Monte Carlo (N={N}, seed 0): mean {rs.mean():.4f}, std {rs.std():.4f}")
r_alt = 0.120 / 0.0224
print(f"cross-check with Planck summary values 0.120/0.0224 = {r_alt:.4f}")
assert abs(r - 5.36) < 0.01 and abs(r_alt - 5.36) < 0.01
print("ground truth: ratio reproduces 5.36 -> PASS")

print("\n=== Stage 2: asymmetric mass, n_dark = n_b ===")
m_dark = r * MP_EV
sm = sr_lin * MP_EV
print(f"m_p = {MP_EV:.6e} eV")
print(f"m_dark = ratio*m_p = {m_dark:.6e} eV = {m_dark/1e9:.4f} +- {sm/1e9:.4f} GeV")
print(f"(m_dark/m_p = {m_dark/MP_EV:.4f})")

print("\n=== Stage 3: gap to the DM-8 wave mass ===")
rho_b = OBH2[0] * rho_crit_h2  # kg/m^3 at h-independent combination
rho_c = OCH2[0] * rho_crit_h2
mp_kg = C.m_p
n_b = rho_b / mp_kg
print(f"rho_b = {rho_b:.4e} kg/m^3, rho_c = {rho_c:.4e} kg/m^3 (cosmic mean today)")
print(f"n_b = rho_b/m_p = {n_b:.4f} /m^3")
n_dark_asym = rho_c / (m_dark * C.e / C.c**2)
print(f"asymmetric: n_dark = rho_c/m_dark = {n_dark_asym:.4f} /m^3 ; n_dark/n_b = {n_dark_asym/n_b:.4f}")
for label, m_w in [("DM-8 smear mass 1e-22 eV", 1e-22), ("Lyman-alpha bound 2e-21 eV", 2e-21)]:
    m_w_kg = m_w * C.e / C.c**2
    n_w = rho_c / m_w_kg
    gap = np.log10(m_dark / m_w)
    print(f"-- {label}")
    print(f"   gap log10(m_dark/m_wave) = {gap:.3f} orders")
    print(f"   n_wave = rho_c/m = {n_w:.4e} /m^3 ; n_wave/n_b = {n_w/n_b:.4e} (log10 {np.log10(n_w/n_b):.3f})")
    # equal asymmetry would need rho_dark/rho_b = m_wave/m_p
    print(f"   equal-asymmetry ratio would be m/m_p = {m_w/MP_EV:.4e}, vs observed {r:.4f}: off by {np.log10(r/(m_w/MP_EV)):.3f} orders")
    # occupation per de Broglie volume at v = 200 km/s, local rho_dm = 0.4 GeV/cm^3 (stated assumption)
    v = 2e5
    lam = C.h / (m_w_kg * v)
    n_loc = 0.4e9 * 1e6 * C.e / (m_w_kg * C.c**2)
    print(f"   de Broglie wavelength at v=200 km/s: {lam/(1e3*C.parsec):.4f} kpc ; occupation n*lam^3 (local 0.4 GeV/cm^3) = {n_loc*lam**3:.4e}")

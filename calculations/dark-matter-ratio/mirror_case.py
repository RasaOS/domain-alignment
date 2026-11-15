"""DM-5 revision: the mirror case. For a dark sector with m_dark = m_p (exact mirror copy),
rho_dark/rho_b = (n_dark/n_b) * (m_dark/m_p). Report the ratio at equal asymmetry and the
n_dark/n_b needed to reach the observed ratio (Planck 2018 inputs recalled, not fetched)."""
import numpy as np

OBH2 = (0.02237, 0.00015)
OCH2 = (0.1200, 0.0012)
rng = np.random.default_rng(0)
r = OCH2[0] / OBH2[0]
sr = r * np.hypot(OCH2[1] / OCH2[0], OBH2[1] / OBH2[0])
print("inputs (recalled, uncorrelated errors assumed): Och2 = 0.1200+-0.0012, Obh2 = 0.02237+-0.00015")
print(f"observed rho_c/rho_b = {r:.4f} +- {sr:.4f} (statistical only, uncorrelated)")
mass_ratio = 1.0  # m_dark/m_p, exact mirror copy
print(f"mirror, m_dark/m_p = {mass_ratio}, equal asymmetry n_dark/n_b = 1: predicted ratio = {1*mass_ratio:.4f}; observed/predicted = {r/(1*mass_ratio):.4f}")
print(f"n_dark/n_b needed at m_dark = m_p: {r/mass_ratio:.4f} +- {sr/mass_ratio:.4f}")
for nr in (1.0, 2.0, 5.0):
    print(f"  n_dark/n_b = {nr}: m_dark/m_p needed = {r/nr:.4f}")
# correlation sensitivity: ratio error for correlation rho between Och2 and Obh2 errors
for rho in (-0.5, 0.0, 0.5):
    var = (sr/r)**2 - 2*rho*(OCH2[1]/OCH2[0])*(OBH2[1]/OBH2[0]) 
    # relative variance of a ratio: (sc/c)^2 + (sb/b)^2 - 2 rho (sc/c)(sb/b); first term above already has both squares
    print(f"  error correlation rho={rho:+.1f}: sigma(ratio) = {r*np.sqrt(var):.4f}")

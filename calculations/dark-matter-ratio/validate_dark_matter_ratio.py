"""Validator for DM-5: independent route to m_dark and the wave-mass gap.

Differs from dark_matter_ratio.py: no scipy constants, no Monte Carlo, no G/H0 derivation.
Uses PDG natural-unit critical density rho_crit = 1.05367e-5 h^2 GeV/cm^3 and PDG
m_p = 0.938272 GeV, forms number densities in cm^-3, and gets m_dark as rho_c/n_b
(not as ratio*m_p). Error by quadrature on the two Planck sigmas, and by a
deterministic 4-corner (+-1 sigma) scan. Also repeats with the Planck 2018 +BAO column.
"""
import math, itertools

RHO_CRIT_H2 = 1.05367e-5   # GeV/cm^3 per h^2 (PDG)
MP = 0.938272              # GeV
sets = {
    "TT,TE,EE+lowE+lensing": ((0.02237, 0.00015), (0.1200, 0.0012)),
    "TT,TE,EE+lowE+lensing+BAO": ((0.02242, 0.00014), (0.11933, 0.00091)),
}
for name, ((b, sb), (c, sc)) in sets.items():
    print(f"=== {name} ===")
    rho_b, rho_c = b * RHO_CRIT_H2, c * RHO_CRIT_H2
    n_b = rho_b / MP                       # /cm^3, baryons counted as protons
    m_dark = rho_c / n_b                   # equal number density -> mass from densities
    ratio = c / b
    # analytic quadrature error
    s_quad = ratio * math.hypot(sc / c, sb / b)
    # deterministic corner scan
    corners = [(c + i * sc) / (b + j * sb) for i, j in itertools.product((-1, 1), repeat=2)]
    s_corner = (max(corners) - min(corners)) / 2
    print(f"rho_b = {rho_b:.5e} GeV/cm^3, rho_c = {rho_c:.5e} GeV/cm^3")
    print(f"n_b = {n_b*1e6:.4f} /m^3")
    print(f"ratio = {ratio:.4f} +- {s_quad:.4f} (quadrature); corner half-range {s_corner:.4f}")
    print(f"m_dark = rho_c/n_b = {m_dark:.5f} GeV +- {MP*s_quad:.5f}")
    for lab, mw_eV in (("1e-22 eV", 1e-22), ("2e-21 eV", 2e-21)):
        mw = mw_eV * 1e-9
        gap = math.log10(m_dark / mw)
        n_w = rho_c / mw
        print(f"  {lab}: gap = {gap:.3f} orders; n_wave/n_b = {n_w/n_b:.4e}; log10 = {math.log10(n_w/n_b):.3f}")

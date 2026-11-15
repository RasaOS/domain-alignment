---
topic: dark-matter-ratio
title: "Does equal particle asymmetry give Omega_c/Omega_b = 5.36, and is that mass compatible with the ultralight wave mass of DM-8?"
question: "Under n_dark = n_baryon, what dark-particle mass gives Omega_c/Omega_b = 5.36 (Planck 2018), and how far is it from the ~1e-22 eV smear mass of DM-8 (Lyman-alpha m > 2e-21 eV)?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-a, item #5, request R1)
authors: [CKR (direction), calc-a (implementation)]
status: complete
version-context: "v0.27.1 → none (no canon change)"
scripts: [dark_matter_ratio.py, validate_dark_matter_ratio.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Planck 2018 VI (arXiv:1807.06209) TT,TE,EE+lowE+lensing: Och2=0.1200+-0.0012, Obh2=0.02237+-0.00015 -> ratio 5.36", "rho_crit/h^2 = 1.87834e-26 kg/m^3 (PDG), reproduced from G and H=100 km/s/Mpc"]
verdict: "Equal asymmetry gives m_dark = 5.364 m_p = 5.03 +- 0.06 GeV, but the DM-8 wave mass (1e-22 eV) lies 31.7 orders of magnitude below it (30.4 for the Lyman-alpha bound), so the two mechanisms cannot both fix the 5.36 ratio."
canon: ["none changed; relates to content/framework/parity-violation.md (hidden alignments) only by the name 'mirror'"]
register: exploratory
---

# Dark/ordinary ratio under equal asymmetry vs the wave mass

## Question

DM-5 asks for the dark/ordinary density ratio (~5.4) from a stated mechanism. Mechanism tested: equal particle number density, n_dark = n_baryon, so the ratio is m_dark/m_p. Is that mass compatible with the ultralight wave mass of DM-8? ("mirror" in this repo means parity; this topic is about a dark/ordinary ratio, hence the slug.)
Refutation: if m_dark = 5.36 m_p were within a few orders of the wave mass, the two would be compatible; a gap of tens of orders refutes joint compatibility.

## Method

The script uses Planck 2018 (TT,TE,EE+lowE+lensing) Och2 and Obh2, forms the ratio with linear and Monte Carlo (1e6 draws, seed 0) error propagation, then sets m_dark = ratio × m_p. It converts Omega h² to mass density with rho_crit/h² computed from G and 100 km/s/Mpc, and compares number densities for the asymmetric mass and for wave masses 1e-22 and 2e-21 eV. **Model assumption (interpretive, not canon):** the dark sector carries the same particle number density as baryons, and the baryon mass per particle is m_p (the baryon mass fraction in helium and binding energy are ignored). No sector projector or ring Z_N is used, so no D360 selection enters.

## Ground truth & validation

- rho_crit/h² computed 1.87834e-26 kg/m³ vs PDG 1.87834e-26, relative difference 8.6e-7. PASS.
- Ratio 0.1200/0.02237 = 5.3643, and 0.120/0.0224 = 5.3571 from the Planck summary values; both reproduce 5.36. PASS.

## Key results

| Quantity | Value |
|---|---|
| Omega_c/Omega_b | 5.3643 ± 0.0646 (MC std 0.0646) |
| m_dark (n_dark = n_b) | 5.0332 ± 0.0606 GeV |
| n_b = n_dark (cosmic mean) | 0.2512 /m³ |
| gap to 1e-22 eV | 31.702 orders |
| gap to 2e-21 eV | 30.401 orders |
| n_wave at 1e-22 eV | 1.2644e31 /m³ (5.03e31 × n_b) |
| n_wave at 2e-21 eV | 6.322e29 /m³ (2.52e30 × n_b) |
| equal-asymmetry ratio at 1e-22 eV | m/m_p = 1.07e-31, off from 5.364 by 31.7 orders |
| de Broglie λ at 200 km/s, 1e-22 eV | 0.602 kpc |

## Interpretation

Shown: equal asymmetry fixes the ratio at m_dark/m_p, which needs a ~5 GeV particle; the error is 1.2% from Planck. An ultralight wave of 1e-22 eV has ~5e31 times more quanta than baryons, so number-asymmetry cannot set its density; the ratio would have to come from something other than particle counting.

Not shown: this does not test whether DM-8's wave mass is right, nor whether a 5 GeV particle exists. The 5.36 is the observed input, not derived. Occupation numbers in the script's last line (2.6e94 at 1e-22 eV) use an assumed local density 0.4 GeV/cm³ and v = 200 km/s that are not Planck inputs; read them as indicative only. Register is exploratory: the model is not canon and no model prediction is being validated.

## Canon disposition

None. No content/ edit. If the dark-sector model is adopted, the lead should note that DM-5 (asymmetric, ~5 GeV) and DM-8 (wave, ~1e-22 eV) are not jointly satisfied by one mass.

## Independent reproduction

Validator, 2026-11-15. `validate_dark_matter_ratio.py` (stdlib only) takes a different route: PDG natural-unit rho_crit = 1.05367e-5 h² GeV/cm³ and m_p = 0.938272 GeV instead of G and H0; m_dark = rho_c/n_b from the densities rather than ratio × m_p; quadrature and a deterministic ±1σ corner scan instead of Monte Carlo. Run: `run-2026-11-15-validate.txt`. Result: ratio 5.3643 ± 0.0646, m_dark 5.0332 ± 0.0606 GeV, n_b 0.2512 /m³, gap 31.702 orders (1e-22 eV) and 30.401 (2e-21 eV), all identical to the calculator's to the printed digits (tolerance 1e-3 relative, set by the 6-digit PDG constants; observed agreement is better). A second Planck 2018 column (+BAO) gives 5.32 and 4.994 GeV, gaps 31.698 / 30.397: the ratio shifts ~0.8% (about 0.7σ), the 31.7-orders gap does not move. The input values themselves are from memory of Planck 2018 Table 2 in both scripts, not fetched here. Not shown: the model assumption (n_dark = n_b, m_p per baryon) is untested by this check.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/dark-matter-ratio/dark_matter_ratio.py
```

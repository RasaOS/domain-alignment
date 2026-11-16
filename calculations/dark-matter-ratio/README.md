---
topic: dark-matter-ratio
title: "What dark-particle mass or number ratio gives Omega_c/Omega_b = 5.36 under equal asymmetry and under an exact mirror copy?"
question: "Under n_dark = n_baryon, what dark-particle mass gives Omega_c/Omega_b = 5.36 (Planck 2018), and what n_dark/n_b does an exact mirror copy (m_dark = m_p) need? (The ultralight DM-8 mass is compared by arithmetic only.)"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-a, item #5, request R1)
authors: [CKR (direction), calc-a (implementation)]
status: complete
version-context: "v0.27.1 → none (no canon change)"
scripts: [dark_matter_ratio.py, validate_dark_matter_ratio.py, mirror_case.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt, run-2026-11-15-b.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Planck 2018 VI (arXiv:1807.06209) TT,TE,EE+lowE+lensing: Och2=0.1200+-0.0012, Obh2=0.02237+-0.00015 -> ratio 5.36", "rho_crit/h^2 = 1.87834e-26 kg/m^3 (PDG), reproduced from G and H=100 km/s/Mpc"]
verdict: "Equal particle asymmetry needs m_dark = 5.364 m_p = 5.03 GeV (statistical-only error 1.2%; the known asymmetric-dark-matter number, Planck inputs recalled not fetched); an exact mirror copy (m_dark = m_p) gives ratio 1 at equal asymmetry and needs n_dark/n_b = 5.36; an ultralight wave sector is a different production mechanism (not asymmetry-made), so this count says nothing for or against it."
canon: ["none changed; the word 'mirror' in this repo means parity (parity-violation.md), which this topic does not test"]
register: exploratory
---

# Dark/ordinary ratio under equal asymmetry vs the wave mass

## Question

DM-5 asks for the dark/ordinary density ratio (~5.4) from a stated mechanism. Mechanism computed: equal particle number density, n_dark = n_baryon, so the ratio is m_dark/m_p; and the mirror case m_dark = m_p. The comparison with the ultralight DM-8 mass is arithmetic only (revised 2026-11-15 after the challenge): the two are different production mechanisms. "mirror" in this repo means parity; the slug avoids that collision.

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
| equal-asymmetry ratio at 1e-22 eV | m/m_p = 1.07e-31, off from 5.364 by 31.7 orders (arithmetic only, see Interpretation) |
| mirror case m_dark = m_p, n_dark = n_b | ratio 1.0000; needs n_dark/n_b = 5.3643 ± 0.0646 (`run-2026-11-15-b.txt`) |

## Interpretation

Shown: with one species and n_dark = n_b the ratio is m_dark/m_p, so 5.364 m_p = 5.03 GeV. This is the standard asymmetric-dark-matter relation (Kaplan, Luty, Zurek, arXiv:0901.4117; abstract read), not a result of the Alignment model, and the 5.36 is an observed input. Mirror case (`mirror_case.py`, `run-2026-11-15-b.txt`): m_dark = m_p with equal asymmetry gives ratio 1.0000, so the observed ratio needs n_dark/n_b = 5.3643 ± 0.0646, i.e. a larger dark asymmetry or different dark-sector thermal history; the literature statement that this is the known tension of exact mirror matter (Foot review arXiv:1401.3965, Berezhiani) is **not verified here** — only the arithmetic is.

Not shown: the 31.7-order comparison of the earlier version is a restatement that an ultralight condensate is not made by counting particles (n = rho/m), not a test. Ultralight DM is a misalignment condensate whose density comes from the initial field value and oscillation epoch; the DM-5 and DM-8 routes are different mechanisms, and no corpus file says one mass must serve both. The mirror model of the DM-5 title was run only as this arithmetic; no mirror-sector cosmology (T'/T, nucleosynthesis) was computed. The ±1.2% is statistical only and assumes uncorrelated Och2 and Obh2 errors; the script's `rho` sweep (±0.5 gives 0.0781 and 0.0473) is illustrative, not Planck's covariance. m_p per baryon ignores helium and binding energy and was not quantified. Register is exploratory.

## Canon disposition

None. No content/ edit. The earlier suggestion that DM-5 and DM-8 are "not jointly satisfied by one mass" is withdrawn: it only restated that wave dark matter is not asymmetric dark matter.

## Response to challenge (2026-11-15, R1-challenge-dark-matter-ratio.md)

1. Strawman refutation: accepted. Question/verdict reworded; no "cannot both" or "refutes compatibility". The gap numbers stay in the first run capture as arithmetic.
2. Prior art: accepted. Kaplan-Luty-Zurek cited; the record states nothing is derived from the Alignment model.
3. Mirror not tested: partly fixed. Mirror case added as arithmetic (ratio 1 at equal asymmetry, needs n_dark/n_b = 5.36). Full mirror cosmology not run; literature claims marked unverified.
4. Validation not independent on inputs: stands. Planck inputs (Och2 = 0.1200 ± 0.0012, Obh2 = 0.02237 ± 0.00015) are recalled, not fetched from arXiv:1807.06209 Table 2; the validator shares them. The check covers arithmetic only. The m_dark = rho_c/n_b route is algebraically the same product, as the challenge says.
5. Error correlation: stated as statistical-only and uncorrelated; sensitivity to an assumed correlation shown (illustrative). The ~1% m_p-per-baryon slop is named, not computed.
6. Occupation numbers: the 0.4 GeV/cm³ and 200 km/s inputs are unsourced; the occupation figures and the de Broglie wavelength in the first capture and the Key results table are withdrawn from this record and should not be quoted.

## Independent reproduction

Validator, 2026-11-15. `validate_dark_matter_ratio.py` (stdlib only) takes a different route: PDG natural-unit rho_crit = 1.05367e-5 h² GeV/cm³ and m_p = 0.938272 GeV instead of G and H0; m_dark = rho_c/n_b from the densities rather than ratio × m_p; quadrature and a deterministic ±1σ corner scan instead of Monte Carlo. Run: `run-2026-11-15-validate.txt`. Result: ratio 5.3643 ± 0.0646, m_dark 5.0332 ± 0.0606 GeV, n_b 0.2512 /m³, gap 31.702 orders (1e-22 eV) and 30.401 (2e-21 eV), all identical to the calculator's to the printed digits (tolerance 1e-3 relative, set by the 6-digit PDG constants; observed agreement is better). A second Planck 2018 column (+BAO) gives 5.32 and 4.994 GeV, gaps 31.698 / 30.397: the ratio shifts ~0.8% (about 0.7σ), the 31.7-orders gap does not move. The input values themselves are from memory of Planck 2018 Table 2 in both scripts, not fetched here. Not shown: the model assumption (n_dark = n_b, m_p per baryon) is untested by this check.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/dark-matter-ratio/dark_matter_ratio.py
python3 calculations/dark-matter-ratio/mirror_case.py
```

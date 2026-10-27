---
topic: crystal-stiffness-split
title: "Does a cosmological shear modulus, or a bulk-stiff / shear-soft split, get a crystal substrate past the graviton-mass wall, and with what mode content?"
question: "If the crystal's shear modulus is mu = rho_c c^2 (rho_c the cosmological critical density), or if the substrate is Planck-stiff in bulk (K = K_P) but soft in shear (mu <= mu_max), does it pass the graviton-mass bounds, and what are its modes, speeds and helicities?"
date: 2026-10-27
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-4, item #13)
authors: [CKR (direction), Claude calculator-4 (implementation)]
status: ongoing (pre-registered; run pending)
version-context: "v0.27.1 -> none (lab provenance; no canon change)"
scripts: [crystal_stiffness_split.py]
runs: []
requires: [python3.11, numpy, scipy, sympy, mpmath]
ground-truth: [crystal-graviton-mass GWTC-3 v3 mu_max = 3.6213e10 Pa (reproduced), closed form m_g c^2 = sqrt(6) hbar H for mu = rho_c c^2 (sympy), Christoffel eigenvalues of isotropic elasticity = (K + 4mu/3)/rho and mu/rho (closed form, 200-digit mpmath)]
verdict: "(pending run)"
canon: [calculations/crystal-graviton-mass (follow-up: adversary objection 3), calculations/crystal-substrate-modes (route A1), calculations/tensor-substrate-modes (route A3), calculations/substrate-vacuum-and-lorentz (K_P = rho_P c^2); no content/ file touched]
register: rigorous for the validations and the arithmetic of each stated assumption; exploratory for what the assumptions mean (the moduli and inertia are inputs, not canon)
---

# Crystal stiffness split: cosmological shear, and bulk-stiff / shear-soft

## Question

`crystal-graviton-mass` (#9) refuted a Planck-size **shear** modulus: the
graviton mass m_g² = 2μ/M_Pl² it implies is ~10¹⁰² too large. Two escapes
were raised and are tested here, as one question (does any of these moduli
assignments pass the wall, and with what modes):

- **(a) Adversary objection 3** (`files/R1-adversary.md`): set the shear speed
  to c with a cosmological inertia, μ = ρ_c c², ρ_c = 3H₀²/(8πG).
- **(b) The bulk/shear split:** canon's "stiffness" read as the **bulk**
  modulus, K = K_P = c⁷/(ħG²) ≈ 4.63×10¹¹³ Pa, with the shear modulus
  μ ≤ μ_max from the graviton-mass bounds. What mode content and speeds
  follow, and is it consistent with route A1 (`crystal-substrate-modes`:
  helicities {0, ±1} only) and route A3 (`tensor-substrate-modes`)?
- **(c)** housekeeping: sympy and mpmath added to
  `calculations/requirements.txt` (adversary objection 8, validator note).

## Equations used (symbol form, then read aloud)

1. m_g² = 2μ / M_Pl²  — "m sub g (the graviton mass) squared equals two times
   μ (mu, the shear modulus) divided by M sub Pl (the reduced Planck mass)
   squared." In SI: (m_g c²)² = 2μ(ħc)³/M_Pl², M_Pl² = ħc⁵/(8πG) in J².
   Source: Dubovsky / solid inflation / Zaanen–Balm–Beekman, as logged in
   `crystal-graviton-mass` (an input, taken as given).
2. ρ_c = 3H₀² / (8πG)  — "ρ sub c (rho c, the critical density) equals three
   times H nought (the Hubble constant) squared, divided by eight π (pi)
   times G (Newton's constant)."
3. Ground truth for (a), derived symbolically in the script:
   m_g c² = √6 ħ H₀  — "m sub g times c (the speed of light) squared equals
   the square root of six times ħ (h-bar, the reduced Planck constant) times
   H nought."
4. Isotropic elasticity (Christoffel): c_L² = (K + 4μ/3)/ρ, c_T² = μ/ρ —
   "c sub L (the longitudinal speed) squared equals K (the bulk modulus) plus
   four-thirds μ, all over ρ (rho, the inertial density); c sub T (the
   transverse speed) squared equals μ over ρ."
5. Poisson ratio ν = (3K − 2μ) / (2(3K + μ)) — "ν (nu, Poisson's ratio) equals
   three K minus two μ, over two times the quantity three K plus μ."
6. Stability (from A1): c_L/c_T > 2/√3 — "c sub L over c sub T is greater than
   two over the square root of three" (holds iff K > 0 given μ > 0).

## Method (pre-registered)

One script, `crystal_stiffness_split.py`, python3.11 + numpy/scipy/sympy/mpmath.

- **S0 validation.**
  - S0a: reproduce `crystal-graviton-mass`'s GWTC-3 v3 μ_max = 3.6213×10¹⁰ Pa
    (4 s.f.) from m_g = 2.42×10⁻²³ eV with λ̄ = ħ/(m_g c).
  - S0b: sympy: substitute μ = ρ_c c², ρ_c = 3H²/(8πG) into eq. 1; the residual
    against (√6 ħH)² must be exactly 0; the numeric pipeline must match the
    closed form to rel < 1e-12.
  - S0c: 200-digit mpmath Christoffel matrix Γ_ik = (K + μ/3) k_i k_k + μ k² δ_ik
    ("Γ sub i k equals K plus μ over three, times k sub i k sub k, plus μ k
    squared δ sub i k") at a random direction: eigenvalues must equal ρ c_L² k²
    and ρ c_T² k² (double) to rel < 1e-150; eigenvectors: longitudinal has
    |k̂·e| = 1 (helicity 0), the two transverse have |k̂·e| = 0 (helicity ±1),
    tested for steel-like moduli and for K/μ ~ 10¹⁰⁶.
  - S0d (control, expected to fail): numpy float64 eigh on the K/μ ~ 10¹⁰⁶ matrix
    loses the transverse eigenvalue (shows why mpmath is needed).
- **S1 (a)** H₀ = 67.4 km/s/Mpc (Planck 2018 VI) and 73.04 (Riess et al. 2022
  ApJL 934 L7). Report ρ_c, μ_c = ρ_c c², m_g, m_g c²/(ħH₀), λ̄ vs c/H₀,
  μ_c vs μ_max for each bound in `crystal-graviton-mass`, and (indicative only)
  m_g²/H_Λ² against the Higuchi bound 2 with H_Λ = H₀√Ω_Λ, Ω_Λ = 0.6847
  (Planck 2018), noting Higuchi is an exact-de Sitter statement.
- **S2 (b)** K = K_P. Inertia **ρ = ρ_P = c⁵/(ħG²)** (pre-registered choice:
  it is the inertia for which K_P = ρ_P c², the identification in
  `substrate-vacuum-and-lorentz`, so c_L → c as μ → 0). μ ∈ {μ_max (GWTC-3 v3),
  μ_max (Bernus 2020 99.7%), μ_max (Mariani 2023), μ_c (S1, H₀ = 67.4)}.
  Report c_L/c, c_L/c − 1, c_T/c, c_T [m/s], c_L/c_T vs 2/√3, ν and ½ − ν,
  mode count and helicities from the S0c solver. Secondary row: same moduli
  with inertia ρ_c, to show the inertia choice controls c_L.

## Refutations (written before the run)

- (a) **refuted** if m_g(μ_c) exceeds any of the three bounds (GWTC-3 v3,
  Bernus 2020 99.7%, Mariani 2023) for either H₀.
- (b) **inconsistent with A1** if the split produces a mode count ≠ 3, any
  helicity outside {0, ±1}, or c_L/c_T ≤ 2/√3. **Fails the wall** if the
  graviton mass depends on K: not testable here — eq. 1 sources m_g from μ
  only (Dubovsky m₂ = TT mass); what K does to the scalar sector of a
  crystal coupled to GR is not computed and is stated as not shown.
- Any S0 gate failing (other than the S0d control) voids the run.

## Ground truth & validation

(pending run)

## Key results

(pending run)

## Interpretation

(pending run)

## Canon disposition

None. No `content/` file touched. Whether canon's "stiffness" is a bulk or a
shear modulus, and what inertia the substrate carries, are questions for Chazz.

## Reproduce

```
pip install -r calculations/requirements.txt
cd calculations/crystal-stiffness-split && /opt/homebrew/bin/python3.11 crystal_stiffness_split.py
```
(Any python3.11 with sympy + mpmath; on this machine the first python3.11 on
PATH lacks sympy.)

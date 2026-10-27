---
topic: crystal-stiffness-split
title: "Does a cosmological shear modulus, or a bulk-stiff / shear-soft split, get a crystal substrate past the graviton-mass wall, and with what mode content?"
question: "If the crystal's shear modulus is mu = rho_c c^2 (rho_c the cosmological critical density), or if the substrate is Planck-stiff in bulk (K = K_P) but soft in shear (mu <= mu_max), does it pass the graviton-mass bounds, and what are its modes, speeds and helicities?"
date: 2026-10-27
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-4, item #13)
authors: [CKR (direction), Claude calculator-4 (implementation)]
status: complete (incl. strong-coupling addendum, item #17)
version-context: "v0.27.1 -> none (lab provenance; no canon change)"
scripts: [crystal_stiffness_split.py, strong_coupling_cutoff.py]
runs: [run-2026-10-27.txt, run-2026-10-27-cutoff.txt]
requires: [python3.11, numpy, scipy, sympy, mpmath]
ground-truth: [crystal-graviton-mass GWTC-3 v3 mu_max = 3.6213e10 Pa (reproduced), closed form m_g c^2 = sqrt(6) hbar H for mu = rho_c c^2 (sympy), Christoffel eigenvalues of isotropic elasticity = (K + 4mu/3)/rho and mu/rho (closed form, 400-digit mpmath)]
verdict: "(a) mu = rho_c c^2 passes the graviton-mass bounds (fix-forward #17: assumes rho + p = rho_c, i.e. w = 0; strong-coupling addendum: the solid-class breakdown length hbar c/Lambda_2 = 67 um (reduced M_Pl) / 30 um (unreduced) sits at the Eot-Wash 52 um range, so 'passes' is not established at sub-mm; fifth-force not checked): m_g c^2 = sqrt(6) hbar H0 = 3.52e-33 eV (H0 = 67.4), 10^8.5-10^10 below the bounds. (b) K = K_P with mu <= mu_max is an incompressible near-fluid: 3 modes, helicity 0 at c_L = c(1 + 5e-104) and helicity +-1 at c_T <= 4.2e-52 c (rho = rho_P); same mode content as A1, no helicity 2; whether K feeds the graviton mass is not computed."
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

## Method (pre-registered; precision amended, see validation)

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

S0 passed (run-2026-10-27.txt):

| gate | test | result |
|---|---|---|
| S0a | reproduce `crystal-graviton-mass` GWTC-3 v3 μ_max | 3.6213e+10 Pa, matches 5 s.f. |
| S0b-i | sympy residual (m_g c²)² − 6ħ²H² with μ = ρ_c c² | 0 |
| S0b-ii | numeric m_g vs closed form √6 ħH₀ | rel 0.00e+00 |
| S0c-i | Christoffel eigen vs closed form, steel-like moduli | rel 2.1e-401; \|k̂·e\| = 0, 0, 1 |
| S0c-ii | same at K = K_P, μ = 6.31e7 Pa, ρ = ρ_P | c_T² rel 5.2e-296, c_L² rel 1.2e-400 |
| S0d (control) | float64 eigh at K/μ ~ 10¹⁰⁶ | transverse lost (−4.7e96, 5.5e97 vs exact 6.31e7), as expected |

**Deviation from the pre-registration, recorded:** the first execution at
200 digits (uncaptured; the script raises SystemExit if any gate fails) failed
S0c-ii with c_T² rel err 1.71e-95. 200 digits minus the 10¹⁰⁶ dynamic range
leaves ~94. Precision raised to 400 digits, tolerance (1e-150) unchanged.
A second uncaptured execution showed c_L/c − 1 = 5.7e-17 for every μ: float64
roundoff of ρ_P c² against K_P. The S2 inertia is now ρ_P = K_P/c² computed in
mpmath. The capture shows c_L/c − 1 = (2/3)μ/K_P to all printed digits.

## Key results

**(a) μ = ρ_c c²** (eq. 3: m_g c² = √6 ħH₀)

| H₀ [km/s/Mpc] | ρ_c [kg/m³] | μ_c [Pa] | m_g [eV] | λ̄/(c/H₀) | m_g/bound: GWTC-3 v3 · Bernus 2020 · Mariani 2023 |
|---|---|---|---|---|---|
| 67.4 (Planck 2018) | 8.5329e-27 | 7.6689e-10 | 3.5217e-33 | 0.408248 | 1.46e-10 · 9.73e-11 · 3.49e-9 |
| 73.04 (SH0ES 2022) | 1.0021e-26 | 9.0061e-10 | 3.8164e-33 | 0.408248 | 1.58e-10 · 1.05e-10 · 3.78e-9 |

Read: λ̄ (lambda-bar, the reduced graviton Compton length) over c/H₀ (the
Hubble radius) equals 0.408248 = 1/√6. m_g²c⁴/(ħH_Λ)² = 8.7630, where
H_Λ = H₀√Ω_Λ (H sub Lambda, the de Sitter rate; Ω_Λ, omega Lambda, the dark-energy
fraction = 0.6847). The Higuchi bound is 2. This is indicative only: Higuchi
is an exact-de Sitter statement.

**(b) K = K_P = 4.6329e113 Pa, inertia ρ_P = K_P/c² = 5.1548e96 kg/m³**

| μ | μ [Pa] | c_L/c − 1 | c_T/c | c_T [m/s] | ½ − ν |
|---|---|---|---|---|---|
| μ_max GWTC-3 v3 | 3.6213e10 | 5.21e-104 | 2.80e-52 | 8.38e-44 | 3.91e-104 |
| μ_max Bernus 2020 | 8.1031e10 | 1.17e-103 | 4.18e-52 | 1.25e-43 | 8.75e-104 |
| μ_max Mariani 2023 | 6.3078e7 | 9.08e-107 | 1.17e-53 | 3.50e-45 | 6.81e-107 |
| μ_c (H₀ = 67.4) | 7.6689e-10 | 1.10e-123 | 4.07e-62 | 1.22e-53 | 8.28e-124 |

Every row: 3 modes, helicities {±1, ±1, 0} (the two transverse degenerate),
c_L/c_T ≫ 2/√3. Secondary inertia ρ_c: c_L/c = 2.46e61 (superluminal) for
every μ, and c_T = c exactly at μ = μ_c.

## Interpretation

**Fix-forward 2026-10-27 (item #17, files/R1-adversary.md obj 11–13).**
- (obj 11) "(a) passes every bound" covers the **graviton-mass bounds only**.
  A Hubble-mass graviton has a low strong-coupling scale; that is computed in
  the addendum below, not in this run.
- (obj 12) Eq. 1 matches solid inflation only under c_T² = μ/(ρ+p) ("c sub T
  squared equals μ over ρ plus p"), unsourced (crystal-graviton-mass M2b).
  With c_T = c that gives μ = (ρ+p)c², not ρc². So (a) as run assumes
  ρ + p = ρ_c, i.e. w = p/ρ = 0 ("w, the equation-of-state ratio, equals p
  over ρ, equals zero"): cold matter, not a vacuum. For a vacuum-like
  substrate, w = −1 gives ρ + p = 0 and so μ = 0 for any finite c_T. Whether
  the substrate's energy is vacuum-like is a question for Chazz. Precedent
  for a cosmological solid with μ ~ ρc²: Bucher & Spergel, "Is the dark
  matter a solid?", PRD 60, 043505 (1999), astro-ph/9812022 (frustrated
  string networks w = −1/3, domain walls w = −2/3).
- (obj 13) (b) "bulk-stiff, shear-soft" is, for gravity, **a fluid**: every
  allowed μ gives c_T ≤ 1.3e-43 m/s and ½ − ν < 1e-103, so shear waves do not
  move on any observable scale. The wall forces the crystal to be a fluid
  (Volovik-type vacuum); R1-audit.md:6 records Chazz's picture as a solid
  with shear rigidity, not a superfluid. (b) is reported to Chazz as that
  question, not as a crystal that passes. c_L = c is an input by
  construction (ρ = ρ_P chosen so K_P = ρ_P c²), not an output.

Original 2026-10-27 interpretation follows, read with the above.

**What the numbers show.**
- (a) Adversary objection 3 holds as arithmetic. A shear modulus equal to
  the cosmological critical energy density gives a graviton mass of exactly
  √6 times ħH₀/c² (√6, root six, ≈ 2.449). That is ~10⁻³³ eV, 8.5 to 10 orders
  below every bound used in `crystal-graviton-mass`. The graviton-mass wall
  does not close this reading. The Compton length is the Hubble radius over √6.
- (b) A bulk-Planck, shear-soft isotropic crystal is, for every allowed μ, an
  incompressible near-fluid: ν (Poisson's ratio) differs from ½ by
  < 10⁻¹⁰³. Its modes are unchanged from A1: one helicity-0 longitudinal wave at
  c_L = c(1 + (2/3)μ/K_P) and two helicity-±1 shear waves at
  c_T = c√(μ/K_P) ≤ 4.2×10⁻⁵² c, i.e. ≤ 1.3×10⁻⁴³ m/s. Read: c sub L equals c
  times one plus two-thirds μ over K sub P; c sub T equals c times the square
  root of μ over K sub P. No helicity-2 mode at any μ, as A1 requires for any
  vector-displacement medium. The split does not reopen A1, and it does not
  touch A3 (A3 needs a tensor order parameter, not a displacement field).
- The shear-soft limit sits beside `river-model-schwarzschild`. A steady river
  flow needs a fluid, and the theorist's note says a solid cannot carry one.
  As μ → 0 the crystal becomes that fluid, with the longitudinal wave at c
  playing the acoustic metric's c_s = c. This is a consistency observation,
  not a derivation.
- The inertia is load-bearing. With ρ = ρ_c instead of ρ_P, the bulk wave is
  10⁶¹ times faster than light.

**What the numbers do not show.**
- Whether K affects the graviton. Eq. 1 sources m_g from μ alone (Dubovsky's
  m₂ is the TT mass). How K maps onto the other mass terms of Dubovsky's eq. 2
  (m₀, m₁, m₃, m₄) is not sourced and was not computed here. A Planck-size K could give Planck-size masses or strong
  coupling in gravity's scalar sector. That is open, for literature/theory.
- Whether the helicity-0 wave at c is allowed. A scalar disturbance at c in
  the substrate faces the GW scalar-polarisation and fifth-force constraints;
  they were not tested here.
- Whether μ = ρ_c c² or K = K_P is what canon means. Canon has no elastic
  constants. Both are readings, not theory. Which modulus "stiffness" names,
  and what the substrate's inertia is, are questions for Chazz.
- Cosserat extension: the (μ + κ/2) acoustic shear and the 2κ/(ρj) optical gap
  were not run under the split.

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

## Addendum: strong-coupling scale of the Hubble-mass graviton (item #17, calculator-2)

PRE-REGISTERED 2026-10-27, before the run (adversary obj 11). Question: for the (a) graviton mass
m_g c² = 3.5217e-33 eV (H₀ = 67.4) and 3.8164e-33 eV (H₀ = 73.04) — values read from this topic's
run-2026-10-27.txt lines 28 and 34 — what are the strong-coupling length scales ħc/Λ of the
effective theory, and how do they compare with the shortest tested gravity range and with the
Earth–Moon distance?

Cutoffs (sourced):
- Λ₂ = (m M_Pl)^½ — "Λ two (lambda two) equals the square root of m times M sub Pl": Dubovsky
  hep-th/0409124 eq. 3, the cutoff of the Lorentz-violating (m₀ = 0) massive gravity, which is the
  solid's class (m₂ = TT mass). Dubovsky quotes Λ₂ ~ (0.1 mm)⁻¹ for m of order the Hubble scale.
- Λ₃ = (m² M_Pl)^⅓ — "Λ three equals the cube root of m squared M sub Pl": Fierz–Pauli with
  non-linear completion (Arkani-Hamed–Georgi–Schwartz hep-th/0210184, Ann. Phys. 305, 96 (2003);
  Dubovsky eq. 1 quotes Λ₃ ~ (1000 km)⁻¹ for Hubble-scale m).
- Λ₅ = (m⁴ M_Pl)^⅕ — "Λ five equals the fifth root of m to the fourth M sub Pl": generic
  Fierz–Pauli (AGS 2003). Reported for comparison only.
M_Pl is taken as the reduced Planck energy (ħc⁵/8πG)^½; the unreduced value is also printed, since
the sources write "∼".

Comparison lengths (sourced): Eöt-Wash, Lee et al. PRL 124, 101101 (2020), arXiv 2002.11761 —
1/r² tested at separations down to 52 μm; gravitational-strength Yukawa excluded for ranges
≥ 38.6 μm (95%). Lunar laser ranging scale: Moon orbit semimajor axis 3.844e8 m (384,400 km, NASA Moon Fact Sheet).

Gates:
- **C0 (validation).** With m c² = ħH₀ (H₀ = 67.4 km/s/Mpc, Planck 2018 as used in this topic's run),
  ħc/Λ₂ is within a factor 3 of Dubovsky's 0.1 mm and ħc/Λ₃ within a factor 3 of his 1000 km (both
  M_Pl conventions printed; pass if either is within factor 3, since the source writes "∼").
  Refuted if neither is.
- **C1 (the numbers).** ħc/Λ₂, ħc/Λ₃, ħc/Λ₅ for both m_g values and both M_Pl conventions.
- **C2 (comparison, reported not pre-judged).** Is ħc/Λ₂ longer than 52 μm (the tested range
  reaches inside the EFT's breakdown length) and is ħc/Λ₃ longer than the Earth–Moon distance?

What a result would mean (stated before the run): a breakdown length longer than a tested range
means the effective theory behind eq. 1 does not predict gravity at that range, so "passes" cannot
be claimed there. It does not by itself mean the theory is excluded (a UV completion or Vainshtein-
type screening might rescue it; not computed).

**Result (run-2026-10-27-cutoff.txt, 2/2 gates; `/opt/homebrew/bin/python3.11
strong_coupling_cutoff.py`).**
- C0 PASS: with m c² = ħH₀ = 1.4377e-33 eV, ħc/Λ₂ = 1.05e-4 m (reduced M_Pl) / 4.71e-5 m
  (unreduced) against Dubovsky's ~0.1 mm; ħc/Λ₃ = 1.15e6 m / 6.73e5 m against his ~1000 km.
- C1, m_g c² = 3.5217e-33 eV (H₀ = 67.4); reduced M_Pl / unreduced M_Pl:

| Cutoff | Λ [eV] | ħc/Λ [m] | ÷ 52 μm | ÷ R_Moon |
|---|---|---|---|---|
| Λ₂ = (m M_Pl)^½ (solid class) | 2.93e-3 / 6.56e-3 | 6.74e-5 / 3.01e-5 | 1.30 / 0.579 | 1.75e-13 / 7.83e-14 |
| Λ₃ = (m² M_Pl)^⅓ | 3.11e-13 / 5.33e-13 | 6.34e5 / 3.70e5 | 1.22e10 / 7.12e9 | 1.65e-3 / 9.63e-4 |
| Λ₅ = (m⁴ M_Pl)^⅕ (generic FP) | 3.27e-21 / 4.52e-21 | 6.03e13 / 4.37e13 | 1.16e18 / 8.40e17 | 1.57e5 / 1.14e5 |

  (H₀ = 73.04, m_g c² = 3.8164e-33 eV: ħc/Λ₂ = 6.47e-5 / 2.89e-5 m; full table in the capture.)
  Read aloud: "ħ c over Λ, the length at which the effective theory stops being predictive".
- C2: ħc/Λ₂ is longer than 52 μm with reduced M_Pl (ratio 1.30) and shorter with unreduced
  (0.579) — the comparison is convention-limited, i.e. the solid-class breakdown length lands on the
  Eöt-Wash range itself. ħc/Λ₃ (6.34e5 m) is shorter than the Moon's orbit; ħc/Λ₅ (6.03e13 m) is
  longer than it.

**Reading.** For the solid class (Dubovsky's Λ₂, the one that applies to a crystal with m₂ = TT
mass), the effective theory behind eq. 1 stops being predictive at tens of micrometres, the same
scale the torsion-balance tests probe. So (a) "passes the graviton-mass bounds" stands, but whether
it survives sub-millimetre gravity tests is not decided by this calculation: the breakdown length
and the tested range coincide within the M_Pl-convention spread. If the theory were in the generic
Fierz–Pauli class instead, Λ₅'s breakdown length would exceed the solar system and the effective
theory would not cover lunar laser ranging at all. Neither statement is an exclusion: a UV
completion or Vainshtein-type screening could change the picture (not computed).

What this does not show: which cutoff the substrate actually has (that needs its full mass matrix,
Dubovsky eq. 2 m₀…m₄, not mapped), any fifth-force amplitude, or anything at H₀ other than the two
quoted values.


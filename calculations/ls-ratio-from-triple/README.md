---
topic: ls-ratio-from-triple
title: "Does a pre-registered number fixed by the canon triple equal the Littlest Seesaw CSD(3) ratio m_b/m_a fitted to NuFIT 6.0, beyond chance? (R2, item #30)"
question: "Fitting LS CSD(3) to NuFIT 6.0 NO (θ₂₃ removed), is r = m_b/m_a inside its 1σ profile interval equal to any member of a finite, pre-registered set of triple-fixed numbers (κ-powers, D_F eigenvalue ratios, democratic/det-H constants), more often than same-size random sets on the same log range; and if so, does LS with r fixed fit NuFIT 6.0 and the Σm bounds?"
date: 2026-10-25
logged: 2026-10-25
session: crew/flavor-fit-emergence-of-b5a3 (calculator-9, item #30, R2)
authors: [CKR (direction), calculator-9 (implemented)]
status: ongoing (pre-registration committed before the run)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [ls_ratio.py]
runs: []
requires: [python3, numpy, scipy]
ground-truth: [pending run]
verdict: "pending run"
canon: [content/framework/spectral-triple.md §1 internal sector ((D_F)_ij = κ^{|n_i − n_j|}, n_i ∈ {1, 2, 5}, κ ≈ 0.24) and §5 (Tr(H²), det H = ⅓Tr(H³)); drew from calculations/theta23-littlest-seesaw (model, χ², NuFIT 6.0 data), flavor-triple-candidates (D_F, points), flavor-sector-modifications (survivors, cosmology_bounds.csv); no content/ change]
register: "exploratory (the use of κ and D_F as an LS ratio is a MODIFICATION, not canon; κ itself is canon). The LS gate reproductions are rigorous (closed forms + published benchmark)."
---

# LS CSD(3) ratio m_b/m_a against triple-fixed numbers

**Labels.** κ (kappa, the canon flavor coupling) and D_F (the canon finite Dirac operator) are canon. Using any of
their numbers as the Littlest Seesaw ratio is a **modification, not canon**. The LS model itself is external
(King arXiv:1512.07531; closed forms of arXiv:2307.13895, gated in `theta23-littlest-seesaw/`).

## Pre-registration (written and committed before the run)

**Disclosure.** The free-r value is not blind: `theta23-littlest-seesaw/README.md` already prints r ≈ 0.0988 (n = 3,
NO IC19, gate) and the paper prints 0.100 ± 0.008 (3σ). I read that record before writing this. The candidate set
below is fixed by a mechanical rule from the canon objects, not chosen by value, and the null measures how often a
set of the same size and range hits by chance.

**The model.** m_ν = m_a (0,1,1)(0,1,1)ᵀ + m_b e^{iη} v vᵀ, v = (1, 3, 1) (normal) or (1, 1, 3) (flipped).
Read aloud: m-nu (the light-neutrino mass matrix) equals m-a (the atmospheric mass) times the outer product of
(0, 1, 1) with itself, plus m-b (the solar mass) times e to the i eta (eta, the one phase) times the outer product of
v with itself. The ratio is **r = m_b/m_a**: r equals m-b over m-a.

**Step 1, the fit.** n = 3, both orientations, both η branches (η⁺: sin η > 0; η⁻: sin η < 0), on NO IC19 and NO
IC24. χ² exactly as the #59 rerun (`ls_scored2.py`, loaded by AST, not copied): θ₁₂, θ₁₃, Δm₂₁², Δm₃₁² split-normal
from the NuFIT 1σ edges, δ piecewise through the 1σ and 3σ edges; θ₂₃ not in the χ²; 3 parameters (m_a, m_b, η),
5 observables, 2 nominal dof. **Profile:** Δχ²(r) = min over (m_a, η in the branch) of χ² at fixed r, minus the
branch minimum. **1σ interval** = {r : Δχ²(r) ≤ 1}. **Primary fit** = normal η⁺ (the published LS branch, which
contains the benchmark η = 2π/3), scored separately on IC19 and IC24. The other three (orientation, branch) fits are
reported as secondary.

**Step 2, the candidate set C** (fixed here; κ_def = √(m_μ/m_τ) at M_Z from
`flavor-emergence-baseline/data/running_masses_hz2020.csv`, the definition used by `flavor-sector-modifications`):

- **C-κ (8):** κ_def^k for k = 1, …, 8. These are the sums of at most two distance exponents from {0, 1, 3, 4}
  (|1−2| = 1, |2−5| = 3, |1−5| = 4 on the points {1, 2, 5}), i.e. the entries of D_F and products of two entries;
  κ², κ⁶, κ⁸ are also the Tr(H²) weights.
- **C-D_F (3):** the ratios λ_i/λ_j, i < j, of the eigenvalues of D_F(κ_def), sorted by absolute value.
- **C-dem (5):** constants of the democratic direction H* = (J − 𝟙)/√6 and the Higgs invariants: 1/√6 (the
  off-diagonal entry), 2/√6 (the large eigenvalue), 1/2 (|eigenvalue ratio| of H*, and the Cayley–Hamilton
  Tr(H⁴) = ½Tr(H²)²), 1/3 (det H = ⅓Tr(H³)), det H* = 2/6^{3/2}.
- Each x is folded to min(x, 1/x) and duplicates (relative 1e-9) removed. |C| is printed by the run.
- **Sensitivity, not counted:** the same set at the canon κ = 0.24.

**Step 3, hits and the null.** A hit = a member of C inside the 1σ interval. **Null:** 200000 sets of |C| numbers,
log-uniform on [log₁₀ min C, 0]; P_null = fraction of sets with at least one member inside the same 1σ interval,
per fit. Seed 20261025.

**Step 4, for each hit.** LS with r fixed at the candidate: free m_a, η (2 parameters). (a) the same 5-observable χ²,
3 dof; (b) the 6-observable χ² with θ₂₃ added (split-normal from its 1σ edges), 4 dof. Report χ², the exact χ² tail
p, θ₂₃, δ, m₂, m₃, and Σm = m₂ + m₃ (m₁ = 0) against `flavor-sector-modifications/data/cosmology_bounds.csv`
(DESI DR2 ΛCDM 0.0642 eV, DESI DR2 w₀w_aCDM 0.163 eV, Planck 2018 0.12 eV, all 95%).

**Refutation.** "The triple supplies the LS ratio" is refuted for a fit if it has no hit, or if P_null ≥ 0.05 for
that fit (a hit is what a random set of this size gets), or if every hit's refit (a) has p < 0.05. A surviving hit is
a numerical coincidence to report, not a derivation: no mechanism connects κ to m_b/m_a.

**Step 5, survivors in LS form** (capture of `files/R2-survey.md` §2.1). m_D = D_F + r H*, D_F at κ = 0.24;
N(y) = m_D (𝟙 − y P₅) m_Dᵀ = c₁c₁ᵀ + c₂c₂ᵀ + (1 − y) c₅c₅ᵀ. Points from `flavor-sector-modifications`: T1 (r, y) =
(2.721747463, sinh 1.940896701), rows e, μ, τ on |5⟩, |1⟩, |2⟩; E2 (r, y) = (−0.1282618571, 0.33566854), rows
|5⟩, |2⟩, |1⟩. Print m_D, the weighted columns in (e, μ, τ) order, N, eig N; for E2 also m_ν = N^{1/2}; |U| of N's
eigenvectors and each column's distance from the TM1 magnitudes (2, 1, 1)/√6 (descriptive).

## Ground truth (gates, before any novel number)

- G1: analytic LS observables = numerical diagonalisation (re-run of the gated functions).
- G2: King 1512.07531 Table 1 benchmark: n = 3, η = 2π/3, m_a = 26.57 meV, m_b = 2.684 meV → θ₁₂ 34.3°, θ₁₃ 8.67°,
  θ₂₃ 45.8°, m₂ 8.59 meV, m₃ 49.8 meV, |δ| = 86.7° up to the sign convention (tolerance: the printed digits).
- G3: the #59 capture's n = 3 normal η⁺ χ² (3.63 IC19, 3.18 IC24) reproduced to 0.01.
- G4: survivor eig N = the captured (−0.532696, 0.10041, 0.13529) (T1) and (0.643754, 0.66716, 1.430302) (E2),
  `flavor-sector-modifications/run-2026-10-24-validate-survivor-2.txt`.
- G5: the profile at the free minimum is 0 and the profiled χ² is ≥ the minimum everywhere.

## Method

Pending run.

## Key results

Pending run.

## Interpretation

Pending run.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/ls-ratio-from-triple/ls_ratio.py
```

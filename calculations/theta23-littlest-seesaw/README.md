---
topic: theta23-littlest-seesaw
title: "Does the Littlest Seesaw / CSD(n) structure, fitted without θ₂₃, predict θ₂₃ inside the NuFIT windows, and does it beat random vectors? (R2-D12)"
question: "GATE (item #40 B): do the closed forms of arXiv:2307.13895 (Littlest Seesaw section) match a numerical diagonalisation of m^ν = m_a (0,1,1)(0,1,1)ᵀ + m_b e^{iη} v vᵀ, v = (1, n, n−2) normal or (1, n−2, n) flipped; and do the published fits (n = 3, 1+√6, 2.5: r, η, θ₁₂, θ₂₃, δ) reproduce from θ₁₃ and m₂²/m₃² at the NuFIT 6.0 normal-ordering centres? QUESTION (pre-registered below, not run): refit each CSD(n) variant with θ₂₃ removed from the χ², and score the predicted θ₂₃ per variant."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #40 B / R2-D12)
authors: [CKR (direction), calculator-5 (implemented)]
status: ongoing (gate complete; D12 scored question pending the NuFIT inputs)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [ls_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [arXiv:2307.13895 Sec. "Littlest Seesaw" (source read from the arXiv TeX): the mass matrix (eq:neutrino-mass), x, y, z, A, B, t, the angle formulas (eq:angles), m₂², m₃² from T and D, the TM1 cosine sum rule, J = ∓24 m_a³m_b³(n−1) sin η/(m₃²m₂²Δm₃₂²), and Tables littlestn3, littlestn1s6, littlest2p5 (printed r, η, θ₁₂, θ₂₃, δ at 3σ); numerical diagonalisation of the same matrix]
verdict: "Gate passed: closed forms match diagonalisation (≤ 4.4e-13 rad, masses 3.4e-13 relative, J 2.5e-15); the published normal-ordering fits for n = 3, 1+√6, 2.5 reproduce inside their printed bands from θ₁₃ and m₂²/m₃² at NuFIT 6.0 NO IC19 and IC24 centres. D12 scored question pending."
canon: [files/R2-plan.md 'D12' and 'Plan-check answers' item 11; drew from calculations/theta23-harmonic-label (NUFIT table), theta23-sum-rules (TM1 sum rule); no content/ change]
register: rigorous for the gate (closed forms, exact diagonalisation); the pre-registered question is the manager's operationalization, not canon
---

# D12 Littlest Seesaw / CSD(n): gate and pre-registration

## Question

The Littlest Seesaw predicts θ₂₃ as a TM1 rule fixed by two numbers (r = m_b/m_a, η), so θ₂₃ is not an
input. The plan-check (item 11) says a published best fit that includes θ₂₃ in its χ² would make the
θ₂₃ score circular. This record gates the model against its source and pre-registers the
θ₂₃-removed refit.

## Method

`ls_gate.py` (numpy/scipy; NUFIT table loaded by AST from `theta23-harmonic-label/t3_question.py`).
The matrix is built from the two input vectors, H = m m† is diagonalised, and angles come from |U| and
the Jarlskog J of the eigenvector matrix (rephasing invariant). The analytic path follows the paper
exactly: x, y, z, A, B, t, then θ₁₃, θ₁₂, θ₂₃, m₂², m₃², cos δ, J.
- PART 1: 3000 random (n ∈ [1.5, 4.5], m_b/m_a ∈ [0.03, 0.25], η), normal and flipped.
- PART 2: for each n and each NuFIT 6.0 NO variant (IC19, IC24), solve (r, η) from sin θ₁₃ and m₂²/m₃² =
  Δm₂₁²/Δm₃₁² (m₁ = 0), by root finding from 280 starts; then compare r, θ₁₂, θ₂₃, δ with the printed
  centres and 3σ bands.
- PART 3: normal ↔ flipped.
- PART 4: the parameter count.

## Ground truth & validation

All PASS in `run-2026-10-23.txt`, exit 0.

## Key results

| Check | Result |
|---|---|
| m₁ = 0 (TM1 vector annihilated), ~5950 configurations | 1.5e-14 |
| sin θ₁₃, tan θ₁₂, tan θ₂₃ closed forms | 1.2e-15 / 4.4e-13 / 4.7e-15 rad |
| m₂², m₃² from T, D | 3.4e-13 relative |
| cos δ from the TM1 rule on the model's θ₁₃, θ₂₃ | 1.0e-13 |
| \|J\| formula | 2.5e-15 |
| normal ↔ flipped | θ₂₃ → 90° − θ₂₃ (2.0e-15); cos δ flips (2.9e-14) |
| n = 3, NO IC19 | r 0.0988, η 2.1125 / 4.1707; θ₁₂ 34.350°, θ₂₃ 45.39°, δ 271.7° / 88.3° (paper: r 0.100 ± 0.008; 34.32, 45.5 ± 2.4, 272.2 / 87.9) |
| n = 1+√6, NO IC19 | r 0.0725, η 2.4052 / 3.8780; θ₂₃ 41.65°, δ 255.0° / 105.0° (paper: 0.072; 41.4 / 41.5; 253.8 / 105.7) |
| n = 2.5, NO IC19 | r 0.1450, η 1.5606 / 4.7226; θ₂₃ 50.79°, δ 296.8° / 63.2° (paper: 0.15; 51.5 / 51.0; 299.9 / 63.6) |
| NO IC24 | within 0.05° of IC19 in each angle and δ (r 0.0993, 0.0728, 0.1456) |

All 12 (n, branch, variant) comparisons inside the paper's printed bands.

## Interpretation

**Shows.** The model and the paper's closed forms agree to double precision. The paper's own fit uses only
θ₁₃ and m₂²/m₃² for (r, η), and the predictions θ₁₂, θ₂₃, δ come out of those two numbers. So the
plan's circularity worry does not apply to the published fits as I reproduced them; it applies to any fit
that adds θ₂₃. The predicted θ₂₃ is 45.4° (n = 3), 41.7° (1+√6), 50.8° (2.5): the n = 2.5 value is 0.9° above the NO IC24 window edge 49.9° and 0.3° above NO IC19 50.5°, and 1+√6 sits 0.65° above the NO IC19 lower edge 41.0°.
Sign convention: δ is quoted with the sign fixed by the paper's J (normal: J < 0 for sin η > 0); the
eigenvector route gives the conjugate (the paper notes its convention is the conjugate of the MPT one).

**Does not show.** No θ₂₃ score, no χ² against NuFIT, nothing about n = 4 (not in the paper's tables), and
nothing on the selection of n. The paper's n ≈ 3 list was chosen with the data in view (it says n ≥ 5 is excluded by θ₁₃),
so the discrete choice is a trial, not a prior.

## D12 question: pre-registration (before any scored run)

**Parameters vs observables, counted:** three real parameters (m_a, m_b, η) at fixed n. Six observables
(θ₁₂, θ₁₃, θ₂₃, δ, Δm₂₁², Δm₃₁²). With θ₂₃ removed: five observables, three parameters, two degrees of freedom.
m₁ = 0 and the Majorana phases are predictions not fitted.

**Variants (N_trials).** n ∈ {2.5, 3, 1+√6, 4} × {normal, flipped} × two η branches = **16 fits**, each scored on four NuFIT 6.0
variants. n = 4 enters because the paper cites CSD(4) as viable but gives no table; if the n = 4 fit fails θ₁₃ outright it is
recorded as a failure, not dropped. Family-wise rule: p_min × 16.

**Refit.** χ² over θ₁₂, θ₁₃, δ, Δm₂₁², Δm₃₁² (θ₂₃ removed), per NuFIT variant (IC19/IC24, NO/IO; IO is expected to
fail since m₁ = 0 gives NO — recorded). The 1D inputs (central, 1σ) for each are **not in hand**: they are requested from the
paper crew. Until then a Gaussian σ = (3σ half-range)/3 is **not** used; the question is not run.
Output: the predicted θ₂₃ band (from the fit's χ² < χ²_min + 1 region, i.e. 1σ in the 2D (r, η) plane) per branch.

**Scoring.** Per variant, the band vs that variant's 3σ θ₂₃ window: a 4-cell table per fit (no union window). Octant: the prediction
is reported, no pass/fail, until the per-variant octant Δχ² is in a capture. If the NuFIT 2D (θ₂₃, δ) tables arrive, the
predicted (θ₂₃, δ) point is scored against them; otherwise "θ₂₃ not scored beyond the window".

**Null.** The same form with random vectors: m = m_a u uᵀ + m_b e^{iη} w wᵀ with u = (0, cos α, sin α), α uniform, and w isotropic in R³ (50000
draws), refit with the same five observables (m_a, m_b, η free). p_fit = fraction of null models with χ²_min ≤ the CSD(n) χ²_min. Also the null's predicted-θ₂₃ window fraction among fits at least as good.

**Refutation.** CSD(n) is not special on θ₂₃ if p_min × 16 ≥ 0.05, or if its predicted band misses a window while the fit is acceptable.
(b) passes by construction for the continuous inputs (r, η are fixed by non-θ₂₃ observables); the discrete n is a trial. "Landed in the window" is never a verdict alone.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-littlest-seesaw/ls_gate.py
```

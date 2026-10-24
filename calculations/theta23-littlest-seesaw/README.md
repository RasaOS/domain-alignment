---
topic: theta23-littlest-seesaw
title: "Does the Littlest Seesaw / CSD(n) structure, fitted without θ₂₃, predict θ₂₃ inside the NuFIT windows, and does it beat random vectors? (R2-D12)"
question: "GATE (item #40 B): do the closed forms of arXiv:2307.13895 (Littlest Seesaw section) match a numerical diagonalisation of m^ν = m_a (0,1,1)(0,1,1)ᵀ + m_b e^{iη} v vᵀ, v = (1, n, n−2) normal or (1, n−2, n) flipped; and do the published fits (n = 3, 1+√6, 2.5: r, η, θ₁₂, θ₂₃, δ) reproduce from θ₁₃ and m₂²/m₃² at the NuFIT 6.0 normal-ordering centres? QUESTION (pre-registered below, not run): refit each CSD(n) variant with θ₂₃ removed from the χ², and score the predicted θ₂₃ per variant."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #40 B / R2-D12)
authors: [CKR (direction), calculator-5 (implemented)]
status: complete (gate #40 B; scored question #53 run)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [ls_gate.py, ls_scored.py, validate-ls.py]
runs: [run-2026-10-23.txt, run-2026-10-23-scored.txt, run-2026-10-23-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: [arXiv:2307.13895 Sec. "Littlest Seesaw" (source read from the arXiv TeX): the mass matrix (eq:neutrino-mass), x, y, z, A, B, t, the angle formulas (eq:angles), m₂², m₃² from T and D, the TM1 cosine sum rule, J = ∓24 m_a³m_b³(n−1) sin η/(m₃²m₂²Δm₃₂²), and Tables littlestn3, littlestn1s6, littlest2p5 (printed r, η, θ₁₂, θ₂₃, δ at 3σ); numerical diagonalisation of the same matrix]
verdict: "Gate passed: closed forms match diagonalisation (≤ 4.4e-13 rad, masses 3.4e-13 relative, J 2.5e-15); the published normal-ordering fits for n = 3, 1+√6, 2.5 reproduce inside their printed bands from θ₁₃ and m₂²/m₃² at NuFIT 6.0 NO IC19 and IC24 centres. D12 scored (item #53, NuFIT 6.0 refits with θ₂₃ removed): predicted θ₂₃ = 45.2 / 44.4° (n = 3 normal / flipped), 48.0° (n = 1+√6 flipped), 41.4° (n = 1+√6 normal), 37–38° (n = 4 normal), 50.6° (n = 2.5 normal), 39.1° (n = 2.5 flipped); the six fits per variant that land inside the 3σ window fit δ poorly (χ² = 18.8–32.5 at NO IC19, 5.5–11.9 at NO IC24 for 2 dof) and beat random vectors with p_fit ≥ 0.005, so p_min × 16 = 0.144 (IC19) / 0.080 (IC24), not below 0.05. IO variants cannot be fitted."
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

## D12 scored run (item #53, calculator-5, run 2026-10-23)

`ls_scored.py`, capture `run-2026-10-23-scored.txt` (exit 0, 335 s). Inputs: `data/nufit6/nufit6_ranges.csv` and
`nufit6_central.csv` (copied from the manager's `files/nufit6`; SHA256 verified; NuFIT 6.0 Table 1, arXiv:2410.05380v2,
transcribed by the paper crew from page images, not nu-fit.org downloads; see `data/nufit6/PROVENANCE.md`, `COPIED.txt`).
The pre-registration (812da29, cbc2d6c) was followed: 16 fits (n ∈ {2.5, 3, 1+√6, 4} × normal/flipped × η branch sin η ≷ 0), each on
four NuFIT variants. χ² = split-normal pulls (bfp, +1σ/−1σ) on θ₁₂, θ₁₃, δ (circular), Δm₂₁², Δm₃₁²; **θ₂₃ not in the χ²**;
3 parameters, 5 observables, 2 dof. Predicted θ₂₃ band = range over {χ² ≤ χ²_min + 1} and {≤ + 9} by Hessian-scaled sampling
(60000 points each; no accepted point near the sampling radius edge). The first constrained-extremisation attempt (SLSQP) gave
bands that missed the best fit in several cases and was replaced before the capture (dry-run history: also an overflow and a
zero-division in the analytic formulas, guarded).

**Validation (PASS):** analytic observables = numerical diagonalisation over 2966 configurations (angles 1.1e-11°, δ 3.3e-12°, masses 2.3e-13); the θ₂₃-removed refit
on the published branch gives r = 0.0980, η = 2.127, θ₂₃ = 45.15° (paper: 0.100 ± 0.008, 2.11 ± 0.15, 45.5 +2.3 −2.4).

**Result 1: the published fits are not good fits to NuFIT 6.0's δ.** On the published branch the n = 3 refit has χ² = 25.4 (NO IC19)
and 6.1 (NO IC24): its δ is 270.7° against 177 +19 −20 (IC19) and 212 +26 −41 (IC24). The old-data "within the 3σ bands" of the gate does not
survive the newer δ. χ²_min across all 16 fits, NO IC19: 7.4 (n = 4 normal η−) to 44.3 (n = 4 flipped η−); NO IC24: 1.6 (n = 4 normal η+) to 15.2.

**Result 2: predicted θ₂₃ (best fit; Δχ² ≤ 9 band) and the 4-cell score (NO IC19, NO IC24; IO columns below).**

| n, orientation | θ₂₃ best (IC19 / IC24) | Δχ²≤9 band (IC24) | vs 3σ window |
|---|---|---|---|
| 2.5 normal | 50.55–50.59 / 50.73–50.76 | [49.5, 51.9] | overlaps both (IC24 1σ band outside) |
| 2.5 flipped | 39.1 / 39.1 | [37.9, 40.4] | outside both |
| 3 normal | 45.15–45.19 / 45.35–45.37 | [44.0, 46.7] | inside both |
| 3 flipped | 44.4 / 44.5 | [43.2, 45.9] | inside both |
| 1+√6 normal | 41.4 / 41.6 | [40.0, 43.1] | overlap both (lower edge) |
| 1+√6 flipped | 48.0 / 48.2 | [46.7, 49.8] | inside both |
| 4 normal | 37.3–37.4 / 37.7 | [35.8, 39.5] | outside both |
| 4 flipped | 51.5–51.6 / 51.9–52.0 | [50.2, 53.8] | overlap (IC19, 9) / outside (IC24) |

Both η branches give the same θ₂₃ to within 0.1°. Octant is reported (n = 3 normal: upper, flipped: lower; 1+√6: normal lower, flipped upper;
2.5: normal upper, flipped lower; 4: normal lower, flipped upper) with no pass/fail. **IO variants:** the m₁ = 0 model predicts a normal hierarchy; its best χ² against IO IC19 / IC24 is
12492 / 16980 (Δm₃₁² sign), so the 4-cell has no valid IO cells.

**Result 3: null (random vectors, 3000 models, same χ², 3 free parameters).** Null χ²_min quantiles (0/5/25/50%) 0.01 / 118 / 1200 / 3188 (IC19) and
0.09 / 106 / 1209 / 3342 (IC24). p_fit of the CSD fits: best 0.0030 (IC19, n = 4 normal η−) and 0.0020 (IC24, n = 4 normal η+; resolution floor 1/3000), so p_min × 16 = 0.048 / 0.032 over all 16 fits.
But the fits that actually land θ₂₃ inside the 3σ window (Δχ²≤9 band inside) have p_fit = 0.0090–0.0157 (IC19) and 0.0050–0.0107 (IC24): **p_min × 16 = 0.144 (IC19) and 0.080 (IC24), not below 0.05.**
Null models at least as good as the CSD fit have θ₂₃ in the window in 0 of ≤ 15 cases (IC24: one of 15 in two rows): the counts are too small to compare.

**Result 4 (exploratory control, not pre-registered): n continuous.** With the best branch, χ² ≤ 9 and θ₂₃ inside the window occurs for no n at NO IC19 and for n = 2.75–3.25 (both orientations) and 3.5 (flipped) at NO IC24. θ₂₃ moves steadily
with n (normal: 54° at n = 2.25 to 34° at n = 4.5; flipped: 35° to 54°), so a window landing at n ≈ 3 is a property of the chosen n, which the paper selects with θ₁₃ in view.

## Interpretation

**Shows.** θ₂₃ is predicted without being fitted. n = 3 and n = 1+√6 flipped land inside every NO window by band; the other discrete n do not. The model fits NuFIT 6.0 NO IC24 acceptably only for several n (χ² 1.6–15 at 2 dof) and poorly at IC19 (χ² ≥ 7.4, ≥ 18.8 for the window-landing ones), because δ (270°/88° at n = 3) is far from 177°.

**Does not show.** That any CSD(n) is preferred over random vectors on θ₂₃: the window-landing fits do not beat the family-wise rule. The null tests fit quality (TM1-like structure fits θ₁₂, θ₁₃, masses), not θ₂₃. The per-variant 4-cell has two valid cells (NO) not four. The 1σ/3σ-like bands assume a quadratic-ish χ² and 60000-point sampling. The NuFIT data are the paper crew's transcription. Window landing is not a verdict by itself; (b) passes for the continuous inputs (r, η fixed by non-θ₂₃ observables) and the discrete n is a trial with θ₁₃ in view.

**Independent reproduction (validator-2, item #57).** `validate-ls.py` (`run-2026-10-23-validate.txt`, exit 0, 556 s,
all checks PASS) imports no calculator code.

*Own route:*
- Diagonalisation by batched SVD, not eigh. δ comes from |U_μ1| and J. The δ convention is fixed by one ground-truth
  point, the paper's n = 3 value 272.2°; the numeric δ there is 272.22°, so no conjugation is needed.
- χ² is profiled over m_a² exactly: a closed-form split-normal minimum, since the scale enters only the masses.
- A global (log r, η) grid plus 2D Nelder–Mead, instead of 3D Nelder–Mead from fixed starts.
- Bands from a local fine grid. The 3D region projects exactly onto (r, η), since θ₂₃ does not depend on m_a.
- An own random-vector null of 6000 models (the calculator used 3000), fitted with the same profiled global grid.

*Results:*
- **Gate.** The 12 published-fit solutions match the capture: r to 4.1e-5, angles to 3.1e-3°, δ to 0.05°. Normal ↔
  flipped gives θ₂₃ → 90° − θ₂₃ (2.1e-14). m₁ = 0 holds exactly.
- **16 fits.** All 32 NO rows have χ²_min equal to the capture. The global grid finds no lower minimum, so there is no
  calculator miss. The best-fit θ₂₃ agrees to 0.005° and the Δχ² ≤ 1 / 9 band edges to 0.066°.
- **Window-landing fits.** The fits whose Δχ² ≤ 9 band lies inside the window are the same six in both NO variants:
  n = 3 normal and flipped, and n = 1+√6 flipped, each in both η branches.
- **δ convention.** The pair {χ²(η+), χ²(η−)} per (n, orientation, variant) equals the capture's as a multiset, so the
  result does not depend on the δ convention.
- **IO.** χ²_min ≥ 12492 for every fit; IO is not fittable.
- **Null, p_fit of the window-landing fits.** NO IC19: 0.0073–0.0120 (capture 0.0090–0.0157). NO IC24: 0.0050–0.0080
  (capture 0.0050–0.0107). All are within 3 binomial se.
- **Null, family-wise.** p_min × 16 among window-landing fits is **0.117 (IC19, capture 0.144) and 0.080 (IC24, capture
  0.080)**, not below 0.05 in either. Over all 16 fits (fit quality only) it is 0.045 / 0.024 (capture 0.048 / 0.032).
- **Null quantiles (0/5/25/50%).** 0.01 / 125 / 1221 / 2975 (IC19) and 0.10 / 104 / 1210 / 2975 (IC24), close to the
  capture's.
- **θ₂₃ among good null fits.** Among the null models at least as good as the best CSD fits (9–26 models), 0.12–0.22
  land θ₂₃ in the window. The capture had 0 of ≤ 15 there, and both counts are too small to compare.

**The verdict stands:** CSD(n) is not special on θ₂₃.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-littlest-seesaw/ls_gate.py
python3 calculations/theta23-littlest-seesaw/ls_scored.py   # ~6 min; needs data/nufit6/
```

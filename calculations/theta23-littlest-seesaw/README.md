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
scripts: [ls_gate.py, ls_scored.py, validate-ls.py, validate-ls2.py]
runs: [run-2026-10-23.txt, run-2026-10-23-scored.txt, run-2026-10-23-validate.txt, run-2026-10-24-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: [arXiv:2307.13895 Sec. "Littlest Seesaw" (source read from the arXiv TeX): the mass matrix (eq:neutrino-mass), x, y, z, A, B, t, the angle formulas (eq:angles), m₂², m₃² from T and D, the TM1 cosine sum rule, J = ∓24 m_a³m_b³(n−1) sin η/(m₃²m₂²Δm₃₂²), and Tables littlestn3, littlestn1s6, littlest2p5 (printed r, η, θ₁₂, θ₂₃, δ at 3σ); numerical diagonalisation of the same matrix]
verdict: "Gate passed (known LS predictions reproduced on NuFIT 6.0). RERUN (item #59, δ χ² rebuilt from NuFIT 1σ and 3σ edges; supersedes the scored run of #53, whose 'published fits are not good fits to NuFIT δ' was an artifact of a Gaussian δ extrapolation): n = 3 now fits well and lands θ₂₃ inside both NO windows — normal η⁺ χ² 3.63 (IC19) / 3.18 (IC24), θ₂₃ 45.4°, δ 271.7°; flipped η⁻ χ² 3.53 / 3.00, θ₂₃ 44.6°; n = 1+√6 flipped η⁻ 4.03 / 3.84, θ₂₃ 48.3°. 3 of 8 (n, orientation) predictions have the whole Δχ²≤9 band inside the window; n = 2.5 and 4 do not. Against random vectors the window-landing fits have p_min × 8 = 0.029 (IC19) / 0.035 (IC24) (× 16 = 0.059 / 0.069; × 54 = 0.198 / 0.234) — a fit-quality statement, not a θ₂₃ one. The θ₂₃ test is the conditional null: among null models of matched fit quality, random vectors land θ₂₃ in the window in about 0.15 (validator-5: 0.13–0.18 at 20–65 matched models; the capture's 0.05–0.10 at 7–22 matched was small-number noise) but vectors in the CSD plane (atm (0,1,1), solar (1,a,b)) land in 36–47% (58–121 matched) — so landing near 45° is generic once the TM1-like structure fits and is not specific to the CSD line. n is chosen with θ₁₃ in view; known LS predictions reproduced, no novelty claimed beyond that control. IO cells dropped (normal-ordering prediction by construction)."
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

## D12 rerun (item #59, calculator-5, 2026-10-24): adversary-4's challenge, all eight adopted

`ls_scored2.py` (loads the model/fit/band functions of `ls_scored.py` by AST; that script and `run-2026-10-23-scored.txt` are untouched), capture
`run-2026-10-24-scored2.txt` (exit 0, 871 s, `files/R2-D12-challenge.md`). **This supersedes Results 1 and 3 and the verdict of the scored run above.**

1. **δ χ² rebuilt (challenge 1).** sqrt(Δχ²) is linear in the signed distance d from the best fit through (0, 0), (1σ edge, 1), (3σ edge, 3) on each side, with the 3σ edges as printed
   (IC19 NO [96, 422], IC24 NO [124, 364], unwrapped), extended with the last slope; on the circle the minimum over d, d ± 360. It is an approximation to the NuFIT profile, not the profile.
   Validation: Δχ² = 1, 1, 9, 9, 0 at the four edges and the best fit (1e-12). At δ = 270.7° the piecewise Δχ² is 2.76 (IC19) and 2.31 (IC24) against the earlier split-normal 24.32 and 5.10 (the challenge's hand
   numbers 2.8 and 2.3 reproduce). The other four observables keep the split-normal from the 1σ edges.
2. **Rerun (challenge 2).** NO IC19 / IC24, nominal 2 dof (θ₂₃ not in the χ²): n = 3 normal η⁺ χ² 3.63 / 3.18, θ₂₃ 45.38 / 45.41°, δ 271.7 / 271.8°, band Δχ²≤9 [44.05, 46.72] / [44.05, 46.75], inside;
   n = 3 flipped η⁻ 3.53 / 3.00, θ₂₃ 44.59 / 44.55°, inside; n = 1+√6 flipped η⁻ 4.03 / 3.84, θ₂₃ 48.32 / 48.26°, inside; n = 1+√6 normal η⁺ 3.16 / 2.44, θ₂₃ 41.6–41.7°, overlaps the lower edge;
   n = 2.5 normal 4.4 / 4.6, θ₂₃ 50.8°, overlaps (above) and flipped 2.85 / 1.99, 39.2°, outside; n = 4 normal 2.65 / 1.63, 37.7°, outside; n = 4 flipped 4.69 / 5.01, 52.2°, overlap / outside.
   So **n = 3 now fits well and lands θ₂₃ in every NO window**, with the η-branch pairs (η⁺/η⁻) being the same θ₂₃ within 0.2°. χ² ranges over the 16 fits: 2.65–11.3 (IC19 η-branch minima ≤ 5 for the good branch of each model), 1.63–19.8 (IC24; the bad branch of each model carries δ on the wrong side).
   Octant is reported (n = 3 normal upper, flipped lower; 1+√6 normal lower, flipped upper; 2.5 normal upper, flipped lower; 4 normal lower, flipped upper), no pass/fail.
3. **Trial counts (challenge 3).** The η branches are one θ₂₃ prediction (same θ₂₃ within 0.2°; they differ in δ and χ²), so θ₂₃ trials = n × orientation = **8**; fit-quality trials = **16**; R2-wide = **54** (the lead's value). Window-landing fits (whole Δχ²≤9 band inside; 6 at IC19, 5 at IC24):
   null A (random vectors, 3000): p_min 0.0037 → × 8 = 0.029, × 16 = 0.059, × 54 = 0.198 (IC19); 0.0043 → 0.035, 0.069, 0.234 (IC24). Null B (below): p_min 0.0120 / 0.0118 → × 8 = 0.096 / 0.095, × 16 = 0.19. The sign of the verdict depends on the count and on the null; the result is not called special or not special on the factor-2 choice.
4. **Conditional θ₂₃ null (challenge 4) — the θ₂₃ test.** Among null models with χ² ≤ the CSD fit, the fraction landing θ₂₃ in the 3σ window. Null A (random vectors): n = 3 normal 0.083 [12 matched] (IC19), 0.077 [13] (IC24); n = 3 flipped 0.091 [11], 0.077 [13];
   n = 1+√6 flipped 0.062 [16], 0.062 [16]. These counts (7–22 matched models) are small. **Corrected (item #61, validator-5 117d760):** at 20–65 matched models the null A fraction is 0.13–0.18, and under the old split-normal δ term 0.09–0.16 on the same draws; the capture's lower 0.05–0.10 and the earlier "0 of ≤ 15" were small-number fluctuations. The explanation previously written here (a different δ χ² and draw) is withdrawn: the δ term does not change the null A fraction.
   Null B (atmospheric (0,1,1) fixed, solar (1, a, b), a, b ~ U[−1, 6]; 6000 draws; CSD is the line b = a − 2): matched counts 23–121, window fraction n = 3 normal 0.447 [76] (IC19) / 0.416 [77] (IC24), flipped 0.431 [72] / 0.366 [71], n = 1+√6 flipped 0.471 [85] / 0.459 [85], n = 4 flipped 0.472 [108] / 0.455 [121], n = 2.5 normal 0.460 [100] / 0.467 [107],
   while the models that land outside (n = 2.5 flipped, n = 4 normal) have 0.00–0.14. The CSD set lands 3 of 8 predictions fully inside the window (0.375). **Landing θ₂₃ near 45° at matched fit quality is as common among vectors off the CSD line (36–47%) as among CSD(n) itself; no θ₂₃ specialness of the CSD constraint is shown.**
   The earlier exploratory continuous-n control (θ₂₃ monotone in n, n chosen from θ₁₃) stays the D12 lead line.
5. **δ carries θ₂₃ information (challenge 5).** The model is TM1, so cos δ is a function of θ₁₃ and θ₂₃ (tan 2θ₂₃ = −K/cos δ); a δ pull therefore moves (r, η) and θ₂₃. That is legitimate for (b) (δ is other data), but NuFIT's 1D δ profile is marginalised over θ₂₃, and the global fit correlates them, so the θ₂₃-removed refit still sees θ₂₃ through δ. The clean version is the 2D (θ₂₃, δ) score, pending NuFIT grids (same open item as D7).
6. **Bands are descriptive (challenge 6).** Δχ² ≤ 1 and ≤ 9 bands assume a quadratic-ish χ² and 2 nominal dof; for poor fits (χ² of the wrong-δ branch up to 19.8) or discrete-n minima chosen with θ₁₃ in view they describe the model, not the data. They are reported for all fits as descriptions only; χ² values are "nominal 2 dof".
7. **IO dropped (challenge 7).** IO excluded by construction (m₁ = 0 with these vectors gives normal ordering); no IO cells in the rerun. The earlier IO χ² (1.2e4, 1.7e4) is not a result.
8. **Prior art (challenge 8; unverified, not fetched).** King arXiv:1304.6264 (CSD(3) minimal predictive seesaw), King arXiv:1512.07531 (Littlest Seesaw), Björkeroth–King arXiv:1412.6996 (testing CSD(n)), King–Molina Sedgwick–Rowley arXiv:1808.01005 (LS from S₄ × U(1)); arXiv:2307.13895 in hand. The LS predictions θ₂₃ ≈ 45°, δ ≈ ±90° for n = 3
   are their headline; the gate and Result 2 are "known predictions reproduced on NuFIT 6.0". New here only: the conditional null with the CSD-plane family (item 4) and the n-selection control.

**Shows.** With the δ term built from NuFIT's own 1σ and 3σ edges, n = 3 (and 1+√6 flipped) fit NuFIT 6.0 NO acceptably (χ² 3–4 at nominal 2 dof) and predict θ₂₃ inside every NO window without θ₂₃ in the fit. **Does not show.** That θ₂₃ is explained by the CSD constraint: vectors of matched fit quality off the CSD line land in the window as often (item 4); the null A window fraction is ≈ 0.15 (interval ≈ 0.07–0.35) against ≈ 0.35 for the CSD-plane null B; n is selected with θ₁₃ in view; δ carries θ₂₃ (item 5); the piecewise δ term is an approximation. The scored-run Result 1 above ("the window-landing fits fit δ poorly, χ² 18.8–32.5") is withdrawn.

**Independent reproduction of the rerun (validator-5, item #60).** `validate-ls2.py` (`run-2026-10-24-validate.txt`, 736 s, exit 1: one of the stated null-quantile checks fails, see 3) re-implements the #57 route
(batched SVD, scale-profiled χ², global grid + Nelder-Mead) with the piecewise δ term built independently (`np.interp` on the 1σ/3σ knots, linear extension); no calculator code is loaded (the calculator AST-loads `ls_scored.py`).
1. **Fits: reproduced.** Piecewise profile = 0, 1, 1, 9, 9 at best fit/1σ/3σ edges (1e-12); SVD observables = eigh(M†M) (1.4e-13°). All 32 fit rows (16 × IC19, IC24) have χ²_min equal to the capture to 0.01 + 1e-3 rel, none lower or higher; θ₂₃ within 0.005°, Δχ²≤9 band edges within 0.069°, all 32 inside/overlap/outside labels equal (n = 3 normal η⁺ 3.63/3.18, flipped η⁻ 3.53/3.00; 1+√6 flipped η⁻ 4.03/3.84).
2. **Null B: reproduced.** Own 6000 draws: χ² quantiles agree (50%: 857/860 vs 851/854), window-landing p_min 0.0125/0.0123 vs 0.0120/0.0118 (× 8 = 0.100/0.099, × 16 = 0.200/0.197, × 54 = 0.675/0.666); conditional window fractions 0.31–0.40 at 74–124 matched (n = 3: 0.372/0.325 normal, 0.360/0.311 flipped) vs 0.37–0.47; models outside the window (n = 2.5 flipped, n = 4 normal) 0.15–0.23 / 0.00–0.15 vs 0.00–0.14. The statement "CSD set lands in the window as often as off-line CSD-plane vectors" holds (CSD set 3 of 8).
3. **Null A: p_min agrees, χ²-distribution does not.** Own 12000 draws: window-landing p_min 0.0027 (IC19) / 0.0032 (IC24) vs 0.0037 / 0.0043 (within ~1 binomial se); × 8 = 0.022 / 0.026, × 16 = 0.044 / 0.052, × 54 = 0.149 / 0.176. But the null A χ²_min median is 2884 / 2901 here vs 3250 / 3428 in the capture (−11%, −15%), and IC24 fails the 12% tolerance. Best reading: the calculator's null fitter (8 fixed Nelder-Mead starts, 3 free parameters) misses minima that the global grid finds, so its null χ² is biased high; the effect on p_min is small (1 se). Not isolated by a separate test.
4. **The 12–22% vs 0-of-15 discrepancy: resolved as sampling noise, not the δ term.** Null A conditional window fraction is 0.13–0.18 (IC19) and 0.14–0.18 (IC24) at 20–65 matched models (Wilson 95% intervals about 0.05–0.39), against the capture's 0.05–0.10 at 7–22. Refitting the CSD models and null A under the OLD split-normal δ term on the same draws gives 0.09–0.16 at 17–194 matched, indistinguishable from the new-δ values 0.13–0.18. So the README item 4 explanation ("the earlier 0 of ≤ 15 differs because the earlier χ² used a Gaussian δ and a different draw") is not supported by this check: the δ term does not change the null A fraction here; 0 of ≤ 15 was a small-number fluctuation, and the better estimate is ≈ 0.15 (interval ≈ 0.07–0.35) against the CSD-plane null B ≈ 0.35. The window fraction rate for random vectors (0.15) and CSD-plane vectors (0.35) differ by about a factor 2 at matched fit quality; the previous reading "no θ₂₃ specialness shown" stands, but "random vectors land in the window 0–10%" should read ≈ 15%.

**Fitter caveat (item #61, validator-5 point 3).** The calculator's null A fitter (8 fixed Nelder–Mead starts, 3 free parameters) gives a median null χ²_min 11–15% higher than the validator's global-grid fitter (3250 / 3428 vs 2884 / 2901), so it likely misses minima; not isolated by a separate test. The window-landing p_min agrees within about one binomial standard error (0.0037 / 0.0043 vs 0.0027 / 0.0032), so the verdict is unchanged; the null A p values here are conservative-to-slightly-high.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-littlest-seesaw/ls_gate.py
python3 calculations/theta23-littlest-seesaw/ls_scored.py   # ~6 min; needs data/nufit6/ (superseded by the rerun)
python3 calculations/theta23-littlest-seesaw/ls_scored2.py  # ~15 min; loads functions from ls_scored.py
```

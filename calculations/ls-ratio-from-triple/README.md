---
topic: ls-ratio-from-triple
title: "Does a pre-registered number fixed by the canon triple equal the Littlest Seesaw CSD(3) ratio m_b/m_a fitted to NuFIT 6.0, beyond chance? (R2, item #30)"
question: "Fitting LS CSD(3) to NuFIT 6.0 NO (θ₂₃ removed), is r = m_b/m_a inside its 1σ profile interval equal to any member of a finite, pre-registered set of triple-fixed numbers (κ-powers, D_F eigenvalue ratios, democratic/det-H constants), more often than same-size random sets on the same log range; and if so, does LS with r fixed fit NuFIT 6.0 and the Σm bounds?"
date: 2026-10-25
logged: 2026-10-25
session: crew/flavor-fit-emergence-of-b5a3 (calculator-9, item #30, R2)
authors: [CKR (direction), calculator-9 (implemented)]
status: complete
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [ls_ratio.py, ls_ratio_posthoc.py]
runs: [run-2026-10-25.txt, run-2026-10-25-posthoc.txt]
requires: [python3, numpy, scipy]
ground-truth: [King arXiv:1512.07531 Table 1 benchmark (n = 3, η = 2π/3, m_a 26.57, m_b 2.684 meV → 34.3°, 8.67°, 45.8°, m₂ 8.59, m₃ 49.8 meV, |δ| 86.7°); analytic LS closed forms = numerical diagonalisation; the #59 capture theta23-littlest-seesaw/run-2026-10-24-scored2.txt (8 χ²_min values); survivor eig N from flavor-sector-modifications/run-2026-10-24-validate-survivor-2.txt:19 (T1) and run-2026-10-24-e2-survivor.txt:18 (E2); the null hit probability against its closed form 1 − (1 − w/L)^|C|]
verdict: "No. No member of the 16-number pre-registered set lies in any 1σ r interval (r_best 0.0988–0.0999; every 1σ interval inside [0.0968, 0.1018]); the nearest member, det H* = 2/6^{3/2} = 0.13608, is 36–38% above r_best; and a random set of the same size would have hit with P_null ≈ 0.050–0.057, so even a hit would not have cleared chance. Refuted under the pre-registered rule. The survivors written in LS form are rank-3 (det N ≠ 0), three-column, no TM1 column (closest |U| column 0.10 from (2,1,1)/√6). POST-HOC (#32, found after the fit was visible): κ_def/√6 = 0.09906 lies inside all 8 intervals, but a products/quotients grammar on C hits by chance with P 0.25–0.54, so it is chance-level; LS CSD(3) with that r and η = 2π/3 (1 param) fits NuFIT 6.0 at p 0.011 (IC19) / 0.063 (IC24), Σm 0.059 eV allowed; survivors not TM1 (θ₁₂ off by −0.39° / −0.68°), CSD residual 0.28 / 0.49."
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


**Deviations from the pre-registration (stated, not hidden).** (i) G4 for E2 is checked against
`flavor-sector-modifications/run-2026-10-24-e2-survivor.txt:18`, the capture at the refined E2 point this run uses;
the validate-survivor-2 eigenvalues are at validator-2's slightly different point (−0.12825, 0.32967) and differ by
6e-6. (ii) Gate G6 was added: the Monte Carlo null against its closed form. Nothing else changed. (iii) The lead had asked for the adversary plan check (#31) before the run; I missed that note and ran first. The
adversary (`files/R2-adversary.md`) saw the plan only after the run. The lead ruled the run valid as committed
(pre-registration 32e156c precedes it); #31's objections are taken up in the post-hoc section below, not by a rerun.

## Method

`ls_ratio.py` loads `ls_obs`, `numeric_obs`, `sn`, `obj`, `fit_branch`, `mnu`, `BR` from
`theta23-littlest-seesaw/ls_scored.py` and `dchi_delta`, `chi2_new` from `ls_scored2.py` by AST (no copy), and
installs the #59 piecewise-δ χ² into `obj`. For each (orientation, η branch, NuFIT NO variant) it takes the #59 free
fit, then profiles χ² over (log m_a, η) at fixed log r (Nelder–Mead, warm start + 5 η starts per point) and finds the
two Δχ² = 1 crossings by bracketing and `brentq`. The candidate set is built by the pre-registered rule, folded and
de-duplicated; the null draws 200000 sets of |C| = 16 log-uniform numbers on [log₁₀ min C, 0] = [−4.9203, 0]. Part 5
rebuilds m_D = D_F + r H* at κ = 0.24 and N(y) for both survivors. Runtime 20 s.

## Ground truth & validation

All 31 gates PASS, exit 0 (`run-2026-10-25.txt`).

| Gate | Result |
|---|---|
| G1 analytic = numerical diagonalisation | 2966 configurations, max dev 1.4e-11 |
| G2 King Table 1 benchmark | θ₁₂ 34.318, θ₁₃ 8.666, θ₂₃ 45.773°, δ 273.33° (the conjugate convention of the printed −86.7°), m₂ 8.591, m₃ 49.807 meV; all within the printed digits |
| G3 #59 χ²_min, 8 fits | all equal to 0.001 (e.g. normal η⁺ 3.6303 / 3.1819) |
| G5 profile ≥ 0, = 1 at the edges | all 8 (edges 1.000000) |
| G6 null MC = 1 − (1 − w/L)^16 | all 8 within 5 binomial se (e.g. 0.05100 vs 0.05067) |
| G4 survivor eig N | T1 dev 4.0e-7, E2 dev 1.7e-7; N = Σ w_k c_k c_kᵀ to 1e-12; (N^{1/2})² = N |

G6 reads: P (the null hit probability) equals one minus (one minus w over L) to the power 16, where w (the interval
width) is log₁₀ r_hi minus log₁₀ r_lo and L (the null range) is 4.9203 decades.

## Key results

**Step 1, the fitted ratio (θ₂₃ removed, 2 nominal dof).**

| Fit | χ²_min | r_best | 1σ interval of r |
|---|---|---|---|
| normal η⁺ NO IC19 (primary) | 3.630 | 0.09884 | [0.09705, 0.10068] |
| normal η⁺ NO IC24 (primary) | 3.182 | 0.09927 | [0.09748, 0.10111] |
| normal η⁻ NO IC19 | 11.285 | 0.09899 | [0.09683, 0.10082] |
| normal η⁻ NO IC24 | 19.594 | 0.09958 | [0.09778, 0.10141] |
| flipped η⁺ NO IC19 | 10.654 | 0.09923 | [0.09744, 0.10107] |
| flipped η⁺ NO IC24 | 19.753 | 0.09995 | [0.09769, 0.10179] |
| flipped η⁻ NO IC19 | 3.528 | 0.09894 | [0.09714, 0.10078] |
| flipped η⁻ NO IC24 | 3.001 | 0.09943 | [0.09763, 0.10126] |

r = m_b/m_a: r (the LS ratio) equals m-b (the solar mass parameter) over m-a (the atmospheric one).

**Step 2, the set C (|C| = 16, κ_def = √(m_μ/m_τ) = 0.24263817 at M_Z).** κ_def^k, k = 1…8: 0.24264, 0.058873,
0.014285, 0.0034661, 8.41e-4, 2.04e-4, 4.95e-5, 1.20e-5; D_F(κ_def) eigenvalues 0.75712, 0.99959, 1.24329, ratios
0.60897, 0.75743, 0.80399; constants 0.13608 (det H* = 2/6^{3/2}), 1/3, 1/√6 = 0.40825, 1/2, 2/√6 = 0.81650.
Read aloud: κ_def (kappa-def) equals the square root of m-mu (the muon mass) over m-tau (the tau mass); det H*
(the determinant of H-star, the democratic direction) equals two over six to the three-halves.

**Step 3, hits and null.** **No hits** in any of the 8 intervals, at κ_def or at κ = 0.24. Nearest member to r_best
in every fit: det H* = 0.13608, +36.2% to +37.7% of r_best, while each interval spans only [0.0968, 0.1018] at most
(table above). P_null(≥ 1 hit) = 0.0504–0.0566 (primary: 0.05100 IC19, 0.05060 IC24).

**Step 4.** No hit, so no fixed-r refit and no Σm score.

**Step 5, survivors in LS form** (κ = 0.24; N in (e, μ, τ) row order; columns weighted).

| | T1 (r 2.721747, y 3.410709) | E2 (r −0.128262, y 0.335669) |
|---|---|---|
| columns (e, μ, τ), weight | c₁ (1.114467, 1, 1.351149) ×1; c₂ (1.124973, 1.351149, 1) ×1; c₅ (1, 1.114467, 1.124973) ×(−2.410709) | c₁ (−0.049045, 0.187637, 1) ×1; c₂ (−0.038539, 1, 0.187637) ×1; c₅ (1, −0.038539, −0.049045) ×0.664331 |
| eig N | −0.532696, 0.10041, 0.13529 | 0.643759, 0.667166, 1.430297 |
| det N (LS: 0) | −7.236e-3 (rank 3) | 0.6143 (rank 3) |
| closest |U| column to TM1 (2,1,1)/√6, max entry diff | 0.125 | 0.103 |

The full matrices (m_D, N, E2's m_ν = N^{1/2}, |U|) are in the capture. The hand numbers of `files/R2-survey.md` §2.1
(m_D entries, columns, weights) are reproduced to their printed digits.

## Interpretation

**Shows (exploratory register).** The LS CSD(3) ratio is pinned (1σ) inside [0.0968, 0.1018] at r_best 0.0988–0.0999, the same in all
four (orientation, branch) fits and both NuFIT NO variants. None of the 16 triple-fixed numbers built by the
pre-registered rule comes within 36% of it. Under the refutation rule the claim "the triple supplies the LS ratio"
is refuted on every fit (no hit). The null also shows that this test had little power: a random 16-member set on the
same 4.9-decade range hits one of these intervals with probability 0.050–0.057, so a single hit would have sat at the chance
threshold. The survivors are not LS-shaped: three weighted columns, full rank (m₁ ≠ 0), no (0, 1, 1) column, and no
eigenvector with the TM1 magnitudes (nearest 0.10–0.12 off).

**Does not show.** Nothing about larger candidate sets (sums, κ at other scales, other point sets, η = 2π/3 or other
fixed phases); that LS is or is not compatible with the canon in another way; anything about n (fixed at 3 here).
The ratio's interval uses the #59 approximate δ profile (an approximation, not the NuFIT profile) and nominal dof.
The disclosure stands: r ≈ 0.099 was known before the set was written, so the set is not blind, only rule-built.

## Post-hoc follow-up (item #32): κ_def/√6, declared POST-HOC

**Stated plainly: this candidate was found after the fit was visible.** κ_def/√6 is a product of two members of the
pre-registered set C (κ_def and 1/√6). It is not in C (C had no closure rule for products of different families),
and it was picked out by looking at r_best (the lead, and adversary-3 in `files/R2-adversary.md` obj 2, both by hand).
Only the grammar-matched null in (1) says whether a hit of this kind is chance. Everything in this section is
**exploratory**, and the κ-relation is a **modification, not canon**; n = 3 and η = 2π/3 are borrowed from King's
S₄ × Z₃ × Z₃′ (adversary obj 6), not from the triple. Convention: unnormalised King eq. (23) (adversary obj 5: the
normalised-coupling ratio is 11/2 times r, and a hit in one convention is not a hit in the other). Low-scale, SM
running (adversary obj 5: ε_τ negligible, not run here).

Rules, written before `ls_ratio_posthoc.py` was run (committed with this text):

**(1) Grammar-matched null.** G(S) = S ∪ {x·y : x, y ∈ S, squares allowed} ∪ {x/y : x ≠ y ∈ S}, each folded to
min(z, 1/z), de-duplicated at relative 1e-9; |G(C)| is printed. Targets: the 1σ r intervals of Part 1, with
**normal η⁺ NO IC19 the single primary target** (adversary obj 4: the King benchmark branch); the other 7 intervals
are look-elsewhere. Reported: (1a) which members of G(C) lie in each interval; (1b) the probability that a random
r_best, log-uniform on [log₁₀ min C, 0] (the pre-registered range) with the primary interval's log-shape moved with
it, has ≥ 1 member of G(C) inside (10⁶ positions); the same on [log₁₀ min G(C), 0]; (1c) the probability that a
random 16-set, log-uniform on [log₁₀ min C, 0], closed under the same grammar, hits the primary interval (20000
sets). Sensitivity, not counted: G(C ∪ C at κ = 0.24) (adversary obj 2b: both κ as candidates).

**(2) Refit.** LS CSD(3), normal orientation, r fixed at κ_def/√6, against NuFIT 6.0 NO IC19 and IC24 with all six
observables (θ₂₃ added split-normal from its 1σ edges): (2a) η = 2π/3 fixed, 1 parameter (m_a), 5 dof; (2b) η free,
2 parameters, 4 dof; baseline (2c) r and m_a free, η = 2π/3, 4 dof. Reported: χ², exact χ² tail p, angles, δ, m₂, m₃
(m₁ = 0), Σm = m₂ + m₃ against `cosmology_bounds.csv`, m_ββ = |(m_ν)_ee|. Gate: m_ββ = m_b exactly in this form.

**(3) Survivors.** (3a) PMNS angles from the eigenvectors of N with columns ordered by |eigenvalue| (the record's
ν₁, ν₂, ν₃ rule gives that order at both points); gate: the recorded angles (T1 33.9394 / 8.5977 / 42.2533°,
`SURVIVOR.md:133`; E2 33.6656 / 8.5609 / 44.8544°, `run-2026-10-24-e2-survivor.txt:17`) to 1e-3°. TM1 test: θ₁₂
against θ₁₂^TM1 = arccos(√(2/3)/cos θ₁₃), and |U_e1|, |U_μ1|, |U_τ1| against √(2/3), 1/√6, 1/√6. (3b) CSD-projection
residual: min over complex m_a, m_b and real n of ‖m − m_a (0,1,1)(0,1,1)ᵀ − m_b (1,n,n−2)(1,n,n−2)ᵀ‖_F / ‖m‖_F
(and the flipped vector), m = N for T1 and m = N^{1/2} for E2, record row labelling; also the minimum over all 6
row labellings (look-elsewhere). Gates: an exact CSD(3) matrix projects to residual < 1e-8 with n = 3 recovered;
every residual ≥ the rank-2 bound σ₃/‖m‖_F (Eckart–Young: σ₃ the smallest singular value).

### Post-hoc results (`ls_ratio_posthoc.py`, `run-2026-10-25-posthoc.txt`, exit 0, 24 gates PASS, 6 s)

**Gates.** The 8 intervals reproduce `run-2026-10-25.txt` Part 1 to 6e-6. MC = exact cover measure for the random-r
null (0.45794 vs 0.45757; 0.25471 vs 0.25542). m_ββ = m_b exactly in all six refits. An exact CSD(3) matrix projects
to residual 5.1e-10 with n = 2.99999999. Both survivors' angles reproduce the record to 1e-4° (T1 33.9394 / 8.5977 /
42.2533; E2 33.6656 / 8.5609 / 44.8544). Every projection residual is at or above its rank-2 bound.

**(1) The candidate and the grammar null.** κ_def/√6 = 0.09905662 is in G(C) and lies inside **all 8** 1σ intervals.
Read aloud: kappa-def over root six equals 0.09905662. It is the only member of G(C) in any interval (2 to 3 members
with κ = 0.24 added). |G(C)| = 199 distinct values (raw 392 = 16 seeds + 136 products + 240 quotients).

| Null (primary target: normal η⁺ NO IC19) | P(≥ 1 member inside) |
|---|---|
| (1b) random r_best, log-uniform on [log₁₀ min C, 0] = [−4.92, 0] | 0.458 |
| (1b) random r_best, log-uniform on [log₁₀ min G(C), 0] = [−9.84, 0] | 0.255 |
| (1c) random 16-sets closed under the same grammar | 0.544 (se 0.004); any of the 8 intervals 0.653 |

**So the hit is what the grammar gives by chance, about half the time.** It is not evidence of a relation.

**(2) Refits, LS CSD(3) normal, r = κ_def/√6, all six NuFIT observables.**

| Model | IC19: χ² / dof, p | IC24: χ² / dof, p |
|---|---|---|
| (2a) η = 2π/3 fixed, 1 parameter (m_a) | 14.868 / 5, 0.0109 | 10.461 / 5, 0.0632 |
| (2b) η free, 2 parameters | 14.779 / 4, 0.0052 | 7.306 / 4, 0.1206 |
| (2c) baseline: η = 2π/3, r free, 2 parameters | 13.818 / 4, 0.0079 | 9.422 / 4, 0.0514 |

The largest χ² term in every row is θ₂₃ (10.30 in (2a) IC19; 5.34 in (2a) IC24): the model gives θ₂₃ ≈ 45.6°
against NuFIT's 48.5° (IC19) and 43.3° (IC24). The cost of fixing r at κ_def/√6 is row (2a) minus row (2c), with one dof gained.

(2a) predictions: θ₁₂ 34.354°, θ₁₃ 8.501°, θ₂₃ 45.612°, δ 272.70°; m₁ = 0, m₂ 8.558 / 8.523 meV, m₃ 50.421 / 50.209 meV
(IC19 / IC24); Σm 0.05898 / 0.05873 eV, **allowed** by DESI DR2 ΛCDM (< 0.0642), DESI w₀w_aCDM (< 0.163) and Planck
2018 (< 0.12); m_ββ 2.669 / 2.658 meV. Read aloud: Σm (sigma m, the sum of the three neutrino masses) equals m₂ plus
m₃ (m-two plus m-three), because m₁ (m-one) is zero; m_ββ (m-beta-beta, the effective neutrinoless double-beta mass)
equals the absolute value of the e-e entry of m_ν, which in this form equals m_b. These are the LS benchmark's
predictions with one more number pinned. The physics inputs n = 3 and η = 2π/3 are King's S₄ × Z₃ × Z₃′.

**(3) Survivors.** Neither is TM1. The TM1 line is θ₁₂^TM1 = arccos(√(2/3)/cos θ₁₃). Read aloud: theta one-two TM1
equals the arc-cosine of root two-thirds over the cosine of theta one-three.

| | θ₁₂ − θ₁₂^TM1 | \|U_e1\|, \|U_μ1\|, \|U_τ1\| (TM1: 0.8165, 0.4082, 0.4082) | CSD residual (rank-2 bound) | best n |
|---|---|---|---|---|
| T1 | −0.393° | 0.8203, 0.4967, 0.2836 | 0.2756 (0.1797) | 0.0002 (flipped) |
| E2 | −0.675° | 0.8230, 0.3056, 0.4788 | 0.4897 (0.4846) | 0.951 |

The residual is ‖m − m_CSD‖_F / ‖m‖_F, minimised over complex m_a, m_b and real n. Read aloud: the norm of m minus the
best CSD matrix, over the norm of m, where ‖·‖_F (the Frobenius norm) is the root of the sum of squared entries. The
minimum over all 6 row labellings is the same as with the record labelling (0.2756, 0.4897). The best CSD fit to E2 is
almost exactly the best rank-2 fit: E2 is far from LS because its spectrum is quasi-degenerate and full rank, not
because of the vector directions. T1's best n ≈ 0 is not CSD(3) either.

**Normalisation caveat (adversary obj 9, added after the run, no rerun).** The 1/√6 in κ_def/√6 is the
normalisation of the democratic direction H* = (J − 𝟙)/√6, chosen so that Tr(H*²) = 1
(`flavor-sector-modifications/validate_modifications.py:10,133`). Read aloud: H-star equals J (the all-ones matrix)
minus 𝟙 (the identity), over root six, so that the trace of H-star squared is one. In the survivors the strength
r multiplies H*, so any rescaling of H* is absorbed into r. The 1/√6 is therefore a convention, not a fixed number of
the triple. The same holds for the C-dem members 1/√6, 2/√6 and det H* = 2/6^{3/2}: each depends on that normalisation.
Only 1/2 and 1/3 (ratios and invariant identities) do not. A hit that uses a C-dem factor, as κ_def/√6 does, carries
that dependence on top of the chance-level null above.

**Post-hoc interpretation.** *Shows:* κ_def/√6 sits inside the 1σ LS ratio interval. A grammar of products and
quotients of two members of C gives such a hit with probability 0.25–0.54, so it is chance-level. LS with that r
and η = 2π/3 is a 1-parameter model (plus King's discrete inputs). It fits NuFIT 6.0 at p 0.011 (IC19) and 0.063
(IC24), and pinning r adds little χ² over the r-free baseline (rows 2a vs 2c). Its Σm ≈ 0.059 eV passes every bound here. The survivors are neither TM1
nor CSD-shaped (residual 0.28 / 0.49). *Does not show:* any mechanism linking √(m_μ/m_τ) to m_b/m_a. It is
Koide-class numerology (adversary obj 6): κ is itself a charged-lepton mass-ratio fit relocated, not removed. It also
does not show that the relation survives in the normalised convention (11/2 times r) or at high scale, and the
prior-art question (adversary obj 7) stays open.

## Canon disposition

None. No `content/` change. κ and D_F are canon; their use as an LS ratio was a modification, and it failed.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/ls-ratio-from-triple/ls_ratio.py           # ~20 s
python3 calculations/ls-ratio-from-triple/ls_ratio_posthoc.py   # ~6 s (post-hoc #32)
# both read theta23-littlest-seesaw/, flavor-emergence-baseline/, flavor-sector-modifications/ data
```

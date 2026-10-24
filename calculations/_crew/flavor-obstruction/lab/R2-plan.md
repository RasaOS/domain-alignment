# R2 plan — flavor-obstruction-lab

Cites `flavor-obstruction/files/brief-R2.md` (the spec per candidate) and files/R2-audit.md. Criteria (a)–(e) as in
R1-plan.md with (b) = "oriented by data other than θ₂₃, or by no continuous input". Every candidate scored on both:
near-maximal (best fit within 3.6° of 45°; 3σ inside [41.0°, 50.6°]) and which octant, against all four NuFIT 6.0 variants (IC19 48.5 vs IC24 43.3). Each topic: gate (known result reproduced) → pre-registered question with null
and refutation → validator (independent route) → adversary. One topic at a time per calculator; gates may pipeline.

Order: D7 (sum rules + D11 PART, `calculations/theta23-sum-rules/`), D8 (QLC, `theta23-qlc/`), D12 (Littlest Seesaw /
CSD(n), `theta23-littlest-seesaw/`), D9 (Haar typicality, `theta23-anarchy/`), D10 (modular fixed points,
`theta23-modular-fixed-points/`). No `theta23-max-j` topic: D11 is settled on paper (J exactly even in θ₂₃ − 45° for
every δ, octant-blind at all orders); one numerical PART in theta23-sum-rules.
Specs, gates, questions, nulls: exactly the brief's sections D7–D11.

R1 trimmed: T3b (#27) finishes with its checks; T4 = PART A only (exact 4D facts), then close; D5/D6 dropped.

## Inputs and scoring (manager, from the paper crew's files/R2-literature.md; ours: files/R2-inputs.md)
CKM PDG 2024 Eq. 12.28: sin θ₁₂ = 0.22501 ± 0.00068, sin θ₁₃ = 0.003732 (+0.000090/−0.000085), sin θ₂₃ = 0.04183
(+0.00079/−0.00069), δ = 1.147 ± 0.026 rad, J = 3.12e-5; V = R23 R13(δ) R12, V_ub = s13 e^{−iδ}.
TM1 (Albright–Rodejohann 0812.0436 Eq. 23–24; King 1701.04413 Eq. 50–51): sin²θ₁₂ = (1 − 3s13²)/(3c13²);
cos δ = −cot 2θ₂₃ (1 − 5s13²)/(2√2 s13 √(1 − 3s13²)). TM2: sin²θ₁₂ = 1/(3c13²); its cos δ form pending re-read.
QLC: Raidal hep-ph/0404046 Eq. 1; composition orders Minakata–Smirnov hep-ph/0405088 Eq. 13 (hybrid Eq. 54).
Anarchy: de Gouvea–Murayama 2003 (KS 64%), 1204.1249 (KS 44% at central, > 24% inside 3σ).
Scoring (paper theorist's correction): every NuFIT 3σ window contains 45°. Near-maximal = best fit within 3.6° of 45°
and 3σ inside [41.0°, 50.6°]; octant = which side. Never quote "3.9σ".

## D7 (+ D11 PART) `calculations/theta23-sum-rules/`
Gate: TM1 forms reproduced numerically from first principles (TM1 = TBM × R23-type rotation keeping the first TBM column;
derive sin²θ₁₂ and cos δ, match Eq. 23–24 to 1e-12); μ–τ reflection limit (T2 gate) as a special case; TM2 after re-read.
Question: with θ₁₃, δ at NuFIT 6.0 (central + δ 3σ ranges, all four variants), θ₂₃ from TM1 (and TM2), octant, inside
3σ? Joint score: θ₁₂ prediction (TM1 ≈ 0.318 vs data 0.307) + the δ–octant correlation sign. Null: random δ uniform /
random first-column-preserving rotations — fraction landing near-maximal with the right θ₁₂. (b) passes by construction;
test is (e). D11 PART (numerical confirmation only): J = A sin2θ₂₃ sin δ even in θ₂₃ − 45 for every δ; critical points
(45°, ±90°); curvature 4A|sin δ| at each variant's δ.

## Scoring correction (manager, approved plan edit 1)
Every NuFIT 3σ window contains 45°: near-maximal = best fit within 3.6° of 45° and 3σ inside [41.0°, 50.6°]; octant =
which side. No "3.9σ / 1.7σ" statement anywhere (Δχ²(45°) from the NuFIT profile is being fetched by the paper crew).

## D12 Littlest Seesaw / CSD(n) `calculations/theta23-littlest-seesaw/` (after D8)
Gate: reproduce a published best fit (arXiv:2307.13895 or 1906.11414) from the two input vectors. Question: which CSD(n)
variants land in all NuFIT windows jointly; parameter count vs observables; octant per variant. Null: same form with
random vectors. Spec: brief-R2.md, last section.

## Plan-check answers (adversary-4, files/R2-plan-challenge.md, 11 objections) — lead adopts all; supersedes earlier lines
1. Scoring per prediction, per variant: the candidate's θ₂₃ band (propagated input uncertainty) vs EACH variant's 3σ
   window, a 4-cell table; the discriminating score is the joint/2D χ² (3). The "3.6°" / union-window rule is dropped.
2. Octant: reported as the candidate's prediction, no pass/fail; per-variant Δχ²(wrong octant) added once in a capture.
3. D7 θ₂₃: score the rule's curve θ₂₃(δ) against NuFIT's 2D Δχ²(θ₂₃, δ) per variant (min Δχ² along the curve). Until
   those tables are in hand, report θ₂₃ at each variant's best-fit δ and the δ the rule needs for each window — and say
   the 1D-range test cannot fail. (Requested from the paper crew via the manager.)
4. Two verdict lines per rule: θ₁₂(θ₁₃) and θ₂₃(δ); NuFIT sin²θ₁₂ ±1σ to be sourced before "≈1σ" is written.
5. Null outside the ansatz: Haar U(3) (T3b sampler) conditioned on θ₁₃ (and θ₁₂) in 3σ; fraction with θ₂₃ in each window.
6. D8 QLC is vacuous on θ₂₃ (bimaximal puts in 45°; θ₂₃ inside every window for all δ): run as one PART of
   theta23-sum-rules testing θ₁₃ and θ₁₂ only; θ₂₃ recorded "input by ansatz, (b) fails". No theta23-qlc topic.
7. D9: gate = de Gouvea–Murayama 1204.1249's statistic exactly; BF as a curve over prior width σ ∈ [0.5°, 10°] with
   no data-taken width; verdict wording "Haar is/isn't disfavoured at p = …"; state whether mass ratios are included.
8. D10 deferred to last; before any run: count the continuous couplings left at a fixed point and what fixes them
   ((b) fails if any angle enters), pre-register ≥ 2 named models with a trials count; null = uniform τ with couplings
   refit to masses only.
9. D11: one-paragraph paper statement + the δ = ±90° test against each δ 3σ range; definition of "extremal" stated;
   curvature PART dropped (it cannot fail).
10. Trials: the full sub-hypothesis list (TM1, TM2, TM², TM³, Petcov TBM/GRA/GRB/HG, QLC orders, CSD(n) variants,
    modular models) is pre-registered in each topic with a family-wise rule (p_min × N_trials); window landing is
    never a verdict alone.
11. D12: refit each CSD(n) with θ₂₃ removed from the χ² (masses, θ₁₂, θ₁₃, δ only), report the predicted θ₂₃ band;
    parameters vs observables counted before the run.
Order now: D7 (+ D8 PART, D11 paragraph) → D12 → D9 → D10. Hand numbers in the challenge (K ≈ 2.20, θ₂₃(δ) ≈ 33/34/48/46°,
24%, 17%) are to be reproduced in a capture before quoting.

### Manager ruling on the plan check (confirms the answers above)
All eleven adopted, matching the answers above. Credit: the plan check is adversary-4's (item #37,
files/R2-plan-challenge.md = R2-adversary.md). Precisions: (3) if the 2D grids cannot be had, D7 states "θ₂₃ not testable
with 1D ranges" and reports only the δ each rule needs; (9) D11 δ test: 270° inside all four δ 3σ ranges, 90° outside.
(2) No octant pass/fail until the per-variant octant Δχ² is in a capture. Order: D7 (+ D8 PART), D12, D9; D10 last,
and only if D7/D9 show anything alive.

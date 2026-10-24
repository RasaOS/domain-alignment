Verdict: proceed with changes

R2 plan check (item #37, adversary-4). TEST DESIGN only. Sources: files/R2-plan.md, flavor-obstruction/files/brief-R2.md,
files/R2-inputs.md, NuFIT 6.0 Table 1 csvs (flavor-paper-wt/analysis/data/nufit6_{central,ranges}.csv).
All numbers below are hand-computed (my role's hook refuses python); approximate to the last digit shown. The calculator
must reproduce them in a capture before anyone quotes them. None is an orphan-number claim for canon.

## 1. The near-maximal criterion is the data's own envelope, so it cannot reject anything a mechanism predicts near 45°
Evidence: R2-plan.md "near-maximal = best fit within 3.6° of 45° and 3σ inside [41.0°, 50.6°]". 3.6 = |48.6 − 45|, the
IC19 IO best fit exactly; [41.0, 50.6] = min 3σ lo (IC19 NO) and max 3σ hi (IC19 IO) from nufit6_ranges.csv, i.e. the
UNION of the four windows. Every window contains 45° (plan's own scoring correction). So exact-45° rules (μ–τ
reflection, bimaximal, TBM) pass by construction, and the criterion is written as a property of data (best fit, 3σ
band), not of a candidate's prediction (a point, or a band from propagated inputs). How a prediction is scored is
undefined. The plan also says "against all four variants", which conflicts with the union window: 50.3° is inside the
union but outside IC24 NO [41.3, 49.9].
Cheaper/safer: one scoring rule per prediction: (i) the prediction's θ₂₃ band (from propagated input uncertainties) vs
EACH variant's 3σ window separately, reported as a 4-cell table; (ii) the discriminating score is the joint χ² (item 3),
not window membership. Drop the "3.6°" threshold: it is fitted to the data, not to a hypothesis.

## 2. The octant has no ground truth to score against; a pass/fail on it is decided by which variant you pick
Evidence: nufit6_central.csv: NO IC19 48.5 (upper), NO IC24 43.3 (lower); both IO variants upper (48.6, 47.9). Header:
IC19 NO Δχ²=0.6 (IO best), IC24 NO best (IO Δχ²=6.1). So "the octant" depends on dataset AND ordering, and the plan has
no Δχ²(wrong octant) per variant (not in either csv; the plan says Δχ²(45°) is "being fetched"). Any candidate that
picks an octant scores 1–1 or 2–2 on the NO pair by arithmetic. The brief's line 11 "3.9σ / 1.7σ" is still in
brief-R2.md:11 although the plan forbids it.
Cheaper/safer: report the octant as the candidate's prediction with NO pass/fail, plus the per-variant Δχ² between
octants once fetched. No verdict may rest on octant agreement until that Δχ² is in a capture.

## 3. D7 feeds δ as an input with its 3σ range and asks if θ₂₃ lands in the 3σ window: two 1D projections of a correlated 2D fit, and it always says yes
Evidence (TM1, AR Eq. 24, exact form cos δ tan2θ₂₃ = −K, K = (1−5s₁₃²)/(2√2 s₁₃√(1−3s₁₃²)) ≈ 2.20 at θ₁₃ = 8.52°):
|tan2θ₂₃| ≥ K ⇒ θ₂₃ ∈ ~[32.8°, 57.2°] over all δ. θ₂₃ ∈ [41.0, 50.6] ⇔ cos δ ∈ ~[−0.31, +0.44] ⇔ δ ∈ ~[64°,108°] ∪
[252°,296°], ~24% of uniform δ. At each variant's best-fit δ: NO IC19 δ=177 → θ₂₃ ≈ 33°; NO IC24 δ=212 → ≈ 34°;
IO IC19 δ=285 → ≈ 48°; IO IC24 δ=274 → ≈ 46°. So TM1 is ~10° outside the window at both NO best fits, yet the
δ 3σ ranges (NO IC19 [96, 422], NO IC24 [124, 364]) both contain [252, 296], so "inside 3σ for δ in its 3σ range" is
yes for every variant. The test as worded passes TM1 everywhere and hides that TM1 at the NO best fit is badly off.
Cheaper/safer: score the TM1 (and TM2) curve θ₂₃(δ) against the NuFIT 2D Δχ²(θ₂₃, δ) map per variant (NuFIT publishes
the χ² tables; the paper crew fetches them), report min Δχ² along the curve vs the global minimum. If the 2D tables
cannot be had, say the D7 θ₂₃ test is not possible with 1D ranges and report only the δ the rule needs.

## 4. D7's "joint θ₁₂" score does not sharpen the θ₂₃ test; it is a separate, independent test of the TM ansatz
Evidence: TM1 sin²θ₁₂ = (1−3s₁₃²)/(3c₁₃²) depends on θ₁₃ only (AR Eq. 23): ≈ 0.318 at θ₁₃ = 8.52° vs data
sin²33.68° ≈ 0.3075. TM2 (AR Eq. 15) ≈ 0.341. The δ–θ₂₃ relation is untouched by θ₁₂. Joining them in one score lets
a good θ₁₂ prop up a bad θ₂₃ (or the reverse). Whether 0.318 is ~1σ depends on NuFIT's sin²θ₁₂ error, which is not
in our csvs.
Cheaper/safer: two separate verdict lines per rule: θ₁₂(θ₁₃) and θ₂₃(δ). Put NuFIT's sin²θ₁₂ ±1σ into R2-inputs with
a source before anyone writes "≈1σ".

## 5. D7's second null ("random first-column-preserving rotations") is the TM1 family itself, not a null
Evidence: AR Eq. 25: U_TM1 = U_TBM R₂₃(θ;ψ), every first-column-preserving unitary. A random member with θ set by θ₁₃
is a random ψ, i.e. a random δ: the same as null 1. The null samples the hypothesis.
Cheaper/safer: the null must lie outside the ansatz: Haar U(3) (T3b's sampler, already gated) conditioned on θ₁₃
(and θ₁₂) inside 3σ; report the fraction with θ₂₃ in each variant window. By my Haar estimate below (item 7) that
base rate is ~17%, against TM1's ~24% over uniform δ. A rule that only beats random by 24% vs 17% is not sharp.

## 6. D8 (QLC) cannot fail on θ₂₃: bimaximal puts in 45° by hand and every composition order keeps θ₂₃ inside the window for every δ
Evidence: R2-inputs MS Eq. 36 (order 1): D₂₃ = ½sin²θ_C + cos²θ_C|V_cb|cos δ ≈ 0.025 ± 0.040 ⇒ sin²θ₂₃ ∈ ~[0.435,
0.515] ⇒ θ₂₃ ∈ ~[41.3°, 45.8°]. MS Eq. 47 (order 2): D₂₃ = cos θ_sun|V_cb|cos δ ≈ ±0.035 ⇒ θ₂₃ ∈ ~[43.0°, 47.0°]. Both
lie inside every NuFIT window for ALL δ. The plan's null ("random corrections with CKM angle sizes") applied to
bimaximal lands there too, so model and null agree and the null tests nothing. For (b): the orientation comes from the
bimaximal ansatz (θ₂₃ = 45° as input), which R1 already showed cannot come from (H_e, H_ν); QLC moves it by
≤ θ₂₃^CKM ≈ 2.4°.
Cheaper/safer: run D8 as a θ₁₃ and θ₁₂ test only (MS Eq. 45 gives θ₁₃ ≈ 1.2° for order 2: the known failure) and
record θ₂₃ as "input by ansatz, (b) fails". This is hours, not a topic: one PART inside theta23-sum-rules.

## 7. D9: "Haar not disfavoured ⇒ no mechanism required" is decided before the run, and the Bayes factor's alternative prior is fitted to the data
Evidence: under Haar sin²θ₂₃ is flat (brief line 35), so P(θ₂₃ ∈ [41.0, 50.6]) = sin²50.6° − sin²41° ≈ 0.597 − 0.430 ≈
0.17. Near-maximal is a 1-in-6 event under Haar: no single-angle test will disfavour it, and the published KS values
(64%; 44% at central, > 24% in 3σ: R2-inputs) say the same. The "μ–τ-reflection-centred prior, width from the D2
breaking size" takes its width from the measured deviation of the data from 45° (R1 T2 record): data used twice. A
Bayes factor against a point-free Haar is set by that width (Lindley): narrow enough wins, wide enough loses, so the
result is the width choice. "Not disfavoured" with four observables is low power, not evidence of no mechanism.
The brief does not name the statistic (KS over what sample? de Gouvea–Murayama's construction must be reproduced
exactly).
Cheaper/safer: pre-register (i) the statistic exactly as in 1204.1249 (gate = their number), (ii) the BF as a curve
over prior width σ ∈ [0.5°, 10°], not one number, with the width NOT taken from data, (iii) the verdict wording
"Haar is/isn't disfavoured at p = …" with "no mechanism is required" written only as the reading of that number.
Also state whether Haar includes the mass-ratio Δm²₂₁/Δm²₃₁ (anarchy's other known weakness); I don't know whether
1204.1249 included it: check.

## 8. D10: "NO continuous input" is false for modular models, and one model at three fixed points has no look-elsewhere control
Evidence: brief-R2.md:44 claims the fixed points carry no continuous input. Modular models at fixed τ still have
continuous Yukawa/superpotential coupling ratios fitted to the charged-lepton masses and, in the published fits,
to the mixing data, θ₂₃ included (my recollection of Feruglio 1706.08749 and the NPPT papers: unverified; literature
must confirm from the PDFs). The model space is large (level N = 2..5+, weights, representation assignments, several
moduli); "one published model" is a pick from it, and it was published because it fits θ₂₃: selection bias. My
recollection (unverified) is that viable modular models need τ NEAR, not AT, a fixed point (NPPT 2021, residual
symmetry and hierarchies).
Cheaper/safer: (i) count the continuous couplings left at the fixed point and which observables fix them, BEFORE the
run; if θ₂₃ or any angle enters that fit, (b) fails for that model; (ii) pre-register the model list (≥ 2 models,
named) and score with a trials count; (iii) null = τ uniform in the fundamental domain WITH the couplings refit to
masses only, not with the published couplings. D10 is last and heaviest: defer it until D7/D9 show anything alive.

## 9. D11: maximal J says nothing about θ₂₃ (tautology) and its only real prediction (δ = ±90°) is in tension with one NO best fit
Evidence: J = s₁₂c₁₂s₁₃c₁₃²·s₂₃c₂₃·sin δ, s₂₃c₂₃ = ½ sin2θ₂₃ is even about 45° for every parametrization choice: the
θ₂₃ extremum is the parametrization, not physics (plan itself: "octant-blind at all orders"). "Extremal" is undefined:
extremal in θ₂₃ at fixed (θ₁₂, θ₁₃, δ) is trivially 45°; extremal over all of U(3) is trimaximal, J_max = 1/(6√3)
≈ 0.096, vs the data's |J|_max ≈ 0.033 (s₁₂c₁₂ ≈ 0.461, s₁₃c₁₃² ≈ 0.145, s₂₃c₂₃ ≈ 0.496), so the data point is not
at the global maximum. At NO IC19 δ = 177°, sin δ ≈ 0.05: J at the best fit is ~5% of its max, near CP-conserving.
Cheaper/safer: state the definition (which variables vary, which are held at data) in the record, keep D11 as the
one-paragraph paper statement plus the δ test (is δ = ±90° inside each variant's δ 3σ range: 270° yes for all four;
90° outside NO IC19 [96, ...] and others), and drop the curvature PART: it can't fail.

## 10. Across D7–D12 there are ~15+ sub-hypotheses scored on ~4 windows with no trials correction
Evidence: TM1, TM2, TM², TM³ (R2-inputs (2)), Petcov TBM/GRA/GRB/HG (R2-inputs Eqs. 31–35), two QLC orders × phase
conventions, CSD(n) variants, modular fixed points × models, each against 4 NuFIT variants. With a Haar base rate of
~17% per window (item 7) and TM-type rules at ~24%, several will "land inside 3σ" by chance.
Cheaper/safer: pre-register the full list and a family-wise rule (e.g. report p_min × N_trials) in R2-plan before
the first run; "a rule landed in the window" is never a verdict on its own.

## 11. D12: the published Littlest-Seesaw best fits use θ₂₃ in the χ², so reproducing them and then scoring θ₂₃ is circular
Evidence: brief-R2.md:62 quotes predictions "sin²θ₂₃ ~ 0.451–0.544 by variant": that range spans both octants and
~±2.6° about 45°, inside every window. The LS has continuous inputs (m_a, m_b, phase η) fitted to the global data
(θ₂₃ included, as I understand the papers; the gate will show it). The gate (reproduce 2307.13895) is right; the
question as written repeats the fit.
Cheaper/safer: refit each CSD(n) with θ₂₃ removed from the χ² (masses, θ₁₂, θ₁₃, δ only) and report the predicted
θ₂₃ band; count parameters vs observables in the record before the run.

## Blast radius
Lab topics only (calculations/theta23-sum-rules, -qlc, -anarchy, -modular-fixed-points, -littlest-seesaw); no canon
until the ingestion protocol. Who notices: the paper crew, whose R2 section is drafted "as results land" (brief:57).
A window-membership "pass" (items 1, 3, 6) copied into the paper would be the visible failure. brief-R2.md:11 still
carries the forbidden "3.9σ / 1.7σ": any artifact copying the brief inherits it. Extra fetches the changes need
(paper crew): NuFIT 2D Δχ²(θ₂₃, δ) tables, octant Δχ² per variant, sin²θ₁₂ ±1σ, modular coupling counts.

## Assumptions
- That 1D 3σ windows suffice to score a δ-dependent rule (false: item 3).
- That near-maximal is a discriminating observable (it is the base rate ~17% under Haar; item 7).
- That the octant is a datum (it is variant- and ordering-dependent; item 2).
- That fixed points mean no continuous input (item 8; to be verified from the PDFs).
- That published fits (modular, LS) are predictions of θ₂₃ (they fitted it; items 8, 11).
- That my hand numbers are right: unverified by a run; the calculator's gate must reproduce K ≈ 2.20, the θ₂₃(δ)
  values, and the 24% / 17% fractions.

## What would change the verdict
- To `proceed`: the plan adopts per-variant scoring with a defined prediction band (1), octant reported without
  pass/fail (2), the 2D-χ² test or an explicit "not testable" for D7 θ₂₃ (3), a null outside each ansatz (5, 6), the
  D9 BF as a width curve with a data-free width (7), and a pre-registered trials list (10).
- To `stop` (for a candidate): D8 θ₂₃ is confirmed vacuous by its gate (θ₂₃ inside every window for all δ): run it
  as θ₁₃/θ₁₂ only or drop it; D10 if the literature shows no viable model exactly at a fixed point with couplings fit
  to masses only.
- My hand numbers off by enough to move a conclusion (e.g. TM1 at the NO best-fit δ inside the window): items 3 and
  5 fall.

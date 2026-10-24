---
topic: theta23-anarchy
title: "Is the measured lepton mixing typical of a Haar-random U(3) (anarchy), and how does Haar compare with a μ–τ-reflection-centred prior? (R2-D9)"
question: "GATE (item #41): does our Haar U(3) sampler and our code reproduce de Gouvêa–Murayama's anarchy KS statistic exactly — the measure (hep-ph/0301050 Eqs 8–9, arXiv:1204.1249 Eq 3), the statistic (0301050 Eqs 6, 10–15, 18; 1204.1249 Eqs 4–9) and their numbers (64% in 2003; ε₃ = 0.054, 44% in 2012; > 24% inside 3σ; CKM < 6e-6)? QUESTION (pre-registered below, not run): with NuFIT 6.0, what is the Haar p-value of the measured angles under that statistic, per variant, and what is the Bayes factor of a μ–τ-reflection-centred prior over Haar as a curve in the prior width?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-6, item #41)
authors: [CKR (direction), Claude (calculator-6, implementation)]
status: ongoing (gate complete; scored run done for the runnable part: best-fit p_H on NuFIT 6.0, BF curve on Valencia 2020 grids; 3σ-box p_H done on NuFIT 6.0 Table 1 ranges, item #54)
version-context: "v0.27.1 → none (lab provenance only)"
scripts: [anarchy_gate.py, anarchy_scored.py, validate-anarchy.py, anarchy_challenge.py, anarchy_box.py]
runs: [run-2026-10-23.txt, run-2026-10-23-scored.txt, run-2026-10-23-validate.txt, run-2026-10-23-challenge.txt, run-2026-10-23-box.txt]
requires: [python3, numpy, scipy]
ground-truth: [Haar U(3) moments E|U_ij|² = 1/3, E|U_ij|⁴ = 2/(n(n+1)) = 1/6; bi-invariance of Haar; de Gouvêa–Murayama hep-ph/0301050 Eqs 6, 8–16, 18 and text (64% at sin²θ₁₃ = 0.05; CKM < 6e-6 from its Table I); de Gouvêa–Murayama arXiv:1204.1249 Eqs 3–9 and text (ε₃ = 0.054, P₃ᴷˢ = 44% at its Eq 2; > 24% inside 3σ, Fig 1); Schwetz–Tórtola–Valle arXiv:1108.1376v3 Table 1 (3σ ranges); Daya Bay arXiv:1203.1669 abstract (sin²2θ₁₃ = 0.092 ± 0.016 ± 0.005); the product-of-uniforms CDF vs scipy quadrature; scored run: Valencia 2020 grid checksums and nodes, evidence integrator vs closed forms (Gaussian L × truncated-normal prior; Gaussian L × Haar sin 2θ), prior normalizations]
verdict: "GATE PASSED except one figure read-off: the statistic is reproduced exactly (64% → 0.6373, ε₃ 0.054478, 44% → 0.4437, CKM max 5.89e-6 < 6e-6) and is exactly a Haar p-value (MC fraction = P₃ᴷˢ within 4 se at four ε); dGM12's '> 24% inside 3σ' is NOT reproduced under our reading of its unlabelled Fig 1 edges (box minimum 0.2275; 24% needs a sin²θ₁₃ edge ≥ 0.0120). Statistic = three angles only, phases marginalized, no mass ratio, octant-blind. SCORED (item #45, reading revised #51): Haar is not disfavoured on the three-angle dGM statistic (p = 0.41–0.43: 0.410 / 0.427 / 0.412 / 0.419 at the NuFIT 6.0 NO IC19 / NO IC24 / IO IC19 / IO IC24 best fits); that statistic cannot detect closeness of θ₂₃ to 45° (exact 45° gives p_H 0.439–0.443); the Haar probability of θ₂₃ being this close to 45° is 0.122 / 0.059 / 0.125 / 0.101 (information, post hoc, not a registered trial). Known result (dGM12, 44% on 2012 data), reproduced and updated. The BF (Valencia 2020 2D χ², an unregistered substitution for NuFIT 6.0) is kept out of the verdict. 3σ box (item #54, NuFIT 6.0 Table 1 independent 3σ ranges of sin²θ₁₂, sin²θ₁₃, θ₂₃): p_H ∈ [0.3526, 0.4847] (IC19 NO), [0.3547, 0.4868] (IC19 IO), [0.3583, 0.4859] (IC24 NO), [0.3621, 0.4880] (IC24 IO): Haar is not disfavoured on the dGM statistic anywhere in the box (min p = 0.353); the box maximum sits at θ₂₃ = 45°, the same blindness."
canon: [none — lab provenance; draws on theta23-majorana-phase (μ–τ reflection fixes θ₂₃ = 45°, δ = ±90°, θ₁₂ and θ₁₃ free), theta23-sum-rules (PDG constructor and extract(), N_trials list), theta23-harmonic-frame (Mezzadri QR sampler, real case)]
register: rigorous (numerical validation) for the gate; the scored question is not run
---

# Is the measured lepton mixing typical of a Haar-random U(3)? (R2-D9)

## Question

R2 asks whether anything orients θ₂₃. D9 is the null of all of them: **anarchy** — U_PMNS a random draw from
the Haar measure on U(3), no organizing principle (de Gouvêa–Murayama, hep-ph/0301050 = dGM03; arXiv:1204.1249 =
dGM12). If the data are typical under Haar, the data do not by themselves demand an orientation mechanism.

Per files/R2-plan.md, plan-check answer 7 (adversary-4, files/R2-plan-challenge.md §7) and the manager ruling, this
item is the **gate** (reproduce dGM's statistic exactly, with the inputs they used; state whether the mass ratio is
in it) and the **pre-registration** of the scored question. No NuFIT 6.0 number is computed here.

## Method

`anarchy_gate.py`, five blocks, one capture.

- **G0 sampler.** Haar U(3) by QR of a 3×3 complex Gaussian with the Mezzadri phase fix (diag(R)/|diag(R)| folded
  into Q): the complex form of T3b's O(3) sampler (`theta23-harmonic-frame/harmonic_frame_gate.py:56`) and the same
  construction D7 used (`theta23-sum-rules/sum_rules_gate.py:320`). 10⁶ draws. The T3b sampler itself is SO(3) Haar
  and cannot be reused for U(3); it is cited, not imported. PDG angles extracted vectorized from moduli and
  J = Im(U_e1 U_μ2 U*_e2 U*_μ1), cross-checked against D7's scalar `extract()` (loaded from its script by `ast`,
  functions only, not copied).
- **G1 closed forms.** For independent uniforms, Prob(u₁u₂ ≤ e) = e(1 − ln e) and Prob(u₁u₂u₃ ≤ e) =
  e(1 − ln e + ½ ln² e), vs `scipy.integrate.quad`.
- **G2 dGM03.** The one-variable KS step (Eq 6: P(D ≥ D₀) = 2(1 − D₀), i.e. P(x₀) = 2 min(x₀, 1 − x₀) for a flat x),
  the three D-functions (Eqs 10–12), their product ε₀ (Eq 13), Eq 15, the Eq 16 coefficient, the 64% at the CHOOZ
  bound, the CKM bound from Table I, and Eq 18.
- **G3 dGM12.** ε₃ (Eq 5) and P₃ᴷˢ (Eq 4) at its Eq 2 central values; the "> 24% inside 3σ" read-off of Fig 1 with
  sin²θ₁₂, sin²θ₂₃ over STV11 Table 1 3σ (0.27–0.36; 0.39–0.64) and sin²θ₁₃ over the Daya Bay 3σ lines; P₂ᴷˢ
  (Eqs 6–9) at central, informational.
- **G4 end to end.** The fraction of Haar draws whose own ε(U) = Π 2 min(x, 1 − x) over x ∈ {sin²θ₁₂, cos⁴θ₁₃,
  sin²θ₂₃} is ≤ ε₀, vs P₃ᴷˢ(ε₀), at four ε₀; KS of ε(U) against the CDF P₃. This fixes what the statistic is: a
  Haar p-value with "more unusual" = smaller ε.

## Ground truth & validation

All from `run-2026-10-23.txt` (exit 0, "ALL CHECKS PASS").

| Check | Ground truth | Result |
|---|---|---|
| E\|U_ij\|², E\|U_ij\|⁴ (9 entries) | 1/3, 1/6 | max dev 1.51e-4, 1.39e-4 (5 se 1.18e-3, 9.87e-4) |
| Unitarity of draws | 1 | 2.0e-15 |
| sin²θ₁₂, cos⁴θ₁₃, sin²θ₂₃, δ flat (dGM12 Eq 3) | uniform | KS p = 0.803, 0.947, 0.540, 0.866 |
| Pairwise correlations of the four | 0 | max \|r\| 1.78e-3 (5/√N = 5.0e-3) |
| Bi-invariance V U W | same law | min KS p 0.140 |
| Vectorized extraction vs D7 `extract()` | equal | 3.9e-14 (2000 draws) |
| P₂, P₃ closed forms vs quadrature | equal | 4.2e-16, 1.9e-16 rel |
| dGM03 Eq 13 = Eqs 10–12 via Eq 6 | identity | 2.3e-14 rel |
| dGM03 Eq 16 coefficient | 2.4 | 2.400000000000000 |
| dGM03 64% at sin²θ₁₃ = 0.05 | 64% | ε = 0.117000, P = 0.6373 |
| dGM03 CKM (Table I 90% box) | < 6e-6 | max (upper corner) 5.891e-6; lower corner 1.314e-6 |
| dGM03 Eq 18 = 2 min(c₁₃⁴, 1 − c₁₃⁴) | identity | 1.4e-16 |
| dGM12 ε₃ at (0.312, 0.52, 0.023) | 0.054 | 0.054478 |
| dGM12 P₃ᴷˢ there | 44% | 0.4437 |
| Haar MC fraction vs P₃ᴷˢ | equal | 0.44398 vs 0.44366; 0.63696 vs 0.63734; 0.22700 vs 0.22749; 0.16181 vs 0.16209 (all < 4 se) |
| ε(U) CDF = P₃ (KS, 10⁶) | P₃ | p = 0.850 |

**Not reproduced: dGM12 "P₃ᴷˢ > 24% inside the 3σ region".** The minimum of P₃ᴷˢ over the box is at the corner
(smallest sin²θ₁₂, sin²θ₂₃ farthest from ½, smallest sin²θ₁₃). With STV11 3σ (0.27, 0.64 → folded 0.36) and the
Daya Bay 3σ edge read as 0.023 − 3(0.004) = 0.011, P₃ᴷˢ = **0.2275**. Readings from the capture:

| sin²θ₁₃ edge | corner P₃ᴷˢ |
|---|---|
| 0.010 | 0.2144 |
| 0.01054 (Daya Bay sin²2θ₁₃ 3σ, stat ⊕ syst) | 0.2215 |
| 0.011 | 0.2275 |
| 0.012 | 0.2400 |
| edge giving exactly 24% | 0.01200 |
| 0.011, s23² edge 0.39 unfolded | 0.2390 |

dGM12 Fig 1's dotted Daya Bay lines carry no numbers and the paper does not state the edges. I do not know which
reading they used; 24% follows if their lower sin²θ₁₃ line sits at ≥ 0.0120. The formula and the two stated-input
numbers (44%, 64%) reproduce, so this is a figure-input ambiguity, not a disagreement with the statistic. It is
recorded, not resolved.

**What the statistic contains** (answer to plan-check 7's question). Three mixing angles only, through the flat
variables sin²θ₁₂, cos⁴θ₁₃, sin²θ₂₃. δ, the Majorana phases and the unphysical phases are marginalized (dGM12,
below Eq 5; dGM03 below Eq 9). **No mass or mass-ratio input**: Δm²₂₁/Δm²₃₁ is not part of it (dGM03: "We have
nothing to say about the value of the neutrino masses. The hypothesis we tested is that the MNS matrix is
'random', independent of whether the masses are degenerate, partially degenerate or hierarchical"). θ₂₃ enters as
min(sin²θ₂₃, cos²θ₂₃) (dGM12 Eq 5): **octant-blind by construction**.

## Key results (gate)

| Quantity | Value |
|---|---|
| dGM03 P(KS) at sin²θ₁₃ = 0.05, (0.3, 0.5) | 0.6373 |
| dGM03 P_1d at sin²θ₁₃ = 0.05 | 0.1950 |
| dGM03 CKM max over Table I box | 5.891e-6 |
| dGM12 ε₃, P₃ᴷˢ at Eq 2 | 0.054478, 0.4437 |
| dGM12 P₂ᴷˢ (12,23), (12,13), (13,23) at Eq 2 | 0.9060, 0.2196, 0.3002 |
| dGM12 P₃ᴷˢ over 3σ box: min (our reading) / max | 0.2275 / 0.5928 |

## Pre-registration of the scored question (written before any NuFIT 6.0 number is computed)

**Statistic (primary, exactly dGM12 Eqs 4–5).** p_H(v) = P₃ᴷˢ(ε₃) with ε₃ = 2 sin²θ₁₂ · 2 min(sin²θ₂₃, cos²θ₂₃) ·
2 (1 − cos⁴θ₁₃), evaluated at each NuFIT 6.0 variant v ∈ {NO IC19, NO IC24, IO IC19, IO IC24} best fit (θ₁₂, θ₁₃,
θ₂₃ from the NUFIT table in `theta23-harmonic-label/t3_question.py`), and its minimum and maximum over the variant's
3σ box (independent ranges, as dGM12 Fig 1). The box needs NuFIT 6.0 θ₁₂ and θ₁₃ 3σ ranges: **not in our inputs**
(the same request D7 made); until they are relayed, only the best-fit cells and the θ₂₃-window edges are run.
No other statistic is scored: the δ-inclusive four-variable form, P₂ᴷˢ pairs and any mass-ratio extension are
**not** run as tests (each would be a new trial). P₂ᴷˢ(θ₁₃, θ₂₃) may be printed as information, labelled so.

**Verdict wording.** Per variant: "Haar is disfavoured at p = …" if p_H(v) < 0.05, else "Haar is not disfavoured
at p = …". The four cells are reported together; none is chosen. "No orientation mechanism is required by the data"
is written only as the reading of that number, with the low-power caveat attached: under Haar sin²θ₂₃ is flat, so
near-maximal θ₂₃ is about a 1-in-6 event (D7 capture: 0.1667) and the statistic is octant-blind; "not disfavoured"
is absence of evidence against Haar, not evidence for it.

**Bayes factor (curve, not a number).** H_A = Haar: flat in sin²θ₁₂, cos⁴θ₁₃, sin²θ₂₃, δ. H_R(σ) = μ–τ-reflection-
centred: same flat priors on sin²θ₁₂ and cos⁴θ₁₃ (reflection leaves θ₁₂ and θ₁₃ free:
`theta23-majorana-phase`, Grimus–Lavoura hep-ph/0305309), θ₂₃ ~ N(45°, σ) truncated to [0°, 90°], δ ~ ½[N(90°, σ) +
N(270°, σ)] wrapped on the circle. Likelihood L = exp(−Δχ²/2) from NuFIT 6.0, per variant: the 2D Δχ²(θ₂₃, δ) table
if relayed, else the product of the 1D θ₂₃ and δ profiles (assumption stated in the capture, as dGM12 did for
angles). θ₁₂, θ₁₃ cancel exactly between H_R and H_A (identical priors, likelihood factorized). Reported:
BF_RA(σ) = ∫L p_R / ∫L p_A on σ ∈ [0.5°, 10°] (grid 0.5° steps, plus 0.5/1/2/3/5/7/10 tabulated), two lines:
(i) joint (θ₂₃, δ), primary; (ii) θ₂₃ only (δ flat in both), secondary. σ is **not** taken from data or from
the D2 breaking size (plan-check 7: that would use the data twice); no single σ is singled out, and no
"preferred width" is read off the curve. Lindley's point is written next to the curve: for small σ the BF is set
by the data's distance from (45°, ±90°), for large σ it tends to 1, so the curve shows the dependence and not a
verdict.

**Ground truth for the scored run.** The gate above (statistic, closed forms, MC = P₃ᴷˢ). The BF integrator is
validated first against a closed case: Gaussian L in θ₂₃ with a Gaussian prior, BF in closed form, to 1e-6.

**Refutation / what would change the reading.** Haar is disfavoured on this statistic only if p_H < 0.05; that
would make "no mechanism required" false as a reading. The BF curve cannot refute either hypothesis; it is reported
whole.

**Trials entry (R2 family-wise rule, plan-check 10).** D9 contributes **N_trials = 1**: the single hypothesis
"Haar" scored by the single pre-registered statistic. The four NuFIT variants are data versions reported as a
4-cell table, not trials. The BF curve has no threshold and is not a trial. Combined R2 count (D7: 10, plus D12,
D10 lists) is reported in the R2 summary with p_min × N_trials.

## Scored run, runnable part (item #45): `anarchy_scored.py`, `run-2026-10-23-scored.txt`

Run as pre-registered above, after the gate. Two data sources, kept apart:
- **(1) p_H** on the NuFIT 6.0 best fits (θ₁₂, θ₁₃, θ₂₃) from the relayed table (`theta23-harmonic-label/t3_question.py`
  NUFIT), statistic = dGM12 Eqs 4–5 loaded from `anarchy_gate.py` by `ast`.
- **(2) BF curve**: every number here is **"Valencia 2020 2D χ², not NuFIT 6.0"**: Zenodo 4726908, de Salas et al.
  arXiv:2006.11237, files and provenance in `calculations/theta23-sum-rules/data/valencia-2020/` (PROVENANCE.md;
  checksums verified by the script). NuFIT 6.0 grids were not obtainable. Valencia has two orderings (NO, IO), each
  Δχ² relative to its own minimum; it has no IC19/IC24 split. Joint line: 2D `sq23-del-{NO,IO}` grid (101 × 51, δ step
  7.2°, interpolator from `sum_rules_d7_scored.py`, linear); θ₂₃-only line: 1D `sq23` profile, δ flat in both. L = 0
  outside sin²θ₂₃ ∈ [0.35, 0.70] (edge Δχ² ≥ 115.7, L ≤ 7.4e-26). Valencia 2D minima: NO θ₂₃ = 49.26°, δ = 194.4°;
  IO θ₂₃ = 49.46°, δ = 288.0°.

**Validation (gate of this run).** Checksums 0 mismatches; grid nodes reproduced; Haar θ₂₃ density, truncated-normal
θ₂₃ prior and wrapped two-peak δ prior integrate to 1 (0.999999999979; max dev 2.4e-14, 2.2e-16); the evidence integrator matches
the closed forms Z_R (Gaussian L × truncated normal, σ 0.5/1/3/10) to 3.3e-16 and Z_A (Gaussian L × sin 2θ) to
1.3e-16. Resolution: halving the grid moves ln BF_joint by ≤ 1.04e-5. Interpolation: cubic vs linear moves
ln BF_joint by 1.69e-2 (NO), 6.29e-3 (IO): the systematic of the coarse δ grid.

**(1) Haar p-value, NuFIT 6.0 best fits** (verdict wording per pre-registration):

| Variant | ε₃ | p_H | Verdict |
|---|---|---|---|
| NO IC19 | 0.04690 | 0.4099 | Haar is not disfavoured at p = 0.410 |
| NO IC24 | 0.05071 | 0.4273 | Haar is not disfavoured at p = 0.427 |
| IO IC19 | 0.04736 | 0.4121 | Haar is not disfavoured at p = 0.412 |
| IO IC24 | 0.04879 | 0.4187 | Haar is not disfavoured at p = 0.419 |

N_trials = 1, so p_min × N_trials = 0.4099. P₂ᴷˢ(θ₁₃, θ₂₃), information only: 0.2725 / 0.2882 / 0.2744 / 0.2803.
The 3σ-box range of p_H, pending at #45, is now run: see "3σ-box p_H" below (item #54). dGM12's "> 24% inside 3σ"
stays not reproduced (gate capture, box minimum 0.2275), recorded as is.

**(2) BF_RA(σ) = Z_R/Z_A, Valencia 2020 2D χ², not NuFIT 6.0** (tabulated σ; the full 0.5° grid is in the capture):

| σ (deg) | NO joint | NO θ₂₃-only | IO joint | IO θ₂₃-only |
|---|---|---|---|---|
| 0.5 | 0.4380 | 0.5898 | 1.0166 | 0.4405 |
| 1 | 0.5923 | 0.8148 | 1.5280 | 0.6624 |
| 2 | 1.0702 | 2.2384 | 4.9565 | 2.1403 |
| 3 | 1.2865 | 3.3397 | 7.6521 | 3.2924 |
| 5 | 1.1559 | 3.3508 | 7.7379 | 3.3379 |
| 7 | 0.9457 | 2.7927 | 6.4101 | 2.7878 |
| 10 | 0.7296 | 2.1266 | 4.7931 | 2.1250 |

Range over σ ∈ [0.5°, 10°]: NO joint 0.438–1.290 (max at σ = 3.5°), IO joint 1.017–8.152 (max at 4.0°); θ₂₃-only
NO 0.590–3.532, IO 0.441–3.509 (max at 4.0°). No σ is singled out; the curve is the result.

**Correction to one pre-registration sentence.** The pre-registration says the BF "tends to 1" for large σ. That is
wrong for these priors: as σ → ∞ the truncated normal tends to uniform in θ₂₃ (2/π per rad), not to Haar
(sin 2θ₂₃), so the large-σ limit is not 1 (at 45° the density ratio is 0.6366; capture). The pre-registered
definitions and grid are unchanged; only that descriptive sentence was wrong.

**Independent reproduction (validator-2, item #47).** `validate-anarchy.py` (`run-2026-10-23-validate.txt`, exit 0,
all checks PASS) imports no calculator code.

*Own route:*
- Haar U(3) by a column-by-column sphere construction, not QR.
- Own KS implementation, with controls: it accepts a uniform sample and rejects u^1.01 at p 3.7e-16.
- P3 checked against a Monte Carlo of three uniforms.
- p_H as the Haar fraction with ε(U) ≤ ε(data), the statistic's definition.
- Monte Carlo evidences for the BF, using direct prior sampling and an own bilinear interpolator, against the
  calculator's trapezoid quadrature.

*Gate.* The Haar moments are 1/3 and 1/6, and s12², c13⁴, s23², δ are flat (KS p 0.115–0.887). Then:
- **dGM03:** ε = 0.117000, P3 = 0.6373. This equals dGM03 Eq 13's form 8 s12² s23² (2 s13² − s13⁴).
- **dGM12:** ε3 = 0.054478, P3 = 0.4437.
- **Haar fractions:** 0.6372 and 0.4441, within 4 se of P3.

*(1) p_H.* The closed forms 0.4099 / 0.4273 / 0.4121 / 0.4187 reproduce to 4 dp. The own Haar fractions are
0.4103 / 0.4277 / 0.4124 / 0.4190 (± 0.0005).

*(2) BF curves, Valencia 2020 2D χ², not NuFIT 6.0.* The four files' SHA256 match. All 20 σ, both lines, agree
in ln BF within 4 MC se + 5e-3 (max 0.33 of that band). Joint NO 0.437–1.287 and IO 1.019–8.190; θ₂₃-only NO
0.589–3.528 and IO 0.440–3.514.

*Corrected large-σ statement: confirmed.*
- The σ → ∞ limit (θ₂₃ uniform on [0°, 90°], δ uniform) gives BF_joint 0.636 (NO) and 0.647 (IO), and BF_θ₂₃
  0.639 (NO) and 0.643 (IO).
- BF_θ₂₃ at σ = 1000° reaches the limit, 0.636 and 0.643.
- So the curve tends to ≈ 0.64 (the uniform/Haar density ratio near 45° is 0.6366), not to 1.

*σ is not from data.* `anarchy_scored.py` has a single σ assignment, the literal grid `np.arange(0.5, 10.0001,
0.5)`.

*Dry-run history (not captured).* The first dry run failed the two Haar-fraction checks, from a test-construction
error of mine. I applied the data-regime formula 2s12² · 2min · 2(1 − c13⁴) to Haar draws. The general statistic
folds each flat variable as 2 min(x, 1 − x), and the capture checks that the two forms are equal at every data
point used (6.9e-18). The BF and p_H closed-form results were the same in that run.

## 3σ-box p_H (item #54): `anarchy_box.py`, `run-2026-10-23-box.txt`

Pre-registered (above): p_H over each variant's independent 3σ box, as dGM12 Fig 1. Inputs: NuFIT 6.0 Table 1,
arXiv:2410.05380v2, transcribed from page images by the paper crew; copied unmodified to `data/nufit6/`
(`PROVENANCE.md`; checksums verified by the script, 0 mismatches). Box variables: sin²θ₁₂ and sin²θ₁₃ 3σ ranges as
printed, θ₂₃ 3σ range in degrees. ε₃ rises with sin²θ₁₂ and sin²θ₁₃ in these ranges and its θ₂₃ factor peaks at 45°
(inside every window), so the minimum is at (low, low, θ₂₃ edge farthest from 45°) and the maximum at (high, high,
45°); a dense scan of each box agrees (checks pass). The θ₁₂/θ₁₃ degree columns give the same box to ≤ 2e-4.

| Variant | sin²θ₁₂ 3σ | sin²θ₁₃ 3σ | θ₂₃ 3σ (far edge) | p_H box | Reading |
|---|---|---|---|---|---|
| IC19 NO | 0.275–0.345 | 0.02023–0.02376 | 41.0–50.5 (50.5) | 0.3526–0.4847 | not disfavoured, min p = 0.353 |
| IC19 IO | 0.275–0.345 | 0.02053–0.02397 | 41.4–50.6 (50.6) | 0.3547–0.4868 | not disfavoured, min p = 0.355 |
| IC24 NO | 0.275–0.345 | 0.0203–0.02388 | 41.3–49.9 (49.9) | 0.3583–0.4859 | not disfavoured, min p = 0.358 |
| IC24 IO | 0.275–0.345 | 0.0206–0.02409 | 41.5–49.8 (49.8) | 0.3621–0.4880 | not disfavoured, min p = 0.362 |

Best fits from the sin² columns: 0.4096 / 0.4123 / 0.4276 / 0.4190, against 0.4099 / 0.4121 / 0.4273 / 0.4187 from the
degree table used at #45 (rounding of the printed values). N_trials = 1; lowest box p_H = 0.3526.

Reading (wording adopted at #51): Haar is not disfavoured on the three-angle dGM statistic anywhere in the NuFIT 6.0
3σ box; that statistic cannot detect closeness of θ₂₃ to 45° (the box maximum is at exactly 45°); the θ₂₃-only Haar
tail at the best fits (0.059–0.125) stays information. What this does not show: anything about the θ₂₃ tail over the
box (not registered, not run), the mass ratio, or the octant; the box treats the ranges as independent, as dGM12 did,
ignoring NuFIT correlations.

## Challenge edits (adversary-4, files/R2-D9-challenge.md; item #51): `anarchy_challenge.py`, `run-2026-10-23-challenge.txt`

All new numbers below are **information, post hoc, not registered trials** (D9 N_trials stays 1). Earlier captures
are untouched. The new capture exits 0; it reproduces the scored joint BF at σ = 0.5/1/3/10 to 1.1e-5 rel.

**(1) p_H is blind to closeness to 45°.** dGM12 Eq 5 enters θ₂₃ as 2 min(sin²θ₂₃, cos²θ₂₃), which is largest (most
typical) at exactly 45°, so more maximal data score *higher*. The θ₂₃-only Haar tail that asks the R2 question,
P_H(|sin²θ₂₃ − ½| ≤ observed) = 2|sin²θ₂₃ − ½| (sin²θ₂₃ flat under Haar; checked against the Haar U(3) sampler,
max 1.61 se):

| Variant | θ₂₃ | θ₂₃ tail P_H | p_H observed | p_H with θ₂₃ = 45.000° |
|---|---|---|---|---|
| NO IC19 | 48.5° | 0.1219 | 0.4099 | 0.4391 |
| NO IC24 | 43.3° | 0.0593 | 0.4273 | 0.4412 |
| IO IC19 | 48.6° | 0.1253 | 0.4121 | 0.4423 |
| IO IC24 | 47.9° | 0.1011 | 0.4187 | 0.4428 |

None of the four tails is below 0.05; NO IC24 is nearest, at 0.0593.

**(2) Reading, reworded.** Haar is not disfavoured on the three-angle dGM statistic (p = 0.41–0.43); that statistic
cannot detect closeness of θ₂₃ to 45°; the Haar probability of θ₂₃ being this close to 45° is 0.059–0.125
(information, not a registered trial). This replaces the earlier reading "on this statistic, no orientation
mechanism is required by the data" for the R2 question: a world with θ₂₃ = 45.000° would get the same p_H reading.

**(3) BF data source: declared deviation.** The pre-registration named NuFIT 6.0 (2D table, else the product of the
NuFIT 1D profiles). The run used Valencia 2020 grids, neither registered option: an **unregistered substitution**.
Valencia's θ₂₃ best fits (49.26° NO, 49.46° IO, both upper octant) differ from the NuFIT variants (43.3–48.6°), and
a reflection-centred prior gains most where θ₂₃ is close to 45°, so a NuFIT-based BF could differ materially (not
computed). The BF is therefore **out of the verdict** until a NuFIT-based likelihood exists; the curves stay in the
record as information.

**(4) Hyperprior-marginal BF; the family is not nested with Haar.** Quoting the max over σ and its argmax is a
hyperparameter maximisation, biased up; the argmax is dropped from the verdict. Summary over a stated hyperprior,
σ log-uniform on [0.5°, 10°] (Valencia 2020 2D χ², not NuFIT 6.0; half-resolution |Δ ln BF| ≤ 4.9e-6):

| Ordering | BF joint (θ₂₃, δ) | BF θ₂₃-only |
|---|---|---|
| NO | 0.8949 | 2.0865 |
| IO | 4.6349 | 2.0051 |

The H_R family is not nested with Haar: as σ → ∞ it tends to uniform in θ₂₃, not to Haar's sin 2θ₂₃, so the
large-σ baseline is 0.6431 (NO) / 0.6432 (IO) on the θ₂₃-only line (validator: ≈ 0.64), not 1. Part of the curve's
shape is that change of measure, not the centring.

**(5) The δ prior puts half its mass on +90°**, which is outside all four NuFIT δ 3σ ranges (manager ruling,
R2-plan.md). That is the registered model (reflection does not pick the sign of δ), but it caps the joint BF near
half the one-peak value. One-peak (δ ~ N(270°, σ)) variant, information: NO 0.8759–2.5689, IO 2.0332–15.4759 over
the tabulated σ (capture), against the registered two-peak 0.4380–1.2865 and 1.0166–7.7379 there.

**(6) Known result; literature.** p_H is dGM12's result (44% on 2012 data) updated to 41–43%: known, reproduced and
updated, not new. Anarchy-vs-structure papers, existence and authors checked on the arXiv abstract pages
2026-10-23, **content not read** (conclusions unverified): Hall–Murayama–Weiner hep-ph/9911341 "Neutrino Mass
Anarchy"; Haba–Murayama hep-ph/0009174 "Anarchy and Hierarchy"; Espinosa hep-ph/0306019 "Anarchy in the neutrino
sector?"; Altarelli–Feruglio–Masina–Merlo arXiv:1207.0587 "Repressing Anarchy in Neutrino Mass Textures";
Bergstrom–Meloni–Merlo arXiv:1403.4528 "A Bayesian comparison of U(1) lepton flavour models"; Lu–Murayama
arXiv:1405.0547 "Neutrino Mass Anarchy and the Universe". Two corrections to the challenge's memory list: 1405.1069
is an unrelated paper (tunnel-junction fabrication), the Lu–Murayama paper is 1405.0547; the 1403.4528 authors are
Bergstrom–Meloni–Merlo.

**(7) Mass ratio.** The statistic has no mass input, so p_H is a test of Haar-distributed *mixing*, not of anarchy:
anarchy's known pressure point, the hierarchy Δm²₂₁/Δm²₃₁, is not tested here. "Haar is not disfavoured" is not
"anarchy is not disfavoured". (The challenge's point that the omission does not bias θ₂₃, eigenvectors of a
unitarily invariant ensemble being Haar and independent of eigenvalues, is from memory and not checked here.)

**Interpretation (scored).** What the numbers show: with the dGM statistic, the NuFIT 6.0 best-fit angles are typical
of a Haar-random U(3): p_H = 0.41–0.43 in all four variants, slightly below the 44% dGM12 found on 2012 data. Read
per the pre-registration this was "no orientation mechanism is required by the data"; that reading is withdrawn for
the R2 question by the challenge edits (2) above. The BF curve on the
Valencia 2020 grids: for NO the joint (θ₂₃, δ) BF stays within 0.44–1.29 at every width, so neither prior is
preferred; for IO it reaches 8.15 at σ = 4°, driven by δ (Valencia IO δ = 288°, near the reflection value 270°;
the θ₂₃-only line alone peaks at 3.51). θ₂₃ alone gives at most 3.53 in favour of a reflection-centred prior.

What they do not show: p_H > 0.05 is absence of evidence against Haar, not evidence for it: the statistic is
octant-blind, uses three angles and no masses, and near-maximal θ₂₃ is about a 1-in-6 event under Haar. The BF
numbers are on 2020 data, not NuFIT 6.0 (Valencia θ₂₃ best fits 49.26°/49.46° vs the relayed NuFIT 43.3–48.6°), they
depend on the width (the curve, not a verdict), and they carry an interpolation systematic of |Δ ln BF| ≤ 1.69e-2 from the 7.2° δ grid.
The BF compares two priors; it is not a test of any mechanism, and the reflection prior here is a centring choice,
not a derived model. No 3σ-box p_H yet.

## Interpretation (gate only)

What it shows: our sampler is Haar on U(3), the induced measure is flat in (sin²θ₁₂, cos⁴θ₁₃, sin²θ₂₃, δ) and
factorizes, and dGM's P(KS) is exactly the Haar probability of a smaller ε. The 2003 (64%) and 2012 (44%) numbers
reproduce with the inputs those papers state; the 2003 CKM bound holds over its whole Table I box.

What it does not show: anything about NuFIT 6.0 (not run). It does not resolve dGM12's 24% (figure inputs unstated).
It says nothing about masses: anarchy's mass-ratio question (Δm²₂₁/Δm²₃₁) is outside this statistic, and testing it
would need a mass-matrix ensemble, a different hypothesis than Haar on U alone. The statistic cannot speak to the
octant.

## Canon disposition

None. No `content/` file touched. Lab provenance only; no version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-anarchy/anarchy_gate.py
python3 calculations/theta23-anarchy/anarchy_scored.py
python3 calculations/theta23-anarchy/anarchy_challenge.py
python3 calculations/theta23-anarchy/anarchy_box.py
```
(Needs `calculations/theta23-sum-rules/sum_rules_gate.py` present: its `R`, `pdg_matrix`, `extract` are loaded by
`ast`. Seed 20261023; about 12 s.)

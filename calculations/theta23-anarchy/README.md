---
topic: theta23-anarchy
title: "Is the measured lepton mixing typical of a Haar-random U(3) (anarchy), and how does Haar compare with a μ–τ-reflection-centred prior? (R2-D9)"
question: "GATE (item #41): does our Haar U(3) sampler and our code reproduce de Gouvêa–Murayama's anarchy KS statistic exactly — the measure (hep-ph/0301050 Eqs 8–9, arXiv:1204.1249 Eq 3), the statistic (0301050 Eqs 6, 10–15, 18; 1204.1249 Eqs 4–9) and their numbers (64% in 2003; ε₃ = 0.054, 44% in 2012; > 24% inside 3σ; CKM < 6e-6)? QUESTION (pre-registered below, not run): with NuFIT 6.0, what is the Haar p-value of the measured angles under that statistic, per variant, and what is the Bayes factor of a μ–τ-reflection-centred prior over Haar as a curve in the prior width?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-6, item #41)
authors: [CKR (direction), Claude (calculator-6, implementation)]
status: ongoing
version-context: "v0.27.1 → none (lab provenance only)"
scripts: [anarchy_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [Haar U(3) moments E|U_ij|² = 1/3, E|U_ij|⁴ = 2/(n(n+1)) = 1/6; bi-invariance of Haar; de Gouvêa–Murayama hep-ph/0301050 Eqs 6, 8–16, 18 and text (64% at sin²θ₁₃ = 0.05; CKM < 6e-6 from its Table I); de Gouvêa–Murayama arXiv:1204.1249 Eqs 3–9 and text (ε₃ = 0.054, P₃ᴷˢ = 44% at its Eq 2; > 24% inside 3σ, Fig 1); Schwetz–Tórtola–Valle arXiv:1108.1376v3 Table 1 (3σ ranges); Daya Bay arXiv:1203.1669 abstract (sin²2θ₁₃ = 0.092 ± 0.016 ± 0.005); the product-of-uniforms CDF vs scipy quadrature]
verdict: "GATE PASSED except one figure read-off: the statistic is reproduced exactly (64% → 0.6373, ε₃ 0.054478, 44% → 0.4437, CKM max 5.89e-6 < 6e-6) and is exactly a Haar p-value (MC fraction = P₃ᴷˢ within 4 se at four ε); dGM12's '> 24% inside 3σ' is NOT reproduced under our reading of its unlabelled Fig 1 edges (box minimum 0.2275; 24% needs a sin²θ₁₃ edge ≥ 0.0120). Statistic = three angles only, phases marginalized, no mass ratio, octant-blind. QUESTION PENDING (pre-registered)."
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
```
(Needs `calculations/theta23-sum-rules/sum_rules_gate.py` present: its `R`, `pdg_matrix`, `extract` are loaded by
`ast`. Seed 20261023; about 12 s.)

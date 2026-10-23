---
topic: theta23-sum-rules
title: "Do the TM1/TM2 (and TM²/TM³, Petcov) sum rules, with the QLC and D11 parts, orient θ₂₃ from θ₁₃ and δ? (R2-D7, + D8 PART, D11 paragraph)"
question: "GATE (item #38): do first-principles TM1 and TM2 reproduce Albright–Rodejohann Eqs 14–16, 20, 22–25 and King–Luhn (3.34)–(3.39) to 1e-12; does Petcov 1405.6006 Eq 30 reproduce its Eq 31 gate number; does the μ–τ reflection point sit inside TM1/TM2; do Minakata–Smirnov hep-ph/0405088 Eqs 30–47 hold for both QLC orders with PDG 2024 CKM; and do the adversary's hand numbers (K, θ₂₃(δ) at best-fit δ, uniform-δ fraction, Haar fraction) reproduce? QUESTION (pre-registered below, not run): with θ₁₃, δ from NuFIT 6.0, where does each rule put θ₂₃, and does it beat a Haar null?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #38 / R2-D7)
authors: [CKR (direction), calculator-5 (implemented)]
status: ongoing (gate complete; D7 scored question pending the 2D χ² tables)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [sum_rules_gate.py, validate-sum-rules.py]
runs: [run-2026-10-23.txt, run-2026-10-23-validate.txt]
requires: [python3, numpy, scipy, sympy (validator script only)]
ground-truth: [Albright–Rodejohann 0812.0436 Eqs 14–16, 20, 22–25 (as relayed in files/R2-inputs.md, moduli relations, not their Table 1); King–Luhn 1301.1340 (3.34)–(3.39); Petcov 1405.6006 Eq 30 → Eq 31 (cos δ = −0.0851 at sin²θ₁₂ = 0.308, sin²θ₂₃ = 0.425, sin²θ₁₃ = 0.0234); Minakata–Smirnov hep-ph/0405088 Eqs 30, 33, 34, 36, 43, 45–47; Haar sin²θ₂₃ flat; PDG 2024 CKM Eq 12.28; the adversary-4 hand numbers in files/R2-plan-challenge.md]
verdict: "Gate passed for TM1, TM2, King–Luhn, first-principles cos δ, TM²/TM³ relations (definitions inferred), Petcov Eq 31, the μ–τ point, MS order 2 (first order), and the hand numbers; NOT reproduced: MS order-1 Eq 36 (definition of Γ_δ needed). D7 scored question pending."
canon: [files/R2-plan.md 'D7 (+ D11 PART)' and 'Plan-check answers'; drew from calculations/theta23-harmonic-label (NUFIT table), theta23-majorana-phase (μ–τ reflection); no content/ change]
register: rigorous for the gate (exact algebra at 1e-12 to 1e-16, first-order MS formulas to stated tolerance); the pre-registered question is the manager's operationalization, not canon
---

# D7 sum rules: gate and pre-registration

## Question

The brief asks whether a trimaximal-type sum rule fixes θ₂₃ from measured θ₁₃ and δ, where
T0–T4 found the θ₂₃ label-frame problem open. This record holds the gate (known results
reproduced, no scored number) and the pre-registered question. Per the plan-check answers
the 1D "θ₂₃ in the window" test is not run as a verdict: it cannot fail.

## Method

`sum_rules_gate.py` (numpy/scipy, seed 20261023, NUFIT table loaded by AST from
`theta23-harmonic-label/t3_question.py`). PDG convention U = R23 R13(δ) R12, U_e3 = s13 e^{−iδ}.
Parameters are extracted from |U| and J (round trip tested). U_TBM = R23(45°) R12(sin²θ=1/3).
- TM1 = U_TBM R23(θ;ψ); TM2 = U_TBM R13(θ;ψ). 3000 random (θ,ψ) each.
- cos δ is also solved from the moduli relation alone (|U_μ1|² = 1/6 for TM1, |U_μ2|² = 1/3 for TM2, with
  |U_e1|² = 2/3 resp. s12²c13² = 1/3) and compared to AR Eqs 24 and 16.
- TM²/TM³: AR Eqs 28–32 are known to me only as the θ₂₃ formulas in R2-inputs. The definitions are
  **inferred**: |U_μ3|² = 1/2 (TM²) and |U_τ3|² = 1/2 (TM³); the formulas follow, nothing more is tested.
- Petcov Eq 30 evaluated at the Eq 31 inputs, then at the other three sin²θ₁₂^ν (GRA 1/(√5φ), GRB (3−φ)/4, HG 1/4).
- μ–τ reflection: TM1/TM2 at ψ = ±90°.
- MS: order 1 U = V†ΓR23^m R12^m, order 2 U = R23^m Γ R12^m V†, Γ = diag(1,1,e^{ig}), PDG 2024 CKM, θ_C = arcsin 0.22501.
- Hand numbers: K at each variant's θ₁₃, θ₂₃(δ) at the variant's best-fit δ, the fraction of uniform δ in each 3σ window (2e6 points), Haar by QR of a complex Gaussian (4e5) vs sin²50.6° − sin²41.0°.

## Ground truth & validation

All PASS lines in `run-2026-10-23.txt`, exit 0.

## Key results

| Check | Result |
|---|---|
| Extraction round trip (2000 draws) | 5.7e-14 |
| TM1: columns, AR Eq 23, Eq 24 (as cos δ sin2θ₂₃ + K cos2θ₂₃ = 0), KL (3.34)–(3.36) | ≤ 1.4e-14 |
| AR Eq 25 (J, sin²θ₂₃, sin²θ₁₂, \|U_e3\|²) | 6e-16 under ψ → π − ψ (AR's phase convention is opposite to mine; recorded, not a defect) |
| TM2: AR Eqs 14, 15, 16 (both forms), 20, KL (3.37)–(3.39) | ≤ 3.9e-14; Eq 20 under ψ → π − ψ |
| First principles cos δ vs Eqs 24 and 16 | 4.1e-15 / 5.3e-15 |
| TM²/TM³ θ₂₃ formulas (definitions inferred) | exact (0) |
| Petcov Eq 31 | cos δ = −0.08508 (paper −0.0851); δ = 94.9° or 265.1° (paper the same) |
| Petcov at GRA / GRB / HG, same inputs | 0.2725 / −0.1614 / 0.4382; relayed Eqs 33–35: 0.273 / −0.161 / 0.438 (INFO: Eq 33–35 inputs unconfirmed) |
| μ–τ point | θ₂₃ = 45°, \|U_μi\| = \|U_τi\| for all i, \|δ\| = 90° to 2e-15 (TM1 and TM2, four θ₁₃) |
| MS order 2: Eq 43 / 45 / 46 / 47 | max diff 2.3e-4 / 1.7e-3 / 3.5e-3 / 5.8e-3 (first-order formulas; Eqs 46–47 need cos δ → −cos δ, i.e. the paper's δ = mine + π) |
| MS order 1: Eqs 30, 33, 34 | agree at 1e-3 to 1e-2 (listed); **Eq 36 not reproduced** |
| K(TM1) at θ₁₃ = 8.52° | 2.1981 (adversary ≈ 2.20) |
| TM1 θ₂₃ at best-fit δ (NO IC19, NO IC24, IO IC19, IO IC24) | 32.78, 34.40, 48.39, 45.92° (adversary ≈ 33, 34, 48, 46) |
| TM1 uniform-δ fraction in the 3σ window | 0.2405, 0.2149, 0.2309, 0.2062 (adversary ≈ 24% for NO IC19) |
| TM2 θ₂₃ at best-fit δ; uniform-δ fraction | 51.07, 50.20, 43.39, 44.57°; 0.584, 0.499, 0.563, 0.475 |
| Haar window fraction | 0.1666 sampled vs 0.1667 analytic |

## Interpretation

**Shows.** The algebra of the relayed equations is right as moduli relations (ψ-convention aside), the
Eq 31 gate number is reproduced, and the adversary's hand numbers hold. TM1 over all δ spans θ₂₃ ∈ [32.7°, 57.3°]
at every variant's θ₁₃, so a window membership test over a δ range cannot fail; at the two NO best-fit
δ the TM1 value (32.8°, 34.4°) is 6.9–8.2° below the lower window edges, and TM2 at the same δ gives 51.1°
and 50.2° (above the windows 41.0–50.5 and 41.3–49.9 by 0.6° and 0.3°). Under Haar the window fraction is
0.167 regardless of θ₁₃ and θ₁₂ (the PDG Haar measure factorizes), against TM1's 0.21–0.24 over uniform δ:
the rule is not sharp by window membership alone (the challenge's point).

**Does not show.** The scored D7 result, the θ₁₂ test (NuFIT σ(sin²θ₁₂) not in hand), the 2D score
(tables not in hand), anything about MS order-1 Eq 36, or whether TM²/TM³ are defined as inferred.
Eq 25/20 "reproduced" means under ψ → π − ψ; I did not read AR's R23(θ;ψ) definition.

**Open items for the lead/paper crew:** (1) AR/MS definitions: TM², TM³ (Eqs 28–32), Γ_δ in MS Eq 9/27;
(2) NuFIT θ₁₃, θ₁₂ 3σ ranges and σ(sin²θ₁₂); (3) NuFIT 2D Δχ²(θ₂₃, δ) per variant; (4) Eq 33–35 inputs of Petcov.

## T-D7 question: pre-registration (written before any scored run)

**Sub-hypothesis list (N_trials).** Within this topic: (1) TM1, (2) TM2, (3) TM², (4) TM³, (5)
Petcov TBM, (6) GRA, (7) GRB, (8) HG (the Petcov rules predict δ from θ₂₃, listed as trials), (9) QLC
order 1, (10) QLC order 2 (θ₁₃, θ₁₂ only, D8 PART). **N_trials = 10.** μ–τ reflection (θ₂₃ = 45°, δ = ±90°) is the
reference point, not a trial. Other topics (D12, D9, D10) carry their own lists; the combined count is reported
in the R2 summary. **Family-wise rule:** report p_min × N_trials per verdict line; "landed in the window" is never a verdict.

**Observables and scoring.** (a) Line θ₁₂(θ₁₃): rule sin²θ₁₂ at each variant's θ₁₃ vs NuFIT sin²θ₁₂ ± σ (σ to be
sourced before "≈1σ" is written); p₁₂ = fraction of the Haar null (conditioned on θ₁₃ in 3σ) with |sin²θ₁₂ − data| ≤
|rule − data|. (b) Line θ₂₃(δ): the rule's curve θ₂₃(δ) vs NuFIT's 2D Δχ²(θ₂₃, δ) per variant; S = min Δχ² along the
curve over the δ 3σ range; p₂₃ = fraction of the Haar null (θ₁₃, θ₁₂ in 3σ) whose own (θ₂₃, δ) has Δχ² ≤ S.
Until the 2D tables are in hand: report θ₂₃ at each variant's best-fit δ and the δ each window requires, and state
that the 1D range test cannot fail. (c) Per-variant 4-cell band score: the rule's θ₂₃ band (θ₁₃ and δ 3σ propagated)
vs each variant's 3σ window, in a table, never pooled to a union window. (d) Octant: the rule's prediction,
reported, no pass/fail; Δχ²(wrong octant) per variant once, from a capture. (e) Two verdict lines per rule.

**Null (outside the ansatz).** Haar U(3) (QR sampler gated here) conditioned on θ₁₃ (and θ₁₂) in 3σ. The
"first-column-preserving rotation" null is dropped: it is the TM1 family itself.

**D8 PART.** QLC orders 1 and 2 with PDG 2024 CKM: predicted θ₁₃ and θ₁₂ vs NuFIT 3σ ranges; θ₂₃ recorded as
"input by ansatz (bimaximal), (b) fails". No θ₂₃ score.

**D11 paragraph.** Definition of "extremal": J = A sin2θ₂₃ sinδ is even about θ₂₃ = 45° at fixed (θ₁₂, θ₁₃, δ);
the critical points are (45°, ±90°). The test is δ = ±90° vs each variant's δ 3σ range, reported per variant. The
θ₂₃ extremum is the parametrization (octant-blind); the curvature PART is dropped (it cannot fail).

**Refutation.** A rule is not special on θ₂₃ if p_min × N_trials ≥ 0.05 on the 2D line, or if the 2D score is
unavailable (then "not testable with 1D ranges"). (b) passes by construction (no continuous θ₂₃ input beyond θ₁₃,
δ); the test is (e).

## Independent reproduction (validator-4, item #39)

`validate-sum-rules.py` -> `run-2026-10-23-validate.txt` (exit 0). Different route from the gate: the TM1/TM2
conditions (|U_e1|² = 2/3 & |U_μ1|² = 1/6; |U_e2|² = 1/3 & |U_μ2|² = 1/3) are imposed on the PDG matrix and K is
derived symbolically with sympy (constant term A0 equals the target identically; A1/A2 = +K for TM1, −K for TM2,
equal to AR Eqs 24/16 to 9e-16 at seven x values); θ₂₃(δ) is then solved from that equation and checked against the
original moduli on the PDG matrix (2e-16) with exactly one root in (0°, 90°) in 80 cases. Hand numbers reproduced to the
printed precision on a 4e6-point δ grid: K = 2.1981 / 2.1861 / 2.1801 / 2.1772; TM1 θ₂₃ at best-fit δ 32.78 / 34.40 /
48.39 / 45.92°; uniform-δ fractions 0.2405 / 0.2149 / 0.2309 / 0.2062 (TM2 0.5840 / 0.4986 / 0.5632 / 0.4749; tolerance
5e-4, set by grid step). Haar by polar factor (not QR): window fraction 0.1675 vs 0.1667 analytic (4 se = 0.0024), flat
in sin²θ₂₃. Petcov Eq 30 checked from first principles (U = R₁₂(θ_e)ᵀ Ψ R₂₃(−π/4) R₁₂(θ_ν), 1200 draws, four θ₁₂^ν): formula
= extracted cos δ to 2e-14; Eq 31 gives −0.08508; GRA/GRB/HG 0.2725 / −0.1614 / 0.4382. μ–τ point exact. MS order 2 Eq 43
agrees to 2.3e-4. **Not reproduced, same as the gate:** MS order-1 Eq 36 (45 Γ placement/argument combos probed, best
deviation 0.0102 against a scale of 0.025); TM²/TM³ remain an inference (my check shares it, so it is not independent).
**Additions to the gate:** the δ each window requires, which the plan-check answer 3 asks for and the gate capture lacks
(see the validator capture; TM1 lies inside the NO IC19 window only for δ ∈ (64.7°, 108.0°) ∪ (252.0°, 295.3°); best-fit δ
is outside the windows for both NO variants and inside for both IO variants, for TM1 and TM2). **Pre-registration check
against R2-plan.md 'Plan-check answers':** items 1, 2, 3, 4, 5, 6, 9, 10 present; gaps: (3) the "δ each window requires" is not
in the gate capture (now supplied here); (9) the manager's precision (270° inside all four δ 3σ ranges, 90° outside) is not
written into the D11 paragraph; (10) the plan answer's list also names CSD(n) and modular models, which the record defers
to other topics (stated, acceptable). Haar conditioned on θ₁₃ ∈ (8.0°, 9.2°): 0.1599 on 4885 samples (consistent with 0.167 within 1.4 se).

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-sum-rules/sum_rules_gate.py
```

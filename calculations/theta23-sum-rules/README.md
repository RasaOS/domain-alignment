---
topic: theta23-sum-rules
title: "Do the TM1/TM2 (and TM²/TM³, Petcov) sum rules, with the QLC and D11 parts, orient θ₂₃ from θ₁₃ and δ? (R2-D7, + D8 PART, D11 paragraph)"
question: "GATE (item #38): do first-principles TM1 and TM2 reproduce Albright–Rodejohann Eqs 14–16, 20, 22–25 and King–Luhn (3.34)–(3.39) to 1e-12; does Petcov 1405.6006 Eq 30 reproduce its Eq 31 gate number; does the μ–τ reflection point sit inside TM1/TM2; do Minakata–Smirnov hep-ph/0405088 Eqs 30–47 hold for both QLC orders with PDG 2024 CKM; and do the adversary's hand numbers (K, θ₂₃(δ) at best-fit δ, uniform-δ fraction, Haar fraction) reproduce? QUESTION (pre-registered below, not run): with θ₁₃, δ from NuFIT 6.0, where does each rule put θ₂₃, and does it beat a Haar null?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #38 / R2-D7; calculator-7, item #42 scored run)
authors: [CKR (direction), calculator-5 (implemented)]
status: ongoing (line (a) rerun on NuFIT 6.0 sigma done, item #55; gate complete; D7 scored question run once on Valencia 2020 grids, NOT NuFIT 6.0; NuFIT-grid rerun open)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [d7_line_a_nufit.py, d7_recount.py, sum_rules_gate.py, sum_rules_d7_scored.py, ms_order1.py, validate-sum-rules.py, validate-d7-scored.py]
runs: [run-2026-10-23-d7-line-a-nufit.txt, run-2026-10-23-d7-recount.txt, run-2026-10-23.txt, run-2026-10-23-d7-scored.txt, run-2026-10-23-ms-order1.txt, run-2026-10-23-validate.txt, run-2026-10-23-d7-validate.txt]
requires: [python3, numpy, scipy, sympy (validator script only)]
ground-truth: [Valencia 2020 stated NO minimum (sin²θ₂₃ = 0.574, δ/π = 1.08) reproduced by the 1D and 2D grids; 2D profiled over one axis = the 1D profile; synthetic-paraboloid interpolation bound; analytic Haar marginals vs the QR sampler; Albright–Rodejohann 0812.0436 Eqs 14–16, 20, 22–25 (as relayed in files/R2-inputs.md, moduli relations, not their Table 1); King–Luhn 1301.1340 (3.34)–(3.39); Petcov 1405.6006 Eq 30 → Eq 31 (cos δ = −0.0851 at sin²θ₁₂ = 0.308, sin²θ₂₃ = 0.425, sin²θ₁₃ = 0.0234); Minakata–Smirnov hep-ph/0405088 Eqs 30, 33, 34, 36, 43, 45–47; Haar sin²θ₂₃ flat; PDG 2024 CKM Eq 12.28; the adversary-4 hand numbers in files/R2-plan-challenge.md]
verdict: "Gate passed for TM1, TM2, King–Luhn, first-principles cos δ, TM²/TM³ relations (definitions inferred), Petcov Eq 31, the μ–τ point, MS order 2 (first order), and the hand numbers; MS order 1 (run-2026-10-23-ms-order1.txt): Γ_δ = diag(1,1,e^{iδ}) from the MS TeX; Eqs 30/33/34 hold at the order written; paper Eq 36 constant term not reproduced: the construction gives ¼ sin²θ_C against the paper's ½ (robust over 12 variants; MS's own 0.025 uses ½), a factor 2, likely a typo or an unstated convention, no claim beyond that. D7 scored question run on the Valencia 2020 grids (labelled, not NuFIT 6.0): see 'D7 scored run' - the registered p×10<0.05 flags are SUPERSEDED as a 'special' set by 'Record edits (item #52)': the registered p is non-discriminating (a same-shape curve family does as well for 13–68% of K), no rule is special on θ₂₃(δ); S is the consistency measure (TM1 IO 0.03, TM2 NO 1.44, TM1 NO 5.48, Valencia 2020); line (a) TM1 is a Valencia artifact (p×10 = 0.21 at NuFIT central sin²θ₁₂); known relations re-scored on 2020 data, no novelty claimed; no verdict on NuFIT 6.0."
data: [data/valencia-2020/ (PROVENANCE.md, SHA256SUMS-files.txt) - Zenodo 4726908, data/nufit6/ (NuFIT 6.0 Table 1 ranges, transcribed from arXiv:2410.05380v2; sha256-checked by the script)]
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


## D7 scored run (item #42, calculator-7): Valencia 2020 grids, **not NuFIT 6.0**

Every number in this section is "Valencia 2020 2D χ², not NuFIT 6.0" (Zenodo 4726908; `data/valencia-2020/PROVENANCE.md`).
Run: `run-2026-10-23-d7-scored.txt` (script `sum_rules_d7_scored.py`; 29 gate PASS, 0 FAIL, exit 0). Pre-registration above was
not changed; where the run departs from it, the departure is listed under "Departures".

### Method (as run)
- Gate formulas (R, pdg_matrix, extract, TM1/TM2 rules, Petcov Eq 30) are loaded from `sum_rules_gate.py` by AST.
- ΔΧ² is bilinear on the grid (coordinates clamped to the box: understates χ² outside, favours the rule). Box:
  sin²θ₂₃ ∈ [0.35, 0.70], δ/π ∈ [0, 2]; sin²θ₁₂ ∈ [0.15, 0.5], sin²θ₁₃ ∈ [0.01, 0.035].
- Rule curves at the ordering's best-fit sin²θ₁₃ (and sin²θ₁₂ for Petcov): TM1 θ₂₃ = ½ atan2(K, −cos δ), TM2 ½ atan2(K₂, cos δ),
  TM² / TM³ constant in δ, Petcov: cos δ = Eq 30(θ₂₃) scanned over the box, both δ branches. Cos δ only, so the sign convention of δ drops out;
  assumes Valencia δ is PDG δ_CP (not checked against the paper).
- **S** = min ΔΧ² along the curve over the δ 3σ set (1D ΔΧ² < 9). **p** (line b) = area fraction of the (sin²θ₂₃, δ) plane
  (sin²θ₂₃ flat on [0,1], δ flat) with ΔΧ² ≤ S; the Haar null factorizes so conditioning on θ₁₃, θ₁₂ in 3σ does not change it
  (QR vs analytic sampler: KS tests in the gate). Area and 2×10⁶-draw MC agree to the 4th decimal.
- Line (a): TM1/TM2 pre-registered form: rule sin²θ₁₂ at best-fit θ₁₃ vs the 1D best fit, p = fraction of flat sin²θ₁₂ at least as close.
  A 2D version (curve in the sin²θ₁₂–sin²θ₁₃ plane, Haar weight 2(1−x) on sin²θ₁₃) is also in the capture. QLC (D8 PART): exact matrices, Γ = diag(1,1,e^{ig}),
  g scanned; 2D point score.
- Family-wise: p × N_trials, N_trials = 10, "special" iff < 0.05. Orderings are reported separately (taking the better would add a factor 2).

### Key results
Gate 6 (Valencia 1D vs the relayed NuFIT IC19/IC24 table; NuFIT 6.0 Table 1 itself not in hand): Valencia NO best fit sin²θ₂₃ = 0.574
(θ₂₃ = 49.26°), δ = 194°, 3σ θ₂₃ 41.2–51.3°, δ/π 3σ 0.712–1.994; IO 0.5775 (49.46°), δ = 288°, 3σ 41.2–51.3°, δ/π 1.111–1.959.
Valencia − relayed: θ₂₃ +0.76° (NO IC19) / +5.96° (NO IC24) / +0.86° (IO IC19) / +1.56° (IO IC24); δ +17 / −18 / +3 / +14°; θ₁₃ within 0.03°;
θ₁₂ +0.65°. The stated NO minimum (0.574, 1.08) is reproduced by the 1D and 2D grids. The grid is IC19-like: it sits near the IC19 rows
and 6° above the IC24 NO θ₂₃, so the NuFIT 6.0 NO answer may differ materially.

| Line | Rule | NO: S, p, p×10 | IO: S, p, p×10 |
|---|---|---|---|
| (b) θ₂₃(δ) | TM1 | 5.48, 0.0187, 0.187 | 0.034, 0.0001, 0.001 |
| (b) | TM2 | 1.44, 0.0038, **0.038** | 3.77, 0.0123, 0.123 |
| (b) | TM² | 7.57, 0.0425, 0.425 | 8.08, 0.0345, 0.345 |
| (b) | TM³ | 7.39, 0.0398, 0.398 | 8.07, 0.0345, 0.345 |
| (b) | Petcov TBM / GRA / GRB / HG | 4.63 / 5.59 / 4.27 / 5.88; p×10 0.146 / 0.194 / 0.132 / 0.216 | 0.51 / 0.10 / 0.81 / 0.86; p×10 0.016 / 0.003 / 0.025 / 0.027 |
| (a) θ₁₂(θ₁₃) | TM1 | 2D S 0.01; pull +0.02σ; p (1D) 0.0007, ×10 = 0.007 | S 0.00; +0.01σ; 0.0003, 0.003 |
| (a) | TM2 | 2D S 1.98; pull +1.39σ; p (1D) 0.0457, ×10 = 0.457 | S 1.99; +1.39σ; 0.0458, 0.458 |
| (a) D8 | QLC order 1 (g free) | S 5.29 (g = 5.89), p×10 0.004 | S 4.31, 0.003 |
| (a) D8 | QLC order 2 | S 339.03 (sin²θ₁₃ = 0.00056), p×10 0.161 | S 353.48, 0.164 |

Resolution/robustness (all in the capture): S moves by ≤ 0.11 under cubic/decimated-grid/curve-density changes for all rules; nearest-neighbour is the outlier
for TM2 (NO 1.10 vs 1.44, IO 3.37 vs 3.77), and at S ≲ 1 the spread is TM1 IO 0.00–0.05, Petcov IO 0.07–0.18 (GRA), 0.45–0.56 (TBM). Over the θ₁₃ 3σ range S(TM2 NO) spans 1.17–1.67; at the worst S of all
variants p×10 = 0.045 (still < 0.05, barely). TM1 IO at its worst S: 0.001; Petcov IO variants: 0.017 / 0.005 / 0.027 / 0.033.
The p×10 < 0.05 set: TM1 (IO), TM2 (NO), Petcov all four (IO) on line (b); TM1 (both), QLC order 1 (both) on line (a).
Mu-tau reflection point (D11): δ/π = 0.5: 1D ΔΧ² 15.94 (NO) / 38.98 (IO), outside the 3σ set; δ/π = 1.5: 4.87 (NO) / 0.31 (IO), inside; 2D ΔΧ²
at (sin²θ₂₃ = 0.5, δ/π = 1.5) = 10.39 (NO) / 8.80 (IO). Octant: Δχ²(wrong octant) 5.81 (NO) / 6.43 (IO); ΔΧ² at sin²θ₂₃ = 0.5 is 7.76 / 8.48.
Rule θ₂₃ at best-fit δ: NO TM1 0.298 (lower octant, data upper), TM2 0.602, TM² 0.511, TM³ 0.489; IO TM1 0.570, TM2 0.467, TM² 0.511, TM³ 0.489.
Exploratory control (added after seeing run 1; not pre-registered): replacing K by a different constant in the same curve shape gives S ≤ S_rule for
52% of K (NO TM1), 13% (NO TM2), 14% (IO TM1), 68% (IO TM2), K log-uniform in [0.2, 20].

### Interpretation
**Shows.** [Superseded as to 'special' by 'Record edits (item #52)' below.] On the Valencia 2020 grids, TM1 (IO), TM2 (NO, marginally), the four Petcov variants (IO), and on line (a) TM1 and QLC order 1 pass the registered
p×10 < 0.05 test (a flag, not a finding); TM², TM³, TM1 (NO), TM2 (IO), Petcov (NO), TM2 on line (a), and QLC order 2 do not (QLC order 2 predicts sin²θ₁₃ = 0.00056, ΔΧ² > 300).
TM1's line (a) agreement is its sin²θ₁₂(θ₁₃) = 0.318 against 0.318. TM² and TM³ are pinned to sin²θ₂₃ ≈ 0.511 / 0.489 and score S ≈ 7.4–8.1 on both orderings; they are not 'special'.
**Does not show.** (1) Anything about NuFIT 6.0: these grids are 2020, with the θ₂₃ best fit 6° above the relayed IC24 NO value; every verdict can move. (2) That the p test is discriminating:
p only measures the area of the plane at least as good as the curve's best point, so any curve through the best-fit region gets a small p; the exploratory control shows a one-parameter
family of same-shape curves reaches S ≤ S_TM1(IO) for 14% of K and S ≤ S_TM2(NO) for 13%, i.e. 'special' on this p is not evidence that the specific K is selected (no look-elsewhere correction for the curve's shape is in the registered test). (3) The IO rows carry no preference of IO over NO: ΔΧ² is relative to each ordering's own minimum
(global NO/IO offset not in these files). (4) Octant: reported, not scored; no octant pass/fail is drawn (the capture's '(data upper)' wording refers to Valencia's own best fit, which is superseded data for NO). (5) TM²/TM³ definitions remain inferred (gate caveat). (6) The (c) band score
is a 2-cell Valencia analog only (the NuFIT 4-cell variants and their δ ranges are not available), and the Petcov curve was scanned only inside the grid box, so (c) is n/a for Petcov. (7) Petcov best-fit-δ θ₂₃ roots lie outside
the 3σ window or do not exist (capture, (d)).

### Departures from the registration
- Variants: Valencia has NO and IO only (no IC19/IC24); the 4-cell band score became a 2-cell analog.
- θ₁₂/θ₁₃ 3σ ranges and σ(sin²θ₁₂) taken from the Valencia 1D profiles (Δχ² < 9, < 1), not NuFIT.
- Line (a) for TM1/TM2 is scored in the registered 1D form for the verdict, plus a 2D form; QLC by the 2D point (no θ₁₃ input).
- Exploratory control added after run 1. Nothing else about the scored question was changed after the first run.

### Reproduce (D7 scored run)
```
pip install -r calculations/requirements.txt
python3 calculations/theta23-sum-rules/sum_rules_d7_scored.py
```

### Independent reproduction of the D7 scored run (validator-4, item #43)

`validate-d7-scored.py` -> `run-2026-10-23-d7-validate.txt` (exit 0, 0 FAIL). Every number: Valencia 2020 2D χ², not NuFIT 6.0.
Different route: own SHA256 loop over the 12 grids (0 mismatches); scipy `RectBivariateSpline` bilinear (same clamping rule as #42) and
bicubic; rule curves swept in θ₂₃ (cos δ = ∓K cot 2θ₂₃, from the sympy-validated relation of the gate reproduction) instead of in δ, TM²/TM³
swept in δ; Haar null by polar factor (2×10⁶ draws, not QR) plus a 3001² dense-grid area; QLC and line (a) rebuilt with own matrices. Result:
all 16 (rule, ordering) S values agree with #42's bilinear S to ≤0.001 (tolerance 0.01) and the area p to ≤1e-4 (tolerance 2e-4); the 16 "special" flags
(p×10 < 0.05) are identical (TM2 NO 0.038, TM1 IO 0.001, Petcov IO 0.016/0.003/0.025/0.027); MC p agrees with the area within 4 se.
Bicubic S differs from bilinear by ≤0.02 (TM1 IO −0.000, TM2 NO 1.430), TM2 NO p×10 = 0.039 bicubic, 0.031–0.046 over the θ₁₃ 3σ range with either
interpolant (still < 0.05); nearest-node 1.104 reproduced. Exploratory-control fractions equal #42's (0.520/0.130/0.143/0.681; #42: 0.142 for IO TM1).
Line (a): 2D S, rule sin²θ₁₂, pulls and 1D p equal #42's (TM1 0.0007/0.0003; TM2 0.0457/0.0458; one pull 1.40 vs 1.39 at the refined σ edge); QLC order 1 min Δχ² 5.29/4.31, order 2 339.03/353.48 (the order-2 point has sin²θ₁₃ = 0.00056, outside the grid box, so those values are clamped; only "far outside 3σ" is meaningful).
D11 and octant rows equal #42's. The 1D cross-check: the 2D grid minimized over δ (or sin²θ₂₃) equals the 1D profile exactly, and the NO minimum (0.574, δ/π 1.08) is reproduced; a comparison against NuFIT 6.0 itself is not possible (its table is not in hand), only against the relayed IC19/IC24 rows (#42 gate 6, not repeated).
**What this does not show.** It shares #42's choices of ΔΧ² clamping outside the box, the 1D 3σ set for δ, the grid-node best-fit θ₁₃/θ₁₂, the Haar-plane area definition of p, and the assumption that Valencia δ is the PDG δ_CP. It cannot test the Valencia→NuFIT 6.0 shift (the θ₂₃ NO minimum is 6° above the IC24 value). Record bookkeeping found: the `scripts:`/`runs:` header lacked `sum_rules_d7_scored.py` and `run-2026-10-23-d7-scored.txt`; both added.

## MS order-1 follow-up (item #40 A, calculator-5): Γ_δ fetched, Eq 36 constant term not reproduced

`ms_order1.py`, capture `run-2026-10-23-ms-order1.txt` (exit 0). This supersedes the gate's INFO line on MS order 1,
which compared against the *extracted PMNS* δ. The arXiv source of hep-ph/0405088 defines Γ_δ ≡ diag(1, 1, e^{iδ})
(Sec 2) and Eq 27 as U = V_CKM† Γ_δ R23^m R12^m, with δ the Γ phase. With that δ:
- Eq 30 (sin θ_sun), Eq 33 (sin θ₁₃), Eq 34 (|U_e3|² = tan²θ_C |U_μ3|²): residuals scale as ε², ε³, ε⁴ when the CKM is
  scaled (λ → ελ, V_cb ∝ ε², V_ub ∝ ε³), i.e. they hold at the order written (ε = 1: 9.4e-3, 6.3e-3, 8.6e-4).
- Eq 36 D₂₃ = ½ sin²θ_C + cos²θ_C |V_cb| cos δ: the residual is O(ε²), the same order as the kept terms (ε = 0.25:
  8.0e-4 vs leading 1.6e-3), under all 12 sign / Γ-placement variants tried. A fit over δ gives
  D₂₃ = **0.2504** sin²θ_C + **1.0003** |V_cb| cos δ (ε = 0.25; 0.2501 and 1.0001 at ε = 0.125; residual 1e-7). The |V_cb|
  term agrees (cos²θ_C is next order); the constant term is ¼ sin²θ_C here against ½ sin²θ_C in the paper. MS's own
  number D₂₃ = 0.025 ± 0.039 uses ½. Not resolved: either the paper's Eq 36 carries a factor 2, or my R23^m R12^m /
  V_CKM conventions differ from theirs in a way none of the 12 variants captures. The gate verdict "MS order-1 Eq 36 not
  reproduced" stands, now with the cause localised to the constant term.

## Record edits (item #52, calculator-7): adversary-4's challenge (`files/R2-D7-challenge.md`), all eight adopted by the lead

Run: `run-2026-10-23-d7-recount.txt` (script `d7_recount.py`; parses the committed Valencia capture, no grid reloaded; exit 0, validated by
reproducing the captured line (a) p to 6e-5). The captures of #42 are untouched; this section supersedes the 'special' wording above.
Valencia numbers stay "Valencia 2020 2D chi^2, not NuFIT 6.0".

1. **Registered p is non-discriminating (post-hoc yardstick).** p scores a one-parameter curve against a point null, so any curve through the best-fit
   region gets a small p. The same-shape control (K log-uniform [0.2, 20]; post hoc, labelled so) gives S ≤ S_rule for 0.520 (TM1 NO), 0.130 (TM2 NO), 0.142 (TM1 IO), 0.681 (TM2 IO);
   on that yardstick p×10 ≥ 1.3 everywhere, so **no TM rule is special on θ₂₃(δ)**. Report S as the consistency measure: TM1 IO 0.03, TM2 NO 1.44, TM1 NO 5.48 (Valencia 2020). The control
   is not defined for the constant-in-δ TM²/TM³ nor for the Petcov curves (no continuous K), so those are judged on the registered p only.
2. **Line (a) TM1 'special' is a Valencia artifact.** Valencia sin²θ₁₂ = 0.318 equals the TM1 value 0.318. At the NuFIT central (relayed θ₁₂ = 33.68°, sin² = 0.3075)
   TM1 gives p₁₂ = 0.021 (×10 = 0.21, ×20 = 0.43) on all four variants; pull +0.65σ and TM2 +2.0σ (p₁₂ = 0.067) use the **Valencia** σ (−0.0162/+0.0164); the NuFIT σ(sin²θ₁₂) is awaited and moves the pulls, not p₁₂.
   Line (a) TM1 is not special on NuFIT central.
3. **Family-wise recount** (N_trials = 10; × 2 orderings because the flag was taken in whichever ordering passes; × 2 lines if 'special on either' counts; R2-wide N = 27 is the adversary's assumed count, the lead's call).
   Registered p×10 < 0.05 on line (b): TM1 IO 0.001, TM2 NO 0.038, Petcov TBM/GRA/GRB/HG IO 0.016/0.003/0.025/0.027. After ×2 orderings: TM1 IO 0.002, TBM 0.032, GRA 0.006 survive; TM2 NO 0.076, GRB 0.050, HG 0.054 do not.
   After ×27: TM1 IO 0.003, TBM 0.043, GRA 0.008 survive; TM2 NO 0.103, GRB 0.068, HG 0.073 do not. After ×27 × 2: TM1 IO 0.005 and GRA 0.016 only. (Parsed p is the printed 4 decimals, so TM1 IO p is 0.0001 ± 0.00005; GRB 0.050 is at the line.) Those survivors are survivors of the registered p only, which item 1 shows is non-discriminating: **the special set is empty on the control yardstick**.
4. **QLC order 1.** Flagged by the registered rule at S = 5.29 (NO) / 4.31 (IO) with the phase g fitted free: ≈ 2σ-level tension (2 dof), reported as 'g fitted'; **not** 'special'. A Haar null rewards any small-θ₁₃ ansatz (Haar weight 2(1 − x) on sin²θ₁₃), and g is an unpenalized fit parameter. 'Special versus Haar' is not 'consistent with the data'.
5. MS order-1 Eq 36 discrepancy (the factor 2, item #40 A section) affects no D7/D8 score: D8 scores θ₁₃, θ₁₂ and uses exact matrices, not Eq 36. Closed as a recorded discrepancy.
6. TM²/TM³ definitions are inferred (|U_μ3|² = ½, |U_τ3|² = ½ reproduce the relayed AR Eqs 28–32 exactly, and any definition giving those formulas gives the same δ-independent curves); no verdict depends on them (neither is flagged, S 7.4–8.1).
7. Octant: no pass/fail. 'Data upper' in the Valencia NO row refers to Valencia's best fit (49.3°), 6° above the relayed IC24 NO value (43.3°); **no NO-row verdict leaves the record** until the NuFIT rerun (TM1 NO and TM2 NO can swap rank on IC24).
   D11 precision (Valencia only): δ = 90° (δ/π = 0.5) is outside the 3σ set in both orderings (1D Δχ² 15.94 NO, 38.98 IO); δ = 270° (δ/π = 1.5) is inside (4.87 NO, 0.31 IO).
8. **Literature.** D7 is standard sum-rule phenomenology re-scored on 2020 data; no novelty is claimed. Albright–Rodejohann 0812.0436 (TM1/TM2 relations) and Petcov 1405.6006 were used in the gate; Ballett–King–Luhn–Pascoli–Schmidt (arXiv:1308.4314, 1410.7573) and Girardi–Petcov–Titov (arXiv:1410.8056) are cited **from memory, unverified** (not fetched). The paper crew verifies and cites.

**Shows.** The registered flags do not survive item 1 (post hoc control), item 2 (NuFIT central) or item 3 (multiplicity) as findings; S gives the consistency ordering on Valencia 2020.
**Does not show.** The NuFIT 6.0 line (b) score (grids not obtained); the NuFIT σ(sin²θ₁₂); the right R2-wide N; whether the control is the right null (it is post hoc and covers only the K-family of TM1/TM2).

Reproduce: `python3 calculations/theta23-sum-rules/d7_recount.py` (needs `run-2026-10-23-d7-scored.txt` beside it).

## Line (a) on NuFIT 6.0 sigma (item #55, calculator-8)

Pre-registered (script header of `d7_line_a_nufit.py`, written before the run). **Question:** with NuFIT 6.0 Table 1 sin²θ₁₂ (±1σ, 3σ) and sin²θ₁₃ (±1σ, 3σ)
as printed, per variant (IC19 w/o SK-atm, IC24 with SK-atm; NO, IO), do TM1 / TM2 / QLC (both orders) agree with θ₁₂ once θ₁₃ is propagated, and does any survive
the stated multiplicity N = 27 × 2 = 54 as 'special'? **Ground truth:** rule formulas from U_TBM × rotation matrices (1e-12); the registered p reproduces the captured Valencia
line (a) p (4 decimals); QLC exact matrices reproduce the captured Valencia-run ranges over g; the area routine reproduces πr². **Refutation:** 'TM1 line (a) is not special'
(item #52) is refuted if any variant has TM1 p₁₂ × 54 < 0.05; TM2 was expected beyond 2σ and is refuted if its total pull < 2 in any variant.
Register: rigorous arithmetic on transcribed inputs; the Gaussian treatment is an approximation (below).

Data: `data/nufit6/` copied from the paper crew's `files/nufit6` (sha256 verified by the script; transcribed from the PDF page images by the paper literature members, not nu-fit.org downloads).
Run: `run-2026-10-23-d7-line-a-nufit.txt`, exit 0, all checks PASS (G1 rule formulas max dev 3.5e-16; G2 Valencia p reproduced to 6e-5; G3 QLC ranges; G4 area; G5 data).
Method: pull = (rule − d)/σ₁₂ on the side toward the rule; total pull adds the θ₁₃-propagated rule half-width in quadrature (independent Gaussians; the NuFIT s₁₂–s₁₃ correlation is not in hand).
p₁₂ is the registered 1D form (fraction of flat sin²θ₁₂ at least as close as the rule), evaluated at the rule value over θ₁₃ ± 1σ. All numbers below are read from the capture.

| rule | variants | rule sin²θ₁₂ (θ₁₃ ±1σ half-width) | pull σ₁₂-only / total | p₁₂ | ×10 | ×27 | ×54 |
|---|---|---|---|---|---|---|---|
| TM1 | four | 0.3181–0.3184 (0.0004) | +0.84 … +0.95 / same | 0.0202–0.0227 | 0.20–0.23 | 0.55–0.61 | 1.000 (min uncapped 1.093) |
| TM2 | four | 0.3408–0.3409 (0.0002) | +2.74 … +2.82 / same | 0.0658–0.0676 | 0.66–0.68 | 1.00 | 1.00 |

NuFIT: sin²θ₁₂ = 0.307/0.308 (+0.012/−0.011), 3σ [0.275, 0.345]. Both rules sit inside the θ₁₂ 3σ range over the whole θ₁₃ 3σ band; θ₁₃ propagation leaves the pull unchanged at two decimals (σ₁₂ dominates).
**Refutation tests: T1 PASS (TM1 not special: min p₁₂ × 54 = 1.093), T2 PASS (TM2 total pulls +2.82/+2.74/+2.74/+2.74).**

QLC (scored as a 2D point (sin²θ₁₂, sin²θ₁₃), independent NuFIT 1σ Gaussians, min over g — **not** the Valencia 2D χ²): order 1: min χ² = 12.69 / 9.40 / 10.09 / 8.90 (IC19 NO / IC19 IO / IC24 NO / IC24 IO),
pulls +2.28…+2.36 on θ₁₂ and +1.93…+2.67 on θ₁₃, Haar-plane area p = 0.00035–0.00050, ×54 = 0.019–0.027 (below 0.05). Order 2: χ² = 1366–1515 (sin²θ₁₃ = 0.00056, pull −36.9…−38.8 on θ₁₃); the area
p (0.050–0.055) is a clipped-box value and meaningless there (the rule is excluded).

**Shows.** On NuFIT 6.0 σ the item-#52 reading stands: TM1 sits +0.84…+0.95σ from the measured sin²θ₁₂ (consistent; p₁₂ is large enough that nothing survives ×54); TM2 is +2.74…+2.82σ
high with the rule still inside the 3σ range; θ₁₃ propagation is negligible. **QLC order 1** passes the registered p × 54 < 0.05 cut in all four variants, but only as a Haar-area flag: its pulls are about
+2σ on both observables with the phase g fitted free, and the Haar area rewards any small-θ₁₃ ansatz (as in item #52 item 4): flagged, not 'special', not shown consistent.
**Does not show.** Anything on line (b) θ₂₃(δ): NuFIT 2D grids not obtained, so the Valencia 2020 verdicts above are unchanged. Not shown: the NuFIT s₁₂–s₁₃ correlation (treated as zero), non-Gaussian
tails (3σ ranges are used only for the inside/outside test), and whether N = 27 × 2 is the right multiplicity (the lead's stated value). Item #52 item 2's 'NuFIT σ awaited' is closed here: p₁₂ does not depend on σ (unchanged),
the pulls are now +0.84…+0.95 (TM1) and +2.74…+2.82 (TM2) against the earlier Valencia-σ +0.65 and +2.0.

Reproduce: `python3 calculations/theta23-sum-rules/d7_line_a_nufit.py` (needs `data/nufit6/` and `run-2026-10-23-d7-scored.txt`).

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-sum-rules/sum_rules_gate.py
```

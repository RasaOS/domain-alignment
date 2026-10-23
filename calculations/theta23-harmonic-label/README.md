---
topic: theta23-harmonic-label
title: "Does a harmonic label assignment (μ, τ on distinct sub-cycle harmonics) give a data-fixed orienting operator for the ν₂–ν₃ pair? (R1-T3, candidate D3)"
question: "GATE (item #18): do the sub-cycle law's own facts reproduce on this branch by an independent route (V_m = m·ℤ_N closed under addition and negation, P_V keeps a real field real, Aut(ℤ_N)-invariance, gcd/LCM composition, for all m | N, N ≤ 200; the quoted numbers of sub-cycle-repair-vs-corpus)? QUESTION (pending, not run): under criteria (a)–(e) of R1-plan with E = ν₂–ν₃ lifted to its data value, does any assignment of distinct harmonic labels to μ and τ give a harmonic phase operator, built with the real H_e, H_ν, that is non-inert on E, oriented by the labels alone, fixes the ε-term's eigenframe, and beats the all-assignments scan on the measured octant / NuFIT 3σ window?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-4, item #18 gate / R1-T3)
authors: [CKR (direction), calculator-4 (implemented)]
status: ongoing (gate complete; T3 question pending the lead)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [harmonic_label_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [subgroups of the cyclic group ℤ_N are exactly m·ℤ_N, one per divisor m | N (closed under + and negation; a·mℤ_N = mℤ_N for every unit a); subgroup lattice of ℤ_N, mℤ_N ∩ m'ℤ_N = lcm(m,m')ℤ_N and mℤ_N + m'ℤ_N = gcd(m,m')ℤ_N; a Fourier mask symmetric under k → −k gives a real projector; the projector onto translation-invariant functions is the group average (1/m)Σ_j T^{jN/m}; the quoted numbers of calculations/sub-cycle-repair-vs-corpus/run-2026-08-01.txt (Z_12 D_N max|Im| 0.683, benzene ‖[P_D,σ_v]‖ 2.000, the D_360 ∩ V_m overlap table, d(N) closed-subset counts 4/4/6)]
verdict: "Gate passed; T3 question pending."
canon: [drew from content/framework/selection-rule.md "Sub-cycle correction (v0.27.0)" and §3a, content/framework/spectral-triple.md §1 (Φ̂|n⟩ = n|n⟩, the phase/number operator), calculations/sub-cycle-repair-vs-corpus/ (reproduced), calculations/mirror-orientation-null/ (the observable lesson); test design from files/R1-plan.md T3 = D3; no content/ change]
register: rigorous for the gate (exhaustive finite checks of group-theory facts with known answers); the T3 test design (E, criteria (a)–(e), the label scan as null, the observable below) is the manager's operationalization in R1-plan.md plus this record's proposal, not canon
---

# T3 (D3 harmonic/frequency): gate

## Question

R1 asks which extra structure could orient the ν₂–ν₃ pair that the θ₂₃
obstruction leaves free. Candidate D3 is the harmonic dimension: give μ and τ
distinct harmonic labels on a cycle and ask whether the resulting phase operator
orients E. Before that question runs, the item asks for a gate: the sub-cycle
law's own facts (v0.27.0 line) reproduced on this branch, by a route independent
of `calculations/sub-cycle-repair-vs-corpus/`, matching that topic's quoted
numbers. This record holds the gate only. The T3 question is not run until the
lead opens it.

## Method

`harmonic_label_gate.py`, numpy only (scipy imported for the stamp). Sets are
residues mod N; V_m = {0, m, 2m, …} for m | N; D_N (the divisors) is the negative
control the reference topic compared against. Every (N, m | N) with N = 1..200 is
tested: 1098 pairs.

- **G1** set closure of V_m under + and negation; D_N control over N = 3..200.
- **G2** P_V built as an FFT mask (`ifft(mask · fft)`), a different construction
  from the reference script's explicit DFT matrix. Checked on random real fields
  (seed 20261023, 4 per pair), as a matrix (Im part), for idempotence, and against
  a second construction: the translation average (1/m)Σ_{j<m} T^{jN/m}. That last
  check is the "symmetry-protected sector" claim (V_m = modes invariant under
  translation by N/m) made operator-level.
- **G3** Aut(ℤ_N): for every unit a, a·V_m = V_m as sets, and ‖Π_a P_V Π_aᵀ − P_V‖
  = 0 with Π_a the dilation x_n → x_{an}. Over all 58589 (N, m, a) triples. D_N
  control.
- **G4** V_m₁ ∩ V_m₂ = V_lcm, V_m₁ + V_m₂ = V_gcd for every pair of divisors of
  every N ≤ 200 (8254 pairs), plus all 576 pairs of N = 360 (the reference range).
- **G5** exhaustive search over all 2^N subsets for N = 6, 8, 9, 10, 12: the
  subsets closed under + are counted and compared, as sets, with {m·ℤ_N}.
- **G6** the reference topic's quoted numbers, recomputed: ℤ₁₂ real-field max|Im|
  for D_N with its rng seed 0, the benzene (N = 6) reflection commutator, the ℤ₃₆₀
  overlap table, d(360) = 24.

Context declaration (D₃₆₀ rule): every projector is the ℤ_N context's own, N stated
per test. N = 360 appears only as the reference topic's test range for G4/G6, and
D_N only as the negative control.

## Ground truth & validation

All gates are themselves the ground truth (finite group theory with known
answers). Run: `run-2026-10-23.txt`, exit 0, every check PASS.

## Key results

| Gate | Result | Reference (sub-cycle-repair-vs-corpus capture) |
|---|---|---|
| G1 V_m closed under + / negation | 0 failures of 1098 (N ≤ 200, incl. N = 1, 2) | "HOLDS for all m\|N" (N 3..200) |
| G1 D_N control | fails + and negation for 198 of 198 N in 3..200 | "FAILS for all N>2" |
| G2 max \|Im P_V x\|, real x, all pairs | 1.42e-15 | ℤ₁₂, m = 3 only: 7.9e-16 |
| G2 FFT mask = translation average | 7.82e-16 | not computed there |
| G3 a·V_m = V_m, all units | 0 failures of 58589 triples | asserted in text; computed only at benzene, a = −1 |
| G3 ‖[P_V, Π_a]‖ max | 1.10e-14 | — |
| G3 D_N control | not Aut-invariant for 198 of 198 N | benzene only |
| G4 ∩ = lcm, + = gcd | 0 failing N ≤ 200 (8254 pairs); N = 360 all 576 pairs true | N = 360 only: True / True |
| G5 closed subsets | ℤ₆ 4, ℤ₈ 4, ℤ₉ 3, ℤ₁₀ 4, ℤ₁₂ 6 = d(N), equal to {m·ℤ_N} | ℤ₆/ℤ₈/ℤ₁₂: 4/4/6 |
| G6 ℤ₁₂ D_N max\|Im\| (seed 0) | 0.682684 | 0.683 |
| G6 ℤ₁₂ V₃ max\|Im\| | 2.67e-17 | 7.9e-16 |
| G6 benzene ‖[P_D, σ_v]‖ / ‖[P_V₂, σ_v]‖ | 2.000000 / 1.57e-16 | 2.000 / 9.3e-16 |
| G6 ℤ₃₆₀ \|V_m\|, \|D₃₆₀ ∩ V_m\| for m = 1,2,3,5,8,15,24,60 | 360/24, 180/18, 120/16, 72/12, 45/6, 24/8, 15/4, 6/4 | identical |

The roundoff-level numbers (7.9e-16 vs 2.67e-17, 9.3e-16 vs 1.57e-16) are not
expected to agree digit by digit: different constructions and numpy versions. Both
sides are below 1e-12.

## Interpretation

**What the gate shows.** Every sub-cycle fact the T3 question will lean on holds on
this branch, computed rather than asserted, for all m | N, N ≤ 200: V_m is a
subgroup (closed under addition and negation), P_V is real, idempotent and equal to
the translation-average projector, P_V commutes with every automorphism of ℤ_N, and
the gcd/LCM composition laws hold for every divisor pair. The reference topic's
quoted numbers reproduce.

**Three scope notes on the reference topic** (no number in it changes):
1. Its verdict says "verified exhaustively for all m|N, N ≤ 200". In its script
   (`sub_cycle_repair_vs_corpus.py:50-61`) that range covers closure under + and
   negation only. Reality was computed at ℤ₁₂, m = 3 (line 66), and Aut-invariance
   at benzene, a = −1 only (lines 74-83); the general statement is printed text
   (lines 86-87). G2 and G3 here supply both for all N ≤ 200.
2. Its exhaustive-subset check prints "✓" unconditionally and sets `gB = True`
   (lines 106-107): the counts are computed, the comparison with d(N) is not. G5
   here compares counts and sets.
3. Its gcd/LCM check is over N = 360 only; G4 here extends it to every N ≤ 200.

**What the gate does not show.** Nothing about flavor. The gate says the harmonic
machinery is sound; it says nothing on whether a harmonic label orients E. No
label was assigned and no H_e, H_ν was built.

## T3 observable — how it will be defined (proposal for the lead; not run)

`mirror-orientation-null`'s lesson (its verdict, Q3): the map from an abstract rotor
phase to a mixing angle is a free choice, and its two notions of "maximal" were
inconsistent, so the observable was ill-defined. A well-posed orientation test
needs the real flavor operators H_e, H_ν. So T3 will not use a rotor. Proposed
definition, using the T0–T2 conventions:

- **Operators.** H_e = diag(m_e², m_μ², m_τ²) in the flavor basis. H_ν = U
  diag(m₁², m₂², m₃²) U† with NuFIT 6.0 masses, Δm², θ₁₂, θ₁₃, δ as inputs and θ₂₃
  the output. E = span(ν₂, ν₃), the eigenvectors of the real H_ν, degeneracy lifted
  to its data value. The ε-term is the traceless part of P_E H_ν P_E.
- **Labels.** An assignment is a cycle N and integers (n_e, n_μ, n_τ) ∈ ℤ_N with
  n_μ ≠ n_τ. The harmonic phase operator is the number operator of spectral-triple
  §1 on those labels, Φ̂ = diag(n_e, n_μ, n_τ) in the flavor basis. Its unitary
  form diag(e^{2πi n_α/N}) is carried too, as Hermitian cos and sin parts.
- **Observables, (a)–(e).** (a) Q_E = P_E Φ̂ P_E restricted to E, not ∝ 𝟙. (b) Q_E's
  eigenframe on E depends only on the labels and non-mixing inputs. (c) the angle
  between Q_E's eigenframe and the ε-term's eigenframe as a function of θ₂₃; the
  "prediction" is θ₂₃ where they align ([Q_E, ε-term] = 0) or where the functional
  class of T0 (Tr, ‖[·,·]‖²) built from (Φ̂, H_ν) is stationary. (d) the null is the
  scan over ALL assignments in the stated range, per R1-plan. Score: the fraction of
  assignments that land in the measured octant and in the NuFIT 3σ window, and
  whether any assignment is special against that distribution. (e) the discrete θ₂₃
  set the assignments produce, and the solar-pair (R2a) effect.

**Structural fact the lead should weigh before opening the question** (exact linear
algebra, no number): any matrix diagonal in the flavor basis is a polynomial in H_e
when the charged-lepton masses are distinct (Lagrange interpolation). So Φ̂ with
flavor-basis labels is a function of H_e, and every functional of (Φ̂, H_ν) is a
functional of (H_e, H_ν) with the eigenvalues m_α² replaced by n_α. T3 in this form
tests whether the label values, not the eigenbasis, can orient E. The eigenbasis is
the same one T0 already uses. If the labels go on the mass eigenstates ν_i instead,
Φ̂ commutes with H_ν and Q_E is diagonal in the ε-term's frame by construction.

**Inputs that need the lead's choice** (none assumed here): (i) labels on flavor
states α or mass states i; (ii) whether labels must lie in one sector V_m, and
which N range to scan (no canon assigns them, per R1-plan); (iii) whether n_e is
scanned or held fixed; (iv) the scoring functional for (c): eigenframe alignment or
T0's stationary-point class. The question, ground truth, null and refutation will
be written in this record before the run, once these are set.

## T3 question — written before the run (item #19, 2026-10-23)

Spec: R1-plan.md "T3 question spec (manager ruling, after gate a56d871)", with
"T3 = D3", "Reshape after T0" and "E for T1..T6". Nothing below has been run when
this section is committed.

**Stated up front (manager ruling).**
- Labels go on **flavor states only** (e, μ, τ). Mass-state labels are circular: a
  Φ̂ diagonal in the mass basis commutes with H_ν, so Q_E is diagonal in the
  ε-term's frame by construction and "aligns" for every assignment.
- **No canon assigns lepton harmonics.** The labels are a free input, so criterion
  (b) fails unless canon fixes them. Logged for Chazz: **"Which harmonic labels do
  e, μ, τ carry (cycle N and n_e, n_μ, n_τ), if any?"** Everything below is
  conditional on that answer and scans all assignments in its absence.

**Objects.** U = PDG(θ₁₂, θ₁₃, θ₂₃, δ) with the NuFIT 6.0 central values as relayed
in `theta23-majorana-phase/t2_question.py:34-40` (paper-crew transcription: four
variants NO/IO × IC19/IC24, with their 3σ θ₂₃ ranges). "Real SO(2)" is taken as
δ ∈ {0°, 180°} (real U); the data δ is reported only as the size of the imaginary
part it adds to the alignment condition (not scored). H_e = diag(m_e², m_μ², m_τ²);
H_ν = U diag(m_i²) U†. E = span(ν₂, ν₃), the data-tilted atmospheric pair; the
ε-term is the traceless part of P_E H_ν P_E, whose eigenframe is (ν₂, ν₃) for any
m₂ ≠ m₃ (checked numerically, so the masses drop out of (c)).
- Linear: Φ̂ = diag(0, n_μ, n_τ), n_e = 0 (no loss: the eigenframe of P_E Q P_E is
  invariant under Q → aQ + b𝟙). Only r = n_τ/n_μ enters.
- Unitary: W = exp(2πiΦ̂/N), scored through its Hermitian parts C = cos(2πΦ̂/N),
  S = sin(2πΦ̂/N), each separately. By the same affine invariance each enters only
  through its own ratio r_C = (cos a_τ − 1)/(cos a_μ − 1), r_S = sin a_τ / sin a_μ,
  a_α = 2πn_α/N.

**Structural facts, verified first** (exact algebra + numerical check):
(F1) Φ̂ = p(H_e) for a degree-2 polynomial p (Lagrange, distinct m_α), in exact
rationals and in floats. (F2) On the exact μ–τ plane E₀ = span(e_μ, e_τ),
P_E₀ f(H_e) P_E₀ is diagonal in (e_μ, e_τ) for every f: frame-degenerate, so D3 acts
only through the data tilt of E (ν₁'s μ/τ components). (F3) Restricting labels to a
sector V_m leaves every r unchanged (r(mk) = r(k)), and W on V_m of ℤ_N equals W on
all of ℤ_{N/m}: sectors add no new frames.

**Score for (c).** Q_E = P_E Q P_E as a real 2×2 in the (ν₂, ν₃) basis. Its
eigenframe is the ε-frame rotated by χ, tan 2χ = 2q₂₃/(q₂₂ − q₃₃), with χ taken in
(−45°, 45°] (minimal rotation: one angle mod 90°). The implied frame is U with
columns 2, 3 rotated by χ; its PDG angles θ₂₃′ (and θ₁₂′, θ₁₃′, which move too) are
the prediction. Closed form for alignment (χ = 0): r* = −U_μ2U_μ3/(U_τ2U_τ3); for
C and S the same r* applies to r_C, r_S. Reading B, reported alongside: θ₂₃ free,
θ₁₂, θ₁₃, δ at data, and θ₂₃ solved from the alignment condition itself (E and Q_E
built at the same θ₂₃), so data θ₂₃ is not an input. Solar pair (R2a): the same
with E = span(ν₁, ν₂), r*₁₂ = −U_μ1U_μ2/(U_τ1U_τ2), implied θ₁₂′.

**Ground truth before any novel number.** PDG round trip (angles → U → angles) to
1e-12; ε-term eigenvectors from data H_ν equal U's columns 2, 3 (both orderings);
analytic χ equals the eigh-based χ; at r = r*, χ = 0 and θ₂₃′ = data to 1e-12; F1–F3.

**Null (d).** The all-assignments scan: every (N, n_μ, n_τ), N = 2..60, n_μ, n_τ ∈
{0, …, N−1} (canonical residues), n_μ ≠ n_τ; plus the same scan restricted to each
sector V_m, m | N, pooled. Each tuple counts once; the distinct-r count is also
reported. Inert assignments (Q_E ∝ 𝟙_E) are counted and set aside (criterion (a)).
For each of linear / C / S, per NuFIT variant and δ ∈ {0, 180}: fraction of
assignments whose θ₂₃′ is in the measured octant, and fraction inside the NuFIT 3σ
window. Small-denominator test: the r-interval that maps into the 3σ window (and
the NO IC19 1σ window, the only 1σ relayed) and the smallest denominator q_min of a
rational inside it, against q_min for windows of the same θ₂₃ width centred on a
grid of θ₂₃ ∈ [40°, 50°]. Divisor-angle test for C, S: whether the best-fitting
assignments have unit-numerator angles 360°/d, against the share of unit-numerator
assignments in the scan.

**Refutation (written now).** D3 fails as a data-fixed θ₂₃ mechanism if any one
holds: (b) the labels are a free input (holds unless Chazz's answer fixes them);
the 3σ-window hit fraction over the scan is ≥ 5% (landing in the window is generic);
the r* interval's q_min sits above the 5th percentile of the centred-window null
(r* not at a distinguished small-denominator rational); no single assignment lands
in the 3σ window in all four variants for a fixed δ. D3 is "alive, pending
canon" only if a small-denominator assignment hits all four variants, beats the
null at < 5%, and the solar pair reading does not contradict it. A pass on these
still needs canon to fix the labels for (b).

## Canon disposition

None. No `content/` change. The gate reproduces canon (selection-rule.md sub-cycle
section, §3a) and does not touch it. The three scope notes concern a calculation
record, not canon; selection-rule.md §3a's table already cites the reference topic
and its claims hold (now computed for all N ≤ 200).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-harmonic-label/harmonic_label_gate.py
```

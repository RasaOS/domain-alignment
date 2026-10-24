---
topic: theta23-harmonic-label
title: "Does a harmonic label assignment (μ, τ on distinct sub-cycle harmonics) give a data-fixed orienting operator for the ν₂–ν₃ pair? (R1-T3, candidate D3)"
question: "GATE (item #18): do the sub-cycle law's own facts reproduce on this branch by an independent route (V_m = m·ℤ_N closed under addition and negation, P_V keeps a real field real, Aut(ℤ_N)-invariance, gcd/LCM composition, for all m | N, N ≤ 200; the quoted numbers of sub-cycle-repair-vs-corpus)? QUESTION (pending, not run): under criteria (a)–(e) of R1-plan with E = ν₂–ν₃ lifted to its data value, does any assignment of distinct harmonic labels to μ and τ give a harmonic phase operator, built with the real H_e, H_ν, that is non-inert on E, oriented by the labels alone, fixes the ε-term's eigenframe, and beats the all-assignments scan on the measured octant / NuFIT 3σ window?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-4, items #18 gate and #19 T3 question / R1-T3)
authors: [CKR (direction), calculator-4 (implemented)]
status: complete
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [harmonic_label_gate.py, t3_question.py, validate-t3-question.py, validate-t3-signed.py, validate-t3-qnull.py, validate-t3-jarlskog.py]
runs: [run-2026-10-23.txt, run-2026-10-23-t3.txt, run-2026-10-23-t3-validate.txt, run-2026-10-23-t3-signed.txt, run-2026-10-23-t3-qnull.txt, run-2026-10-23-t3-jarlskog.txt]
requires: [python3, numpy, scipy]
ground-truth: [T3: PDG round trip; ε-term eigenframe = (ν₂, ν₃) for any masses; analytic χ = eigh χ; closed-form r* = −U_μ2U_μ3/(U_τ2U_τ3) gives χ = 0; Lagrange interpolation (Φ̂ = p(H_e), exact rationals); GATE: subgroups of the cyclic group ℤ_N are exactly m·ℤ_N, one per divisor m | N (closed under + and negation; a·mℤ_N = mℤ_N for every unit a); subgroup lattice of ℤ_N, mℤ_N ∩ m'ℤ_N = lcm(m,m')ℤ_N and mℤ_N + m'ℤ_N = gcd(m,m')ℤ_N; a Fourier mask symmetric under k → −k gives a real projector; the projector onto translation-invariant functions is the group average (1/m)Σ_j T^{jN/m}; the quoted numbers of calculations/sub-cycle-repair-vs-corpus/run-2026-08-01.txt (Z_12 D_N max|Im| 0.683, benzene ‖[P_D,σ_v]‖ 2.000, the D_360 ∩ V_m overlap table, d(N) closed-subset counts 4/4/6)]
verdict: "Gate passed. T3 fails as a data-fixed θ₂₃ mechanism, on (b) and on the small-denominator null; consistency check, known. (b) No canon assigns lepton harmonics, so the labels are a free input (question logged for Chazz). Flavor-diagonal labels are the charged-lepton residual Z_N generator T of discrete-flavor-symmetry models (King–Luhn 2013, arXiv:1301.1340), which fixes only the charged-lepton basis (= H_e, F1); integer flavor charges are Froggatt–Nielsen charges, which set hierarchies, not angles (citations being verified by the paper crew). Null: r* is not at a distinguished small-denominator rational, P(q_min ≤ data) = 0.55–1.00 (reading B) and 0.44–0.95 (reading A), reproduced independently (run-2026-10-23-t3-qnull.txt). The δ = 0 and 180 columns are near-mirrors (μ ↔ τ, r → 1/r): about 4 independent cells, not 8. Measure-dependent: 3σ landing for linear labels in reading A is 4.8–6.5% (7 of 8 cells ≥ 5%) with canonical residues and 2.6–3.3% (0 of 8) with signed residues; PART 7's four-variant hits (incl. 9/11, 11/9) are what the null expects and are not results. Consistency checks, unitarity: r* = 1 + U_e2U_e3/(U_τ2U_τ3) (column orthogonality) explains r* = 1 at θ₁₃ = 0, the narrow reading-B windows and the reading-B octant = sign(cos δ). CP-odd closure: det[Φ̂, H_ν] = 2iJ·(n_μ−n_e)(n_τ−n_μ)(n_τ−n_e)·Δm²₂₁Δm²₃₂Δm²₃₁ (Jarlskog 1985; verified to 1e-11, run-2026-10-23-t3-jarlskog.txt), so labels only rescale J. Convention-free: no single ratio r aligns both pairs (best single r leaves ≥ 31.4° on one pair). IO rows use δ ∈ {0, 180}, not the data δ (274–285°)."
canon: [drew from content/framework/selection-rule.md "Sub-cycle correction (v0.27.0)" and §3a, content/framework/spectral-triple.md §1 (Φ̂|n⟩ = n|n⟩, the phase/number operator), calculations/sub-cycle-repair-vs-corpus/ (reproduced), calculations/mirror-orientation-null/ (the observable lesson); test design from files/R1-plan.md T3 = D3; no content/ change]
register: rigorous for the gate and for T3 PART 0–2 (exact linear algebra and closed forms on stated inputs); exploratory for T3 PART 3–7 (the null distribution depends on the stated label range N ≤ 60, canonical residues and the 0.5° θ₁₃ column, all choices); the T3 test design (E, criteria (a)–(e), the label scan as null, the observable below) is the manager's operationalization in R1-plan.md plus this record's proposal, not canon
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

## T3: method (item #19)

`t3_question.py`, capture `run-2026-10-23-t3.txt` (exit 0). It implements the
section above as written, in parts: PART 0 validation; PART 1 facts F1–F3; PART 2
r* per variant (with the r*₁₂, r*₁₃ ratios for the other pairs) and the data-δ
obstruction; PART 3 the null, all labels and all sectors pooled; PART 4 the best
assignments per variant (smallest |χ|) and the divisor-angle share; PART 5 the
small-denominator test, readings B and A, each against its centred-window null;
PART 6 the solar pair; PART 7 the pre-registered "one assignment in all four
variants" criterion. Reading B finds every root of the alignment function on a
9001-point θ₂₃ grid in (0°, 90°) and refines it by bisection. Its octant uses the
root nearest 45°.

Run history: the first full capture had no PART 7, so the pre-registered
four-variant criterion was not computed. PART 7 was added and the capture
regenerated before commit. PARTS 0–6 output is line-identical between the two
runs (diff checked). The PART 5 reading-A null was added before the first
capture. No committed capture was edited.

## T3: validation

All PASS (PART 0–1): PDG round trip 0.0; ε-term off-diagonal/diagonal ≤ 4.6e-16 over
the four variants, δ 0/180 and m_lightest 0–0.05 eV, so the ε-frame is (ν₂, ν₃) and
the masses drop out; analytic χ = eigh χ to 9.2e-14° (2000 random q); χ(r*) = 0 and
the implied angles equal data (both pairs); implied() = explicit U·R₂₃(χ) to 1.4e-14°;
reading B returns the data θ₂₃ at r* (roots 35.861° and 48.500°). F1: p(m_α²) = n_α
exactly in rationals, and p(H_e) = Φ̂ to 1.3e-12 in floats (GeV). F2: on the exact
μ–τ plane the off-diagonal is exactly 0 for 1000 random f. At θ₁₃ = 0, r = 1 aligns
every θ₂₃ (max |h| 5.6e-17) and r* = 1.0 at θ₂₃ = 30, 45, 48.5, 60. F3: V_m labels
give the same r set and the same W set as ℤ_{N/m}, for every N ≤ 60.

## T3: key results

**r\* (PART 2).** δ = 0: r*₂₃ = 0.8157–0.8202 over the four variants. δ = 180:
1.2180–1.2221. *Consistency check, unitarity:* for real U, column orthogonality gives
r*₂₃ = 1 + U_e2U_e3/(U_τ2U_τ3) exactly (validator, `run-2026-10-23-t3-jarlskog.txt`: 8.3e-16 over the 8 cells and 2000
random real U). The deviation from 1 is the U_e3 (θ₁₃) term. *Mirror:* μ ↔ τ sends r → 1/r. r*(δ 180) equals
1/r*(δ 0; θ₂₃ → 90° − θ₂₃) exactly and 1/r*(δ 0) at the data θ₂₃ to 3–6e-3, so the two δ columns are near-mirrors
(about 4 independent cells, not 8). The IO rows score δ ∈ {0, 180}, not the IO data δ (274–285°). Solar pair r*₁₂ = −0.59 to −1.47 (negative in every cell). With the
data δ there is no real r that aligns exactly: arg(A/B) = +0.59° (NO IC19, δ 177),
−6.13° (NO IC24), −11.13° (IO IC19), −11.41° (IO IC24).

**Null (PART 3), all labels: 71980 tuples; sectors pooled: 86272. Fraction per
cell, range over the 4 variants × δ 0/180.**

| kind | distinct r | A: measured octant | A: in 3σ | A: in 3σ and \|Δθ₁₃′\| < 0.5° | B: ≥ 1 root | B: root in 3σ |
|---|---|---|---|---|---|---|
| linear | 2172 | 0.43–0.60 | 0.048–0.065 | 0.008–0.010 | 0.42 | 0.0022–0.0033 |
| C | 14215 | 0.43–0.59 | 0.034–0.048 | 0.006–0.007 | 0.43 | 0.0013–0.0025 |
| S (60 inert) | 17223 | 0.48–0.74 | 0.026–0.038 | 0.005–0.006 | 0.68 | 0.0014–0.0026 |

Pooling the sectors moves each fraction by < 0.01 and leaves the distinct-r count
unchanged, as F3 says it must. **Reading B octant:** the root nearest 45° is in the
upper octant for δ = 0 and the lower for δ = 180, at ≥ 0.9993 of tuples with a root,
in every cell and every kind.

**Small-denominator test (PART 5, linear).**

| reading | δ | 3σ r-interval | q_min | null P(q_min ≤ data) |
|---|---|---|---|---|
| B | 0 | ≈ [0.813, 0.821] | 11 (all four variants) | 0.88–1.00 |
| B | 180 | ≈ [1.218, 1.226] | 9 (all four) | 0.88–0.995 |
| B, NO IC19 1σ | 0 / 180 | [0.81607, 0.81812] / [1.21792, 1.21820] | 49 / 55 | 0.55 / 0.89 |
| A | 0 | ≈ [0.74, 0.92] | 4–5 | 0.44–0.72 |
| A | 180 | ≈ [1.10, 1.35] | 3–4 | 0.46–0.95 |

In reading A, θ₁₃′ moves from 3.5° to 13.3° across the 3σ r-interval.

**Four-variant criterion (PART 7) — expected under the null, not a result.** Some assignments land in all four
3σ windows at fixed δ, in every kind. The reading-B interval [0.813, 0.821] contains 9/11, and the PART 5 null finds
a q ≤ 11 rational in such a window with P = 0.88–1.00. The R1 summary must not quote 9/11 or 11/9. Linear: A 2.7% / 2.4% of tuples (δ 0 / 180), smallest
r = 4/5 / 5/4. B 0.29% / 0.19%: r ∈ 4 distinct values incl. 9/11 (δ 0), and the
single value 11/9 (δ 180). C: A 1.9/1.7%, B 0.19/0.11%. S: A 1.5/1.4%, B 0.21/0.14%.

**Best assignments (PART 4)** reach |χ| = 0.002–0.06° in every cell, e.g. linear NO
IC19 δ 0: (n_μ, n_τ) = (49, 40), any N ≥ 50, θ₂₃′ = 48.553°. The same r recurs for
every N above the labels: N plays no role for linear labels. **Divisor angles:** the
share with n_μ | N and n_τ | N is 0.0112 over all tuples, and 0.000–0.011 among the
3σ hits. No enrichment.

**Solar pair (PART 6). Headline (convention-free; validator, `run-2026-10-23-t3-signed.txt`).** Any label set
(n_e, n_μ, n_τ), with any residue convention, acts on every pair only through the single ratio
r = (n_τ − n_e)/(n_μ − n_e). The same holds for C and S through their own single ratios. Aligning both pairs needs
r = r*₂₃ and r = r*₁₂ at once:

| | δ = 0 | δ = 180° |
|---|---|---|
| r*₂₃ | +0.8157 … +0.8202 | +1.2180 … +1.2221 |
| r*₁₂ | −0.9905 … −1.4653 | −0.5907 … −0.8784 |
| best single r: min over r of max(\|χ₂₃\|, \|χ₁₂\|) | 31.68 … 32.17° | 31.43 … 32.02° |

At r*₂₃ the solar misalignment is \|χ₁₂\| = 34.5–34.6°. **No label set orients both pairs.**

Secondary (convention-dependent): the capture's scan shows linear and C labels at 0.0000 within 3° of θ₁₂ (median
\|Δθ₁₂\| 29–31°), and S at 0.006–0.045 within 1°. With canonical residues, linear r ≥ 0 cannot reach r*₁₂ < 0. With
signed residues, linear labels reach \|Δθ₁₂\| < 1° in 0.006–0.024 of tuples (< 3°: 0.024–0.042). Rotating ν₁–ν₂
leaves θ₁₃ and θ₂₃ fixed to ≤ 7e-15.

## T3: interpretation

**Against the pre-registered refutation:**
1. **(b) fails.** No canon assigns lepton harmonics. The labels are a free input,
   and T3 has no data route to fix them. Question for Chazz, carried forward:
   *which harmonic labels do e, μ, τ carry, if any?*
2. **r\* is not distinguished.** Its q_min (11 / 9 in reading B, 3–5 in reading A)
   sits at the median of the centred-window null (P = 0.44–1.00, never < 0.05).
   The data frame lands where any frame would find a rational of that denominator.
3. **Window-landing (measure-dependent) is generic for linear labels in reading A, with canonical residues** (4.8–6.5%; ≥ 5% in
   7 of 8 cells; "6 of 8" corrected by the validator's recount of the capture, both tables). With signed residues
   (validator) it is 2.6–3.3%, 0 of 8 cells, so this leg is convention-dependent. For C and S, and for reading B, it is below 5%. That is not a
   pass: it reflects how narrow the r-interval is, and that interval's
   denominators are typical (item 2).
4. **The four-variant criterion does not refute** (PART 7: assignments hit all four).
   It is not sufficient on its own; items 1–2 refute.

Verdict: **fails as a data-fixed θ₂₃ mechanism**, on (b) and on the
small-denominator null.

**What the numbers do show (rigorous, PART 0–2):**
- **F1/F2: D3 acts only through the θ₁₃ tilt — consistency check, unitarity.** r* = 1 + U_e2U_e3/(U_τ2U_τ3)
  (column orthogonality): r* = 1 at θ₁₃ = 0 is U_e3 = 0. The narrow reading-B r-window is the flatness of
  sin 2θ₂₃ at 45°. Reading B inverts a function stationary at 45°, so its θ₂₃ is ill-conditioned by construction. A flavor-basis label operator is a
  polynomial in H_e, so T3 is the T0 functional class with the eigenvalues
  relabelled. On the exact μ–τ plane, and at θ₁₃ = 0 for any θ₂₃, r = 1 aligns
  every frame. All θ₂₃ sensitivity comes through ν₁'s μ/τ components. That is why
  the r-windows are narrow (reading B width ≈ 0.007 for the whole 3σ range).
- **The octant in reading B is set by sign(cos δ), not by the labels — consistency check, unitarity.** It comes
  from the subleading U_e3 (Re, cos δ) term in U_τ2, the only piece that breaks θ₂₃ ↔ 90° − θ₂₃. δ = 0 gives
  the upper octant and δ = 180 the lower, for ≥ 99.9% of label choices. With the
  data δ's sign of cos δ, NO IC19 (δ 177) would be predicted lower against a
  measured upper. The other three agree. This is a correlation between δ and the
  octant in the real-U approximation. The data δ also leaves an imaginary
  obstruction of 0.6–11.4° (PART 2), so the real-SO(2) score is an approximation
  there.
- **No single label set orients both pairs (convention-free).** One ratio r has to equal r*₂₃ ≈ 0.82 / 1.22 and
  r*₁₂ ≈ −1.0 / −0.6 (δ 0 / 180) at once. The best compromise leaves ≥ 31.4° on one pair (validator,
  `run-2026-10-23-t3-signed.txt`). Secondary: r*₁₂ < 0 in every cell, so canonical-residue linear labels (r ≥ 0)
  and cos labels (r_C = sin²(a_τ/2)/sin²(a_μ/2) ≥ 0, convention-free) cannot orient ν₁–ν₂ at all, while signed
  linear residues can (0.6–2.4% within 1°).

**What they do not show:**
- Nothing about labels the canon might fix. A canon assignment would be a new
  input, scored once, not scanned.
- Reading A uses the data E (built with data θ₂₃), so its θ₂₃′ is not a prediction
  free of θ₂₃. Reading B is. Its θ₂₃ in-window rates (≤ 0.33%) reflect r-interval
  width, not specialness.
- Linear Φ̂ is not ℤ_N-invariant. The canonical-residue choice sets r ≥ 0. Signed residues were run by the
  validator (`validate-t3-signed.py`):
  - reading-A 3σ: 2.6–3.3%, against 4.8–6.5% with canonical residues;
  - reading-A octant: 0.48–0.76;
  - reading B: roots for 0.71 of tuples, in-3σ 0.15–0.17%, and the octant still set by sign(cos δ) at 1.0000;
  - four-variant criterion still met (A 1.3% / 1.3%, B 0.17% / 0.15%; smallest r 4/5, 9/11, 5/4, 11/9);
  - q_min and its null: unchanged by construction (they depend only on θ₂₃ windows).

  Conclusions unchanged except the 3σ-generic leg (item 3) and the secondary solar sign remark.
- The "|Δθ₁₃′| < 0.5°" column and the θ₁₂ shares are descriptive. No NuFIT θ₁₃ or
  θ₁₂ window was relayed.
- NuFIT values are relayed (the paper-crew transcription via T2's script), not
  re-fetched. Complex δ is not scored. **CP-odd closure** (validator, `validate-t3-jarlskog.py`):
  det[Φ̂, H_ν] = 2iJ(n_μ−n_e)(n_τ−n_μ)(n_τ−n_e)(m₂²−m₁²)(m₃²−m₂²)(m₃²−m₁²), with J = Im(U_e1U_μ2U*_e2U*_μ1) (PDG
  sign). It holds as quoted, with no sign or factor correction: det/formula = 1 to 7e-12 (real part) and 9e-12
  (imaginary) at the 4 data points × 3 label sets and 2000 random points. The agreement is 1e-11, not 1e-12,
  because of floating cancellation in a determinant of size ~1e-11 eV⁶. The labels enter only through the
  Vandermonde factor and rescale J, so they cannot orient through the CP-odd part (Jarlskog, PRL 55 (1985) 1039;
  cited, not fetched).
- T3b (harmonic basis ≠ flavor basis) is not run. Per spec it opens after T3's
  challenge.

## T3: independent reproduction (validator-2, item #20)

`validate-t3-question.py` → `run-2026-10-23-t3-validate.txt` (exit 0, every check PASS). The script uses its own
code and imports nothing from `t3_question.py`. Comparison values are parsed from `run-2026-10-23-t3.txt`.

**Different route.**
- Projective reduction: for q = (0, x, y) the eigenframe of P_E diag(q) P_E depends only on the direction
  w = atan2(y, x) mod 180°. So each observable (3σ, octant, 3σ & |Δθ₁₃′| < 0.5°) is computed once per
  (variant, δ) as a union of w-intervals, with endpoints bisected to 1e-12°. Label tuples are then counted by
  interval membership. The calculator instead evaluates angles per tuple.
- Reading B by inverting the curve w*(θ₂₃) = atan2(−U_μ2U_μ3, U_τ2U_τ3) on a 180001-point grid; the calculator
  bisects roots per direction on a 9001-point grid.
- q_min by direct search.
- F1 in exact Fractions with my own Lagrange basis, and F3 by integer set identities.

**Results.**
- **PART 0–2.**
  - The ε-term frame is (ν₂, ν₃) to 1.2e-15.
  - F1 is exact (200 random label triples). F2: r* = 1 at θ₁₃ = 0 to 2.2e-16. F3 is exact for all N ≤ 60.
  - r*₂₃ and r*₁₂ agree with the capture to 4.8e-11, and arg(A/B) at the data δ to 4.2e-5°.
- **PART 3, all 48 cells** (two tuple sets × three kinds × four variants × δ 0/180): every fraction agrees to
  ≤ 5.0e-5, i.e. the capture's 4 dp. That covers the A octant, A 3σ and A 3σ&θ₁₃ fractions, and the B ≥1-root,
  B root-in-3σ and B nearest-45° octant fractions. Inert counts agree (0 / 60 / 222). Tuple counts are
  71980 / 86272.
- **PART 7** counts agree exactly in all 12 cells (e.g. 1917 / 207 / 1759 / 135 for linear). The distinct linear r
  values are 57 / 4 / 52 / 1, with smallest-denominator r = 4/5, 9/11, 5/4 and 11/9.
- **PART 4.** The best linear assignment for NO IC19 at δ 0 is r = 40/49, θ₂₃′ = 48.553°. The divisor share is
  0.0112, against 0.000–0.011 among hits: no enrichment.
- **PART 5.** q_min agrees in all 8 cells (reading B 11 / 9, reading A 3–5). Reading-B r-intervals agree to 1e-6.
  Reading-A intervals agree within the capture's r-grid step (5e-6). My endpoints are bisected and sit on the
  window bounds to 1e-8°.
- **PART 6.** The solar-pair shares and medians reproduce the capture exactly. The centred-window null
  P(q_min ≤ data) was not re-run.

**Findings (descriptive; no verdict change).**
1. **PART 6, S kind.** The capture does not mask the 60 tuples with q = 0. Since sin π = 1.2e-16, they enter with
   round-off directions. Excluding them moves the median |Δθ₁₂| by +0.003 to +0.017° and the < 1° share by
   ≤ 4e-5.
2. **PART 3 distinct-r for S.** The true count of distinct directions mod 180° is **17220**: exact by gap
   clustering, with no gaps between 1e-14 and 7.6e-8 rad. The capture's 17223 adds 1 because it keeps
   π − 1e-16 apart from 0, the same direction mod 180°, and 2 because rounding at 1e-11 rad splits values. Linear
   (2172, exact Fractions) and C (14215) agree.

**First runs (not captured; script revised before the committed run).**
- My own bugs:
  - a 180001-point θ grid without caching (too slow);
  - initial checks too strict for two capture artifacts: the 5e-6 r-grid, and the PART 6 inclusion above.
- The distinct-count check first assumed +2. The wrap duplicate was found afterwards, so it is now +3. Each
  relaxed check now tests the specific cause rather than a looser number.

**Verdict reproduced; no mismatch in any scored number.** Not independently checked: the relayed NuFIT inputs
(shared) and the PART 5 centred-window null.

## Canon disposition

None. No `content/` change. The gate reproduces canon (selection-rule.md sub-cycle
section, §3a) and does not touch it. The three scope notes concern a calculation
record, not canon; selection-rule.md §3a's table already cites the reference topic
and its claims hold (now computed for all N ≤ 200).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-harmonic-label/harmonic_label_gate.py
python3 calculations/theta23-harmonic-label/validate-t3-question.py   # validator, ~3 min
```

**Follow-up checks (validator-2, item #20, manager), `validate-t3-signed.py` → `run-2026-10-23-t3-signed.txt`
(exit 0).**
- (c) Recount: the linear reading-A 3σ column is ≥ 5% in **7 of 8** cells in both the all-labels and the pooled
  tables. The verdict's "6 of 8" was a miscount and is corrected; the 3σ & |Δθ₁₃′| < 0.5° column is 0 of 8.
- (a) Signed residues: numbers in "What they do not show"; the verdict holds on (b) and q_min.
- (b) The PART 6 headline is now the convention-free joint-alignment obstruction.

No capture was edited.
- (d) PART 5 centred-window null, own route (`validate-t3-qnull.py` → `run-2026-10-23-t3-qnull.txt`, exit 0).
  - Method: Stern–Brocot simplest-rational q_min (checked against brute force on 3000 intervals); reading-B
    r-images by sampling plus golden-section; reading-A components by monotone inversion; 2001 centres in place of
    1001.
  - Agreement: q_min equals the capture in all 18 rows. With the calculator's window convention (data-relative
    offsets), P(q_min ≤ data) agrees to ≤ 5e-4 in every row.
  - With symmetric windows of the same width, P changes by up to 0.27 (e.g. NO IC19 δ 180 reading A: 0.95 →
    0.67). The minimum over all rows and both conventions is 0.441.
  - **The P values do not move materially, and the verdict's "never < 0.05" holds under both conventions.**

**Record edits (#28, validator-2; adversary-3 challenge `files/R1-T3-challenge.md`, all five items adopted;
headline stands).**
1. The unitarity identity is added as the explanation of PART 1–2; r* = 1 at θ₁₃ = 0, the narrow B window and the
   B octant rule are relabelled consistency checks.
2. The δ 0/180 near-mirror is stated (about 4 independent cells).
3. CP-odd closure is verified (new run) and the IO δ-scope is flagged.
4. The 3σ leg is measure-dependent and PART 7 is null-expected.
5. The verdict is "consistency check, known" (King–Luhn; Froggatt–Nielsen; being verified by the paper crew).

No earlier capture was edited.

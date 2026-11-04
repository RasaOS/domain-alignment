---
topic: axiom-a4-emergent-n
title: "Axiom A4: which (N, d*) emerge under each reading, for N <= 400?"
question: "For every reading of axiom A4 in files/R3-derivation.md sec 3 (embedding x parity x zero range x divisor rule x A6), which pairs (N, d*) with N <= 400 admit a kernel, what is the minimal N, and does the divisor rule ever change the family?"
date: 2026-10-27
logged: 2026-10-27
session: crew/fourier-quasicrystals-survey-ope-8b1e (calculator-2, items #11 and #18, request R3)
authors: [CKR (direction), calculator-2 (implementation), theorist-2 (readings and predictions, files/R3-derivation.md)]
status: complete
version-context: "v0.27.1 -> none (lab provenance only)"
scripts: [a4_families.py, analyze_dv.py, validate_a4.py]
runs: [run-2026-10-26.txt, run-2026-10-27.txt, run-2026-10-27b.txt, run-2026-10-27-analyze.txt, run-2026-10-27-analyze-b.txt, run-2026-10-27c.txt, run-2026-10-27c-analyze.txt, run-2026-10-27c-analyze-b.txt, run-2026-10-27d.txt, run-2026-10-27e.txt, run-2026-10-27e-analyze.txt, run-2026-10-27-validate.txt, run-2026-10-27-validate-b.txt]
requires: [python3, numpy, scipy, mpmath]
ground-truth: [lemmas L1-L3 of R3-derivation.md reproduced by brute force over all 9-subsets for N <= 20 (G-a), lemma L5 (G-b), lemma L6 over every family entry (G-k), lcm(1..8) = 840 and lcm(1..9) = 2520 with the DivGap table M = 7..12 (G-c), utoy-2.py:949-960 ring kernel (G-d), FFT = direct DFT sum and the geometric-sum closed form of the DFT of kappa^{d_N} (G-e), two independent solvers agree (G-f, G-i, G-j), explicit mp witness kernels (G-j), 9-cycle circulant closed form and Kac-Murdock-Szego positive definiteness for the A2 eigenvalue routine (G-l)]
verdict: "The literal reading (induced C9, no parity, zero range 1..N-1, A6) admits only N = 9, with d* in 5..8, a forbidden distance that never enters K. Across all computed readings (N <= 400): the 37 hand-predicted families match; divisor closure (D0/D+/DZN) changes 0 of 144 families; Dv (spectrum inside the divisors of N) removes N with too few divisors (P9 E Zf A6: exactly the even N with tau(N) >= 9) and never selects one N. No computed reading has minimum 360 or singles out d* = 7. A2 (K PSD; borderline eigenvalues decided at 80 and 120 digits, none undecided) removes d* = 7 at many pinned-kappa N in P9 E Zh A6-prime, leaving d* = 5 as the unique d* at several N; the literal complex reading changes families but selects neither. The precision rerun (120 digits) changes 0 entries."
canon: [none touched; source text is outside content/ (Flavor repo flavor/v2/360-axioms.txt:21-119); nearest canon row content/EQUATIONS.md:161; feeds files/R3-derivation.md (theorist-2)]
register: rigorous (numerical validation) for the families at N <= 400 under the computed readings; the "degrees-of-freedom threshold" description of Dv is an empirical fit (exploratory); the tau(N) law is a computed identity for N <= 400, not a theorem
---

# Axiom A4: which (N, d*) emerge under each reading, for N <= 400?

## Pre-registration (written 2026-10-26, before any run; commit 92d48b3)

**Question.** Axiom A4 (Flavor repo `flavor/v2/360-axioms.txt:54-86`, not canon) asks for a ring
ℤ_N (Z sub N, the integers mod N), an embedding ι (iota) of 9 sites, and a real kernel k̃ (k-tilde) on
ℤ_N with k̃(0) = 1, divisor-closed Fourier support, and exactly one zero d* (d-star). The text is
ambiguous; theorist-2 listed the readings (files/R3-derivation.md §3) and predicted each family by hand
(§3.2, §3.4). This topic decides each family exhaustively for N ≤ 400 (N at most 400). No N is targeted:
the script scans every N in 9..400 and every d* in the zero range; 360 is read off afterwards as a
comparison only.

**Readings computed** (names from R3-derivation.md §3):
- Emb: I (induced C₉), M (isometric C₉), R4 (realized distance set {0..4}), S (scaled, N = 9s,
  ι(i) = s·i, k̃(s·d) = κ^d), P9-iso (d_N(ιi, ιj) = |i − j|), P9-ind (induced path, A6 values κ to the
  ambient distance). The Inj row (any injection) is not in this item's scope and is not computed.
- Par: E (k̃(d) = k̃(N − d)) or O (k̃ free). Zero: Zf (unique zero over 1..N−1) or Zh (over 1..⌊N/2⌋).
- A6: A6 (k̃ = κ^d on every realized distance, κ in (0,1)) or A6′ (same, except 0 at d* when d* is realized).
- Div: none (baseline), D0, D+, Dℤ_N (divisor-closed support, three readings of "m | n"), Dv-sub
  (support of k̂ inside {0} ∪ ±Div(N)), Dv-eq (support equal to it).

**Method fixed in advance.** Embeddings: exhaustive backtracking / forced enumeration for every
N ≤ 400 (not assumed from L1-L3). Kernel feasibility at fixed (N, image, d*): the equalities are linear in
k̃ with right-hand sides polynomial in κ (kappa) of degree ≤ 8, so solvability and "identically zero"
are decided on polynomial coefficients (np.roots for the finitely-many-κ case), not by sampling.
Divisor-closed readings: generic support (complement of the identically-zero k̂(n)) tested for closure.

**Gates (ground truth, must pass before any family is quoted).** G-a … G-f as listed in the frontmatter;
G-g … G-k were added during the work (see "Run history"), never removed.

**Prediction (R3-derivation.md §3.4).** For D0, D+, Dℤ_N the family equals the no-divisor-rule family in
every reading (L5: divisor closure never fixes N), and equals the §3.2/§3.4 entries where theorist-2 gave
one. Dv: no prediction.

**Refutation.** Any gate failing; any reading where D0/D+/Dℤ_N changes the family; any §3.4 entry that
differs from the computed family at any N ≤ 400.

## Pre-registration #18 (written 2026-10-27, before run 4)

Item #18 answers files/R3-adversary.md (objections 1-7). Run 4 is a new file; run-2026-10-27b.txt stays as is.

- **(a) Precision.** The Dv scan is rerun at 120 digits with zero threshold 1e-60. Every thresholded
  quantity is logged as a margin per reading and per category: the smallest |value| called nonzero and
  the largest |value| called zero. The G-j reference runs at **100 digits / 1e-45**, a different precision
  and threshold. The families are diffed against `families-2026-10-27b.json`.
  - Prediction: 0 changed entries; margin gap > 20 orders of magnitude around the threshold.
  - Refutation: any changed entry, or a margin within 10 orders of the threshold.
- **(b) A2.** K (9×9, K_ij = k̃(d_N(ιi, ιj))) must be positive semidefinite at some feasible κ (kappa), for some
  image. When κ is free ('all' path) it is tested at κ = 1e-3; when κ is pinned, at the root itself.
  Reads: K sub i j equals k-tilde of the ring distance between the embedded sites i and j.
  - Gate G-l: the 9-cycle circulant closed form, and Kac–Murdock–Szegő positive definiteness.
  - Prediction: no removal where κ is free (K → I as κ → 0). Removals are possible only at pinned roots.
    No prediction on which.
- **(c) Literal complex reading (DvC).** k̃ complex, k̂ supported in {0} ∪ Div(N) with no ± mirror.
  - Under O, the basis is e^{2πind/N}, n ∈ {0} ∪ Div(N). Reads: e to the 2 pi i n d over N.
  - Under E, evenness forces n and N − n both in the support, so the basis is cos over that symmetric part.
  - Same constraints, A2 filter, G-j reference, and margins as Dv. No prediction.
- **(d) τ conjecture (theorist-2).** P9 E Zf A6 Dv_sub family = {even N ≤ 400 : τ(N) ≥ 9}. Reads: tau of N,
  the number of divisors of N, is at least 9. Exact set comparison against run 3 and run 4; every mismatch
  listed.
  - Refutation: any mismatch.
- **(e) DivGap.** M = 7 → (60, 7) and M = 8 → (120, 7), derived by lcm arithmetic in R3-adversary.md §6. They are
  now run as gate G-c and in the DivGap section.

## Method

The unknown is a real kernel k̃ on ℤ_N. For a reading and a candidate (N, d*) the constraints are:

- k̃(0) = 1. Reads: k-tilde of 0 equals 1.
- k̃(a) = κ^e at every realized ambient distance a, e its source exponent (A6), or 0 when a = d* (A6′).
  Reads: k-tilde of a equals kappa to the power e.
- k̃(d*) = 0, and k̃(d) ≠ 0 for every other d in the zero range (Zf: 1..N−1; Zh: 1..⌊N/2⌋).
  Reads: k-tilde of d-star equals zero; k-tilde of d is not zero (≠, "is not equal to") elsewhere.
- Parity E: k̃(d) = k̃(N − d). Reads: k-tilde of d equals k-tilde of N minus d.
- Fourier rule on k̂(n) = Σ_{d=0}^{N−1} k̃(d) e^{−2πind/N}. Reads: k-hat of n equals the sum (Σ, sigma),
  over d from 0 to N minus 1, of k-tilde of d times e to the minus 2 pi i n d over N.

Embeddings are enumerated exhaustively for every N ≤ 400: backtracking over every point of ℤ_N for M and
P9-iso; growth enumeration of connected 9-subsets for I and P9-ind; the ball B(0, 4) for R4. Every image
has one realized-distance profile per N.

Two solvers:
1. **Coordinate solver** (no rule, D0, D+, Dℤ_N). The equalities fix coordinates of k̃, so feasibility is
   combinatorial: conflicts, forced zeros, and the generic Fourier support (an n is excluded only if every
   free coefficient of k̂(n) vanishes, which is tested exactly with integer arithmetic, and its fixed part is
   the zero polynomial in κ). There is no floating-point decision beyond 1e-9 on O(1) polynomial
   coefficients.
2. **Spectral solver** (Dv). k̃ = Σ_c α_c cos(2πn_c d/N) (+ β_c sin under O), with n_c ranging over
   classes of {0} ∪ ±Div(N). Reads: k-tilde of d is the sum over classes c of alpha sub c times cosine of
   2 pi n sub c d over N. The constraint matrices are badly conditioned: base singular values reach 5.7e-14
   relative (run 4). The solver therefore decides rank, consistency in κ (polyroots on degree ≤ 8
   polynomials) and forced values in mpmath: 80 digits with a 1e-40 threshold in run 3, and 120 digits with
   1e-60 in run 4. Double precision is only a prefilter. A row whose double residual is ≥ 1e-6 is called
   non-forced without an mp check; double error on that residual is ~1e-15, because the mp-orthonormal basis
   makes it well conditioned. Every candidate below 1e-6 is re-decided in mp. The 9 worker processes are
   deterministic per N.
3. **Literal complex reading (DvC, run 4).** k̃ is complex, with k̂ supported in {0} ∪ Div(N) and no mirror.
   - Under O the basis is e^{2πind/N}. Reads: e to the 2 pi i n d over N.
   - Under E the basis is cos over the part of the support that is closed under n ↦ N − n.
   - The solver is the same, conjugate-aware code.
4. **A2 filter (run 4).** For each feasible entry, K (9×9, K_ij = k̃(d_N(ιi, ιj))) must have smallest
   eigenvalue ≥ −1e-12 at some feasible κ, for some image. Pinned κ is tested at the root; free κ at
   κ = 1e-3.

## Ground truth & validation (run 3 `run-2026-10-27b.txt`; runs 4 and 6 `run-2026-10-27c.txt`, `run-2026-10-27e.txt` repeat every gate)

| gate | what | result |
|---|---|---|
| G-a | fast enumerators vs brute force over all 9-subsets ∋ 0, N ≤ 20 (up to rotation) | all equal; induced C₉, isometric C₉, realized {0..4} only at N = 9; isometric P₉ first at 16; induced P₉ first at 10 (L1-L3 confirmed) |
| G-b | L5: random k̃ in the constraint space, N 9..40, E and O | 0 vanishing k̂(n); min abs k̂(n) 5.504e-04 |
| G-c | lcm(1..8), lcm(1..9); DivGap table M = 8..12 (run 3), M = 7..12 (run 4) | 840, 2520; (60,7) [run 4], (120,7), (360,7), (360,7), (2520,11), (2520,11) |
| G-d | utoy-2.py:949-960 ring kernel, forbidden_d = 7 vs plain κ^d | max abs diff 0.0 (the zero never fires); control forbidden_d = 2 differs (2.5e-03) |
| G-e | FFT vs direct DFT; DFT of κ^{d_N} vs 1 + 2 Re[z(1−z^m)/(1−z)] | 8.4e-13; 6.2e-15 |
| G-f | coordinate solver vs spectral SVD solver with full support, N ≤ 60 | 21740 cases, 0 disagreements |
| G-i | Dv v2 vs run-1 double solver, N ≤ 40 (where run 1's own checks passed) | 5016 decisions, 0 disagreements |
| G-j | Dv v2 vs independent full-mp reference (one SVD of the whole system, every row tested against the null space), all N ≤ 30 + 1000 random cases N 36..400; plus mp witness kernels | 4197 decisions (925 feasible), 0 disagreements; 0 witness failures |
| G-k | lemma L6 (E + Zf ⇒ d* = N/2) over every family entry of the scan | 0 violations (runs 3 and 4) |
| G-j run 4 | main solver (120 digits, 1e-60) vs reference at a **different** precision and threshold (100 digits, 1e-45), for Dv and for DvC | Dv: 4197 decisions (925 feasible), 0 disagreements; DvC: 4214 decisions (227 feasible), 0 disagreements; 0 witness failures for both |
| G-l run 4 | A2 eigenvalue routine: 9-cycle K vs min_k [1 + 2 Σ_{d=1}^{4} κ^d cos(2πkd/9)]; Kac–Murdock–Szegő positive definiteness | max err 1.23e-15; min eigenvalue 5.181e-03 over κ = 0.01..0.99 |

In G-e, z = κe^{iθ} and m = (N−1)/2. Reads: z equals kappa times e to the i theta; m is N minus 1, over 2.
G-l reads: the smallest eigenvalue is the minimum over k of 1 plus twice the sum, over d from 1 to 4, of
kappa to the d times cosine of 2 pi k d over 9.

## Key results

**Margin first (run 6, `run-2026-10-27e.txt`, N ≤ 400, every mp decision of the scan).**
- The smallest value called nonzero is **5.8e-26** and the largest value called zero is **5.0e-108**.
  Both are relative, as compared. The 1e-60 threshold sits 34 orders below the first and 48 above the
  second.
- 120-digit families equal run 3's (80 digits) in every entry.

**0. The literal reading.** The text fixes these choices:
- the embedding is an induced subgraph ≅ C₉ (I);
- the zero range is 1..N−1 (Zf);
- no parity is stated, and k̃ is defined on 0..N−1 (O);
- A6 applies.

That reading admits **only N = 9, with d* ∈ {5, 6, 7, 8}**. Every one of those distances exceeds ⌊9/2⌋ = 4,
so by L7 it never enters K̃: the forbidden distance does nothing. d* = 7 is one of the four, not singled out.
The line-119 Proposition (N = 360, d* = 7) does not hold under the literal reading.

**1. Predictions.** Theorist-2 gives a family for 37 of the 48 (Emb × Par × Zero × A6) readings. All 37
match the computed family at **every N ≤ 400 where the reading has an embedding**
(`run-2026-10-27-analyze-b.txt`: "readings with a prediction: 37; matching at every embedded N: 37").
24 of the 37 are single-N checks at N = 9 (I/M/R4); 13 are checked at many N
(`run-2026-10-27c-analyze-b.txt`: "single-N checks (N = 9): 24, multi-N: 13").
The other 11 readings (S with A6′; P9-iso O Zf A6′; P9-ind except E Zf) have no prediction. Their
computed families are in the capture and the JSON.

Caution on the main capture: its "pred MATCH all N" label on those 11 lines checks only N without an
embedding, so it is not evidence. Use the analyze-b count. The L1-L3 collapse to N = 9 for I/M/R4 is
confirmed by exhaustive enumeration up to N = 400, not only by the lemmas.

**2. Divisor closure (D0, D+, Dℤ_N) never fixes N.** It changes **0 of 144** reading-families, and
0 cases were undecided (the generic support was always closed). This confirms L5.

**3. Families (Div = none; identical for D0/D+/Dℤ_N).**

| reading | family, N ≤ 400 | minimal (N, d*) | N = 360 |
|---|---|---|---|
| I / M / R4, E, Zf | none | none | excluded |
| I / M / R4, Zh, A6 | none | none | excluded |
| I / M / R4, Zh, A6′ | N = 9 | (9, {1..4}) | excluded |
| I / M / R4, O, Zf, A6 / A6′ | N = 9 | (9, {5..8}) / (9, {1..8}) | excluded |
| S, E, Zf, A6 or A6′ | N = 18t (22 values) | (18, 9) | d* = 180 |
| S, Zh, A6 | N = 9s, s ≥ 2 | (18, {1,3,5,7,9}) | d* ∈ 1..180 except 40, 80, 120, 160 |
| P9-iso, E, Zf, A6 | even N ≥ 18 | (18, 9) | d* = 180 |
| P9-iso, E, Zf, A6′ | even N ≥ 16 | (16, 8) | d* = 180 |
| P9-iso, Zh, A6 | every N ≥ 18 | (18, 9) | d* ∈ 9..180 (7 excluded, realized) |
| P9-ind, E, Zf, A6′ | even N ≥ 10 | (10, 5) | d* = 180 |
| P9-ind, E, Zf, A6 | even N ≥ 18 | (18, 9) | d* = 180 |

Wherever d* is unique at an N, it is N/2 (E with Zf). The only exceptions are the trivial Zh cases at
N = 18, 19, where the range 9..⌊N/2⌋ has one element. All 48 no-rule lines are in the capture.

**4. Dv (spectrum inside {0} ∪ ±Div(N)), the one rule with teeth.**
- Dv-sub and Dv-eq give identical families in all 48 readings.
- Every Dv family is a subset of its no-rule family. Dv removes N; it never adds one.
- What it removes is mostly N with too few divisors.
- **Criterion, in words.** A reading is *trivial* if both its Dv and no-rule families lie inside {9}. A
  non-trivial reading is an *exact fit* if some single integer t makes its Dv-sub family's set of N equal to
  {N in its no-rule family : m(N) ≥ t}. m(N) is the number of real basis functions on {0} ∪ ±Div(N), and t
  is refitted per reading (one free parameter each). An *exception* is an N in the symmetric difference at
  the best t.
- **Count (`run-2026-10-27e-analyze.txt`).** 24 trivial readings (I, M, R4). Among the 24 non-trivial,
  **15 are exact fits**. The other 9, with their exceptional N, are:
  - P9-ind E Zh A6 (225) and P9-iso E Zh A6 (225);
  - P9-ind E Zh A6′ (12);
  - P9-ind O Zf A6′ (10, 15) and P9-ind O Zh A6′ (10, 15);
  - S E Zf A6, S E Zf A6′ and S E Zh A6 (162, 306, 342);
  - S E Zh A6′ (153, 171, 243, 333).
- R3-adversary.md §3 counted 13 exact fits. Its list of exceptional N matches the one above, but it
  counted 11 readings where the per-reading list above has 9. Anyone can recount from the analyze capture.
- The exceptions are unexplained. For example, 225 is excluded under P9 E Zh A6 although m(225) ≥ t.
- Example values under E: m(36) = 9, m(60) = 12, m(360) = 24.
- **τ law (theorist-2's conjecture, item #18 (d)), exact for N ≤ 400:** the P9-iso and P9-ind E Zf A6
  Dv-sub families are each exactly {even N ≤ 400 : τ(N) ≥ 9} (71 N), with d* = N/2 at every N. This holds
  in run 3, and in run 6 both without and with the A2 filter, with 0 mismatches either way
  (`run-2026-10-27e-analyze.txt`). Reads: tau of N, the number of divisors of N,
  is at least 9.
- Minima move up: P9 or S with E, Zf has minimum **(36, 18)** (no rule: (18, 9)); P9-iso Zh A6′ has
  (24, {2, 5, 7}); P9-ind Zh A6′ has (12, {2, 5}); P9 O Zf A6′ has (16, {2, 5, 7}).
- 360 is a member wherever the no-rule family contains it, with the same d* set. It is never the
  minimum, and d* = 7 is never singled out: it appears only inside multi-element sets such as {2, 5, 7}
  at N = 16 or 24.

**5. DivGap (R3 §3.3, distance domain; lcm arithmetic).** Take the N whose divisors include all of 1..M
except exactly one. The minimum is lcm of the rest, with the excluded value e required not to divide it.
Run 4 gate G-c gives:
- **M = 7 → (60, 7)**, M = 8 → (120, 7), M = 9 → (360, 7), M = 10 → (360, 7), M = 11 and 12 → (2520, 11).
- So d* = 7 is stable for M = 7..10 while N moves 60 → 120 → 360 → 360. That is 360 = lcm(1..9)/7
  restated, not an emergence.
- M = 8 is the distance range of the 9-site path the code uses (1..8), and it gives 120. M = 9 has no
  derivation from A4: 9 is the site count, not a distance.

All N ≤ 400 (run 4):
- M = 7: 11 N, (60,7) (84,5) (120,7) (168,5) (180,7) (210,4) (240,7) (252,5) (300,7) (336,5) (360,7).
- M = 8: (120,7) (168,5) (240,7) (336,5) (360,7).
- M = 9, 10: only (360, 7).

**6. A2 (K positive semidefinite) on the Dv families (run 6; run 4's A2 families are identical in every
entry).**
- **How each eigenvalue was decided.** If double |eig| ≥ 1e-8, the double value decides.
- Otherwise the eigenvalue is evaluated in mp twice: at 80 digits with the κ root rounded to 80 digits, and
  at 120 digits.
  - It is a **zero** if it shrinks with precision (|e₁₂₀| < 1e-90 and |e₈₀| < 1e-60).
  - It is **converged** if the two values agree to 1e-6 relative and exceed 1e-30.
  - Anything else is **undecided**, and is listed rather than forced.
- **Result.** 1706 eigenvalues were re-decided: **50 zero** (max |e₈₀| 7.5e-81, max |e₁₂₀| 5.0e-120;
  singular but positive semidefinite K), **1656 converged** (all positive, smallest 4.5e-13), **0 undecided**.
- So 1656 deciding eigenvalues lie in 1e-30 < |eig| < 1e-8, and the two-precision test settles every one.
  They are genuine small positive values from κ roots near 1, where K is nearly all-ones.
- A2 removes **868 entries** (sub and eq together), all in three readings with E, Zh and A6′, where κ is
  pinned to a root.
- No entry with free κ is removed, as predicted. No N = 360 entry changes.
- **P9-ind E Zh A6′:** 212 entries removed, 47 N leave the family. The minimum (12, {2, 5}) becomes
  **(12, 5)**, and d* is unique (= 5) at N = 12, 24, 30, 42, 54, 66.
- **P9-iso E Zh A6′:** 211 entries removed. The minimum (24, {2, 5, 7}) becomes **(24, 5)**, and d* is
  unique (= 5) at N = 24, 30, 42, 54, 66.
- **In both P9 readings, d* = 7 is removed by A2** at N = 24, 30, 40, 42, 54, 56, 66, 70, 78, 88, … (list
  in the capture).
- **S E Zh A6′:** 11 entries removed and no N leaves. The minimum (18, {4, 8}) becomes (18, 4); d* becomes
  unique at 11 N, e.g. (18, 4), (54, 12), (162, 36).
- The τ law survives A2 unchanged.
- Removal margin: in the removed entries the best smallest-eigenvalue was decided in double and was
  clearly negative. The per-reading failing magnitudes are in the run-6 capture's A2 section.

**7. The literal complex reading DvC (k̂ in {0} ∪ Div(N), no mirror; run 4).**
- Under E it admits **no model at any N ≤ 400** in every reading. Evenness needs the support closed under
  n ↦ N − n, which leaves too few functions.
- Under O the families shrink further than under Dv:
  - P9 O Zf/Zh A6 starts at **(48, 9..47)** / (48, 9..24);
  - P9 O A6′ starts at (36, 1..8);
  - S O starts at (18, ·).
- 360 is a member with the same d* sets as under Dv. 360 is never the minimum, and d* is never unique.
- DvC-sub = DvC-eq throughout. A2 removes nothing in DvC.
- The threshold description fits 20 of 24 non-trivial readings (t refitted).

**8. Precision (runs 4 and 6 vs run 3).**
- Rerun at 120 digits with a 1e-60 threshold: **0 entries differ** from run 3 over all 144 reading keys.
- Measured margins over every mp decision of the scan: the **smallest value called nonzero is 5.8e-26**
  and the **largest value called zero is 5.0e-108**. Both are relative, as compared. The threshold 1e-60
  sits 34 orders below the first and 48 above the second.
- Run 3's 1e-40 threshold was therefore 14 orders below the smallest genuine value.
- Per category and per reading, in the capture's MARGINS section:
  - base singular values ≥ 5.7e-14;
  - d* row residuals ≥ 4.3e-13;
  - forced values ≥ 5.8e-26;
  - noise ≤ 2e-108 in every category.

## Interpretation

**What the numbers show.**
- Under every **computed** reading (the grid of §3 plus A2 and the literal complex reading, N ≤ 400), the
  emergent N with no divisor rule is fixed by three inputs: the site count (9, through the cycle or the path
  diameter 8), the parity of k̃, and A6. This is theorist-2's §3.4 pattern. It is not a claim about
  readings that were not computed (Inj, or other choices of the A3 permutation group).
- Divisor closure contributes nothing (L5, 0/144).
- Dv is the only rule under which the divisor structure of N matters, and it acts as a
  degrees-of-freedom filter: N needs enough divisors for the spectrum to carry the ~10 constraints. It
  raises some minima (to 36, 24, 16 or 12). Under it, 360 = 2³·3²·5 (2 cubed times 3 squared times 5)
  passes because it has many divisors, as many other N do; it is not selected.
- A2 bites only where κ is pinned. There it prefers d* = 5 over 7 on the 9-site path (P9 E Zh A6′).
- The only statement found that yields (360, 7) is DivGap. That is lcm arithmetic in the distance domain,
  not A4's text, and its N moves with M (60, 120, 360 for M = 7, 8, 9).

**What they do not show.**
- Nothing here bears on N > 400 (Dv was not scanned to 720 as R3 §7 suggested).
- The Inj reading was not computed (out of scope).
- A2 was imposed on the Dv and DvC families only. The no-rule families keep free κ, and K → I as κ → 0, so A2
  removes nothing there (argument, not computed).
- The threshold description of Dv is an empirical fit with t per reading and listed exceptions, not a
  theorem. The τ law is an identity checked for N ≤ 400 only.
- Infeasible verdicts carry no certificate beyond the solver logic. The measured margins and two
  independent solvers at different precision and threshold (G-j covers all N ≤ 30 plus 1000 random cases
  per kind) are the evidence. G-k is a theorem check on the E/Zf readings only.
- Nothing here says which reading Chazz intends. Gaps G1-G8 of R3-derivation.md §6 stay open.

## Run history (every capture kept; none edited)

- `run-2026-10-26.txt` (run 1): Dv solved in double precision. Gates passed. The Dv checks **FAILED**:
  25,558 witness failures and 20,020 disagreements with mp, starting at N = 80, where constraint singular
  values reach ~1e-9 and forced zeros (e.g. k̃(71) = k̃(9) under E) were read as nonzero. **Its Dv
  families are invalid.** Its no-rule/D0/D+/Dℤ_N families are valid and identical to run 3.
- `run-2026-10-27.txt` (run 2): mp solver v2 at 50 digits with a 1e-38 threshold. G-i and G-j passed, but
  the new full-scan check G-k found 24 L6 violations (e.g. N = 304, d* = 9), from a 12-digit precision
  loss when normalizing a ~3e-12 residual. **Its Dv families are invalid** in those 16 (reading, N)
  entries. Every other entry is identical to run 3.
- `run-2026-10-27b.txt` (run 3): 80 digits, single 1e-40 threshold, all checks pass.
  `families-2026-10-27b.json` holds every family as d* ranges per N. The JSON files for runs 1 and 2 are kept
  beside their captures.
- `run-2026-10-27c.txt` (run 4, item #18, the current record): 120 digits / 1e-60, reference 100 / 1e-45,
  margins, A2, DvC, DivGap M = 7. All checks pass; 0 diffs vs run 3; 84 min on 9 workers.
  `families-2026-10-27c.json` adds the `_A2` and `DvC_*` families.
- `run-2026-10-27c-analyze.txt` and `run-2026-10-27c-analyze-b.txt`: `analyze_dv.py` on the run-3 and run-4
  JSON (τ law, threshold tally, prediction count). analyze-b adds the A2-effect section and is otherwise
  identical.
  - Run 4's A2 verdicts used double precision on eigenvalues as small as 1e-13 to 1e-18, so they were not
    quotable until run 6 re-decided them. Run 6 confirms every one.
- `run-2026-10-27d.txt` (run 5): **failed record**. The process died at N ≤ 260, when the session ended;
  there is no result.
- `run-2026-10-27e.txt` (run 6, the current record): as run 4, plus the two-precision A2 decision.
  - It ran detached (setsid + nohup + caffeinate) with a resumable per-N cache in a scratch folder
    (`files/a4-cache-run6`, not committed).
  - All checks pass. 0 diffs vs run 3 over the 144 run-3 keys, and every family equals run 4.
  - `families-2026-10-27e.json` holds the full set.
- `run-2026-10-27e-analyze.txt`: `analyze_dv.py` on runs 3 and 6 (τ law with and without A2, tally,
  prediction split, A2 effect).
- `run-2026-10-27-analyze.txt`: `analyze_dv.py` applied to the run-3 JSON (Dv-sub = Dv-eq; threshold law).
- `run-2026-10-27-analyze-b.txt`: the same, plus the explicit prediction count (37 of 37 match). Its
  first section is identical to the analyze capture.

## Canon disposition

No canon change. A4 has no row in `content/EQUATIONS.md`, and nothing here edits `content/`. The result
feeds theorist-2's `files/R3-derivation.md` (§3.4 now numerically validated for N ≤ 400; the DP-2/Dv row
filled for N ≤ 400). Any canon row for A4 waits on Chazz's reading (gaps G1-G8).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/axiom-a4-emergent-n/a4_families.py 400 --json calculations/axiom-a4-emergent-n/families-2026-10-27e.json --diff-json calculations/axiom-a4-emergent-n/families-2026-10-27b.json --cache <scratch-dir>   # run 6, 1.5-3 h on 10 cores
python3 calculations/axiom-a4-emergent-n/analyze_dv.py calculations/axiom-a4-emergent-n/families-2026-10-27b.json calculations/axiom-a4-emergent-n/families-2026-10-27e.json
python3 calculations/axiom-a4-emergent-n/a4_families.py 40     # quick check, ~2 min
```

## Independent reproduction (validator, item #19, 2026-10-27)

Script `validate_a4.py` (own code; `a4_families.py` is neither imported nor read). It was written from
R3-derivation.md §1 and §3 and this record's Method section. The families JSON is read only for the final
comparison. Environment: python 3.11.10, numpy 1.26.4, mpmath 1.3.0.

**Solver.**
- Embeddings are built directly: P9-iso is a 9-site arc with N ≥ 16; P9-ind is the same arc with N ≥ 10,
  valued κ to the ambient distance; S is N = 9s.
- I (the induced C₉ embedding) is tested by brute force over every 9-subset containing 0, for N ≤ 20.
- No rule and D0 use a coordinate solver, plus the DFT support of a random generic member.
- Dv_sub writes k̃ = Σ_c α_c cos(2πn_c d/N) over the classes of {0} ∪ ±Div(N). Read aloud: k-tilde of d
  equals the sum over classes c of alpha sub c times cosine of 2 pi n sub c d over N. The solver does
  Gauss-Jordan elimination in mpmath (not SVD) to get the rank, the polynomial consistency conditions in κ
  (kappa), with roots from `mp.polyroots`, and the forced values.
- Every decision is taken at 50 and at 90 digits, and the two must agree.
- Every feasible entry gets an explicit witness kernel, checked directly at 80 digits: imposed values to
  1e−30, the other zero-range values > 1e−20, and the DFT off {0} ∪ ±Div(N) below 1e−30.
- A2: K_ij = k̃(|i−j|), i, j = 0..8. Read aloud: K sub i j equals k-tilde of the absolute value of i minus j.
  Its smallest eigenvalue is computed by `mp.eigsy` at each pinned κ root, at 50 and 90 digits.

**Runs.**
- `run-2026-10-27-validate.txt` (run 1): every family matched, but 3 witnesses per embedding failed my own
  1e−30 bar, at N = 336, 360, 396. The imposed-value error was 1e−30 to 3e−28 and the off-support DFT
  about 1e−55. The witness α had been taken from the 50-digit solve, and the constraint matrix is
  ill-conditioned at large N. This was a tolerance artefact in the check, not a family difference. The run 1
  script is in commit 0f672b1.
- `run-2026-10-27-validate-b.txt` (run 2): the witness is built from the 90-digit solve, with the same bar.
  All gates pass.

| item | my result (run 2) | record / JSON (families-2026-10-27e.json) | verdict |
|---|---|---|---|
| (1) P9-iso and P9-ind, E Zf A6 Dv_sub, N ≤ 400, every d* tried | 71 N each, d* = N/2, minimum (36, 18); 0 precision disagreements; 0 witness failures | {even N ≤ 400 : τ(N) ≥ 9}, 71 N; JSON identical | **MATCH** |
| (2) L5 on P9-iso E Zh A6, P9-iso O Zf A6, S E Zf A6, P9-ind E Zf A6′, N ≤ 120 | no-rule family = D0 family in all four (103, 105, 6, 56 N). The generic DFT support is closed in every entry | JSON no-rule families identical; the record's claim is D0 = no rule | **MATCH** |
| (3) literal reading I O Zf A6 | induced C₉ exists only at N = 9 (brute force, N ≤ 20); d* ∈ {5, 6, 7, 8} | (9, {5..8}) | **MATCH** |
| (4) A2 at P9-iso E Zh A6′ Dv_sub, N = 24, d* = 1..12 | Dv_sub {2, 5, 7}, each κ pinned. Smallest eigenvalue of K at 50 / 90 digits: d* = 2, κ = 0.553592, −0.213071; d* = 5, κ = 0.687456, +0.055373; d* = 7, κ = 0.817654, −0.081945. After A2: {5} | Dv_sub {2, 5, 7}; Dv_sub_A2 {5} | **MATCH** |

τ(N), tau of N, is the number of divisors of N. Tolerances: decisions are relative 10^(−dps/2), that is 1e−25 at
50 digits and 1e−45 at 90 digits, chosen as half the working precision. Equal decisions at both precisions are
the evidence they are not threshold-driven. The A2 removals sit far from zero: the eigenvalues are −0.21 and
−0.08, against an A2 tolerance of −1e−12.

**What this does not show.**
- The τ law is reproduced as a computed identity for N ≤ 400 only. It is not proved.
- Items 2–4 cover the readings and ranges listed, not all 144 keys.
- DvC, Dv_eq, the M and R4 embeddings, and the S readings under Dv were not reproduced.
- The I-embedding brute force stops at N = 20; above that it rests on lemma L1.


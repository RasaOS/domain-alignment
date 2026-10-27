---
topic: axiom-a4-emergent-n
title: "Axiom A4: which (N, d*) emerge under each reading, for N <= 400?"
question: "For every reading of axiom A4 in files/R3-derivation.md sec 3 (embedding x parity x zero range x divisor rule x A6), which pairs (N, d*) with N <= 400 admit a kernel, what is the minimal N, and does the divisor rule ever change the family?"
date: 2026-10-26
logged: 2026-10-26
session: crew/fourier-quasicrystals-survey-ope-8b1e (calculator-2, item #11, request R3)
authors: [CKR (direction), calculator-2 (implementation), theorist-2 (readings and predictions, files/R3-derivation.md)]
status: ongoing (pre-registered; not yet run)
version-context: "v0.27.1 -> none (lab provenance only)"
scripts: [a4_families.py]
runs: []
requires: [python3, numpy]
ground-truth: [pending - see Pre-registration]
verdict: "pending"
canon: [none touched; source text is outside content/ (Flavor repo 360-axioms.txt:21-119); nearest canon row content/EQUATIONS.md:161]
register: exploratory until the gates pass
---

# Axiom A4: which (N, d*) emerge under each reading, for N <= 400?

## Pre-registration (written 2026-10-26, before any run)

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

**Gates (ground truth, must pass before any family is quoted).**
- G-a: brute force over all 9-subsets containing 0, N ≤ 20, agrees with the fast enumerators: induced C₉
  only at N = 9, isometric C₉ only at N = 9, realized set {0..4} only at N = 9, isometric P₉ first at
  N = 16, induced P₉ first at N = 10 (lemmas L1-L3 of R3-derivation.md).
- G-b: lemma L5 numerically for N ≤ 40: random k̃ in the constraint space has full Fourier support and
  exactly the imposed zeros (report minimum |k̂(n)| and |k̃(d)|).
- G-c: DivGap lcm table M = 8..12 gives (120, 7), (360, 7), (360, 7), (2520, 11), (2520, 11); known
  lcm(1..8) = 840, lcm(1..9) = 2520.
- G-d: utoy-2.py:949-960 ring kernel with forbidden_d = 7 equals the plain κ^d ring kernel (reimplemented
  from the cited lines).
- G-e: DFT convention: FFT equals the direct O(N²) sum to 1e-12, and the DFT of κ^{d_N} matches the
  textbook geometric-sum closed form (N odd).
- G-f: two independent feasibility solvers (coordinate solver, and the spectral-basis SVD solver with the
  full frequency set) agree on every (reading, N, d*) for N ≤ 60.

**Prediction (R3-derivation.md §3.4).** For D0, D+, Dℤ_N the family equals the no-divisor-rule family in
every reading (L5: divisor closure never fixes N), and equals the §3.2/§3.4 entries where theorist-2 gave
one. Dv: no prediction.

**Refutation.** Any gate failing; any reading where D0/D+/Dℤ_N changes the family; any §3.4 entry that
differs from the computed family at any N ≤ 400.

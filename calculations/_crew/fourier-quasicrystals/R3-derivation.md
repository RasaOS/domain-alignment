# R3 — Axiom A4 formalised: readings, consistency, emergent (N, d*)

theorist-2, item #9, 2026-10-26. Read-only work; no numbers run by me. Every claim below is marked
**[proof]** (hand algebra / combinatorics, checkable line by line), **[given]** (stated by the source text,
code, or a committed run), **[sketch]** (argument outline with a named missing step), **[open]**, or
**[conjecture]** (my expectation, for the calculator to settle).

**Correction log.**
- 2026-10-27: §3.4 pattern sentence on unique d* corrected (old sentence struck, kept); exposed by
  `calculations/axiom-a4-emergent-n/run-2026-10-27.txt` lines 385, 397, 409, 421.
- 2026-10-27 (b), per `files/R3-adversary.md` (#17): L5 proof reason corrected (obj 5; old sentence struck);
  §4 register citation moved off the superseded run-2 "pred MATCH" label to run 3 / analyze-b (obj 4); the
  τ(N) ≥ 9 statement marked [conjecture], pending calculator-2's test; §3.4 Dv row filled from run 3 but held
  open; DivGap note extended with M = 7, 8 (obj 6); literal-reading headline added (obj 7); scope of "every
  reading" narrowed to the computed readings, A2 (PSD) and complex no-mirror Dv named as not computed (obj 1).
- 2026-10-27 (c), after #18 (commit f497430, run 6 = `run-2026-10-27e.txt`): §3.4 Dv row **closed**; the τ law
  changes from [conjecture] to **verified for N ≤ 400, not proved**; A2 and the complex reading DvC are now
  computed (§2, §3.4, §6 G8/G9 updated); new §3.5 gives a partial proof route for the τ law.
- 2026-10-27 (d), after #20 (`calculations/tau-law-quadrature/`, fb7faf4) and #19 (validator MATCH): the §3.5
  sign-change condition is valid but **is not the reason** — it holds at only 19 of the 67 τ ≥ 10 N; the uniform
  fact is rank 10 (non-interpolability). §3.5 bullet annotated; new §3.6 is the proof attempt on the three targets.
- 2026-10-27 (e), per `files/R3-adversary-21.md` (#21): new (1e) nonvanishing paragraph G-NV, closing the gap
  "rank 10 ⇒ feasible" (§3.5's "generic" claim replaced by a proof); (1b) restated as a corollary of (1a);
  (1d) now enumerates which open-shape N ≤ 400 (1c) closes (30) and leaves open (10); Target 2 retitled — 4p² is
  open for two reasons, the sign of c₀ and nonvanishing at the pinned κ* (G-NV9); Target 3 marked diagnostic only,
  with the direct Q_q(1) = q(1) = 0 proof, and the τ 6-8 margin stated not to extrapolate past 400; Outcome
  rewritten to the adversary's honest scope.
- 2026-10-27 (f), after #22 (`calculations/tau-law-quadrature/run-2026-10-27-shapes.txt`, d823953): the (1d)
  hand counts are now **run-checked** — the 67 τ ≥ 10 N split 27 (1a) / 30 (1c) / 10 open, the same 10 N as by
  hand; (1d), (2d), §4 and §7 updated with the #22 margins (σ_min/σ_max, min |k̃(d)(κ*)|).

**Headline (2026-10-27 b).** Read literally — induced 9-cycle (l.61), zero range 1…N−1 (l.77-79), no parity
stated with k̃ defined on 0…N−1 (l.57), A6's κ^d (l.111) — A4 is reading (I, O, Zf, A6). Its only model is
**N = 9 with d* ∈ {5, 6, 7, 8}**, and by L7 that zero never enters K̃: **the literal axiom is consistent only at
N = 9, with a forbidden distance that does nothing** (§3.2 row 4; confirmed exhaustively for N ≤ 400 in
`calculations/axiom-a4-emergent-n/`, runs 3 and 6, and reproduced by the validator, #19). This is the direct
answer to the line-119 Proposition.

**Framing (Chazz, via lead, 2026-10-26):** do not aim at N = 360. For each reading, derive which N and d*
*emerge* from the constraints — the minimal N and the full solution family — and name the structural input that
fixes N. 360 appears only as a comparison point. The emergent families are §3.4; §3.1-3.2 are the lemmas and
the minimal pairs they rest on; §3.5-3.6 are the proof work on the τ law.

Source read: `~/rAI/Flavor/research-development/flavor/v2/360-axioms.txt:1-119` (whole section 3.5, A1-A6);
code `Core 9-Site Triadic Alignment Library.py:64-91` (the item's "Core 9-Site Library.py" is this file),
`flavor-pipeline-5-table.py:92-113`, `utoy-2.py:299-315, 949-965`.

---

## 1. The statement

Axiom A4 (360-axioms.txt:54-86), in the source's own words: *"Ambient divisor-closed harmonic support with a
single forbidden distance."* There exist an integer N, an injection ι of the 9 sites into ℤ_N, and a function
k̃ on {0, …, N−1}, such that

1. **Ambient geometry (l.58-62).** d_N(x, y) = min(|x − y|, N − |x − y|). "The proto-flavor graph F₉ is realized as
   the induced subgraph of the cyclic graph on ℤ_N with vertex set ι({1,…,9}), and this induced subgraph is
   isomorphic to the 9-cycle. The distance d used in Axiom A1 is the restriction d(i,j) := d_N(ι(i), ι(j))."
   - Reads: d sub N of x and y equals the minimum of the absolute value of x minus y and N minus the absolute value
     of x minus y — the shortest way round a ring of N sites.
2. **Ambient Toeplitz kernel (l.63-67).** K̃_xy = k̃(d_N(x, y)); K_ij = K̃_{ι(i)ι(j)} = k̃(d(i, j)).
   - Reads: K-tilde sub x y equals k-tilde of d sub N of x and y; K sub i j equals K-tilde at the embedded sites
     iota of i, iota of j, which equals k-tilde of d of i and j.
3. **Divisor-closed harmonic support (l.68-74).** k̃(d) = (1/N) Σ_{n=0}^{N−1} k̂(n) e^{2πind/N};
   D = {n ∈ {0,…,N−1} : k̂(n) ≠ 0}; n ∈ D and m | n ⇒ m ∈ D.
   - Reads: k-tilde of d equals one over N times the sum, Σ (sigma, the sum over) n from 0 to N minus 1, of
     k-hat of n times e to the 2 pi i n d over N. D is the set of n from 0 to N minus 1 at which k-hat of n is not
     zero. If n is in D and m divides n (m | n, "m divides n"), then m is in D (⇒, "implies").
4. **Single forbidden ambient distance (l.75-82).** A unique d* ∈ {1,…,N−1} with k̃(d*) = 0 and k̃(d) ≠ 0 for all
   other d ∈ {1,…,N−1}. Then k(d) := k̃(d), d ∈ {0,…,4}, "obtained by evaluating k̃ only on the distances actually
   realized among the embedded sites. No vanishing of k(d) on {1,2,3,4} is assumed a priori."
   - Reads: there is exactly one d-star between 1 and N minus 1 where k-tilde vanishes; k-tilde is nonzero at every
     other d in that range.
5. **Minimality (l.85-86).** N is minimal: no N′ < N with an ι′, k̃′ satisfying items 1-4.

The source's own proposal (l.119, **[given] as unproved**, "insert your Proposition"): N = 360, d* = 7 under
A1-A4 + A6. Used below only as a comparison point.

Neighbouring axioms used: A1 (l.21-34) the 9-cycle distance d(i,j) = min(|i−j|, 9−|i−j|) ∈ {0,…,4} and
K_ij = k(d(i,j)); A2 (l.35-44) K real, symmetric, K ⪰ 0 (positive semidefinite), K_ii = 1; A6 (l.100-113) the
realized profile is k(d) ∝ κ^d, d = 0,…,4, κ ∈ (0,1) (κ, kappa; ∝, "is proportional to").

**What the code computes [given]:**
- `Core 9-Site Triadic Alignment Library.py:64-84` and `flavor-pipeline-5-table.py:92-113`: K_ij = ε^{|i−j|},
  K_ii = 1, K_ij = 0 at |i−j| = d* = 7 (pipeline-5: allowed {1,…,6,8}). **Chain (path) distance |i−j| on 9 sites,
  values 0…8, not the cycle distance of A1.** d* = 7 is realized by the pairs (0,7), (1,8) — four matrix entries.
- `utoy-2.py:949-960`: ring distance min(|i−j|, 9−|i−j|) ∈ {0,…,4}, zero at `forbidden_d`; with forbidden_d = 7
  the zero **never fires** (agrees with literature-4's F-dead-ends). `utoy-2.py:299-315`: ring, default
  forbidden_d = 2, otherwise e^{−γd} (γ = 0 used).
- No code anywhere in these files builds k̃ on ℤ_N, takes its DFT, or checks divisor-closure or minimality.
  A4's ambient construction is text only.
- The code kernel is κ^d **except** 0 at d* — i.e. the zero is at a *realized* distance, which A6's "k(d) ∝ κ^d"
  (never zero for κ ∈ (0,1)) does not allow. Code and text disagree here; see reading A6′ below.

## 2. Assumptions (each with where it is stated)

The defining text is outside `content/` (Flavor repo, not canon). Canon that touches it:
- `content/EQUATIONS.md:161` — Alignment Spectral Triple, (D_F)_ij = κ_A^{|nᵢ−nⱼ|}: the canon κ^distance
  kernel; A4 itself has **no row** in EQUATIONS.md (grep for forbidden/schur/alignment kernel: only l.99, the
  unrelated vertex wrap U_int[P_D A]).
- `content/framework/selection-rule.md` — divisor projector P_D, the ℤ₃₆₀ context.
- Projector-context rule (CLAUDE.md, calculations/README.md § "Projectors declare their context"): D₃₆₀ is the
  ℤ₃₆₀ context only. Here N is meant to *emerge*; the rule is respected only if every N quoted comes out of
  items 1-5, never imported.

Assumptions I use, all from 360-axioms.txt: A1 (l.22-33), A2 (l.40-43, notably K_ii = 1 ⇒ k̃(0) = 1), A4 items
1-5 (l.55-86), A6 (l.105-113). Standard facts used: DFT inversion on ℤ_N; a vector space over ℝ or ℂ is not a
finite union of proper subspaces; Vandermonde invertibility; the Poisson kernel's Fourier coefficients; a nonzero
polynomial of degree ≤ e has at most e roots; a polynomial not identically zero on a connected open set has a
nowhere-dense zero set.
**A2 and complex k̃ (updated 2026-10-27 c):** the lemmas do not use A2's K ⪰ 0 and take k̃ real. Both are now
computed by #18: A2 as a post-filter on the Dv/DvC families, and the literal complex reading DvC (support
⊆ {0} ∪ Div(N), no mirror). A2 is not imposed on the no-rule families (argued only: K → I as κ → 0).

## 3. The readings, and what each forces

The text is ambiguous on five axes. I enumerate; I do not pick.

| axis | options |
|---|---|
| **Emb** (item 1) | **I** induced subgraph ≅ C₉ (literal); **M** isometric: d_N(ιi, ιj) = d₉(i, j) (literal "d is the restriction" + A1's formula); **R4** realized distance set = {0,…,4} (literal l.80-81); **S** scaled: d_N(ιi, ιj) = s·d₉(i, j), s ≥ 1 (ℤ₉ as the subgroup sℤ_N, N = 9s); **P9** the 9-site *path* (what the code uses): P9-ind (induced subgraph ≅ path, i.e. 9 consecutive vertices, distances d_N) or P9-iso (d_N = |i−j|); **Inj** any injection, A1 relaxed to "K depends only on d₉" |
| **Par** | **E** k̃ even, k̃(d) = k̃(N−d) (k̃ = g∘d_N, the circulant's first row); **O** k̃ arbitrary on {0,…,N−1} |
| **Zero** (item 4) | **Zf** uniqueness over 1…N−1 (literal); **Zh** over 1…⌊N/2⌋ (only values that enter K̃) |
| **Div** (item 3) | **D0** 0 in the premise (literal: n ∈ {0,…,N−1}); **D+** premise over n ≥ 1; **Dℤ_N** divisibility in the ring ℤ_N; **Dv** support inside ±(divisors of N) (the F1 kernel's actual spectrum); **DvC** complex k̃, support inside {0} ∪ Div(N), no mirror |
| **A6** | **A6** k ∝ κ^d on every realized distance (literal); **A6′** κ^d except 0 at d* (the code) |

### 3.1 Lemmas (each [proof])

**L1 (induced cycle ⇒ N = 9; hypothesis (a)).** For N ≥ 3, every proper vertex subset of C_N induces a
subgraph of C_N minus a vertex, which is the path P_{N−1}, hence a forest. A 9-cycle is not a forest, so the
vertex set must be all of ℤ_N: N = 9. Injectivity rules out N < 9. ∎ Then ι is a bijection; with A1's distance
formula it must be an isometry of C₉, i.e. ι(i) = ±i + c (the dihedral group D₉, 18 maps).

**L2 (isometric ⇒ N = 9).** Under M, consecutive sites go to adjacent vertices, so ι(1), …, ι(9), ι(1) is a
closed walk of 9 steps of ±1 on C_N. Its net displacement is a sum of nine ±1's — odd, in [−9, 9] — and must be
≡ 0 (mod N). It is nonzero (odd), so N divides one of 1, 3, 5, 7, 9. N ≥ 9 by injectivity ⇒ N = 9. ∎ (This only
uses "adjacent ↦ adjacent", so it holds for any injective graph homomorphism C₉ → C_N.)

**L3 (realized distances {0,…,4} ⇒ N = 9).** Under R4, take N ≥ 10 and x ∈ ι(sites). All 9 points lie within
distance 4 of x, i.e. in the arc {x−4, …, x+4} of 9 distinct points, so they *are* that arc. Then
d_N(x−4, x+1) = min(5, N−5) ≤ 4 forces N ≤ 9, contradiction. ∎

So **every reading in which the embedded sites see only distances 0…4 (I, M, R4) forces N = 9.** Minimality
(item 5) is then vacuous.

**L4 (0 ∈ D ⇒ D = everything; hypothesis (b)).** Every m ≥ 1 divides 0, so under D0, 0 ∈ D ⇒ {1,…,N−1} ⊆ D.
Same under Dℤ_N (in ℤ_N, m | n ⇔ gcd(m, N) | n; and gcd(m, N) | 0 always). ∎ It is a dichotomy, not a
trivialisation: 0 ∉ D is allowed, and 0 ∈ D ⇔ k̂(0) = Σ_d k̃(d) ≠ 0.
- Reads: k-hat of 0 equals the sum over d of k-tilde of d.

**L5 (item 3 is vacuous for existence — stronger than (b)).** D = {0,…,N−1} is divisor-closed under D0, D+ and
Dℤ_N. Given any N and any candidate d*, the k̃ with k̃(0) = 1, k̃(d*) = 0 (and, under E, k̃(N−d*) = 0), and the
A6 values at realized distances, form an affine space whose *free coordinates* are the unrealized d ≠ d*. Each
condition k̃(d) ≠ 0 at a free d removes a proper hyperplane. ~~(k̂(n) is a functional with a nonzero coefficient 1
at d = 0, so it is not a multiple of the evaluation at d*).~~ **[Corrected 2026-10-27 b; the struck reason is wrong
because k̃(0) = 1 is fixed, so the d = 0 term is a constant, not a direction.]** The correct reason:
- k̂(n) = Σ_d k̃(d) e^{−2πind/N} carries the coefficient e^{−2πind/N} on every free coordinate d.
  - Reads: k-hat of n equals the sum over d of k-tilde of d times e to the minus two pi i n d over N.
- **Under O** this coefficient is never zero, so whenever at least one coordinate is free, k̂(n) is non-constant on
  the feasible set, its zero set is a proper hyperplane, and the complement is non-empty.
- **Under E** a free pair (d, N − d) carries 2cos(2πnd/N), which vanishes only when 4nd ≡ N (mod 2N).
  - Reads: four n d is congruent to N modulo two N.
  So k̂(n) is non-constant unless *every* free pair satisfies that congruence. In that exceptional configuration
  k̂(n) is a constant fixed by the imposed values, and could be zero. That case is not excluded by hand; the run
  found none for N ≤ 400 (run-2026-10-27b.txt l.79-81, "UNDECIDED … count = 0").

A vector space is not a finite union of proper subspaces, so a generic feasible member satisfies all the
nonvanishing conditions at once. ∎ (Under E, the proof holds outside the exceptional configuration, and the run
covers it for N ≤ 400.)
**Consequence:** under D0, D+, Dℤ_N, the "divisor-closed harmonic support" constrains nothing; the emergent
(N, d*) is decided by items 1, 2, 4 and A6 alone. Only **Dv** (support restricted *into* the divisors) has teeth.

**L6 (even + Zf ⇒ d* = N/2; hypothesis (c)).** Under E, k̃(d*) = 0 ⇒ k̃(N−d*) = 0. Uniqueness over 1…N−1 forces
N−d* = d*, so d* = N/2 and N is even. ∎ Under Zh there is no such constraint.

**L7 (values above N/2 never enter K̃; hypothesis (d)).** d_N ≤ ⌊N/2⌋, so K̃ uses only k̃(0), …, k̃(⌊N/2⌋). ∎
They still enter k̂, D, and (under Zf) the zero count. Under O + Zf one can place d* ∈ (N/2, N) where it is
invisible in K — the "forbidden distance" then does nothing.

**L8 (A6 ⇒ d* is not a realized distance).** κ^d ≠ 0 for κ ∈ (0,1), so k(d) ≠ 0 at every realized distance.
Under A6 the zero must sit at a distance no pair of embedded sites has. ∎ (Under A6′ this lemma is dropped.)

### 3.2 Minimal pairs (all entries [proof] from L1-L8, under D0/D+/Dℤ_N; Inj and Dv rows excepted)

| Emb | Par | Zero | A6 | minimal result |
|---|---|---|---|---|
| I / M / R4 | E | Zf | A6 or A6′ | **inconsistent** — N = 9 (L1-L3) is odd, L6 needs N even. No model exists. |
| I / M / R4 | E or O | Zh | A6 | **inconsistent** — Zh range is {1,…,4}, all realized (L8). |
| I / M / R4 | E or O | Zh | A6′ | N = 9, d* ∈ {1, 2, 3, 4}, **not unique**. |
| I / M / R4 | O | Zf | A6 | N = 9, d* ∈ {5, 6, 7, 8}, all **invisible** in K (L7) — this is utoy-2's ring with forbidden_d = 7, and it is the literal reading (headline). |
| I / M / R4 | O | Zf | A6′ | N = 9, d* ∈ {1,…,8}, not unique. |
| S (N = 9s) | E | Zf | A6 | d* = N/2 = 9s/2 is never a multiple of s (9/2 ∉ ℤ), so never realized; N even ⇒ s even. **(18, 9)**, d* unique. |
| S | E or O | Zh | A6 | s = 1 inconsistent (row 2); s = 2: N = 18, Zh range {1,…,9}, realized {2,4,6,8} ⇒ d* ∈ {1, 3, 5, 7, 9}. N = 18, d* not unique. |
| S | O | Zf | A6 | s = 1 feasible ⇒ N = 9, as row 4. |
| P9-iso (needs N ≥ 16) | E | Zf | A6 | d* = N/2 must exceed 8 ⇒ N ≥ 18. **(18, 9)**, unique. |
| P9-iso | E | Zf | A6′ | d* = N/2 may be realized ⇒ **(16, 8)**, unique. |
| P9-iso | O | Zf | A6 | N = 16, d* ∈ {9,…,15}, all invisible (L7). |
| P9-iso | E or O | Zh | A6 | N = 18 (first N with ⌊N/2⌋ ≥ 9), d* = 9. **(18, 9).** |
| P9-iso | E or O | Zh | A6′ | N = 16, d* ∈ {1,…,8}, not unique; d* = 7 admissible (the code's case), not selected. |
| P9-ind (needs N ≥ 10) | E | Zf | A6′ | **(10, 5)**, unique. |
| P9-ind | E | Zf | A6 | realized set {min(t, N−t) : t = 1…8} contains N/2 for N ≤ 16 ⇒ **(18, 9).** |
| Inj | — | — | — | [conjecture] no Inj model beats the rows above; not computed. |
| any | — | — | — (Dv, DvC) | not decided by hand; computed, see §3.4 Dv row; proof work §3.5-3.6. |

### 3.3 A distance-domain reading the text does not state (DivGap) [proof]

**Observation (DivGap).** Let M be 9 or 10. Among all N whose divisors include every d ∈ {1,…,M} except exactly
one, the smallest is N = 360, and the excluded d is 7.

Proof. If e is excluded, N is a multiple of L_e = lcm({1,…,M} ∖ {e}), and e ∤ L_e is needed (∤, "does not
divide").
- M = 9. e ∈ {1, 2, 3, 4, 6} is impossible: e divides the lcm of the rest (1 always; 2 and 4 via 8; 3 via 6 or 9;
  6 via 2·3). Remaining: L₅ = lcm(1,2,3,4,6,7,8,9) = 504; L₇ = lcm(1,…,6,8,9) = 360; L₈ = lcm(1,…,7,9) = 1260
  (8 ∤ 1260); L₉ = lcm(1,…,8) = 840 (9 ∤ 840). Minimum 360, at e = 7.
- M = 10. Additionally e = 5 is impossible (5 | 10) and e = 10 is impossible (10 | lcm(1,…,9) = 2520).
  L₇ = lcm(1,…,6,8,9,10) = 360; L₈ = lcm(1,…,7,9,10) = 1260; L₉ = lcm(1,…,8,10) = 840. Minimum 360, at e = 7. ∎
- Equivalently 360 = lcm(1,…,9)/7 = 2520/7, and 7 is the least positive integer not dividing 360.
  - Reads: 360 equals the least common multiple of 1 through 9, divided by 7; that is 2520 over 7.
- Control: M = 8 gives (120, 7); M = 11 and M = 12 give (2520, 11). The output moves with M.
- **Added 2026-10-27 b (adversary obj 6):** M = 7 gives (60, 7) (excluding 7 needs lcm(1,…,6) = 60; excluding 5
  gives 84, excluding 4 gives 210, excluding 6 is impossible) [proof, hand lcm; run-confirmed in G-c, run 6]. So
  d* = 7 is stable for M = 7…10 while N runs 60 → 120 → 360 → 360. **The only M grounded in the code is M = 8**
  (the 9-site path's realized distances 1…8), and it gives **(120, 7), not 360**. M = 9 is the site count, not a
  distance; nothing in A4 derives it. DivGap is the arithmetic fact 360 = lcm(1,…,9)/7 restated, not an emergence.

DivGap is a *distance-domain* statement ("the distances up to M that divide N, with one hole"), not the
Fourier-domain statement A4 writes ("the frequencies where k̂ ≠ 0 are divisor-closed"). Nothing in A4 converts
one into the other. Listed as gap G1; not asserted as intent.

### 3.4 Emergent N and the full solution families (Chazz's framing) [proof unless marked]

"Fixes N" names the input that does the work. Divisor-closure (D0/D+/Dℤ_N) is never that input (L5). Families
are over all N, not only the minimum; item 5 (minimality) then just picks the bottom of the family.

| reading | full family (N, d*) | minimal | what fixes N | 360 as comparison |
|---|---|---|---|---|
| I / M / R4, any Par/Zero/A6 | N = 9 only; d* as in §3.2 rows 1-5 (or no model) | 9 or none | **the 9 sites + the cycle distance pattern alone** (L1-L3). Nothing else participates. | 360 excluded outright |
| S, E, Zf, A6 | N = 18t, d* = 9t, t ≥ 1 (N = 9s, s even) | (18, 9) | 9 sites (factor 9) × **evenness** of k̃ (factor 2, via L6) | 360 = 18·20 is a member, with d* = 180, not 7 |
| S, E/O, Zh, A6 | N = 9s, s ≥ 2; d* ∈ {1,…,⌊9s/2⌋} ∖ sℤ | (18, ·) | 9 sites × **A6** (zero must avoid the multiples of s, which needs s ≥ 2) | s = 40: d* any of 1…180 not divisible by 40 — 7 allowed, nothing selects it |
| S, O, Zf, A6 | N = 9s, s ≥ 1; d* ∈ {1,…,N−1} ∖ {s, 2s, 3s, 4s} | (9, ·) | 9 sites only | member; d* free |
| P9-iso, E, Zf, A6 | N even, N ≥ 18; d* = N/2 | (18, 9) | path diameter 8 (N ≥ 16) + **A6** (N/2 > 8) + **evenness** | member, d* = 180 |
| P9-iso, E, Zf, A6′ | N even, N ≥ 16; d* = N/2 | (16, 8) | path diameter 8 + evenness | member, d* = 180 |
| P9-iso, O, Zf, A6 | every N ≥ 16; d* ∈ {9,…,N−1} (invisible) | (16, ·) | path diameter only; **N otherwise anything** | member, d* free, invisible |
| P9-iso, E/O, Zh, A6 | every N ≥ 18; d* ∈ {9,…,⌊N/2⌋} | (18, 9) | path diameter + A6; **N otherwise anything** | member, d* ∈ 9…180 — 7 **excluded** (realized) |
| P9-iso, E/O, Zh, A6′ | every N ≥ 16; d* ∈ {1,…,⌊N/2⌋} | (16, ·) | path diameter; **N otherwise anything** | member, d* free (7 allowed) |
| P9-ind, E, Zf, A6′ | N even, N ≥ 10; d* = N/2 | (10, 5) | 9 consecutive sites (N ≥ 10) + evenness | member, d* = 180 |
| P9-ind, E, Zf, A6 | N even, N ≥ 18; d* = N/2 | (18, 9) | as P9-iso, E, Zf, A6 | member, d* = 180 |
| DivGap (M = 9) | N ∈ 360ℤ with 7 ∤ N (d* = 7); 504ℤ with 5 ∤ N (d* = 5); 1260ℤ with 8 ∤ N (d* = 8); 840ℤ with 9 ∤ N (d* = 9) | (360, 7) | **the range M** of distances tested (M = 9 is the site count, not a distance; the code's distance range M = 8 gives (120, 7)) | the minimum itself; but it is a reading, not A4's text |
| **Dv (closed 2026-10-27 c)** [given by runs 3 and 6; τ law verified, not proved] | Cycle I/M/R4 + A6: no model for any N ≤ 400; + E + A6′: none; only O + A6′ survives (N = 9, d* ∈ 1…4). S/P9 E Zf → (36, 18); P9-iso O Zf A6 → 18; P9-ind O Zf A6 → 12. **τ law: P9-iso and P9-ind, E Zf A6 Dv_sub = {even N ≤ 400 : τ(N) ≥ 9}, 71/71, 0 mismatches, in run 3 and run 6, with and without A2** (`run-2026-10-27e-analyze.txt`), reproduced independently by #19 and recast exactly by #20 (`calculations/tau-law-quadrature/run-2026-10-27.txt`). 120-digit / 1e-60 rerun: 0 diffs vs run 3 (smallest nonzero 5.8e-26, largest zero 5.0e-108). | per reading | **the divisor count τ(N)** (τ, tau, the number of divisors of N) against the number of imposed equations; for the path's E Zf A6 reading the threshold is **τ(N) ≥ 9 = the number of sites** (§3.5-3.6) | member with d* = 180 (E Zf) or a free d*; never minimal, never selected |
| **Dv + A2** [given, run 6] | A2 removes 868 entries, all in E Zh A6′ (κ pinned to a root): P9-ind minimum (12, {2,5}) → **(12, 5)**; P9-iso (24, {2,5,7}) → **(24, 5)**; d* = 5 unique at N = 12, 24, 30, 42, 54, 66 (P9-ind) and 24, 30, 42, 54, 66 (P9-iso); **d* = 7 removed** at N = 24, 30, 40, 42, 54, … ; S E Zh A6′ (18, {4,8}) → (18, 4). τ law unchanged; no free-κ entry removed; N = 360 unchanged | per reading | A2 bites only where κ is pinned; there it prefers **d* = 5 over 7** on the path | unchanged |
| **DvC** (literal complex, no mirror) [given, run 6] | under E: no model at any N ≤ 400; under O families shrink (P9 O A6 from (48, 9…47)) | — | — | nothing selects 360 or 7 |

Pattern [proof, read off the table]: across the computed Fourier readings, the emergent N is fixed by three inputs
only — the **number of sites** (9, through the cycle or the path diameter 8), the **parity/evenness** of k̃ (forces
d* = N/2 and N even), and **A6** (pushes the zero past every realized distance) — plus, under Dv only, the
**divisor count τ(N)**. ~~Where d* is unique it is always N/2.~~ **[Corrected 2026-10-27]** d* is unique in exactly
two situations among the no-rule rows: (i) E + Zf rows (S, P9-iso, P9-ind), where L6 gives d* = N/2 at every
feasible N; (ii) the path rows with Zh + A6 (P9-iso and P9-ind, E or O), where the only unrealized value in
1…⌊N/2⌋ is 9, which happens at N = 18 and N = 19 only, giving (18, 9) and **(19, 9) — d* = ⌊N/2⌋, not N/2**
(`calculations/axiom-a4-emergent-n/run-2026-10-27.txt` lines 385, 397, 409, 421: "d* unique at 2 N (NOT always
N/2)"). The old sentence overgeneralised from (i); §3.2's wording (unique via L6 or a one-element unrealized
range) was right. (Under Dv + A2 a third situation appears: d* = 5 unique at pinned κ, row above.) Several
readings (P9 with O or Zh) leave N unbounded above: there "N can be anything ≥ 16 (or 18)", and only minimality
chooses. No computed reading under D0/D+/Dℤ_N lets the divisor structure of N matter. **Scope:** "computed" means
the grid of §3 plus A2 (on Dv/DvC) and DvC, for N ≤ 400; not Inj, not A2 on the no-rule families, not N > 400.

### 3.5 Proof route for the τ law (added 2026-10-27 c) — the reformulation

Reading: P9 (iso or ind, N ≥ 18), E, Zf, A6, Dv_sub. So k̃(d) = κ^d for d = 0…8, k̃(N/2) = 0 (L6), k̃ ≠ 0
elsewhere, k̂ supported on {0} ∪ ±Div(N).

**Step 1 — the basis depends on N only through its divisors [proof, algebra].** Under E the allowed functions
are cos(2πmd/N) for m | N (m = N gives the constant). Put j = N/m, which runs over the divisors of N as m does:
- cos(2πmd/N) = cos(2πd/j).
  - Reads: cosine of two pi m d over N equals cosine of two pi d over j.
- So k̃(d) = Σ_{j|N} b_j cos(2πd/j), with τ(N) real unknowns b_j.
  - Reads: k-tilde of d equals the sum over the divisors j of N of b sub j times cosine of two pi d over j.
- Write x_j = cos(2π/j) (x sub j). Then cos(2πd/j) = T_d(x_j), with T_d the Chebyshev polynomial of degree d.
  The nodes are distinct: x₁ = 1, and x_j for j ≥ 2 increases strictly with j inside [−1, 1).
- At d = N/2: cos(π N/j) = s_j := (−1)^{N/j} (s sub j, a sign).

**Step 2 — reformulation as a moment problem [proof, algebra].** The constraints become, with
P_κ(θ) = (1/2π)(1 − κ²)/(1 − 2κ cos θ + κ²) the Poisson kernel, whose cosine moments are exactly κ^d:
- Σ_j b_j T_d(x_j) = κ^d for d = 0, …, 8 — nine equations (one per site of the path, distances 0…8).
  - Reads: the sum over j of b sub j times T sub d of x sub j equals kappa to the d, for d from 0 to 8.
- Σ_j b_j s_j = 0 — the zero at N/2.
  - Reads: the sum over j of b sub j times s sub j equals zero.
- Equivalently: a signed quadrature with τ(N) atoms at the nodes x_j that reproduces the first nine Chebyshev
  moments of the Poisson measure, subject to one sign condition. Ten equations; τ(N) + 1 unknowns (the b_j and κ).
- Feasibility test via the left kernel: the system is solvable at κ iff ∫ q dP_κ = 0 for every polynomial q of
  degree ≤ 8 whose node values are proportional to the sign vector (q(x_j) = −λ s_j for all j | N).
  Write Q_q(κ) := ∫ q dP_κ = Σ_d c_d κ^d, where q = Σ_d c_d T_d (Q sub q, the Poisson average of q).
- Membership also needs k̃(d) ≠ 0 at every d ∈ {1, …, N−1} other than N/2 (item 4); this is the nonvanishing
  condition handled in §3.6 (1e) and G-NV9.

**Step 3 — what follows by hand (first pass).**
- **τ(N) ≤ 5 ⇒ infeasible [proof].** The nodes include x₁ = 1 and x₂ = −1 (N even). Take
  q(x) = (1 − x)(1 + x) Π_{j | N, j ≥ 3} (x − x_j)², of degree 2 + 2(τ − 2) = 2τ − 2 ≤ 8. It vanishes at every node
  (λ = 0), is ≥ 0 on [−1, 1] and not identically zero. P_κ has strictly positive density, so ∫ q dP_κ > 0 for every
  κ ∈ (0,1). No κ works. ∎ (Gate G3 of #20 confirms the certificate numerically: min 0.0334 > 0. For even N ≥ 18,
  τ ≤ 5 means exactly N = 2p — adversary #21.)
- **The positivity certificate cannot reach τ ∈ {6, 7, 8} [proof].** Any certificate with λ ≠ 0 needs q(x_j) = −λ s_j
  of one sign at all nodes, but s₁ = (−1)^N = +1 and s_N = (−1)¹ = −1, so the node values change sign; with λ = 0
  the degree bound 2τ − 2 ≤ 8 fails for τ ≥ 6.
- **τ(N) = 9 ⇒ one root condition [proof of the reduction].** Nine nodes, Vandermonde invertible, so b is fixed by
  κ, and the sign condition becomes Q(κ) = Σ_d c_d κ^d = 0, where p = Σ_d c_d T_d interpolates the signs
  (p(x_j) = s_j). Q(κ) → p(1) = s₁ = +1 as κ → 1, and Q(0) = c₀. If c₀ < 0, a root exists in (0,1). (Membership
  then still needs nonvanishing at that root: G-NV9, §3.6.)
- **τ(N) ≥ 10 ⇒ feasible if the signs are not degree-8 interpolable [proof, with (1e)].** Then the 10 × τ matrix has
  rank 10 and every κ ∈ (0,1) admits a solution. ~~the remaining nonvanishing conditions are generic.~~
  **[Corrected 2026-10-27 e: "generic" was asserted without argument (adversary #21, gap G-NV); the proof is §3.6
  (1e).]** A sufficient condition: ≥ 9 sign changes of s along the nodes. **[Annotated 2026-10-27 d: valid but not
  the reason — it holds at only 19 of the 67 τ ≥ 10 N ≤ 400, while rank 10 holds at all 67 (#20). §3.6 Target 1
  replaces it.]**

### 3.6 Proof attempt on the three targets (added 2026-10-27 d; revised 2026-10-27 e)

Setting for all three: N = 2^a·o with a ≥ 1 and o odd (o, the odd part). Then s_j = −1 ⇔ N/j is odd ⇔ 2^a | j.
- The **minus nodes** M = {x_j : 2^a | j} number τ(o); the **plus nodes** P = {x_j : 2^a ∤ j} number a·τ(o);
  τ(N) = (a+1)·τ(o). x₁ = 1 ∈ P and x_N ∈ M always.
- Reads: N equals two to the a times o; s sub j is minus one exactly when two to the a divides j.
- Node order: x_j increases with j for j ≥ 2, and x₁ = 1 sits above all of them. "Between" below means in this
  order.

**Target 1 — rank 10 at τ(N) ≥ 10, i.e. no polynomial p of degree ≤ 8 with p = +1 on P and p = −1 on M; and then
feasibility.**

- **(1a) [proof] |P| ≥ 9 or |M| ≥ 9 suffices.** If a·τ(o) ≥ 9, then p − 1 has ≥ 9 roots, so p ≡ 1, contradicting
  p(x_N) = −1. If τ(o) ≥ 9, p + 1 ≡ 0, contradicting p(1) = +1. ∎
- **(1b) [proof] corollary of (1a): τ(N) ≥ 17 suffices.** |P| = a·τ(o) = τ(N)·a/(a+1) ≥ τ(N)/2 ≥ 8.5, so |P| ≥ 9 and
  (1a) applies. ∎ ~~p² − 1 has degree ≤ 16 and vanishes at all τ(N) nodes, so p² ≡ 1~~ **[2026-10-27 e: that
  argument is also correct, but redundant — adversary #21 (c).]**
- **(1c) [proof] a parity refinement.** If p exists and |P| ≤ 8, write p = 1 + A·π_P with π_P(x) = Π_{x_j ∈ P}(x − x_j)
  and deg A ≤ 8 − |P|. On each minus node, A(x_m)·π_P(x_m) = −2, so A(x_m) ≠ 0 and
  sign A(x_m) = −(−1)^{n_m}, with n_m the number of plus nodes above x_m. Between consecutive minus nodes, A must
  change sign — and so has a root there — whenever an **odd** number of plus nodes lies between them. These roots
  are distinct, and A is not identically zero. So if the number of such "odd gaps" exceeds 8 − |P|, p cannot exist.
  The mirror statement holds with P and M exchanged (p = −1 + B·π_M, deg B ≤ 8 − |M|). ∎
- **(1d) the open shapes, enumerated for N ≤ 400 [proof, hand count; run-checked, #22,
  `calculations/tau-law-quadrature/run-2026-10-27-shapes.txt`].** After (1a), the shapes left are
  (a = 1, τ(o) ∈ {5,…,8}), (a = 2, τ(o) = 4) and (a = 4, τ(o) = 2): 40 even N ≤ 400 (the adversary's list; #22's
  gate confirms the list exactly). Per shape, (1c) reduces to a closed rule:
  - **a = 4, N = 16p (|P| = 8, |M| = 2; A constant).** Closed ⇔ an odd number of p, 2p, 4p, 8p exceed 16. The mirror
    count is ≤ 2 ≤ 6, so it never helps. p = 3 (one: 24) closed; p = 5, 7 (two) open; p = 11, 13 (three) closed;
    p = 17, 19, 23 (four) open.
    **Closed: 48, 176, 208. Open: 80, 112, 272, 304, 368.**
  - **a = 2, N = 4o, τ(o) = 4 (|P| = 8, |M| = 4; A constant; mirror never helps, since its count is ≤ 4).**
    - o = 27: the gap (36, 108) holds only 54. Closed.
    - o = 3q: the gap (4q, 12q) holds only 6q. Closed.
    - o = pq with 5 ≤ p < q: the gap (4q, 4pq) holds pq and 2pq, an even count. The gaps (4, 4p) and (4p, 4q) are
      odd exactly when 2p < q < 4p.
    **Closed: 60, 84, 108, 132, 156, 204, 220, 228, 260, 276, 340, 348, 372, 380. Open: 140 (o = 35),
    308 (o = 77), 364 (o = 91).**
  - **a = 1, N = 2o, τ(o) ∈ {5, 6, 8} (|P| = |M| = τ(o); τ(o) = 7 does not occur for o ≤ 200).**
    - Minus nodes are 2o′ and plus nodes are o′ (o′ | o); a gap (2o′_i, 2o′_{i+1}) counts the odd divisors inside
      it. The top gap (2o/p_min, 2o) always holds exactly o, so it is odd; hence every τ(o) = 8 case closes (needs
      more than 0 odd gaps).
    - τ(o) = 6 needs at least 3 odd gaps, τ(o) = 5 needs 4. Hand counts: o = 81: 4 of 4 odd; o = 45, 63, 99, 117,
      153: 3; o = 147, 171: 5; o = 75, 175: only 1, with mirror count 1 ≤ 2.
    **Closed: 90, 126, 162, 198, 210, 234, 270, 294, 306, 330, 342, 378, 390. Open: 150 (o = 75), 350 (o = 175).**
  - **Total: (1c) closes 30 of the 40; open: 80, 112, 140, 150, 272, 304, 308, 350, 364, 368** (10 N).
    ~~the hand counts above are mine and unchecked by a run.~~ **[2026-10-27 f: run-checked — #22 splits the 67
    τ ≥ 10 N into 27 (1a) / 30 (1c) / 10 open, the same 10 N; per-N gap counts in the capture.]** All 10 open N
    have rank 10 numerically (#20), with σ_min/σ_max (the ratio of smallest to largest singular value of the
    10 × τ matrix) between 7.4e-13 (N = 368) and 8.0e-7, identical at 60 and 120 digits; the margin shrinks with
    N (#22).
    Remaining cases need exact identities among the cos(2π/j) excluded by cyclotomic arithmetic (x_j ∈ ℚ(ζ_N)⁺,
    the real cyclotomic field), which I do not have uniformly. **[open]**
- **(1e) [proof] G-NV — rank 10 ⇒ feasible (nonvanishing), argument from adversary #21, checked.**
  - Let C be the constant 10 × τ matrix with rows r₀, …, r₈ (r_e = (T_e(x_j))_j) and s. At rank 10 the solution set
    is S = {(κ, b) : κ ∈ (0,1), C b = (κ⁰, …, κ⁸, 0)}. It is an affine bundle of fibre dimension τ − 10 over (0,1),
    hence ≅ (0,1) × ℝ^{τ−10}, connected. Each k̃(d) = r_d·b with r_d = (cos(2πd/j))_j is a polynomial function on S
    (b = particular solution polynomial in κ + fibre coordinates).
  - If r_d ∉ rowspace(C): r_d is not orthogonal to ker C, so k̃(d) is a non-constant affine function on every fibre.
    Hence it is not identically zero on S.
  - If r_d ∈ rowspace(C): r_d = Σ_e μ_e r_e + ν s, so k̃(d) = Σ_e μ_e κ^e. This is identically zero only if every
    μ_e = 0, i.e. r_d = ν s. The entry j = 1 gives cos(2πd) = 1 = ν·s₁ = ν, so ν = 1. The entry j = N then gives
    cos(2πd/N) = s_N = −1, so d = N/2.
  - So the only forced zero is d = N/2. Every other k̃(d), d ∈ {1, …, N−1}, is a polynomial on the connected set S
    that is not identically zero. Its zero set is nowhere dense, and a finite union of these is still nowhere dense.
    So some (κ, b) has all of them nonzero (and k̃(d) = κ^d ≠ 0 at d ≤ 8 regardless). ∎
  - Reads: r sub d equals the sum over e of mu sub e times r sub e, plus nu times s.
  - **Consequence:** wherever rank 10 is proved, membership is proved, not just solvability.

**Target 2 — τ(N) = 9: open for two reasons, the sign of c₀ AND nonvanishing at the pinned κ* (G-NV9).**
- **(2a) [proof] the cases are two shapes.** τ(N) = 9 with N even forces exponents (2, 2) or (8): N = 4p²
  (p an odd prime: 36, 100, 196, 484, …) or N = 2⁸ = 256. So one infinite family plus one sporadic N.
- **(2b) [proof] c₀ is an explicit signed weight sum.** c₀ = (1/π)∫_{−1}^{1} p(x)(1 − x²)^{−1/2} dx
  = Σ_j s_j λ_j, with λ_j = (1/π)∫ ℓ_j(x)(1 − x²)^{−1/2} dx the arcsine-weight integrals of the Lagrange basis
  polynomials ℓ_j on the nine nodes.
  - Reads: c sub zero equals one over pi times the integral from minus one to one of p of x over the square root of
    one minus x squared; equivalently the sum over j of s sub j times lambda sub j.
- **(2c) [sketch] why c₀ is negative and large.** For N = 4p² the nodes split into scales: x₂ = −1, x₄ = 0; three
  nodes at distance ≈ 2π²/j² ∝ p^{−2} below 1 (j = p, 2p, 4p); three at ∝ p^{−4} (j = p², 2p², 4p²); and x₁ = 1.
  The signs on the tightest cluster near 1 are (+ at 1; − at 4p²; + at 2p²; + at p²), so the interpolant
  oscillates with amplitude growing like a power of p near x = 1, and the Lagrange weights λ_j of the clustered
  nodes dominate c₀. This matches the run's growth (c₀ = −9.4e3, −3.1e8, −1.7e11 at N = 36, 100, 196) and the
  root of Q tending to 1. **Missing step:** the sign of the dominant cluster term, uniformly in p. **[open]**
- **(2d) [open] G-NV9 — nonvanishing at the pinned root.** At τ = 9 the rank is 9 = τ, so b is fixed by κ and κ is
  pinned to a root κ* of Q. The (1e) argument shows each k̃(d) is a polynomial in κ that is not identically zero
  (d ≠ N/2), but that does not stop it vanishing *at* κ*. Membership needs k̃(d)(κ*) ≠ 0 for every d ≠ N/2. This
  is checked numerically only. #20 checked it (quadrature.py:141-169). #22 logged the margins: κ* = 0.99980,
  1 − 5.6e-9, 1 − 1.0e-11 and 1 − 8.8e-13 at N = 36, 100, 196, 256; min |k̃(d)(κ*)| = 0.0409, 1.24e-3, 4.91e-4,
  3.01e-4, attained at d = N/2 ± 1, identical at 60 and 120 digits. The margin shrinks with N; no extrapolation.
- **Status:** 4p² is open for both reasons; verified at N = 36, 100, 196, 256 (#20, #22), each with exactly one
  root of Q in (0, 1).

**Target 3 — the κ → 1 limit for τ ∈ {6, 7, 8}: diagnostic only.**
- **(3a) [proof] κ = 1 is a common root of the λ = 0 members.** For a left-kernel q with λ = 0, q vanishes at every
  node, including x₁ = 1, so Q_q(1) = Σ_d c_d = Σ_d c_d T_d(1) = q(1) = 0 directly. ~~(via the Poisson measure tending
  to the point mass at x = 1)~~ **[2026-10-27 e: the direct line is simpler — adversary #21 (f).]** For τ ≤ 8 there
  are 9 − τ ≥ 1 independent such q (for τ = 8, exactly q₀ = Π_j (x − x_j)).
- **What it does and does not do.** κ = 1 lies outside (0, 1), so this **proves no infeasibility**. It only
  explains the near-misses: the smallest residuals sit at roots of Q₁ just below 1 (N = 76: root 0.99973, residual
  2.2e-4; N = 68: 0.99933, 6.0e-4). The margin shrinks with N, so **the τ 6-8 verification does not extrapolate
  past N = 400**.
- (3b) [sketch, unchanged] near κ = 1, Q_q(κ) ≈ (κ − 1)·Q_q′(1), Q_q′(1) = Σ_d d·c_d; a uniform lower bound on the
  λ ≠ 0 member where |Q_{q₀}| is small would be needed. **[open]**

**Outcome (honest scope, after adversary #21).** For P9, E, Zf, A6, Dv_sub at even N ≥ 18:
- **Proved for all such N:**
  - τ(N) ≤ 5, i.e. N = 2p, is infeasible (§3.5).
  - Rank 10, and hence membership by (1e), holds whenever max(|P|, |M|) ≥ 9. That includes every τ(N) ≥ 17.
  - It also holds in the shapes (1c) closes, whose rules (1d) states in closed form for each shape (the
    N ≤ 400 split run-checked by #22).
- **Verified for N ≤ 400 only:**
  - τ = 6, 7, 8 are infeasible (79 N).
  - τ = 9 is feasible (36, 100, 196, 256).
  - Rank 10 holds in the 10 open N (80, 112, 140, 150, 272, 304, 308, 350, 364, 368), with shrinking margin.
  - The full law holds 71/71.
- **Not covered:** the A2 version (numerical only), the other readings, and N > 400.
- I am not forcing more.

## 4. Register

| result | register |
|---|---|
| L1-L8, §3.2 and §3.4 no-rule entries marked [proof] | rigorous · derived by hand and matched exhaustively for N ≤ 400: ~~run-2026-10-27.txt ("pred MATCH all N")~~ **[corrected 2026-10-27 b: that is the superseded run 2, and the label is not evidence]** → `run-2026-10-27-analyze-b.txt:105`, 37 of 37 predicted readings match at every embedded N — of which **13 are multi-N family checks and 24 are single-N checks at N = 9** |
| L5 conclusion (divisor closure never fixes N) | rigorous for O (all N); for E outside the exceptional configuration (all N), and covered by the run for N ≤ 400 (0 of 144 families change, runs 3 and 6) |
| DivGap families | rigorous number theory (hand lcm; G-c passes, M = 7…12); its *link* to A4 is **interpretive**; the code-grounded M = 8 gives (120, 7) |
| Source proposal "N = 360, d* = 7" (l.119) | **unproved in the source; not emergent** under any computed reading; the literal reading gives (9, invisible d* ∈ 5…8) |
| Dv, Dv + A2, DvC families | rigorous (numerical validation, N ≤ 400): gates pass, 120-digit rerun 0 diffs, measured margin 5.8e-26 vs 5.0e-108 (run 6); independent reproduction MATCH (#19) |
| τ law (P9 E Zf A6 Dv) | **verified for every even N in 18…400 (71/71), not proved in general.** Proved for all N: τ ≤ 5 infeasible; membership wherever max(\|P\|,\|M\|) ≥ 9 (incl. all τ ≥ 17) and in the (1c)-closed shapes (1d), via (1e). Open: τ ∈ {6,7,8} (verified to 400, does not extrapolate), τ = 9 (c₀ sign and G-NV9), and the (1c)-open shapes (10 N ≤ 400). ~~The (1d) hand counts are not run-checked~~ **[2026-10-27 f: run-checked, #22, run-2026-10-27-shapes.txt]** |
| "the threshold is the number of sites" | the count is [proof]; reading it as a structural statement is **interpretive** |
| Inj; A2 on no-rule families; N > 400 | open — not computed |

Not flattened: no reading derives 360 from A4's text; DivGap reproduces it from a different statement; the τ law
is a computed identity with proved parts, not a theorem.

## 5. EQUATIONS.md

- No row states A4, the forbidden distance, or an emergent N. Nothing to correct.
- Nearest row: `content/EQUATIONS.md:161` Alignment Spectral Triple, (D_F)_ij = κ_A^{|nᵢ−nⱼ|}, status
  "rigorous · derived (10 Connes axioms)". A4 is not cited there; the result here does not touch it.
- **Proposal (do not edit):** if Chazz adopts A4 into canon, it needs a new row whose status is decided by the
  reading he names: under D0/D+/Dℤ_N readings, "rigorous · N emerges as 9 / 10 / 16 / 18 (family per §3.4), fixed
  by site count + parity + A6"; under Dv, "rigorous (N ≤ 400) · N needs τ(N) ≥ number of sites; proved for
  τ ≤ 5 and wherever a sign class has ≥ 9 divisors, verified between"; under DivGap, "rigorous number theory,
  interpretive link". Until then, no row. Projector-context note: whichever N emerges is that context's own cycle
  and must be stated as such.

## 6. Gaps — questions for Chazz (I do not fill these)

- **G1.** Is the intended statement DivGap — "the distances 1…9 (or 1…10) that divide N, with exactly one
  exception" — rather than a Fourier-support condition? If yes, why the range 9 (number of sites?) or 10, when the
  code's own distance range is 1…8 (which gives 120)?
- **G2.** Cycle or path? A1 says the 9-cycle (distances 0…4); the code that realizes d* = 7 uses the 9-site path
  (distances 0…8). Under the cycle, d* = 7 is never a realized distance.
- **G3.** May the forbidden distance be a realized one (code, A6′) or not (A6 text, κ^d ≠ 0)? The two are
  incompatible.
- **G4.** Is k̃ even (a function of d_N, as K̃_xy = k̃(d_N(x,y)) suggests), or free on all of 0…N−1?
- **G5.** Does "single forbidden distance" range over 1…N−1 (text) or only the distances K̃ can see, 1…⌊N/2⌋?
- **G6.** Is the harmonic support meant to be *contained in* the divisors of N (Dv, as in the F1 kernel
  Σ_{k|360} w_k cos(2πkd/360)), or only divisor-closed? The latter is vacuous (L5).
- **G7.** Is ι meant to be a scaled embedding (ℤ₉ as sℤ_N, sites s apart)? Then A4's "k(d) := k̃(d), d ∈ {0,…,4}"
  should read k̃(s·d).
- **G8 (now computed on Dv/DvC).** Is A2's K ⪰ 0 meant to constrain N or d*? Computed answer: on the path with a
  realized zero at pinned κ, A2 removes d* = 7 and leaves d* = 5 (§3.4). Whether that is intended is for Chazz.
- **G9 (now computed).** Is k̃ meant to be complex (l.57)? Computed: the literal complex no-mirror reading has no
  even model and selects nothing.

## 7. Setup for the calculator

**The one falsifiable question (answered for N ≤ 400 by #11, #18, #19, #20, #22).** For each reading in the grid
Emb × Par × Zero × Div × A6 (§3), does the exhaustive family match §3.4? Yes for all 37 predicted readings
(analyze-b:105); Dv, A2, DvC families recorded in run 6 and reproduced.
- ~~Check the (1d) hand counts~~ and ~~log the smallest singular value at the open N~~ — **done, #22
  (2026-10-27 f).**
- **Optional, only if the lead wants it (no item needed otherwise):** Target 2, the scaled cluster limit of c₀
  for N = 4p², p up to ~50 (growth exponent and sign).

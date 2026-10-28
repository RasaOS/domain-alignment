---
topic: triadic-simplex
title: "Does minimizing the triadic alignment functional E_△ yield a tetrahedron / n-simplex?"
question: "Is 'minimizing E_△ yields a 3-simplex (tetrahedron); n sectors give n-simplices' a genuine, checkable mathematical result, or geometric-sounding language over a plain pairwise misalignment minimization?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.3 → (canon flag proposed for operator-system.md §3 / EQUATIONS.md:150; no bump yet)"
scripts: [triadic_simplex.py]
runs: [run-2026-07-19.txt]
requires: [python3, numpy]
ground-truth: [
  "min_R ||H1 R - R H2||^2 = 0 iff H1,H2 isospectral (minimizer co-diagonalizes)",
  "min over O(d) of ||H1 R - R H2||^2 = sum_i (lam_i^up(H1) - lam_i^up(H2))^2 (von Neumann / Hoffman-Wielandt)",
  "n distinct points span an (n-1)-dimensional affine simplex; complete graph K_n has n vertices and n(n-1)/2 edges"
]
verdict: "MISCOUNTED + TRUE-BUT-TRIVIAL: 3 sectors give a triangle (2-simplex), not a tetrahedron (3-simplex); n sectors give an (n-1)-simplex, not an n-simplex; and that simplex is only the K_n complete-graph bookkeeping of the pairwise terms — the minimization produces no filled/simplicial content."
canon: [
  "operator-system.md §3 (FLAG — proposed correction; author decision)",
  "EQUATIONS.md:150 (FLAG — proposed correction)",
  "draws on: emergence-pivot; anchors the E_direct functional used by flavor-alignment.md"
]
register: rigorous (numerical validation)
---

# Does minimizing E_△ yield a tetrahedron / n-simplex?

## Question

`operator-system.md` §3 and `EQUATIONS.md:150` claim that minimizing the
triadic alignment functional

```
E_△(R₁,R₂,R₃) = E₁₂ + E₂₃ + E₃₁,     E_ij = ‖H_iR_j − R_iH_j‖²_F
```

"yields a **3-simplex (tetrahedral) relational geometry**; **n sectors
give n-simplices**," billed as the Triadic Closure Law "now made
mathematically correct." Two things need pinning down:

1. **What does "yields an n-simplex" mean operationally, and is it a
   theorem or an assertion?**
2. **The counting.** A 3-simplex (tetrahedron) has **4** vertices and
   **6** edges, but there are only **3** sectors. Does "3 sectors →
   3-simplex" hold, or should 3 sectors give a **2-simplex (triangle)**?

## Method

Real-symmetric sector operators `H_i`, real orthogonal rotations `R`
(the claim's own "rotation R" / "SO(3)" language). Seed
`numpy.default_rng(20260719)`.

**Part A — anchor the pairwise functional `E_direct(R)=‖H₁R−RH₂‖²`
before interpreting anything.** The exact minimizer over O(d) is
`R* = U₁ U₂ᵀ` pairing the two sorted eigenbases (maximizing the
Brockett cost `tr(RᵀH₁RH₂)` ⇒ sorted-eigenvalue matching). Validate
against the von Neumann / Hoffman–Wielandt identity
`min = Σ_i (λ_i↑(H₁) − λ_i↑(H₂))²`, which is also a rigorous lower
bound for *every* orthogonal `R`.

**Part B — minimize `E_△` for n = 3, 4, 5.** Exact block Procrustes
coordinate descent: fixing all rotations but one, `E_△` is an
orthogonal-Procrustes problem in that block, solved exactly by an SVD
(`R_k = UVᵀ`); 40 random restarts.

**Part C — dissect the minimizer.** Count vertices/edges of the
relational graph; classical-MDS the `n` optimal rotations (as `n`
points, distance `‖R_i−R_j‖_F`) to read off their affine span; compare
against what an n-simplex vs an (n−1)-simplex demands.

## Ground truth & validation

| Check | Expected | Got |
|---|---|---|
| A1 isospectral `min E_direct` | 0 | analytic R*: 6.4e-30; HW: 5.5e-30 |
| A2 generic: analytic R* vs HW bound | equal | 1.289747 vs 1.289747, |Δ| = 2.2e-16 |
| A2 R* stationary (Riemannian grad) | ≈0 | 2.4e-14 |
| A2 20 000 random O(d) draws | all ≥ HW bound | min draw 6.56 ≥ 1.29 ✓ |

The pairwise functional is fully anchored: `min E_direct = 0` iff the
two operators are unitarily equivalent (same spectrum), and the value
otherwise is the sorted eigenvalue-difference sum. **No triadic number
was read until this passed.**

## Key results

For the triadic minimizer, every n gives the **complete graph K_n** and
nothing more:

| n sectors | pairwise terms (edges) | relational graph | MDS span of the n frames | claim needs (n-simplex) | honest (n−1)-simplex |
|---|---|---|---|---|---|
| 3 | 3 | K₃ (3 vtx, 3 edges) | **2-dim** | 4 vtx, 6 edges | **3 vtx, 3 edges ✓ (triangle)** |
| 4 | 6 | K₄ (4 vtx, 6 edges) | **3-dim** | 5 vtx, 10 edges | **4 vtx, 6 edges ✓** |
| 5 | 10 | K₅ (5 vtx, 10 edges) | **4-dim** | 6 vtx, 15 edges | **5 vtx, 10 edges ✓** |

Frustration aside-test: three **isospectral** sectors still give
`min E_△ = 4.39 > 0` — triadic alignment is cyclically frustrated even
at equal spectra (you cannot simultaneously align all three pairs).

> Pointer note (v0.27.2): the 4.39 inputs were `rand_orth.T @ H0 @ rand_orth`
> with independent Q's (non-symmetric). Hermitian isospectral rerun:
> `calculations/triangle-frustration-spectra/`. (The run capture is unedited.)

## Interpretation

**"Yields an n-simplex," operationally, reduces to: one rotation per
sector = n points, one misalignment term per pair = the edges.** That
is the complete graph K_n — whose vertex set (n points) spans, and is
the 1-skeleton of, the **(n−1)-simplex**. The MDS span confirms it: the
n optimal frames occupy exactly n−1 dimensions.

**The counting in the claim is off by one.** n sectors give an
**(n−1)-simplex**, not an n-simplex. Concretely: **3 sectors give a
TRIANGLE (2-simplex: 3 vertices, 3 edges), not a TETRAHEDRON
(3-simplex: 4 vertices, 6 edges).** A tetrahedron would need a 4th
sector; there is no 4th vertex anywhere in `E_△`. The likely origin of
the error is a conflation in §3's own text — "three principal angles,
SO(3) relations" (all *3*-flavored) sliding into "3-simplex" — plus
counting the *dimension label* of the simplex from the sector count
rather than from the vertices.

**There is no genuine simplicial content.** The "simplex" is not
produced by the minimization — it is the trivial fact that *any* n
labelled objects with pairwise relations form K_n / span an
(n−1)-simplex. Two adversarial checks confirm the triviality:

- The relative frames `G_ij = R_iᵀR_j` satisfy the cocycle
  `G_ij G_jk = G_ik` **identically, by definition** — not as an
  emergent property of the optimum — so no non-trivial flat-connection
  or filled-simplex structure is generated.
- `E_△` is a **sum of independent pairwise terms**; every such sum over
  n items has the K_n structure regardless of the operators, the
  minimization, or the physics.

**Honest caveat / what IS real.** The functional is well-defined and
its pairwise piece is a bona-fide, anchored object (Hoffman–Wielandt).
The triadic sum even has a genuine non-trivial feature — **cyclic
frustration** (min `E_△ > 0` even for isospectral sectors, because the
three pairwise co-diagonalizations are mutually incompatible). That is
real mathematical content. It is simply **not simplicial**, and it is
**not** what the claim advertises. Calling K_n bookkeeping a
"tetrahedral simplicial geometry derived by minimization" over-reads it.

## Verdict

**MISCOUNTED + TRUE-BUT-TRIVIAL (not a theorem as stated).**

- *Miscounted:* 3 sectors → 2-simplex (triangle), not 3-simplex
  (tetrahedron); general n → (n−1)-simplex, not n-simplex.
- *True-but-trivial:* the simplex is only the complete-graph K_n
  bookkeeping of the pairwise terms (n points → their (n−1)-simplex);
  the minimization produces no filled/simplicial content.
- The register tag "**rigorous · derived**" on `EQUATIONS.md:150`
  overstates it: the pairwise `E_direct` is rigorous/derived, but the
  simplicial claim layered on top is neither derived nor correctly
  counted.

## Canon disposition

**No file edited** (per audit scope — FLAG for the author). Proposed
corrections:

**`operator-system.md` §3** — replace
> "Minimization yields a **3-simplex (tetrahedral) relational
> geometry**; n sectors give n-simplices."

with something like:
> One rotation per sector and one misalignment term per pair make the
> relational graph the **complete graph K_n** — n vertices, n(n−1)/2
> edges — i.e. the 1-skeleton of an **(n−1)-simplex** (three sectors →
> a **triangle**, not a tetrahedron). The nontrivial content is not
> simplicial but **cyclic frustration**: `min E_△ > 0` even when all
> sectors share a spectrum, because the pairwise alignments cannot be
> simultaneously satisfied.

and drop/repair the mapping lines ("triadic functional → tetrahedral
simplicial geometry"; "n-sector → n-simplex").

**`EQUATIONS.md:150`** — amend the "Reads as" cell (currently "yields a
tetrahedral (3-simplex) relational geometry — n sectors give
n-simplices") to "the pairwise terms form the complete graph K_n on n
sectors (an (n−1)-simplex's 1-skeleton — three sectors give a
triangle); the genuine effect is cyclic frustration, min > 0," and
reconsider the "**derived**" status (the pairwise E_direct is derived;
the simplex claim is not).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/triadic-simplex/triadic_simplex.py
```


---

**Resolved (v0.20.4).** Per CKR's go-ahead, `operator-system.md` §3 was corrected: minimizing E_△ gives **K_n = the 1-skeleton of an (n−1)-simplex** (3 sectors → a triangle, not a tetrahedron; the "n-simplex" claim was off by one and is trivial pairwise bookkeeping); the functional's real content is **cyclic frustration** (min E_△ > 0 even at equal spectra). Synced to `EQUATIONS.md:150` + Reconciliations. Pairwise E_direct kept (verified exact).

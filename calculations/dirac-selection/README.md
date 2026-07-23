---
topic: dirac-selection
title: "Does the divisor selection live in a Dirac operator, or in the cycle's closure?"
question: "If the Dirac operator is the generator that 'puts a space into motion', does it hold the selection rule (only harmonics that divide the cycle persist) within it — as its own spectrum/commutant?"
date: 2026-07-23
logged: 2026-07-23
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.4 → (audit note; no version bump yet)"
scripts: [dirac_selection.py]
runs: [run-2026-07-23.txt]
requires: [python3, numpy]
ground-truth: ["Gauss divisor-sum identity sum_{d|N} phi(d) = N", "explicit divisor set of 360 (selection-rule.md §1)"]
verdict: "No. The selection is a TOPOLOGICAL fact of the closed cycle (a function on Z_N can only have a period dividing N), not a spectral property of the Dirac operator; on the free ring [P,H]=0 is satisfied by EVERY diagonal mask, so it does not single out divisors — corroborating selection-rule.md §13. The spectral triple's D_geom=Phi-hat is the number operator; the divisor structure is imposed by the projector algebra, not derived from the Dirac operator."
canon: [content/framework/selection-rule.md §13, content/framework/spectral-triple.md §1]
register: rigorous (numerical validation)
---

# Does the divisor selection live in a Dirac operator, or in the cycle's closure?

## Question

The conversational thread: the Dirac operator is the first-order *generator* that
"puts a space into motion" (its exponential is time evolution; its commutators are the
calculus; its perturbations are the gauge fields). If the closures it generates are what
the selection rule selects, shouldn't the Dirac operator **hold the selection equation
within it** — as its own spectrum or its own commutant? And can we test that against the
existing canon (`selection-rule.md`, `spectral-triple.md`), assuming those might be off?

## Method

Founding context = the discrete 360-cycle `Z_360`. Build the cyclic shift generator `S`
(a 360×360 permutation) and its Hermitian first-order **discrete Dirac** form
`D = (S − S⁻¹)/2i` (verified Hermitian, nearest-neighbour band, `D²` second-order). Its
Fourier eigenmodes `e^{2πikx/N}` are the harmonics. Then measure, on the *free* ring:
(1) which fundamental periods are realizable and with what multiplicity; (2) whether
non-divisors ever occur; (3) closure under gcd/LCM; (4–5) two **controls designed to
fail** — an open line (no closure) and a random Hermitian operator (no cyclic symmetry);
(6) the commutator `[P_d, S]` for divisor projectors **and** for an arbitrary
diagonal-in-Fourier mask. Ground truth is Gauss's identity `Σ_{d|N} φ(d)=N` and the
explicit divisor list; no interpretation is quoted until those reproduce.

## Ground truth & validation

- Gauss divisor-sum identity `Σ_{d|360} φ(d) = 360` — **PASS** (exact).
- Divisor set reproduces the 24-element `D₃₆₀` list in `selection-rule.md §1` — **PASS**.
- `D` is Hermitian, first-order (nearest-neighbour only), `D²` is a second-order band — **PASS**
  (a genuine discrete Dirac operator).

## Key results

| Test | Result |
|---|---|
| 1 · realizable fundamental periods on `Z₃₆₀` == `D₃₆₀`, multiplicity `φ(d)`, Σ=360 | PASS |
| 2 · non-divisor periods (7, 11, 50, …) realize **0** modes | PASS |
| 3 · allowed set closed under gcd & LCM (divisor lattice) | PASS |
| 4 · **closure control** — ring → 24 allowed periods; open line → 360 (selection dissolves) | selection is the closure's |
| 5 · **specificity control** — Fourier participation ratio: cyclic generator **1.00**, random Hermitian **181** | selection needs the cyclic symmetry |
| 6 · `‖[P_d, S]‖ ≈ 1.8e-15` for divisor projectors — **but** an arbitrary diagonal mask gives `3.9e-16` | `[P,H]=0` is trivial on the free ring |
| — · contextual: `Z₁₀₀`→9, `Z₆₄`→{powers of 2}, `Z₇`→{1,7} | different cycle, different law |

`spec(D) = sin(2πk/N) ∈ [−1, 1]` — bounded, and **not** the divisor set: the divisors are
*not* read off the Dirac spectrum.

## Interpretation

**What it establishes.** "Only harmonics that divide the cycle persist" is an exact,
non-negotiable fact — but it is a **theorem about the closed cycle**, not about the Dirac
operator: any function on `Z_N` has a fundamental period that *must* divide `N`, and the
realizable periods are exactly the divisors, populated by `φ(d)` each (Σ = N, Gauss). The
gcd/LCM grammar and the v0.17.0 contextual pivot both fall straight out (change the cycle,
change the law). It **discriminates** — an open boundary (Test 4) or a non-cyclic operator
(Test 5) produces no divisor lattice.

**What it does *not* show (explicit caveats).**
1. It validates the *algebra/topology*, not the physics — nothing here shows a substrate
   *is* this operator or dynamically enforces it.
2. **The Dirac operator does not "hold" the selection.** The divisors are not its spectrum
   (`spec(D)=sin(2πk/N)`), and on the free ring `[P,H]=0` is satisfied by **every**
   diagonal mask (Test 6), so the commutator criterion does not single them out. The
   selection is carried by the *closure topology*, and (in the spectral-triple construction)
   *imposed* by the projector algebra. This independently reproduces the statement already
   in `selection-rule.md §13` — "P_D₃₆₀ commutes with no generic context (only with the
   free ring, where every diagonal mask trivially commutes)."
3. Nothing here privileges 360 beyond its being highly composite (24 divisors).

## Canon disposition

Two findings, **surfaced for a ruling — not written into canon here** (per CLAUDE.md
ingestion protocol; author decides):

- **`selection-rule.md §13` — no correction; corroborated.** This topic is an independent
  free-ring confirmation of the §13 caveat, and adds the `φ(d)` multiplicity structure and
  the participation-ratio discrimination. Candidate: a one-line cross-reference to this
  topic beside the existing `emergence-stress-test`/`projected-schrodinger` citations.
- **`spectral-triple.md §1` — candidate clarification.** The geometric Dirac operator is
  `D_geom = Φ̂` (the number operator, `Φ̂|n⟩ = n|n⟩`); the divisor selection is supplied by
  the **projector algebra** `A_geom = Alg(Ĉ₃₆₀, …)`, whose diagonal masks commute with
  `Φ̂` only *trivially* (the free-ring case §13 flags). So the triple **postulates** the
  divisor structure as input and uses `Φ̂` to grade it — the selection is *not derived from*
  the Dirac operator. This is consistent with the v0.17.0 pivot (D₃₆₀ = founding instance /
  engineering input), but the section's framing ("D₃₆₀ is load-bearing mathematics, not
  numerology") is worth an explicit line noting it is load-bearing **as an input that passes
  the axioms**, not a structure the Dirac operator selects. Same spirit as the v0.20.2–.4
  sweeps (valid construction; a "derivation" that is really an input/fit).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/dirac-selection/dirac_selection.py
```

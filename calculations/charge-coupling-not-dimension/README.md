---
topic: charge-coupling-not-dimension
title: Is charge a 4th DIMENSION or a 4th COUPLING? Sharpening the ghc gap
question: >
  ghc-dimensional-basis found rank({G,ħ,c} over M,L,T,Q) = 3 < 4 — a "missing
  4th axis." Is that missing axis a missing DIMENSION (charge as an irreducible
  base unit) or a missing dimensionless COUPLING (α), with the "dimension"
  reading being an SI unit-convention artifact?
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: >
  v0.20.5-era. SHARPENS calculations/ghc-dimensional-basis (does not refute it).
  ghc got rank 3<4 over (M,L,T,Q) using SI, where Q is a declared base unit.
  This calc shows the gap is invariantly a missing NUMBER, not a missing axis,
  and ties into the "charge = phase-twist" stance (resonance-equations.md;
  charge-flux-rederivation). Honesty anchor: the SCALE-FREEDOM theorem
  (framework-predicts-only-dimensionless) — no dimensionful quantity, and here
  not α either, is derived.
scripts: [charge-coupling-not-dimension.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "SI declares charge Q a base dimension by convention ⇒ ghc's rank 3<4 over (M,L,T,Q)"
  - "Gaussian Coulomb F=q₁q₂/r² ⇒ [e]=M^½ L^{3/2} T^{-1} (pure mechanical monomial)"
  - "Gaussian charge monomial: e = √(ħc), i.e. (a_G,a_ħ,a_c)=(0,½,½); G-exponent 0"
  - "α = e²/(ħc) dimensionless with G-exponent 0; CODATA α ≈ 1/137.036"
  - "Homotopy: π₁(U(1))=ℤ, π₁(T^k)=ℤ^k, π₁(SO(3))=ℤ₂, π₂(SO(3))=0, π₃(SO(3))=ℤ"
  - "SU(2): U(2π)=−I, U(4π)=+I (the two-valued spinor charge)"
verdict: >
  Charge is a missing COUPLING, not a missing DIMENSION. ghc's "4th axis" was an
  SI-convention artifact: SI posits Q as a base unit, so {G,ħ,c} score rank 3<4.
  In Gaussian units the Coulomb law makes charge a pure mechanical monomial
  [e]=M^½L^{3/2}T^{-1}, which solves to e=√(ħc) with G-exponent EXACTLY 0 — so
  {G,ħ,c,e} has rank 3 over (M,L,T): e adds NO new axis. What {G,ħ,c} genuinely
  cannot reach is the dimensionless NUMBER α=e²/(ħc), which is also G-free (EM
  decoupled from gravity as a number). So the ghc conclusion — "EM is an
  independent input outside {G,ħ,c}" — STANDS, refined: it is a missing coupling
  (α, and every other dimensionless gap = species), not a missing dimension. A
  conserved integer EM-like charge LOCATES in the abelian sectors (U(1) winding
  = n ∈ ℤ; phason torus ℤ^k), consistent with "charge = phase-twist"; it does
  NOT arise from orientation/spin (π₂(SO(3))=0, no monopole; only the ℤ₂ spinor
  sign). This LOCATES charge-topology; it derives neither α nor charge
  quantization.
register: rigorous
---

## Question

`ghc-dimensional-basis` found that {G, ħ, c} have **rank 3 over (M, L, T, Q)** —
one axis short of spanning charge — and called that a "missing 4th axis." But
"axis" is ambiguous. Is the thing {G, ħ, c} miss a genuine fourth **dimension**
(charge as an irreducible base unit of nature), or a dimensionless **coupling**
(the number α), with the "extra dimension" being nothing but a choice of unit
system? This sharpens ghc; it does not overturn it.

## Key results

All **14 gates pass** (`run-2026-07-27.txt`). Two blocks, every gate on a real
computed object.

**Block 1 — dimension (SI) vs. coupling (Gaussian).**

- *SI reproduces the ghc gap by convention.* With Q declared a base unit,
  {G, ħ, c} (all Q-exponent 0) give **rank 3 of 4** over (M, L, T, Q). The
  fourth "axis" exists **only because SI posits it** — a bookkeeping choice.
- *Gaussian dissolves the axis.* Coulomb's law without 4πε₀, F = q₁q₂/r²,
  forces [q]² = [F][r]² = M L³ T⁻², so **[e] = M^½ L^{3/2} T⁻¹** — a pure
  mechanical monomial. Solving e = G^a ħ^b c^d gives **(a_G, a_ħ, a_c) =
  (0, ½, ½)**, i.e. **e = √(ħc)**, with **G-exponent exactly 0**. Over
  (M, L, T) the matrix {G, ħ, c, e} has **rank 3 — e adds no new axis.**
- *What is really missing is a number.* α = e²/(ħc) is **dimensionless**
  (zero dimension vector) and, as a G^a ħ^b c^d monomial, carries **G-exponent
  0**. So {G, ħ, c} cannot fix α — dimensionally α could be anything;
  √α = e/√(ħc) is a measured input. Numerically α = 7.2973e-3 = **1/137.036**,
  matching CODATA to <0.1% (ground-truth anchor). The G-exponent-0 result also
  says EM is decoupled from gravity **as a number**, not as a dimension.

**Block 2 — where a topological "charge" lives (located, not derived).**

- *Abelian winding is integer.* For φ(s) = n·s, S¹→S¹, the winding
  (1/2π)∮dφ computes to **n exactly** for n = 1, 2, 3, −2 — the integer charge
  of π₁(U(1)) = ℤ. This is the topological reading of "charge = phase-twist."
- *Spin gives only a two-valued charge.* Via SU(2), a **2π rotation = −I** and
  **4π = +I** — the ℤ₂ spinor sign (π₁(SO(3)) = ℤ₂), the *only* topological
  charge the orientation sector supplies.
- *Cited homotopy* fixes the map: π₁(U(1))=ℤ, π₁(T^k)=ℤ^k (phason torus),
  π₁(SO(3))=ℤ₂, **π₂(SO(3))=0** (no monopole from pure orientation),
  π₃(SO(3))=ℤ (a different, 3-D texture invariant).

## Interpretation

**The ghc conclusion stands, refined: charge is a missing coupling, not a
missing dimension.** The "extra dimension" ghc surfaced is invariantly a
dimensionless *number* (α), and the appearance of a fourth *axis* was an
SI-unit-convention artifact — Gaussian units expose e as √(ħc), a mechanical
monomial that adds no axis at all. EM is genuinely outside the reach of
{G, ħ, c}, but as a **pure number** (α, and by extension every other
dimensionless gap — mass ratios, mixing angles, "species"), not as a dimension.
This is a strictly cleaner statement of what ghc already found.

A conserved integer, EM-like topological charge does have a home: the **abelian**
sectors — U(1) phase winding (n ∈ ℤ) and the phason torus (ℤ^k) — which is
exactly consistent with the corpus stance "charge = phase-twist"
(`resonance-equations.md`, `charge-flux-rederivation`). It does **not** come from
the orientation/spin sector: π₂(SO(3)) = 0 kills any monopole/point charge from
pure orientation, and π₁(SO(3)) = ℤ₂ leaves that sector only the two-valued
spinor sign. So charge-topology and spin-topology are **distinct homes** — a
real, useful localization.

**Over-credit guard (the honest ceiling).** This calc derives neither α nor
charge quantization, and it must not be read as doing either:

- **α is not derived.** e = √(ħc) is the dimensional *form* only; the value of e
  needs the dimensionless prefactor √α, which is **measured** (nobody derives α;
  this framework does not either). The <0.1% match to 1/137.036 is a *consistency
  check on inputs*, not a prediction.
- **Charge quantization is not explained.** The integer winding is the topology
  of an **assumed** U(1) order parameter. The framework does not derive that the
  relevant order-parameter space is U(1) rather than ℝ; the integer-ness is put
  in with the S¹, not earned.
- **Gaussian units do not "reduce charge to mechanics" physically.** That e's
  *unit* is mechanically expressible does not make EM mechanical — the physical
  content is α, which stays independent (and G-free). If anything the result
  underlines EM's independence, not its dissolution.
- **The abelian localization is consistency, not proof.** Charge living in the
  abelian sectors is *consistent with* "charge = phase-twist"; it is a structural
  observation about homotopy groups, not a derivation that the substrate's charge
  actually is a U(1) winding.

Net: the ghc "missing 4th axis" is, invariantly, a missing dimensionless
**coupling** α — with species = every other dimensionless gap — and the abelian
sectors are where an integer charge-topology could sit. Both are localizations
of the problem, not solutions to it.

## Reproduce

```
{ echo "=== run: charge-coupling-not-dimension ==="; \
  echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"; \
  echo "host: $(uname -srm)"; \
  echo "python: $(python3 --version 2>&1)"; \
  echo "numpy: $(python3 -c 'import numpy; print(numpy.__version__)' 2>&1)"; \
  echo "git-HEAD: $(git rev-parse --short HEAD)"; \
  echo "======================================================================"; \
  python3 calculations/charge-coupling-not-dimension/charge-coupling-not-dimension.py; \
} 2>&1 | tee calculations/charge-coupling-not-dimension/run-2026-07-27.txt
```

Deterministic; numpy only; no network. All 14 gates assert at the end (a failure
aborts loudly).

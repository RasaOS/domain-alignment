---
topic: ghc-dimensional-basis
title: Do {G, ħ, c} define the substrate — and what is missing?
question: >
  Are Newton's constant, the reduced Planck constant, and the speed of light a
  complete dimensional basis for the substrate, what do they fix, and what do
  they demonstrably fail to reach?
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: >
  v0.20.5-era. Tests the "constants define the substrate" reading against the
  domain's SCALE-FREEDOM theorem (framework-predicts-only-dimensionless memory):
  the framework cannot derive any dimensionful quantity. This calc pins down
  exactly what {G,ħ,c} do and do not buy.
scripts: [ghc-dimensional-basis.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "|det| of the (M,L,T) dimension matrix of {c,ħ,G} = 2 (dimensional independence)"
  - "Planck monomials: ℓ_P=√(ħG/c³), t_P=√(ħG/c⁵), m_P=√(ħc/G)"
  - "CODATA Planck values: ℓ_P≈1.616e-35 m, t_P≈5.39e-44 s, m_P≈2.176e-8 kg"
  - "ρ_P=c⁵/(ħG²)≈5.155e96 kg/m³ ; c⁷/(ħG²)≈4.633e113 Pa"
  - "rank({G,ħ,c} over MLTQ)=3 ; rank({G,ħ,c,e})=4"
  - "α=e²/(4πε₀ħc)≈1/137"
verdict: >
  {G,ħ,c} form a COMPLETE, invertible basis for MECHANICS (M,L,T) — |det|=2,
  and the Planck length/time/mass/density/stiffness fall out as unique monomials
  matching CODATA to <1%. But this fixes the substrate's SCALE, not its
  STRUCTURE: (a) the Planck scale is measured input re-expressed — scale-freedom
  is untouched; (b) {G,ħ,c} have rank 3 over (M,L,T,Q) and CANNOT reach charge —
  α needs the independent 4th input e (rank jumps to 4); (c) every piece of
  physical content lives in the dimensionless ratios sitting ON TOP of the ruler
  (m_p/m_P, ρ_Λ/ρ_P, gravity/EM, α), none of which the ruler predicts. SCALE,
  not STRUCTURE.
register: rigorous
---

## Question

The corpus sometimes reads {G, ħ, c} as constants that "define the substrate."
Made rigorous, that splits into two very different claims — do they define the
substrate's *units* (its scale), or its *material structure*? And whichever it
is, what is provably **missing** from the trio?

## Key results

All 14 gates pass (`run-2026-07-27.txt`). Four blocks, each touching real objects:

**1 — Complete basis for mechanics.** The dimension matrix of {c, ħ, G} over
(M, L, T) has **|det| = 2 ≠ 0**. The three constants are dimensionally
independent ⇒ they span (M, L, T) ⇒ any mechanical unit is a unique monomial
G^a ħ^b c^d.

**2 — The Planck units fall out by inversion.** Solving A·x = (target dimension)
reproduces the textbook exponents exactly:
ℓ_P = G^½ħ^½c^−³ᐟ², t_P = G^½ħ^½c^−⁵ᐟ², m_P = G^−½ħ^½c^½.
Evaluated numerically against CODATA: ℓ_P = 1.616e-35 m, t_P = 5.391e-44 s,
m_P = 2.177e-8 kg — all within <1%. The substrate's Planck **density**
ρ_P = c⁵/(ħG²) = 5.155e96 kg/m³ and the **Planck pressure / stiffness** c⁷/(ħG²) = 4.633e113 Pa
(cf. `substrate-vacuum-and-lorentz`) likewise reproduce to <1%. This is the
"they fix a scale" result, made exact.

**3 — The missing axis is charge.** Extend to (M, L, T, Q). {G, ħ, c} all carry
Q-exponent 0, so their dimension matrix has **rank 3 < 4** — they cannot span
charge. Adding the elementary charge e (which carries Q) raises the rank to
**4**. And α = e²/(4πε₀ħc) ≈ 1/137, though dimensionless, is **not** a
G^a ħ^b c^d monomial: the only dimensionless monomial of {G, ħ, c} is the
trivial one (nullspace dimension 0), whose value is exactly 1 ≠ α. So the EM
sector is a **genuine 4th independent input**, not hiding inside G, ħ, c.

**4 — The content is in the dimensionless ratios above the ruler** (CITED /
computed, predicted by nothing here): m_p/m_P = **7.7e-20** (mass hierarchy),
ρ_Λ/ρ_P = **1.2e-123** (cosmological constant), G·m_p²/(k_e·e²) = **8.1e-37**
(gravity/EM for two protons), α = **1/137**. The constants set the ruler; the
physics is in these pure numbers — and the ruler predicts none of them.

## Interpretation

The honest split: **{G, ħ, c} define the substrate's SCALE, not its STRUCTURE.**

- They *are* a complete, invertible basis — but only for mechanics (M, L, T).
  That is a real, clean mathematical fact (|det| = 2), and the Planck
  quantities are its unique consequence.
- That completeness buys **units, not material**. The Planck scale is three
  *measured* numbers re-expressed as a length/time/mass — it does not *derive*
  any scale. This is exactly the domain's **scale-freedom theorem**
  (`framework-predicts-only-dimensionless`): the framework cannot produce a
  dimensionful quantity, and "the constants fix the Planck scale" does not
  evade that — it *is* that. Measured input in, measured scale out.
- The trio provably **misses charge**: rank 3 over MLTQ. The EM sector (α, e)
  is an independent fourth axis. So "define the substrate" cannot mean "define
  everything" — a whole force sector is dimensionally outside the span.
- Everything with actual physical content — hierarchies, the CC, the strength
  of gravity vs. EM, α — is a **dimensionless number sitting on top of the
  ruler**, and the ruler is silent about every one of them.

So the phrase "the constants define the substrate" is true in the weak sense
(they set its units) and false in the strong sense (they do not set its
structure, and cannot even reach its charge sector). SCALE, not STRUCTURE.

**Not over-read (see `tempted_to_overcredit`):** the clean |det| = 2 and the
exact Planck-monomial reconstruction are dimensional-analysis facts true of
*any* theory using these constants — they are not evidence for the Alignment
framework specifically, and they derive no new number. The one framework-shaped
claim they *support* is a negative one: the missing charge axis says the "one
cracked mirror" EM/weak sector is a genuinely separate input, consistent with
the corpus treating it as special rather than derived.

## Reproduce

```
{ echo "=== run: ghc-dimensional-basis ==="; \
  echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"; \
  echo "host: $(uname -srm)"; \
  echo "python: $(python3 --version 2>&1)"; \
  echo "numpy: $(python3 -c 'import numpy; print(numpy.__version__)' 2>&1)"; \
  echo "git-HEAD: $(git rev-parse --short HEAD)"; \
  echo "======================================================================"; \
  python3 calculations/ghc-dimensional-basis/ghc-dimensional-basis.py; \
} 2>&1 | tee calculations/ghc-dimensional-basis/run-2026-07-27.txt
```

Deterministic; numpy only; no network. All 14 gates assert at the end (a
failure aborts loudly).

Note on one prompt figure: the task estimated m_proton/m_Planck ≈ 1.7e-19; the
honest computed value is **7.7e-20** (the estimate was ~2.2× high). The gate
uses the computed decade [1e-20, 1e-19], not the estimate.

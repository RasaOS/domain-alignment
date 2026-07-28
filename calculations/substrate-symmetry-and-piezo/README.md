---
topic: substrate-symmetry-and-piezo
title: Does icosahedral substrate symmetry permit a piezoelectric (sound↔EM) coupling?
question: >
  For a point group G, count the independent components of the linear
  piezoelectric tensor d_i(jk) via the trivial-rep multiplicity in
  V⊗Sym²(V). Ground-truth against known crystallographic counts, then read
  the icosahedral answer for the chiral group I (order 60) and the
  centrosymmetric group I_h (order 120): does an icosahedral substrate allow
  ordinary linear piezoelectricity at all?
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: >
  Alignment corpus post-v0.20.5. Bears on the E360 resonant-energy /
  D360 device tracks (harmonic-array, quartz-phase-array) and on the
  parity/inversion-breaking thread: whether a sound↔EM linear transducer
  is symmetry-allowed by an icosahedral (quasicrystal-flavored) substrate.
scripts: [substrate-symmetry-and-piezo.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "C1 (order 1) piezoelectric count = 18 (triclinic, free tensor)"
  - "D3/32 (order 6, α-quartz) piezoelectric count = 2"
  - "T/23 (order 12) piezoelectric count = 1  [REQUIRED trust anchor]"
  - "O/432 (order 24) piezoelectric count = 0 — famous non-centro-but-non-piezo  [REQUIRED trust anchor]"
  - "C1 elastic (4th-rank) independent constants = 21 (triclinic)"
  - "O/432 elastic constants = 3 (cubic)"
  - "isotropic elastic constants = 2"
  - "group orders: |C1|=1, |D3|=6, |T|=12, |O|=24, |I|=60, |I_h|=120"
verdict: >
  GATE-VERIFIED NEGATIVE. Icosahedral symmetry — both the chiral rotation
  group I (60) and the centrosymmetric I_h (120) — gives piezoelectric
  count = 0. Ordinary linear piezoelectricity is SYMMETRY-FORBIDDEN under
  icosahedral symmetry, exactly as it is for cubic 432. A sound↔EM linear
  coupling therefore cannot exist in a fully icosahedral substrate; it
  requires the symmetry to be lowered to a piezoelectric subgroup
  (parity/inversion breaking), or a mechanism outside the linear 3rd-rank
  tensor (phason-mediated / higher-rank — NOT computed here, only flagged).
  Secondary: icosahedral elastic response is isotropic (2 constants).
register: rigorous
---

## Question

Underneath the Alignment framework's device/energy tracks (D360 quartz-phase-array,
E360 harmonic-array) sits a concrete transducer claim: sound couples to EM.
The cleanest linear form of that coupling is **piezoelectricity** — a 3rd-rank
tensor d_i(jk) mapping strain (a symmetric 2-tensor) to polarization (a vector).
Whether such a tensor can be nonzero is *pure point-group representation theory*:
it is allowed iff the group leaves at least one component invariant.

If the substrate's natural symmetry is icosahedral (the highest-symmetry
point group compatible with 5-fold / quasicrystal order), does it even *permit*
a linear sound↔EM coupling? This calc answers with a gate-verified count.

## Method

For a point group G given as a set of 3×3 orthogonal matrices, the number of
independent components of a tensor living in a representation R is the
multiplicity of the trivial rep:

    n = (1/|G|) Σ_g χ_R(g)

The piezoelectric tensor lives in **V ⊗ Sym²(V)** (a vector times a
symmetric-in-two-indices strain tensor), so

    χ_R(g) = χ_V(g) · χ_{Sym²V}(g),
    χ_V(g) = tr(g),
    χ_{Sym²V}(g) = ½( χ_V(g)² + χ_V(g²) )  =  ½( tr(g)² + tr(g²) ).

The elastic stiffness tensor (secondary check) lives in **Sym²(Sym²V)**, giving
the standard 21 / 3 / 2 counts for triclinic / cubic / isotropic.

Groups are built explicitly and closed under multiplication (Rodrigues
generators): C1; D3/32 (C₃ᶻ + C₂ˣ); T/23 (C₂ᶻ + C₃ about (1,1,1)); O/432
(C₄ᶻ + C₃ about (1,1,1)); the chiral icosahedral group **I** from a 5-fold
about an icosahedron vertex (0,1,φ) plus a 2-fold about the edge-midpoint axis
(0,0,1); and **I_h = I ∪ (−I)** by adjoining inversion. Every group's order is
gate-checked before its count is read.

## Key results

All 16 gates pass (`run-2026-07-27.txt`).

**Ground-truth (trust anchors reproduced before reading the answer):**

| Group | order | piezo count | known |
|-------|------:|------------:|-------|
| C1 (triclinic)      | 1  | **18** | 18 (free tensor) |
| D3 / 32 (α-quartz)  | 6  | **2**  | 2 |
| T / 23              | 12 | **1**  | 1  ← required |
| O / 432             | 24 | **0**  | 0  ← required (non-centro, non-piezo) |

Both required anchors (23→1 **and** 432→0) reproduce exactly, so the method
is trustworthy.

**The icosahedral answer:**

| Group | order | piezo count |
|-------|------:|------------:|
| I (chiral)       | 60  | **0** |
| I_h (centro)     | 120 | **0** |

**Secondary — elastic (4th-rank) independent constants:**

| Group | elastic constants | known |
|-------|------------------:|-------|
| C1 (triclinic) | 21 | 21 |
| O / 432 (cubic) | 3 | 3 |
| I  | 2 | isotropic = 2 |
| I_h | 2 | isotropic = 2 |

## Interpretation

**A gate-verified NEGATIVE.** Icosahedral symmetry forbids ordinary linear
piezoelectricity. This is not a "we didn't find one" — it is a computed zero
in the same projection that correctly returns 18, 2, 1, and 0 for the
crystallographic reference groups. The chiral group I (order 60) gives 0 too:
even *removing* inversion is not enough — icosahedral symmetry is simply too
high-symmetry to support a rank-3 polar tensor, exactly like cubic 432, the
textbook "non-centrosymmetric yet non-piezoelectric" case. The presence or
absence of a center of symmetry (I vs I_h) is irrelevant here; both are 0.

Consequences for the sound↔EM coupling claim:

- **In a fully icosahedral substrate, a linear piezoelectric (sound↔EM)
  transducer cannot exist.** Symmetry forbids it.
- To get a nonzero linear coupling you must **lower the symmetry below
  icosahedral** — break to a piezoelectric subgroup. This is the natural
  place the framework's parity/inversion-breaking thread would enter: a
  broken-symmetry defect region can be piezoelectric even when the ambient
  substrate is not.
- The elastic response of an icosahedral medium is **isotropic** (2 constants,
  same as an amorphous solid) — a real, separate result: icosahedral order is
  elastically indistinguishable from isotropic at the linear level.

**What this calc does NOT establish (honesty guardrails):**

- It does **not** derive any dimensionful quantity — coupling strengths,
  frequencies, field magnitudes are untouched (scale-freedom theorem stands).
- It does **not** show a sound↔EM channel *does* exist by some other route.
  A **phason-mediated** or **higher-rank / nonlinear** coupling is the
  remaining logical possibility, but it is *not computed here* — do not read
  this calc as deriving one. It only rules out the ordinary linear 3rd-rank
  channel under unbroken icosahedral symmetry.
- The result is standard crystallographic representation theory (Neumann's
  principle). The Alignment-specific content is only the *framing*, and it is a
  strict **conditional**: **IF** the substrate is icosahedral **THEN** a linear
  sound↔EM transducer is symmetry-forbidden and the coupling *must* be
  symmetry-breaking-mediated. Icosahedral is a **candidate / contested**
  substrate symmetry, not an established framework postulate — its 5-fold / φ
  order is in explicit *tension* with the framework's commensurate "divide the
  cycle" (D360) law (see the `commensurate-vs-incommensurate-tension` note).
  So this is a constraint the framework must honor *if it adopts icosahedral
  order*, not a prediction it earns.

register: **rigorous** (a theorem-level count, gate-anchored to known values).

## Reproduce

```
python3 calculations/substrate-symmetry-and-piezo/substrate-symmetry-and-piezo.py
```

Deterministic, numpy only, no network. The script asserts all 16 gates at the
end, so any regression fails loudly. Env-stamped capture: `run-2026-07-27.txt`.

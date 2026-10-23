---
topic: maxwell-c-from-mu0-epsilon0
title: "Does c = 1/√(μ₀ε₀)? (Wheeler’s correct medium-wave-speed statement)"
question: "Wheeler (ledger J3) states c=1/√(μ₀ε₀). Is it right, and how does it relate to his broken G=elasticity/density?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [maxwell_c_from_mu0_epsilon0.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["μ₀=1.25663706212e-6, ε₀=8.8541878128e-12", "c=2.99792458e8 m/s", "1/√(μ₀ε₀)=c to ~1e-9"]
verdict: "Correct — Wheeler right here (validation node): 1/√(μ₀ε₀)=2.99792458e8 m/s=c to ~1e-9, μ₀ε₀=1/c². This medium-wave-speed relation is the honest core of his medium ontology and the corrected form of G=elasticity/density (it gives c², a speed², not G)."
canon: ["content/reference/external/wheeler/CLAIMS.md (J3)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Does c = 1/√(μ₀ε₀)? (Wheeler’s correct medium-wave-speed statement)

## Question

Ken Wheeler, in *Uncovering the Missing Secrets of Magnetism* (3rd ed.
2014), asserts that the speed of light is a property of the medium — that
`c` is fixed by the vacuum's permeability and permittivity via
`c = 1/√(μ₀ε₀)`, equivalently `μ₀ε₀ = 1/c²`. Unlike most of the book's
quantitative claims, this one is stated **correctly**: it is the standard
Maxwell result for the phase speed of an electromagnetic wave in a medium.
The ledger flags row J3 as a **validation node** — a place to confirm
Wheeler is right and to pin down *why* it matters. Two questions: (1) does
the relation reproduce `c` from the CODATA `μ₀`, `ε₀`? and (2) how does
this correct statement relate to his *broken* `G = elasticity/density`
formula (tested in the aether-elasticity-density-G / standing-wave-synthesis
topics)?

## Method

Pure Python (no numpy/scipy), three deterministic tests:

1. Compute `1/√(μ₀ε₀)` from the ground-truth `μ₀`, `ε₀` and take the
   relative error against the defined `c`.
2. Compute the product `μ₀ε₀` and compare it to `1/c²` (the same relation
   inverted).
3. A dimensional check, using SI unit-exponent vectors only (no invented
   constants). Show that `elasticity/density` — the ratio Wheeler's medium
   ontology is built on — carries dimensions `m²·s⁻²`, i.e. a **speed²**,
   and is therefore `c²`, never Newton's `G` (`m³·kg⁻¹·s⁻²`). The
   electromagnetic instance `(1/ε₀)/μ₀` is confirmed to have the identical
   speed² shape (in `[m,kg,s,A]`). "Stiffness over inertia" is always a
   wave speed squared.

The gate asserts all five ground-truth checks (both numeric agreements
plus the three dimensional identities) before the verdict prints.

## Ground truth & validation

Constants (given, not invented): `μ₀ = 1.25663706212e-6 N·A⁻²`,
`ε₀ = 8.8541878128e-12 F·m⁻¹`, `c = 2.99792458e8 m·s⁻¹`. The computed
`1/√(μ₀ε₀)` reproduces `c` to `2.2e-14` relative and `μ₀ε₀` reproduces
`1/c²` to `4.3e-14` — far inside the ledger's stated `~1e-9` tolerance
(the residual is just the rounding of the CODATA `μ₀`/`ε₀` mantissas,
since post-2019-SI `μ₀` is no longer exactly `4π×10⁻⁷`). All gates PASS.

## Key results

| Test | Quantity | Result |
|------|----------|--------|
| 1 | `1/√(μ₀ε₀)` vs `c` | `299792458.0000065` m/s; rel err **2.2e-14** → AGREE |
| 2 | `μ₀ε₀` vs `1/c²` | `1.112650e-17` s²/m²; rel err **4.3e-14** → AGREE |
| 3 (mech.) | `elasticity/density` dims | `(2,0,-2)` = **speed²**; ≠ `G` `(3,-1,-2)` |
| 3 (EM) | `(1/ε₀)/μ₀` dims | `(2,0,-2,0)` = **speed²** — same shape |

## Interpretation

Wheeler is **right** on row J3. `c = 1/√(μ₀ε₀)` is exactly the Maxwell
medium-wave-speed relation: the vacuum's magnetic permeability `μ₀` plays
the inertia (density-like) role, its electric permittivity sets the
stiffness (`1/ε₀`, elasticity-like), and their ratio is a wave speed
squared, `c²`. This is the honest, load-bearing core of his "medium"
ontology — light as a disturbance whose speed the medium fixes — and it is
genuine textbook physics.

It is also the **corrected form of his `G = elasticity/density`**. That
formula fails for a purely dimensional reason this topic makes explicit:
`elasticity/density` is `m²·s⁻²`, a *speed squared*. Fed the vacuum's own
stiffness and inertia it yields `c²`, not Newton's `G` (which is
`m³·kg⁻¹·s⁻²` and cannot be built from a stiffness/inertia ratio alone).
So the same intuition that is *correct* for the wave speed is *mislabeled*
when Wheeler points it at gravity. Cross-link: `standing-wave-synthesis`
(which assembles `c² = 1/(μ₀ε₀) = K/ρ` into the corrected kernel) and the
`aether-elasticity-density-G` gravity test.

**What it does NOT show.** This validates only the *EM wave-speed relation*
and the *dimensions* of stiffness/inertia. It does **not** endorse an
aether/dielectric ontology, does not show the vacuum is a mechanical
medium, and does not derive `μ₀` or `ε₀` from anything deeper — they are
inputs here, and the residual `~1e-14` is a rounding artifact, not a
physical discrepancy. Crediting Wheeler on J3 is crediting a correctly
*restated* standard result, not a novel derivation; and it says nothing
about the book's other (broken) claims, including the gravity formula this
same ratio exposes.

## Canon disposition

No CKR-canon change. This is a third-party-source test; it feeds the
**Wheeler claims-ledger** row **J3**
(`content/reference/external/wheeler/CLAIMS.md`), not the Alignment
framework. It confirms a validation node and supplies the dimensional
argument that ties J3 (correct: yields `c²`) to the broken
`G = elasticity/density` claim. The corrected kernel it points to already
lives in canon via `standing-wave-synthesis` and
`content/framework/particles-duality.md`.

## Reproduce

```
python3 calculations/maxwell-c-from-mu0-epsilon0/maxwell_c_from_mu0_epsilon0.py
```

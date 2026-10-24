---
topic: aether-elasticity-density-G
title: "Is gravity (Newton's G) the elasticity-to-density ratio of the Aether?"
question: "Ken Wheeler's gravity claim (manifesto v2 pt 8 / book Gravity chapter): G = elasticity/density of the aether. Is that dimensionally possible, and if not, what does elasticity/density actually equal?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [aether_G_dimensional.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["elasticity/density has dimension of velocity² (m²·s⁻²)", "G has dimension m³·kg⁻¹·s⁻²", "the elastic-aether wave speed √(modulus/density) is the classical c² result", "G/c² = 7.426e-28 m/kg (geometrized mass→length)"]
verdict: "Dimensionally impossible, not merely circular. elasticity/density = m²·s⁻² = a VELOCITY² (the classic elastic-aether c² result; the superfluid sound speed c_s²=K/ρ) — NOT G (m³·kg⁻¹·s⁻²). In (M,L,T) exponent space, modulus (1,−1,−2) and density (1,−3,0) span only a 2-D subspace that G (−1,3,−2) lies outside, so no product/power of a modulus and a density can be G. The bridge factor to reach G is length/mass, and with elasticity/density tuned to c² it is exactly G/c² — you must already know G. His equation is right up to the label: it computes c², not Newton's constant."
canon: ["content/reference/external/wheeler/CLAIMS.md (row G-grav / W-W5)", "calculations/standing-wave-synthesis (the corrected medium relation c²=1/μ₀ε₀)", "memory framework-predicts-only-dimensionless (the scale-freedom theorem this instantiates)"]
register: rigorous (dimensional span proof + numerical bridge) — external-source test
---

# Is gravity the elasticity/density ratio of the Aether?

## Question

Wheeler's one quantitative gravity claim: Newton's G *is* the
elasticity-to-density ratio of the aether. Does it survive dimensional
analysis, and if not, what does elasticity/density actually equal?

## Method

Assign SI dimension vectors over [m, kg, s] to a modulus (Pa), density,
velocity, and G; compute the dimension of elasticity/density; test whether
G lies in the span of {modulus, density} in exponent space; and compute
the numerical bridge factor needed to force elasticity/density → G.

## Ground truth & validation

elasticity/density = m²·s⁻² (a velocity²); G = m³·kg⁻¹·s⁻². The elastic
medium wave speed √(modulus/density) is the historical elastic-aether c²
result (MacCullagh/Kelvin/Maxwell). All checks are closed-form and gated.

## Key results

| Check | Result |
|-------|--------|
| dim(elasticity/density) | **m²·s⁻² = velocity²** (not mass, not G) |
| dim(G) | m³·kg⁻¹·s⁻² — outside the 2-D span of {modulus, density} |
| bridge factor to reach G | length/mass; = **G/c² = 7.426×10⁻²⁸ m/kg** (circular) |
| what it actually is | c² = 1/(μ₀ε₀) = K/ρ (a wave speed) |

## Interpretation

The claim fails at the level of units: elasticity/density is a speed²,
and G is three exponents away in (M,L,T) space — no product or power of a
modulus and a density can reach it, so it is *dimensionally impossible*,
not just unproven. To force it you must insert a length-and-mass scale,
and that scale is exactly G/c² — you must know G to "derive" G. **What it
does show, positively:** the equation is correct up to its label — it
computes **c²** (the elastic-aether / superfluid wave speed), which is the
honest core of Wheeler's "medium" ontology (see `standing-wave-synthesis`,
`maxwell-c-from-mu0-epsilon0`). This is the scale-freedom theorem in a
third party's work: a dimensionful coupling cannot be built from scale-free
medium ratios without inserting a scale.

## Canon disposition

No CKR-canon change; feeds Wheeler ledger row G-grav. Cross-links the
corrected medium relation and the scale-freedom memory.

## Reproduce

```
python3 calculations/aether-elasticity-density-G/aether_G_dimensional.py
```

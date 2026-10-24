---
topic: hyperbolic-237-curvature
title: "Does 2,3,5 → 2,3,5,7 give a next shape? (No — 7 is a curvature transition to hyperbolic)"
question: "CKR's brainstorm: the icosahedron is {2,3,5}; would {2,3,5,7} be the dodecahedron or some other shape? Does leaving the sphere (the hyperbolic (2,3,7) regime) mean anything for the substrate?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — brainstorm thread A (E360/D360 phase-array docs peek); adversarially verified (wf_3c05513f-5fe / task w0v6wncub); candidate canon input flagged (not applied)"
status: complete
scripts: [hyperbolic_237_curvature.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["(2,3,n) triangle-group angle sum ½+⅓+1/n: >1 spherical (n=3,4,5), =1 flat (n=6), <1 hyperbolic (n≥7)", "F=4n/(6−n) for {3,n}: 4,8,20 (tetra/octa/icosa) then ∞ then negative", "Klein quartic: {3,7} 56 triangles→E=84,V=24,χ=−4,genus 3; |PSL(2,7)|=168=2³·3·7=84(g−1) Hurwitz bound", "hyperbolic tilings grow exponentially (Gauss–Bonnet: area~e^r in negative curvature)"]
verdict: "7 is a CURVATURE PHASE TRANSITION, not a next shell. The (2,3,n) ladder is spherical for n=3,4,5 (tetra/octa/icosa; the dodecahedron is the icosahedron's DUAL — SAME group, SAME {2,3,5}, NOT +7), Euclidean at n=6, and hyperbolic for n≥7. F=4n/(6−n) is finite (4,8,20) then ∞ then negative — the Platonic/spherical world is CLOSED at {2,3,5} (icosahedral is the maximal finite 3-D symmetry). 7 first appears as PSL(2,7)=2³·3·7 on the genus-3 Klein quartic (Hurwitz-maximal), an infinite exponentially-growing hyperbolic object. So nesting cannot climb 5→7; a 7-fold substrate would have to be HYPERBOLIC (a real option — hyperbolic band theory, Kollár–Fischer–Houck circuit-QED 2019), a DIFFERENT geometry, not an extension of the icosahedral cluster. CALIBRATION (verifier): the excluder is NOT isotropy — hyperbolic H³ is EQUALLY isotropic (SO(3,1), dim 6); the real excluder is the assumption that physical space is FLAT 3-D (taken as given, not derived), plus the framework's closure/'divide the cycle' tenet which needs a finite closable cycle. 'No finite closure' holds only IN FLAT 3-space (the compact Klein quartic itself is closed)."
canon: ["brainstorm from E360/D360 phase-array docs (peek, not ingested)", "calculations/icosahedral-235-selection ({2,3,5} maximality)", "calculations/crystallographic-restriction-quasicrystal (ℓ=6, 5-fold)", "calculations/mackay-nested-shells (thread B)", "adversarial verification wf_3c05513f-5fe / task w0v6wncub"]
register: rigorous (triangle-group curvature + Euler counts + Klein quartic + Gauss–Bonnet, all verified/recomputed); adversarially verified — CKR-canon-relevant
---

# 2,3,5 → 2,3,5,7? No — 7 is a curvature transition

## Question

CKR's brainstorm: {2,3,5} is the icosahedron; is {2,3,5,7} the dodecahedron
(or some other shape)? And does the hyperbolic (2,3,7) regime mean anything
for the substrate?

## Key results

- **The dodecahedron is not it** — it's the icosahedron's *dual*: same group,
  same {2,3,5}. All five Platonic solids together span only {2,3,5}.
- **The (2,3,n) ladder is a curvature ladder:** spherical (n=3,4,5), flat
  (n=6), **hyperbolic (n≥7)**. F=4n/(6−n) is finite (4,8,20), blows up at 6,
  goes negative at 7 — the spherical world is **closed at {2,3,5}**.
- **7 lives on the far side of flat 6**, as **PSL(2,7)=2³·3·7** on the genus-3
  **Klein quartic** (Hurwitz-maximal, 84(g−1)=168) — an infinite,
  exponentially-growing hyperbolic object (Gauss–Bonnet).

## Interpretation

**7 is a curvature phase transition, not a next shell.** You cannot nest your
way from 5 to 7 — the icosahedron is the *last finite* case, and 7 falls off
the sphere into negative curvature. A 7-fold substrate would have to be
**hyperbolic** — a real, studied option (hyperbolic lattices / band theory;
Kollár–Fischer–Houck circuit-QED 2019; any {p,q} tiling, no crystallographic
restriction) — but a **different geometry**, not an extension of the {2,3,5}
icosahedral cluster.

### Calibration (verifier — important)

- **The excluder is NOT isotropy.** Hyperbolic H³ is *equally* isotropic
  (isometry group SO(3,1), dim 6 = flat E³ = spherical S³). Isotropy cannot
  choose flat over hyperbolic. The real excluder is the assumption that
  **physical space is flat 3-D** (the framework takes this as given, not
  derived), and the framework's **closure / "divide the cycle" tenet** (needs a
  finite closable cycle) is its own lever that disfavors hyperbolic.
- **"No finite closure" holds only in flat 3-space** — the *compact* Klein
  quartic is itself a finite, closed, 7-fold surface; it just cannot sit in
  flat 3-space.
- The {3,7} shell-growth recurrence in the script is labeled *illustrative*;
  the rigorous exponential claim rests on Gauss–Bonnet, not the recurrence.

## Canon disposition — candidate input (author ruling; not applied)

The substrate cannot grow by adding primes: {2,3,5} is the flat-3-space ceiling.
A 7-fold (hyperbolic) substrate is a genuine but different fork; choosing
spherical-clustered (quasicrystal) vs hyperbolic is CKR's, and the honest
deciding lever is the flat-3-space commitment + the closure tenet, not isotropy.
Routes through the ingestion protocol; no canon changes applied.

## Reproduce

```
python3 calculations/hyperbolic-237-curvature/hyperbolic_237_curvature.py
```

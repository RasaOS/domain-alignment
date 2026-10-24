---
topic: mirror-breaking-engine
title: "The mirror engine — SSB is REAL (symmetric config is unstable) but it is NOT the hierarchy engine (breaks into O(1), not decades); separates amplitude from orientation"
question: "The mirror idea: amplitudes come from SYMMETRY BREAKING. Every prior engine test looked for a stable resting point and found flat. This asks about STABILITY: on the framework's own misalignment functional (coupled rotors on the divisor harmonics), is the SYMMETRIC configuration a stable minimum (→ flat) or an unstable hilltop (→ SSB rolls to an asymmetric state that sets the amplitudes)? And if it breaks, is the broken state FLAT (O(1)) or HIERARCHICAL (decades, like the masses)?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (the mirror/asymmetric-twin insight + direction), Claude (implementation)]
status: complete
version-context: "v0.26.0. Follows multiplicity-amplitude (symmetric weights → flat) — its compression pointed to the mirror side; this tests the mirror/SSB engine directly. Opens under memory amplitude-orientation-open-problem."
scripts: [mirror_breaking_engine.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "Q1 validation: single-harmonic mirror (repulsive XY, all-to-all) ground state is balanced, |Σ e^{iφ}| = 0 — reproduced exactly (|ρ₁|=0.000 for n=3,4,5)"
  - "energy/gradient/Hessian are analytic (Pauli-free; standard coupled-rotor derivatives), vectorised over harmonics; grad ≈ 1e-10 at the equally-spaced critical point confirms it IS a critical point before its stability is read"
  - "fermion mass hierarchy span (target for 'hierarchy'): 5.53 decades; mixing angles are O(1) (span < 1 decade)"
verdict: "SPLIT — mechanism CONFIRMED, hierarchy REFUTED, points at orientation (and SEPARATES the two problems). On the framework's OWN misalignment functional (coupled rotors, divisor harmonics): (Q2) the ATTRACTIVE/selection side has alignment as its global minimum → FLAT/trivial (confirms every prior engine test). (Q3 — the finding) the MIRROR/frustrated side makes the SYMMETRIC (equally-spaced) configuration UNSTABLE: a strongly negative Hessian eigenvalue at a verified critical point (grad ≈ 1e-10), in 13/15 (M,n) cases, the instability growing with the number of competing divisor harmonics. So SPONTANEOUS SYMMETRY BREAKING is REAL — the system does not sit at the symmetric point, it rolls off to an asymmetric one. First engine test to find the symmetric config is a hilltop, not a valley; CKR's structural intuition (symmetric unstable → breaks) holds on the framework's own object. (Q4 — the honest limit) BUT the broken ground state is only MILDLY asymmetric — gap ratios 0.39–1.18 decades (factors 2.5–15), NOT the 5.53-decade fermion hierarchy. Bounded cos-interactions cannot manufacture exponential scales, so mirror-breaking is NOT the mass-hierarchy engine. (The direction) the asymmetry it DOES produce is O(1) — the SCALE of mixing angles, not masses — so mirror/SSB is a candidate for the ORIENTATION/mixing (Problem 2) sector, not the amplitude/mass (Problem 1) sector. This SEPARATES the two open problems: they are NOT the same engine (the 'same problem' hypothesis is refuted here). No angle-matching performed (look-elsewhere-prone; deferred). One door remains for a hierarchy FROM breaking: a CASCADE of sequential breakings (multiplicative O(1) factors) — untested, speculative. Derives no number; scale-freedom intact."
canon: ["memory amplitude-orientation-open-problem (this is the mirror-side test that memory names as the live direction; result separates its two faces)", "calculations/multiplicity-amplitude (symmetric weights → flat; its compression motivated going to the mirror side)", "calculations/self-consistency-engine (found the symmetric config a STABLE fixed point; here, on the MIRROR sign, it is UNSTABLE — the contrast is the point)", "calculations/theta23... / memory theta23-obstruction-paper (the orientation/O(1) sector the mirror mechanism plausibly touches)", "content/framework/parity-violation.md (the 'one cracked mirror' primitive)", "memory framework-predicts-only-dimensionless; lean-generous-on-interpretive-claims"]
register: "rigorous for the MECHANISM: energy/gradient/Hessian are analytic and vectorised; the instability is exact eigenvalues at critical points verified by grad ≈ 1e-10; Q1 validates the machinery (|ρ₁|=0). The 'O(1) → orientation/mixing' reading is an explicitly-flagged DIRECTION, not a fit — no mixing-angle matching was performed (that regime is look-elsewhere-cheap). The cascade idea is labelled speculative/untested."
---

# The mirror engine

## Question

`multiplicity-amplitude` showed the **symmetric** selection side gives a **flat**
spectrum. The compression pointed to the mirror: CKR's insight that *amplitudes
come from symmetry breaking* (mass IS chiral-mirror-breaking; the neutrino is the
"cracked mirror"). Every prior engine test hunted for a **stable** resting point;
this one asks about **stability**.

On the framework's **own** misalignment functional — coupled rotors on the allowed
(divisor) harmonics, pair energy `E = sign · Σ_{i<j} Σ_{d|M} w_d cos(d(φ_i−φ_j))`
— is the **symmetric** (equally-spaced) configuration a stable minimum or an
**unstable hilltop** (→ SSB)? And if it breaks, is the broken state **flat** or
**hierarchical**?

## Key results

- **Q2 — attractive/selection side: FLAT.** Alignment is the global minimum
  (`E=−90` vs random `−53.8`, M=12, n=6). The symmetric side rests symmetric —
  confirms every prior engine test.
- **Q3 — mirror side: the symmetric config is UNSTABLE (SSB is real).** At the
  equally-spaced configuration (a verified critical point, `‖grad‖ ≈ 1e-10`) the
  Hessian has a strongly **negative** eigenvalue in **13 of 15** (M,n) cases —
  e.g. M=360,n=6 gives min-eig ≈ −1.18×10⁶. The instability **grows with the
  number of competing divisor harmonics** (more frustration → deeper hilltop).
  The system does **not** sit at the symmetric point; it rolls off. *First engine
  test where the symmetric configuration is a hilltop, not a valley.*
- **Q4 — but the broken state is only mildly asymmetric.** The SSB ground state
  has gap ratios of **0.39–1.18 decades** (factors 2.5–15), **not** the **5.53
  decades** of the fermion hierarchy. Bounded cos-interactions cannot make
  exponential scales.

## Interpretation

**The mirror hypothesis is half-confirmed, half-refuted — and the split is the
result.**

- ✅ **Mechanism confirmed.** The mirror/frustrated side genuinely destabilizes
  the symmetric configuration. SSB is present in the framework's own functional;
  CKR's "symmetric is unstable → it breaks" is correct, and it is the one thing
  none of the stable-fixed-point engine tests could see.
- ❌ **Not the hierarchy engine.** The break is O(1) (≤1.2 decades), not the
  exponential mass hierarchy. Mirror-breaking on a bounded interaction can't
  manufacture 5.5 decades.
- ➡️ **It separates the two problems.** The asymmetry SSB produces is **O(1)** —
  the *scale of mixing angles*, not masses. So mirror/SSB is a candidate engine
  for the **orientation/mixing** face (Problem 2), and **not** for the
  **amplitude/mass-hierarchy** face (Problem 1). The earlier "these two might be
  the same problem" hypothesis is **refuted here**: different engines, different
  scales. (No angle-matching done — that regime is look-elsewhere-cheap.)

The one remaining route to a hierarchy *from breaking*: a **cascade** of
sequential symmetry breakings whose O(1) factors **multiply** into decades — a
real mechanism in physics, but untested here and flagged speculative.

## Reproduce

```
python3 calculations/mirror-breaking-engine/mirror_breaking_engine.py
```

Deterministic (seeded), numpy only, no network. Energy/gradient/Hessian analytic
and vectorised; Q1 validates the machinery; the instability is exact Hessian
eigenvalues at critical points confirmed by `‖grad‖ ≈ 1e-10`.

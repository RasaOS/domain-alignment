---
topic: mirror-orientation-null
title: "The orientation null — mirror-SSB gives no clean mixing prediction; the rotor→angle map is ill-defined (needs real flavor operators)"
question: "mirror-breaking-engine's O(1) asymmetry is the mixing-angle scale. Does mirror-SSB in the 2-state (μ-τ) sector pick out an angle near maximal like θ23≈49°, and is that framework-SPECIAL or generic against a null?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — sharpen the orientation test), Claude (implementation)]
status: complete
version-context: "v0.26.0. Follows mirror-breaking-engine (SSB → O(1) = the mixing scale). Problem-2 (orientation) face of memory amplitude-orientation-open-problem. Null-controlled by design (angles are all O(1) → look-elsewhere-cheap)."
scripts: [mirror_orientation_null.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "measured angles (deg, ~NuFIT): θ23≈49 (near maximal 45), θ12≈33.4, θ13≈8.6"
  - "n=2 mirror energy E(Δφ)=Σ_{d|M} cos(dΔφ); Δφ*=argmin over a 4000-pt grid; exact"
  - "null ensemble: 20000 random 24-harmonic subsets of {1..360} (same size/range as divisors of 360)"
verdict: "NO CLEAN SIGNAL — inconclusive-leaning-null, and the test exposed its own flaw. (Q1) the divisor lattice (M=360, n=2) gives Δφ*=157.4° (dev-from-Δφ=π of 22.6°), effective angle θ=Δφ*/2=78.7° — which does NOT match θ23=49° (or θ12/θ13). Other M give scattered values (dev 22–135°). (Q2 null) the divisor Δφ* sits at the 12th percentile of the null (median null dev 96°) — mildly toward the balanced side but NOT in the tail (>10% → generic/bulk); a single random subset lands within 3° of θ23 3.3% of the time (borderline look-elsewhere). (Q3 — the flaw) the map from abstract rotor phase-difference to a physical mixing angle is a FREE CHOICE, and the test's two notions of 'maximal' are inconsistent (Δφ=π balanced ↔ θ=Δφ/2=90°, whereas maximal mixing θ=45° ↔ Δφ=90°). So the observable is ill-defined; this test cannot cleanly confirm OR refute the orientation idea. NET: mirror-SSB gives no clean, framework-special mixing prediction in the abstract rotor model, and a well-posed orientation test REQUIRES the real flavor operators (H_e, H_ν) — where the SYMMETRIC part already gives alignment (θ23-obstruction / referee), leaving only the antisymmetric/CP-odd (commutator/Jarlskog) structure untested. Derives no number; scale-freedom intact."
canon: ["calculations/mirror-breaking-engine (SSB → O(1) asymmetry = the mixing scale this probes)", "memory theta23-obstruction-paper (the real flavor-operator setup; symmetric functionals give alignment; the clean orientation test lives there, not in abstract rotors)", "memory amplitude-orientation-open-problem (Problem-2 face)", "memory lean-generous-on-interpretive-claims (12th %ile is NOT a tail — resisted reading it as a lead)"]
register: "rigorous for the NULL (Δφ* by exact grid argmin; the 20000-sample percentile and the 3.3% look-elsewhere rate are exact + deterministic). The physical MAPPING (rotor phase → mixing angle) is an explicitly-flagged FREE CHOICE that the run exposed as internally inconsistent — hence the verdict is inconclusive-leaning-null, NOT a clean refutation, and the well-posed test is deferred to the flavor-operator setting."
---

# The orientation null

## Question

`mirror-breaking-engine` produces O(1) asymmetry — the *scale* of mixing angles.
Does mirror-SSB in the 2-state (μ–τ) sector pick out an angle **near maximal**
like θ23≈49°, and is that **framework-special** or generic? Null-controlled,
because O(1) angles make a lone "match" cheap.

## Key results

- **Q1 — no match.** Divisor lattice (M=360, n=2): Δφ*=157.4°, effective angle
  θ=Δφ*/2=**78.7°** — does not match θ23=49° (nor θ12/θ13). Other M scatter (22–135°).
- **Q2 — generic against the null.** The divisor Δφ* is at the **12th percentile**
  of 20000 random 24-harmonic subsets (median dev 96°) — mildly balanced-leaning
  but **not** in the tail; 3.3% of random subsets land within 3° of θ23 (a lone
  match is borderline look-elsewhere).
- **Q3 — the observable is ill-defined.** The rotor-phase → mixing-angle map is a
  free choice, and the test's two "maximal" notions are inconsistent (Δφ=π ↔
  θ=90° under θ=Δφ/2, but maximal mixing is θ=45° ↔ Δφ=90°). The test can't
  cleanly confirm or refute.

## Interpretation

**No clean, framework-special mixing prediction from abstract mirror-SSB.** And the
honest lesson is structural: an abstract rotor model has **no canonical
mixing-angle readout** — a well-posed orientation test needs the **real flavor
operators** (H_e, H_ν). There the symmetric functionals already give alignment
(the θ23-obstruction / referee result), so the only untested orientation piece is
the **antisymmetric / CP-odd (commutator, Jarlskog)** structure — narrow, because
CP violation is small and descriptive rather than generative. The 12th percentile
was *not* read as a lead (it isn't a tail); calibration held.

## Reproduce

```
python3 calculations/mirror-orientation-null/mirror_orientation_null.py
```

Deterministic (seeded), numpy only. The Δφ* argmin, the 20000-sample null
percentile, and the look-elsewhere rate are exact; the angle map is a flagged
choice.

---
topic: self-consistency-engine
title: "The recursion/self-consistency 'engine' — fully tested across 5 framework-native feedback loops, and REFUTED for the mass ratios"
question: "CKR's engine idea: the amplitude ratios (masses/couplings) are the self-consistent fixed point of a feedback loop — the substrate 'tuned and closed to itself'. Does ANY framework-native feedback loop PREDICT the charged-lepton mass ratios (both, with <2 free parameters, no tuning), or do they all just fit?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation + multi-agent test)]
status: complete
version-context: "v0.26.0 (run). The climactic 'engine' test, following growth-ratio-search (the ratio is not a closed form → needs a mechanism). Answer: the natural mechanism fails too."
scripts: [self_consistency_engine.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "charged-lepton pole masses (PDG): m_e=0.5109989, m_mu=105.6584, m_tau=1776.86 MeV → ratios r1=0.05946, r2=0.004836"
  - "Koide's relation Q=(Σm)/(Σ√m)² = 0.666661 ≈ 2/3 (holds to ~1e-5; the real, unexplained lepton structure)"
  - "a 1-parameter geometric ladder predicts r2=r1²=0.003536, a 27% miss on the measured r2 (masses are NOT geometric)"
  - "self-consistency closure fixed points: golden 1/φ=0.618, 1/φ²=0.382, silver √2−1=0.414 — none near κ=0.244 or r1=0.059"
  - "5-model prediction-vs-fit sweep verified in wf_7a690f50-1e4 (10 agents, param counts honest, all verdicts sound)"
verdict: "REFUTED (documented negative). Five framework-native feedback loops — gap equation a=g·S(a), replicator/ESS competition, eigenvalue self-consistency a=lead_eig(M(a)), penalty–coherence (the Master Law 𝓕=argmin in amplitude mode), and the self-similar cascade (closure→r) — were each solved for their fixed point and adversarially verified against the bar 'PREDICTS = reproduces BOTH lepton ratios with <2 free parameters and no tuning'. ALL FIVE FAIL: most give a trivial (near-uniform / degenerate / collapsed) fixed point, and the one that reproduces both ratios needs 2 tuned parameters (a fit, no reduction below the outputs). The DECISIVE model-agnostic reasons are gated here: (§1) the real structure is Koide's Q=2/3 — unexplained by everyone, produced by none of the loops; (§2) the lepton masses aren't a geometric ladder, so a 1-param self-consistent ladder mispredicts the 2nd ratio by 27% and needs a 2nd knob; (§3) the 'ugly numbers' self-consistency naturally makes (golden 0.618, silver 0.414, 1/φ² 0.382) match neither ratio nor κ=0.244; (§4) a live minimal eigenvalue loop converges near-uniform (trivial), not to the hierarchy. The mechanism produces the right KIND of object (ugly non-trivial closure numbers) but not the right VALUES, and matching costs one knob per number. SCOPE: refutes the natural framework-native engines for the mass-ratio target (which nobody derives), not the existence of any engine. Derives no number; scale-freedom intact."
canon: ["calculations/growth-ratio-search (the ratio is not a simple closed form → needs a mechanism; this tests the mechanism)", "calculations/phason-elastic-ratio + K2/K1 closure scout (a natural principle also failed to fix that ratio)", "content/framework/operator-system.md (the Master Law Truth=argmin 𝓕 — tested here in 'amplitude mode' as the penalty–coherence loop)", "memory framework-predicts-only-dimensionless (this is the strongest evidence yet for the 'organizing ontology, not value-engine' reading)", "memory lean-generous-on-interpretive-claims (the params<outputs bar is the guard)", "multi-agent test wf_7a690f50-1e4 (5 build + 5 adversarial-verify)"]
register: "rigorous (fixed-point solves + Koide/geometric/closure computations, all gated; the exhaustive 5-model sweep multi-agent-verified with an explicit prediction-vs-fit / parameter-counting bar)"
---

# The recursion/self-consistency 'engine' — fully tested, and refuted

## Question

The session established: **shape (symmetry) fixes *which* modes are allowed; the
amplitude ratios are a residual free number**; and `growth-ratio-search` proved that
residual is **not a simple closed form** — it needs a *mechanism*. CKR's mechanism:
the amplitudes are the **self-consistent fixed point** of a feedback loop (a
recursion / gap equation — the substrate "tuned and closed to itself"). This calc
tests that idea exhaustively.

## The honest bar

A feedback loop **PREDICTS** only if its fixed point reproduces **both** charged-
lepton mass ratios (r1 = m_μ/m_τ = 0.05946 **and** r2 = m_e/m_μ = 0.004836) with
**strictly fewer than 2 free parameters** and **no tuning to the target**.
Reproducing 2 ratios with ≥2 parameters is a **fit**, not a prediction. (This is the
same params-vs-outputs discipline that keeps the whole thing honest.)

## Key results

**All five framework-native feedback loops FAIL** (each solved + adversarially
verified, `wf_7a690f50-1e4`, param counts honest):

| feedback loop | result | why |
|---|---|---|
| gap equation `a=g·S(a)` | **FAILS** | best 1-knob miss ~90–106%; 0 hits within 20% on both |
| replicator / ESS competition | **FAILS** | no hierarchical stable state near the ratios |
| eigenvalue self-consistency | **FAILS** | 2nd ratio collapses to 0 (trivial); ~5 hidden knobs |
| penalty–coherence (Master Law 𝓕) | **FAILS** | native fixed point trivial/degenerate |
| self-similar cascade (closure→r) | **FAILS** | reproduces both only with 2 tuned params = a fit |

The **decisive model-agnostic reasons** (gated in this script):

- **§1 — the real target is Koide's 2/3.** Q = (Σm)/(Σ√m)² = **0.666661 ≈ 2/3**, an
  unexplained high-precision relation in exactly these masses. *That* is what an
  engine would have to output. None of the loops produced it.
- **§2 — the masses aren't a geometric ladder.** A 1-param geometric fixed point
  predicts r2 = r1² = 0.00354, a **27% miss** on the measured 0.00484. So any 1-param
  self-consistent ladder needs a 2nd knob → a fit.
- **§3 — the 'ugly numbers' are the wrong ugly numbers.** Self-consistency closures
  make golden 0.618, silver 0.414, 1/φ² 0.382 — matching **neither** r1 (0.059)
  **nor** κ (0.244).
- **§4 — the live loop collapses.** A minimal eigenvalue self-consistency loop
  converges to a **near-uniform** fixed point (a ≈ [0.29, 0.42, 0.29]), not the
  observed hierarchy — the collapse the full sweep found for every dynamical loop.

## Interpretation

**The engine is not hiding in framework-native feedback loops.** We took the best
idea (recursion/self-consistency), gave it a fair, exhaustive, adversarial test, and
it failed the prediction bar in every form. The mechanism produces the right *kind*
of object (ugly, non-trivial fixed points) but **not the right values**, and hitting
the real numbers costs **one knob per number** — a fit, not a prediction.

This is the **strongest evidence yet** for the session's honest boundary. Three
independent attempts to make the framework *predict a value* — a symmetry principle
(shape only selects), a closed-form growth ratio (`growth-ratio-search`: no signal),
and a self-consistency engine (here: all fail) — have all been tested and failed. The
converging read: **the framework is a selection / organizing ontology (real,
valuable — it says *what is aligned*) that does not predict dimensionless *values*.**
It is the *thermodynamics* of the substrate, not the *statistical mechanics* — a true
constraint layer, with the value-engine a separate theory it does not contain.

### Scope / over-credit guard

This refutes the **natural framework-native engines for the mass-ratio target** —
which *nobody* derives (Koide is universally unexplained). It does **not** prove no
engine can ever exist. And the honest positive is preserved: self-consistency *is*
the right *type* of mechanism for ugly numbers; it simply doesn't, in any form we
could build, produce *these* numbers with fewer knobs than outputs. Derives no
number; scale-freedom intact.

## Reproduce

```
python3 calculations/self-consistency-engine/self_consistency_engine.py
```

Deterministic (seeded). numpy only, no network. All gates asserted; the decisive
facts (Koide, geometric impossibility, closure values, live eigenvalue collapse) are
computed here; the exhaustive 5-model prediction-vs-fit sweep is verified in
`wf_7a690f50-1e4` (10 agents).

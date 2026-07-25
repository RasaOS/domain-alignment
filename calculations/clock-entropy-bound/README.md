---
topic: clock-entropy-bound
title: "Does counting proper time necessarily cost entropy? (the dτ∝dL entropy half)"
question: "Can the thermodynamics of clocks justify the entropy/loss half of dτ ∝ dL — does realizing a clock that counts proper time necessarily cost entropy?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.0 (run) — NEGATIVE result; the dτ∝dL entropy half stays OPEN in canon (no bump)"
scripts: [clock_entropy_bound.py]
runs: [run-2026-07-24.txt]
requires: [python3, numpy]
ground-truth: ["Monte Carlo (Poisson) reproduces analytic drift/variance/entropy of a continuous-time biased hopper", "TUR bound Q=(r+1)ln r/(r-1) >= 2 for continuous-time Markov jump processes (Barato-Seifert), saturating at r->1"]
verdict: "NEGATIVE. The TUR math is correct (MC-validated to 1.8e-3), but it does NOT close dτ∝dL: (1) the TUR floors entropy per unit of clock PRECISION (v²/D), not per unit of elapsed proper time — entropy per elapsed tick is σ/v = ln r → 0, so counting proper time has NO entropy floor; (2) the framework's own coherent Compton phase clock counts proper time at ZERO entropy (unitary, not Markov — the TUR doesn't apply), a direct counterexample. 'Counting time requires loss' was smuggled in by model choice. The entropy half of dτ∝dL remains OPEN. Caught by adversarial verification (4 skeptic agents, wf_797817ab-08d)."
canon: ["content/EQUATIONS.md §VI (the dτ∝dL register split — this TESTS and RULES OUT the thermodynamics-of-clocks candidate; the entropy half stays owed)", "calculations/proper-time-as-action (the reversible/rigorous half)"]
register: rigorous (the TUR math) / negative result (the interpretive candidate is ruled out)
---

# Does counting proper time necessarily cost entropy? (the dτ∝dL entropy half)

## Question

[proper-time-as-action](../proper-time-as-action/README.md) showed the
rigorous half of dτ ∝ dL: proper time = free-particle action / phase,
which is **reversible**. The open half is the identification of that
increment with the framework's **L (loss/entropy)** operator — an arrow
the phase clock does not have. This topic tests one candidate
justification: *does the thermodynamics of clocks show that realizing a
clock which counts proper time necessarily costs entropy?*

## Method

The minimal dissipative clock: a continuous-time biased Poisson hopper
(k+ = r, k− = 1); the clock reads net hops as elapsed ticks. Standard
steady-state rates — entropy σ = (r−1)ln r, drift v = r−1, variance
D = r+1, precision v²/D — and the thermodynamic uncertainty relation
(TUR) ratio Q = Σ·Var/⟨X⟩² = (r+1)ln r/(r−1). Monte Carlo (exact Poisson
sampling) validates the analytics.

## Ground truth & validation

- **MC vs analytic** (r = 3): drift/variance/entropy/Q match to ≤1.8e-3.
  PASS.
- **TUR bound** Q ≥ 2 over r ∈ (1, 50], saturating at 2 as r → 1
  (Barato–Seifert theorem for continuous-time Markov jump processes).
  PASS. *(Universal only within this model class — the discrete-time
  walk gives Q = 1.78 < 2; coherent clocks have no such floor.)*

## Key results

| r | drift v | entropy/time σ | **entropy/tick σ/v = ln r** | precision v²/D | Q |
|---|---|---|---|---|---|
| 1.5 | 0.50 | 0.203 | **0.406** | 0.100 | 2.03 |
| 3 | 2.0 | 2.197 | **1.099** | 1.000 | 2.20 |
| 10 | 9.0 | 20.72 | **2.303** | 7.36 | 2.81 |
| 50 | 49 | 191.7 | **3.912** | 47.1 | 4.07 |

**The load-bearing number is σ/v = ln r → 0 as r → 1:** entropy per unit
of *elapsed proper time* has no lower bound. The TUR's ≥2k_B floor is per
unit of *precision* (v²/D) — resolution of time, not amount of time.

## Interpretation

**Negative result: the candidate fails.** The TUR is correct math but it
does not justify dτ ∝ dL, for two independent reasons surfaced by an
adversarial verification pass (4 skeptic agents; math confirmed clean,
interpretation refuted):

1. **Precision ≠ proper time.** The TUR floors entropy per unit of clock
   *precision* (an SNR²), not per elapsed proper-time tick. Per-tick cost
   σ/v = ln r → 0 in the reversible limit — where the framework's proper
   time actually lives — so the "bound on dτ∝dL" is vacuous (dL ≥ 0·dτ)
   exactly where a nonzero proportionality would be needed.
2. **A counterexample from the framework's own physics.** The Compton
   phase clock e^{−imc²τ/ℏ} ([proper-time-as-action](../proper-time-as-action/README.md))
   is a coherent **unitary** oscillator — its phase *is* its reading,
   zero entropy, not a Markov process, so the TUR does not apply. A real
   clock counting proper time at zero dissipation. "Realizing a clock
   requires loss" is false; it was smuggled in by *choosing* a
   dissipative model (and discarding the discrete walk that violated the
   bound).

**What survives** (narrow, true, does no work for dτ∝dL): a classical
dissipative Markov clock's *precision* costs ≥2k_B per unit SNR². Also
noted: "dissipated entropy" presupposes a bath at temperature T that a
fundamental substrate does not obviously have.

**So dτ ∝ dL's entropy half remains OPEN.** This topic rules out the
thermodynamics-of-clocks path and sharpens *why* it fails.

## Canon disposition

No `content/` change. Because the closure was **held pending this
verification**, canon was never polluted — `EQUATIONS.md` §VI already
records the entropy half as *owed*, which remains correct. This record is
the evidence that the thermodynamics-of-clocks *candidate* named there is
ruled out; an optional one-line pointer could be added to §VI, but no
retraction is needed (nothing was claimed).

## Reproduce

```
python3 calculations/clock-entropy-bound/clock_entropy_bound.py
```

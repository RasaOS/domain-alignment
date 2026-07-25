---
topic: relativistic-rocket
title: "Under constant thrust, is the approach to c exponential in the traveler's own time?"
question: "The conversation claimed 'the closer you get to c, the more there's an exponential growth of change.' Is that exact, and in what variable?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — no canon bump"
scripts: [relativistic_rocket.py]
runs: [run-2026-07-24.txt]
requires: [python3]
ground-truth: ["Newtonian limit x→(1/2)a τ^2, β→a τ/c at small τ", "4-velocity norm γ^2-(γβ)^2=1"]
verdict: "Yes, and exactly: rapidity φ=aτ/c grows LINEARLY in the traveler's proper time, but γ, energy, time-dilation, and distance grow EXPONENTIALLY (γ→½e^φ), while the gap to c closes as 2e^{-2φ}. At 1 g the e-folding time is 0.969 yr. Standard SR (relativistic rocket); confirms the intuition, confirms nothing Alignment-specific."
canon: ["conversational thread 2026-07-24 (exponential-approach turn)"]
register: rigorous (numerical validation)
---

# Under constant thrust, is the approach to c exponential in the traveler's own time?

## Question

The thread claimed that approaching c brings "exponential growth of
change." True? And in which variable — velocity, or something else?

## Method

Standard relativistic rocket at constant proper acceleration a: rapidity
φ = aτ/c, β = tanh φ, γ = cosh φ, coord time t = (c/a)sinh φ, distance
x = (c²/a)·2sinh²(φ/2) (the numerically stable form of cosh φ − 1).
Tabulated against the traveler's proper time τ at a = 1 g; γ compared to
its asymptote ½e^φ.

## Ground truth & validation

- **Newtonian limit:** at τ = 1 ms, x = 4.9033e-6 m vs ½aτ² = 4.9033e-6
  m (rel 5e-16); β matches aτ/c exactly. PASS.
- **4-velocity norm:** γ² − (γβ)² − 1 max deviation 1.4e-14 over
  τ = 0.5…6 yr. PASS.

## Key results (constant 1 g, vs the traveler's own τ)

e-folding time of rapidity c/a = **0.969 yr**.

| τ [yr] | φ | γ | 1 − v/c | x [ly] | t_home [yr] |
|---|---|---|---|---|---|
| 1 | 1.03 | 1.58 | 2.3e-1 | 0.56 | 1.19 |
| 3 | 3.10 | 11.1 | 4.1e-3 | 9.8 | 10.7 |
| 6 | 6.19 | 245 | 8.3e-6 | 236 | 237 |
| 12 | 12.39 | 1.20e5 | 3.5e-11 | 1.16e5 | 1.16e5 |

γ vs ½e^φ: ratio → 1.000 by τ = 6 yr. Energy to hold 1 g reaches
2.2e19 J per kg by τ = 6 yr (γ = 245).

## Interpretation

The intuition is exactly right, with the precise statement: **rapidity
grows linearly with effort; its consequences (γ, energy, dilation,
distance) grow exponentially in the traveler's proper time**, and the
gap to c closes exponentially. The "exponential" lives in the coupling
to the outside world and the energy cost — not in the traveler's local
state, which feels a steady 1 g throughout.

**What this does NOT show.** Pure special relativity; nothing
Alignment-specific. It vindicates the conversational claim and quantifies
"the substrate resists final alignment with an exponentially rising
cost" — but that reading is interpretation laid over standard SR.
Consistency-ledger entry.

## Canon disposition

No `content/` change. Quantifies the exponential-cost reading of the
c-limit discussed in-session; pairs conceptually with the L-operator
"no free lunch on loss" note (see proper-time-as-action).

## Reproduce

```
python3 calculations/relativistic-rocket/relativistic_rocket.py
```

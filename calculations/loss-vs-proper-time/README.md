---
topic: loss-vs-proper-time
title: "The contextual (weak) reading of dτ∝dL: loss ∝ cycles in a dissipative resonator"
question: "With L = context-dependent energy loss, does energy loss accumulate ∝ proper time in a dissipative context — and does the lossless limit evade it?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.0 (run) → feeds the v0.21.0 dτ∝dL scoping ingestion"
scripts: [loss_vs_proper_time.py]
runs: [run-2026-07-24.txt]
requires: [python3, numpy]
ground-truth: ["steady-state amplitude A=F0/(2γω0) at resonance", "energy balance <P_drive>=<P_diss>", "Q-factor energy-loss-per-cycle = 2π<E>/Q"]
verdict: "POSITIVE but deliberately WEAK. In a driven dissipative resonator, cumulative energy loss is LINEAR in the internal cycle count (dL/dN = 2π E/Q, matched to 2e-5; L(N) linear R²=0.99999), so loss ∝ proper time (τ = N/f) with a CONTEXT-dependent slope. The lossless limit (Q→∞) ages 127 cycles at ZERO loss, and undriven transients saturate — so this does NOT resurrect the fundamental dτ∝dL. Q-factor bookkeeping: true, but does not derive time from loss. Adversarially reviewed (verdict: holds; framing fixes applied)."
canon: ["content/EQUATIONS.md §VI (dτ∝dL scoping — this is the contextual/positive half)", "calculations/clock-entropy-bound (the fundamental/negative half)", "calculations/proper-time-as-action (proper time = cycle count, the analogy link)"]
register: rigorous (Q-factor numerics) / weak-positive (the contextual claim)
---

# The contextual (weak) reading of dτ∝dL

## Question

The author clarified **L (Loss) = context-dependent energy loss**
(dissipation), not thermodynamic entropy. The fundamental claim
dτ∝dL was ruled out ([clock-entropy-bound](../clock-entropy-bound/README.md)).
This tests the surviving *contextual* claim: in a dissipative context,
does energy loss accumulate ∝ proper time — and does the lossless limit
evade it?

## Method

A driven damped harmonic oscillator (unit mass), x″ + 2γx′ + ω₀²x =
F₀cos(ω_d t), integrated by RK4 at resonance (Q = ω₀/2γ = 10). Track
cumulative dissipated energy L(t) = ∫2γv²dt against the internal cycle
count N = ω₀t/2π. N is a *mechanical* clock — an **analogy** to the
Compton clock (τ = N/f), not an identity (ω₀ is mechanical, not mc²/ℏ).

## Ground truth & validation

| check | measured | analytic | rel |
|---|---|---|---|
| steady-state amplitude | 10.0000 | F₀/(2γω₀) = 10 | 8e-11 |
| energy balance ⟨P_drive⟩=⟨P_diss⟩ | 4.9894 = 4.9894 | — | 7e-11 |
| loss per cycle | 31.4152 | 2π⟨E⟩/Q = 31.4159 | 2e-5 |
| L(N) linearity | — | — | R² = 0.99999 |

PASS. (The 0.2% offset of ⟨P_diss⟩ from 5.000 is a non-integer-cycle
windowing artifact, self-consistent — it cancels in the amplitude.)

## Key results

- **Loss is linear in cycle count:** dL/dN = 2π E/Q per cycle (the
  Q-factor relation), so dL = (2πE/Q)·f·dτ ∝ dτ — with a slope set by the
  **context** (Q, drive), not universal.
- **Lossless boundary:** at γ = 0 the oscillator completes 127 cycles
  with cumulative loss **identically 0** — it ages with zero loss. This is
  the free-electron counterexample in oscillator form; the *fundamental*
  dτ∝dL fails here.
- **Undriven transient:** loss **saturates** at E₀ (energy runs out) — not
  linear. The proportionality is the driven steady state only.

## Interpretation

With L = energy loss, **dτ∝dL holds only contextually**: a driven
dissipative resonator loses 2πE/Q per internal cycle, so cumulative loss
tracks cycle count (∝ proper time) with a context-dependent slope. This
is Q-factor bookkeeping — **true but weak**. It honors the "every real
cycle bleeds a little" intuition without deriving time from loss.

**What it does NOT do (honest, and the skeptic pressed on this):** it does
not resurrect the fundamental claim (the lossless limit ages at zero
loss; proper time itself stays reversible, dτ∝dS_action); and "proper
time" vs elapsed lab time does no work here — they coincide
non-relativistically. The content is simply "dissipation accrues per
cycle," linked to proper time only via the Compton-clock *analogy*
(proper time ∝ cycle count).

## Canon disposition

Feeds the **v0.21.0** dτ∝dL scoping in `EQUATIONS.md` §VI: fundamental =
dτ∝dS_action (exact); contextual = dτ∝dL with L = energy loss (this
topic, weak/true); thermodynamic-entropy reading ruled out
([clock-entropy-bound](../clock-entropy-bound/README.md)).

## Reproduce

```
python3 calculations/loss-vs-proper-time/loss_vs_proper_time.py
```

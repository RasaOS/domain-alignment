---
topic: proper-time-as-action
title: "Is proper time the accumulated action / internal phase? (dτ ∝ dL)"
question: "The conversation proposed dτ ∝ dL — each tick of proper time is one increment of the Loss operator. How much of that is rigorous?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — anchors the proposed dτ ∝ dL relation; no canon bump"
scripts: [proper_time_as_action.py]
runs: [run-2026-07-24.txt]
requires: [python3]
ground-truth: ["free action S=-mc^2 tau recovers Newtonian ∫(1/2)mv^2 dt as c→∞ (error ∝ β^2)", "de Broglie wavelength of a 100 eV electron ≈ 1.226e-10 m"]
verdict: "Rigorous: proper time IS the free-particle action over -mc^2, and the internal quantum phase advances at ω_C per unit proper time (N = f_C·τ cycles) — so dτ ∝ dS_action and dτ ∝ d(internal phase) are EXACT, and the photon limit gives S=0. NOT shown: dτ ∝ d(entropy/loss) — action is time-reversible, entropy has an arrow; identifying L with thermodynamic loss is the framework's separate, unproven claim."
canon: ["content/framework/operator-system.md (the L operator, Reality Functional)", "content/framework/alignment-laws.md Law 8 (Alignment–Entropy)", "calculations/compton-clock (ω_C, f_C)"]
register: mixed (proper-time/action/phase rigorous; L=loss identification interpretive)
---

# Is proper time the accumulated action / internal phase? (dτ ∝ dL)

## Question

The thread proposed **dτ ∝ dL**: "aging = counting ticks = accumulating
loss." Separating the rigorous core from the interpretive overlay is the
whole point — the framework already carries an **L (Loss)** operator and
a second-law (Law 8). Which part of dτ ∝ dL is exact, and which is a new
claim needing its own justification?

## Method

Closed-form + a small numeric limit check. (1) Free relativistic action
S = −mc²∫dτ = −mc²τ evaluated on a constant-velocity worldline, expanded
toward the Newtonian action as β→0. (2) The quantum phase e^{iS/ℏ} =
e^{−imc²τ/ℏ}: internal cycles N = mc²τ/h = f_C·τ. (3) The de Broglie
wave of the moving clock, λ_dB = h/p, phase velocity c²/v.

## Ground truth & validation

- **Newtonian limit:** the dynamical part of S converges to ∫½mv²dt with
  relative error falling as β² (2.4e-2 → 2.3e-6 across β = 0.3 → 0.003).
  PASS.
- **de Broglie:** 100 eV electron λ_dB = 1.2264e-10 m vs known 1.226e-10
  m (rel 3.5e-4). PASS.

## Key results

| proper time τ | \|S\| = mc²τ [J·s] | internal cycles N = f_C·τ |
|---|---|---|
| 1 ns | 8.19e-23 | 1.24e11 |
| 1 s | 8.19e-14 | **1.236e20** |
| 1 yr | 2.58e-6 | 3.90e27 |

Photon limit: null worldline → dτ = 0 → S = 0 → N = 0. The de Broglie
table confirms phase velocity c²/v > c and group velocity = v.

## Interpretation

**The rigorous core:** proper time is literally the free-particle action
divided by mc², and the internal quantum phase advances at ω_C = mc²/ℏ
per unit proper time. So **dτ ∝ dS_action** and **dτ ∝ d(internal
phase)** are exact, and "aging = counting internal (Compton) cycles" is
a true statement of standard relativistic QM. Light's zero proper time =
zero action = zero phase falls straight out.

**What this does NOT show (the honest caveat, and it is the crux of dτ ∝
dL).** Action is **time-reversible** — the laws don't care which way τ
runs. **Entropy/loss has an arrow.** So identifying the framework's **L
(loss) operator** with dτ gives the *reversible* action, not
*irreversible* thermodynamic loss. dτ ∝ dS_action is proven here; dτ ∝
d(entropy) is a *separate* claim the framework must justify elsewhere
(e.g. via the thermodynamics-of-clocks result that a real clock must
dissipate to tick). This calc pins down exactly which half is free.

## Canon disposition

No `content/` change this run. If the framework adopts dτ ∝ dL, this
record is its anchor and its boundary: adopt the **action/phase** reading
as rigorous; flag the **entropy/loss** reading as interpretive and
pending a separate justification. Candidate EQUATIONS.md row (rigorous):
S = −mc²τ, internal phase = ω_C τ.

## Reproduce

```
python3 calculations/proper-time-as-action/proper_time_as_action.py
```

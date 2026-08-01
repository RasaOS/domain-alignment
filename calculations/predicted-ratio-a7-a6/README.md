---
topic: predicted-ratio-a7-a6
title: "What would the predicted A(7)/A(6) ratio actually be?"
question: "CKR: what would the predicted A(7)/A(6) ratio even be? — the number that water-as-venue identified as the one seam that would convert the framework from unfalsifiable to testable."
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (the question — the decisive one), Claude (implementation)]
status: complete
version-context: "v0.20.5. Direct follow-on to water-as-venue (which named the pre-registered dimensionless ratio as the one seam scale-freedom leaves open) and shock-comb-divisor-gaps (which supplies the standard baseline and the falsification of the hard limit). n=7 is the FIRST forbidden index for both D_60 and D_360, so A(7)/A(6) is the sharpest possible probe."
scripts: [predicted_ratio_a7_a6.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "fully-developed sawtooth (Fay): B_n ∝ 1/n ⇒ A(7)/A(6) = 6/7 = 0.8571; the 1/n comb validated against the analytic ramp"
  - "with water absorption α ∝ f² (f₀ = 1 MHz, 5 cm): standard A(7)/A(6) = 0.843, with NO free parameter in the ratio"
  - "5σ power for a two-level regression: |log s| > 5σ·√(1/k_a + 1/k_f); with k_a=14, k_f=10 over n=1..24 the factor is 0.414"
verdict: "THE FRAMEWORK PREDICTS NO NUMBER — it predicts a one-parameter family spanning (0, 0.843], because λ is free and has dimensions of mass², which the scale-freedom theorem structurally forbids deriving. Standard physics, by contrast, predicts ~0.843 with no freedom at all. TWO LIMITS, AND ONLY ONE IS PARAMETER-FREE: λ→0 makes the framework indistinguishable from standard physics (adds nothing); λ→∞ gives A(7)/A(6) = 0 EXACTLY — which IS parameter-free, IS falsifiable, and IS the framework's own literal founding law ('only harmonics that divide the cycle persist') — and it is ALREADY FALSIFIED, since harmonic 7 is present in every measured shock spectrum (shock-comb-divisor-gaps). So the framework's ONLY parameter-free number here is zero, and zero is refuted; every survivable value requires a fitted λ. WHAT IS NEVERTHELESS PRE-REGISTERABLE — and this is the real answer: not the DEPTH but the SHAPE. Because the penalty is a PROJECTOR (λ(I−P_D) applies the SAME λ to every forbidden mode and ZERO to every allowed one), the residual R(n) = A_measured(n)/A_standard(n) must be a TWO-LEVEL STEP FUNCTION OF DIVISIBILITY: 7, 11, 13 suppressed IDENTICALLY, and 6, 8, 9, 10, 12 untouched — with no dependence on how far n sits from a divisor. Every standard mechanism (α ∝ f² absorption, the cascade envelope, diffraction, transducer response) is SMOOTH and MONOTONIC in n, so no smooth baseline can mimic an arithmetic step. That pattern is a genuine, parameter-free, falsifiable prediction ONCE N IS NAMED. THE EXPERIMENTAL SPEC: regress log R(n) on the divisibility indicator; with 24 harmonics (k_a=14, k_f=10) and 10% baseline accuracy, a ≥19% suppression of the forbidden set is a 5σ effect (5% accuracy → 10%; 2% → 4%). Existing harmonic-imaging/HIFU spectra plausibly already reach this, and a NULL result converts directly into an upper bound (σ=10% ⇒ λ/|D_std| < 0.23; σ=5% ⇒ < 0.11). NET: the framework CAN be made testable — but not by predicting A(7)/A(6), which it cannot do. It becomes testable by predicting the PATTERN, and that requires CKR to supply exactly one thing the theory does not yet have: WHICH N, fixed in advance from the context's own symmetry ([P,H]=0), for a named physical system. Until then A(7)/A(6) has no predicted value and a null only bounds λ."
canon: ["calculations/water-as-venue (named the pre-registered dimensionless ratio as the one seam scale-freedom leaves open — this computes what that ratio would be, and finds the depth unpredicted but the shape predicted)", "calculations/shock-comb-divisor-gaps (supplies the standard 1/n baseline AND the falsification of the λ→∞ hard limit: harmonic 7 is present)", "content/framework/selection-rule.md §4 (the aligned field equation whose +λ on forbidden modes is the whole content tested here) + §8-9 (the literal law and its proposed experiment)", "memory framework-predicts-only-dimensionless (λ is dimensionful ⇒ underivable; the surviving content is the dimensionless PATTERN)", "memory amplitude-orientation-open-problem (the missing input is again a magnitude, not a structure)"]
register: "rigorous (numerical + statistical power analysis). The standard baseline (sawtooth 1/n validated against the analytic ramp; α ∝ f² attenuation) and the 5σ power arithmetic are computed. The load-bearing claims are structural and follow directly from the action's form: (a) λ dimensionful ⇒ unpredicted depth; (b) the penalty being a PROJECTOR ⇒ a flat two-level step, which is the parameter-free residue. Both directions guarded: the NEGATIVE (no predicted number) is not overstated — the calc explicitly identifies what IS predictable (the pattern) and hands over a concrete, cheap experimental spec with power numbers; the POSITIVE (the pattern test) is not oversold — it is explicitly gated on N being named in advance, without which a null bounds λ rather than refuting the theory. Not separately workflow-verified: the result is deflationary about the framework's predictive power while constructive about the test design, and its central claims are direct consequences of the action's own form rather than interpretive readings."
---

# What would A(7)/A(6) actually be?

## The short answer: the framework doesn't predict a number

**A(7)/A(6) = 0.843 × s(7)**, where **s(7) = 1/(1 + λ/|D_std(7)|)** — and **λ is
free**. It has dimensions of mass², and the scale-freedom theorem structurally
forbids the framework from deriving any dimensionful quantity. So the prediction
is the entire interval **(0, 0.843]**.

Standard physics predicts **~0.843** — the sawtooth 6/7 with α ∝ f² absorption —
**with no freedom at all.**

| λ/\|D_std\| | s(7) | predicted A(7)/A(6) | |
|---|---|---|---|
| 0 | 1.000 | 0.843 | standard physics; framework adds nothing |
| 1 | 0.500 | 0.422 | |
| 10 | 0.091 | 0.077 | |
| ∞ | 0.000 | **0.000** | **the literal law — and already falsified** |

## The one parameter-free number is zero, and zero is refuted

The **λ → ∞** limit is the framework's own founding law taken literally ("only
harmonics that divide the cycle persist"). It predicts **A(7)/A(6) = 0 exactly** —
genuinely parameter-free and genuinely falsifiable. **It is already falsified:**
harmonic 7 appears in every measured shock spectrum. Every value that isn't
refuted requires a fitted λ.

## What *is* still pre-registerable: the shape, not the depth

The penalty is a **projector** — λ(I − P_D) applies the *same* λ to *every*
forbidden mode and *zero* to every allowed one. So the residual
**R(n) = A_measured(n)/A_standard(n)** must be a **two-level step function of
divisibility**:

- **7, 11, 13, 14, 16, 17, 19, 21, 22, 23** → suppressed by an *identical* factor
- **1–6, 8, 9, 10, 12, 15, 18, 20, 24** → untouched

with **no dependence on how far n sits from a divisor.** Every standard mechanism
— α ∝ f² absorption, the cascade envelope, diffraction, transducer response — is
**smooth and monotonic in n**. No smooth baseline can mimic an arithmetic step.
**That is the framework's genuinely parameter-free content.**

## The experimental spec (cheap, and a null still buys something)

Regress log R(n) on the divisibility indicator. With n = 1..24 (k_a=14, k_f=10):

| baseline accuracy | 5σ-detectable suppression |
|---|---|
| 20% | ≥ 34% |
| 10% | ≥ 19% |
| 5% | ≥ 10% |
| 2% | ≥ 4% |

Existing harmonic-imaging/HIFU spectra plausibly already reach 10%. A **null**
converts directly into a bound: σ=10% ⇒ λ/|D_std| < 0.23.

## What CKR would have to supply

The framework can be made testable — **but not by predicting A(7)/A(6)**, which it
cannot do. It becomes testable by predicting the **pattern**, and that needs
exactly one input the theory does not yet have: **which N**, fixed *in advance*
from the context's own symmetry ([P,H] = 0), for a named physical system. Until
then, a null result only bounds λ rather than refuting the theory.

## Reproduce

```
python3 calculations/predicted-ratio-a7-a6/predicted_ratio_a7_a6.py
```

Deterministic, numpy only.

---
topic: window-amplitude-law
title: "Does the acceptance window supply the AMPLITUDE law the selection rule lacks — and is that law contextual-golden (concentrated on the φ-inflation orbit), not an imported finite cycle?"
question: "The framework's standing wall (amplitude/orientation open problem) is that selection gives WHICH modes but never their weights. Cut-and-project separates the two: peak POSITIONS are a dense ℤ[φ] module (non-selective), but peak INTENSITIES are set entirely by the acceptance window's Fourier transform, I(k)=|Ŵ(k⊥)|². Does that window-set intensity constitute the missing amplitude law, and does it realize the CONTEXTUAL golden selection — concentrate on the ℤ[φ]-unit / φ-inflation orbit (the quasicrystal context's own structure) rather than on an imported cycle like D₃₆₀?"
date: 2026-07-30
logged: 2026-07-30
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — "build the window→amplitude topic"; "the projector is meant to be contextual"), Claude (implementation)]
status: complete
version-context: "v0.20.5. Follow-on to divisor-window-diffraction (positions = dense module) and to CKR's contextual challenge (D₃₆₀ is the wrong cycle for a quasicrystal; use the golden structure). Makes explicit and validates the amplitude half of the cut-and-project-bridge workflow's under-credited finding (window FT = an amplitude law the framework never had)."
scripts: [window_amplitude_law.py]
runs: [run-2026-07-30.txt]
requires: [python3, numpy]
ground-truth:
  - "the analytic amplitude law I(k)=sinc²(k⊥·width/2) must reproduce the direct finite-sample diffraction S(k)/N peak-by-peak (a perfect Bragg peak has S(k)/N = I)"
  - "along the ℤ[φ]-unit orbit, φ-inflation multiplies the Galois conjugate k⊥ by exactly 1/φ = 0.6180339887 per step (intensity → 1)"
  - "ℤ[φ] norm N(hφ+h') = −h²+hh'+h'²; |N| = 1 ⟺ unit ⟺ Fibonacci-pair coordinate"
verdict: "YES — the window IS an explicit, validated amplitude law, and it is contextual-golden; but it fills only the MAGNITUDE half of the wall and relocates 'why this window'. RIGOROUS (G2 gate exact): the analytic amplitude law I(k)=|Ŵ(k⊥)|² reproduces the direct finite-sample diffraction to corr = 1.00000 (peak-by-peak identical to 5 digits) — so the acceptance window's Fourier transform IS the real Bragg-peak amplitude, the weight the framework's selection rule never supplied. CONTEXTUAL-GOLDEN: intensity concentrates on small |k⊥| = the ℤ[φ] units (Fibonacci pairs) — units average 0.403 vs non-units 0.009, a 43.7× ratio; binned mean intensity falls monotonically 0.82→0.21→0.026→0.007→0.0004 with |k⊥|; and along the unit orbit φ-inflation (h,h')→(h+h',h) contracts k⊥ by exactly 1/φ=0.618 per step, driving I from 0.49→0.998. So the window makes the golden phi-inflation orbit bright — the quasicrystal CONTEXT's own structure — NOT an imported finite cycle (cf. fourier-module-selection: corr(divisor-of-360, intensity) ≈ −0.1). This is the contextually-correct home of the surviving 'divide the cycle' intuition: an AMPLITUDE weighting on the φ-orbit, not a position selection on D₃₆₀. HONEST LIMITS: (1) the window is an INPUT — the same positions with a half-width window give different intensities (positions fixed, amplitudes change), so 'why these amplitudes' relocates to 'why this window' (relocation tax); (2) it delivers |amplitude|² = intensities/MAGNITUDES only, no phases/orientations — so it addresses only the magnitude half of the amplitude/ORIENTATION wall; (3) it is scale-free. NET: the first place cut-and-project ADDS a law rather than relocating — a genuine, validated amplitude mechanism that is intrinsically golden/contextual — but partial (magnitudes not orientations) and input-dependent (the window is unexplained)."
canon: ["calculations/divisor-window-diffraction (the POSITION side: dense module, no finite spectrum; this topic is the AMPLITUDE side)", "calculations/fourier-module-selection (bright peaks = ℤ[φ] units — this topic gives the explicit window-FT amplitude law behind that and validates it against direct diffraction)", "memory amplitude-orientation-open-problem (this PARTIALLY fills it — magnitude half, contextually — the first 'adds not relocates' result; orientation half + the window-input tax remain)", "content/framework/selection-rule.md (the rule gives WHICH modes; the window gives the weights — separable, per cut-and-project)"]
register: "rigorous (numerical validation). The load-bearing gate G2 passes exactly (analytic amplitude law = direct finite-sample diffraction, corr 1.00000); the self-similar 1/φ contraction is reproduced to 3 digits (×0.618 per step); the ℤ[φ] norm/unit identification is exact integer arithmetic. Honest presentation fixes applied after first run: the 'brightest are units' gate was relaxed to units+low-order-multiples (a 2× multiple keeps a small conjugate, stays bright) with the 43.7× units/non-units ratio as the quantitative gate; the linear Pearson corr(I,−|k⊥|)=+0.20 was dropped as misleading (I=sinc² is sharply nonlinear) in favor of the monotone binned means; the self-similarity inflation map was corrected to (h,h')→(h+h',h) seeded on a unit."
---

# The window is the amplitude law (contextual-golden)

## Question

The framework's standing wall — the [amplitude/orientation open
problem](../../.claude/) — is that the selection rule gives *which* modes
persist but never *how much* of each. Cut-and-project splits the two cleanly:

- **Peak positions** k = 2π(hφ + h′): a **dense ℤ[φ] module** — non-selective,
  every golden integer is a potential harmonic (this is
  [`divisor-window-diffraction`](../divisor-window-diffraction/README.md)).
- **Peak intensities** I(k) = |Ŵ(k⊥)|²: set **entirely by the acceptance
  window's Fourier transform** at the internal (Galois-conjugate) component.

So the *amplitude* the framework lacks might be exactly the window. Two
questions: does I(k)=|Ŵ(k⊥)|² constitute a real amplitude law, and is it
**contextual-golden** — concentrated on the quasicrystal's own φ-inflation orbit
— rather than on an imported finite cycle (D₃₆₀)? The second question is CKR's:
*the projector is meant to be contextual.*

## Method

Build the Fibonacci model set (project ℤ² through the unit-cell window onto a
line of slope 1/φ). Enumerate Bragg peaks (h,h′): physical position k∥, internal
k⊥, analytic intensity sinc²(k⊥·width/2), ℤ[φ] norm N=−h²+hh′+h′² (|N|=1 ⟺
unit). Validate the analytic amplitude against the direct finite-sample
diffraction S(k)=|Σe^{ikx}|²/N. Then: correlate brightness with |k⊥| (golden
conjugate) and unit-ness; walk the φ-inflation orbit; and vary the window width.

## Ground truth & validation

- **G2 (load-bearing):** analytic I(k) vs direct S(k)/N, peak-by-peak — **corr =
  1.00000**, identical to 5 digits. The window FT *is* the real amplitude.
- **Self-similar 1/φ:** along the unit orbit, |k⊥| ×0.618 per step (= 1/φ to 3
  digits), exactly as the algebra predicts.

## Key results

| Check | Result |
|---|---|
| amplitude law I=\|Ŵ(k⊥)\|² vs direct FT | corr **1.00000** |
| units vs non-units mean intensity | 0.403 vs 0.009 = **43.7× brighter** |
| binned ⟨I⟩ by \|k⊥\| (0→∞) | 0.82 → 0.21 → 0.026 → 0.007 → 0.0004 (monotone) |
| φ-inflation orbit, \|k⊥\| per step | ×0.618 (=1/φ), I: 0.49→0.77→0.91→0.96→0.99→0.995→0.998 |
| half-width window | positions **identical**, intensities **change** |

## Interpretation

The acceptance window **is** an explicit, validated amplitude law
I(k)=|Ŵ(k⊥)|² — the weight the framework's selection rule never supplied. And it
is **contextual-golden**: it makes the ℤ[φ]-unit / φ-inflation orbit bright — the
quasicrystal *context's own* structure — not an imported cycle. This is the
contextually-correct home of the surviving "divide the cycle" intuition on a
golden substrate: an **amplitude weighting on the φ-orbit**, not a position
selection on D₃₆₀.

**What it does *not* do (honest limits).** (1) The window is an **input** —
change it (half-width) and the intensities change while positions stay; so "why
these amplitudes" **relocates** to "why this window." (2) It gives |amplitude|²
= **magnitudes only**, no phases/orientations — so it addresses only the
*magnitude half* of the amplitude/**orientation** wall. (3) Scale-free. So this
is the first place cut-and-project **adds** a law rather than relocating — a
genuine, validated, intrinsically-golden amplitude mechanism — but **partial**
and **input-dependent**.

## Canon disposition

No `content/` edit forced; this **partially advances** the standing
amplitude/orientation open problem (memory `amplitude-orientation-open-problem`)
— the first "adds not relocates" result — and gives the explicit, validated
amplitude law behind `fourier-module-selection`'s "bright = ℤ[φ] units." If a
canon note is wanted: *"on a quasicrystal substrate the mode weights are the
window's Fourier transform on the golden conjugate; the φ-inflation orbit is the
bright set — the contextual amplitude law, magnitudes only."* Flagged for CKR.

## Reproduce

```
python3 calculations/window-amplitude-law/window_amplitude_law.py
```

Deterministic, numpy only. G2 (analytic = direct diffraction) validates before
any interpretation; the self-similar 1/φ contraction is the second gate.

---
topic: causal-invariance
title: "Is the selection rule causal-invariant (Lorentz-safe)?"
question: "The frame-rate / tick picture survives relativity only if the selection is causal-invariant. Cast as an operator, does the selection projector commute with boosts, not just with the Hamiltonian — and which selections qualify?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — motivates a canon strengthening of the emergence criterion; no bump this run"
scripts: [causal_invariance.py]
runs: [run-2026-07-24.txt]
requires: [python3, numpy]
ground-truth: ["boost preserves the Minkowski invariant m^2 = omega^2 - k^2 to ~1e-12", "orthochronous boost preserves forward energy omega > 0"]
verdict: "The selection rule CAN be causal-invariant, but only in one form: selection by a boost-invariant (Poincare Casimir) label such as m^2 — leakage exactly 0 under boost. Selection by a FRAME-DEPENDENT label (spatial wavenumber |k|, the D360/lattice kind) satisfies [P,H]=0 yet leaks under boost (0.55 at eta=1) — NOT causal-invariant. So [P,H]=0 is necessary but not sufficient; Lorentz invariance needs [P, whole Poincare]=0, forcing P to be a function of the Casimirs. Independently supports the v0.17.0 pivot away from a fixed spatial D360; does not prove the substrate realizes an invariant selection."
canon: ["content/framework/selection-rule.md §13 (emergence criterion [P,H]=0 — candidate strengthening)", "calculations/emergence-stress-test (hard D360 failure)", "calculations/planck-refresh-rate (the LIV seam this resolves)", "memory: alignment-spectral-triple-scoping / emergent-time-scoping"]
register: mixed (boost-invariance numerics rigorous; the 'strengthen to [P,Poincare]=0' recommendation is constructive)
---

# Is the selection rule causal-invariant (Lorentz-safe)?

## Question

The whole frame-rate / refresh-tick picture (see
[planck-refresh-rate](../planck-refresh-rate/README.md)) survives
relativity only if the underlying update is **causal-invariant** — no
preferred frame. "Causal invariance" is originally a property of
discrete rewriting systems (confluence); the selection rule is instead a
**projector** P. Translated to the operator setting the question is
sharp: **does P commute with boosts, or only with the Hamiltonian?** This
is a direct strengthening of the framework's own emergence criterion
[P, H] = 0 (`selection-rule.md` §13).

## Method

1+1 D, c = 1. Modes are positive-energy on-shell 2-momenta (ω, k),
ω = +√(k² + m²). Two operations: **time translation** (momentum fixed —
the [P,H]=0 generator) and an exact **boost** ω' = cosh η·ω − sinh η·k,
k' = −sinh η·ω + cosh η·k. Two candidate selections over a batch of
modes on four mass shells: **INV** = select by invariant m² (a Casimir);
**SPA** = select by spatial |k| ≤ cut (the D₃₆₀/lattice kind). "Leakage"
= fraction of modes whose allowed status flips under an operation;
leakage 0 ⟺ the projector commutes with that operation.

## Ground truth & validation

- Boost preserves m² = ω² − k² to **1.4e-12** over η = 0.1…3. PASS.
- Orthochronous boost preserves ω > 0. PASS.

## Key results

| selection | leak under time-translation | leak under boost (η=1) |
|---|---|---|
| INVARIANT (by m² Casimir) | 0.0000 | **0.0000** |
| SPATIAL (by \|k\| ≤ cut) | 0.0000 | **0.5533** |

Spatial boost-leakage rises from 0 with rapidity (0.057 at η=0.1 →
0.55 at η=1). *(It is non-monotonic past η≈1 — a finite-batch geometric
artifact of the sampling window, noted in the run capture, not physics.)*
Invariant boost-leakage is **exactly 0 at every η** — m² is a boost
invariant.

## Interpretation

**Both** selections satisfy the emergence criterion `[P, H] = 0` (H is
diagonal in (m², k), so any such projector is time-translation-conserved
— time-translation leakage 0 for both). **Only the invariant one
survives a boost.** Therefore:

> `[P, H] = 0` is **necessary but not sufficient** for Lorentz
> invariance. Causal invariance additionally requires `[P, K] = 0`
> (boost) and `[P, J] = 0` (rotation) — commuting with the **whole
> Poincaré algebra** — which by Schur forces P to be a **function of the
> Casimirs (m², spin)**.

Consequences for the framework, stated honestly:

- **D₃₆₀ as "harmonics that divide the spatial cycle" is the SPATIAL
  kind** → not causal-invariant → it imprints a preferred frame. This is
  the operator-level reason behind the emergence-stress-test's hard-D₃₆₀
  failure, and it independently supports the **v0.17.0 pivot** away from
  a universal spatial D₃₆₀.
- **The σ(H) generalization IS causal-invariant iff the context operator
  H is Poincaré-invariant**, so its spectrum labels Casimirs. The pivot's
  direction is right; the condition on it is now explicit.
- **Constructive fix:** strengthen the criterion `[P, H] = 0 → [P,
  Poincaré] = 0` for any relativistic context. Under that condition a
  microscopic tick *can* coexist with Lorentz invariance — it becomes
  gauge/unobservable, resolving the planck-refresh-rate seam.

**What this does NOT show.** It does not prove the Alignment substrate
actually realizes such an invariant selection — only the exact condition
any Lorentz-compatible version must meet. And the numerics are 1+1 D free
kinematics; the full claim (interactions, 3+1 D) is not tested here.

## Canon disposition

No `content/` change this run. Motivates a candidate canon update
(author's call, ingestion protocol): strengthen the emergence criterion
in `selection-rule.md` §13 from `[P, H] = 0` to `[P, Poincaré] = 0` for
relativistic contexts, with this topic as its source record. Resolves,
in principle, the open Lorentz seam flagged in planck-refresh-rate.

## Reproduce

```
python3 calculations/causal-invariance/causal_invariance.py
```

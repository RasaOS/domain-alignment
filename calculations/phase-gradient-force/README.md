---
topic: phase-gradient-force
title: "Testing the Phase Gradient Law F = −∇φ: the force law vs the winding relation"
question: "Does the framework's own force law F = −∇φ (the 'Atla-Tane Force') carry novel or independently-falsifiable content, and where does the real quantized-circulation physics actually come from?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — tests a CKR-canon equation; a candidate canon SPLIT is flagged for author ruling (not applied)"
scripts: [phase_gradient_force.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["F=−∇V recovers inverse-square (φ=k/r) and Hooke (φ=½κr²)", "rotational F=(−y,x): ∮F·dℓ=2π≠0, curl=2 (non-conservative → not a gradient)", "single-valued phase ⇒ ∮∇φ·dℓ=2πn (π₁(S¹)=ℤ)", "κ=h/m_He4=9.97e-8 m²/s; Φ0=h/2e=2.068e-15 Wb"]
verdict: "Split. (A) As a force law, F=−∇φ is the DEFINITION of a conservative force (∇×F=0): it recovers inverse-square/Hooke by definition — a restatement, not a prediction — and is FALSE as a universal law (rotational fields, the magnetic Lorentz force qv×B, and friction are not −∇ of any scalar; demonstrated: ∮F·dℓ=2π≠0 for F=(−y,x)). (B) The real, falsifiable, CONFIRMED content — quantized circulation ∮∇φ·dℓ=2πn, physically κ=nh/m and Φ0=h/2e — does NOT follow from the force law; it follows from the SEPARATE premise that φ is a single-valued phase (topology π₁(S¹)=ℤ) plus the companion winding relation q=∮∇φ·dℓ, and is standard (Onsager–Feynman/London), scale-free, and not framework-derived. Adversarially reviewed (wf_df58dbdb): the original draft misattributed the quantization to the force law; corrected."
canon: ["content/framework/phase-mechanics.md §2 (F=−∇φ)", "content/EQUATIONS.md:126 (Phase Gradient Law) + charge-as-phase-twist row q=∮∇φ·dℓ", "memory framework-predicts-only-dimensionless (scale-freedom)", "adversarial review wf_df58dbdb"]
register: rigorous (closed-form + CODATA-gated); adversarially reviewed — CKR-canon-relevant
---

# Testing F = −∇φ: force law vs winding relation

## Question

`F = −∇φ` (the Phase Gradient Law / "Atla-Tane Force", EQUATIONS.md:126,
`interpretive · postulate`) says force is the downhill slope of phase. Does
it carry novel or independently-falsifiable content, and where does the
real quantized-circulation physics it's associated with actually come from?

## Method

Three parts: (A) recover conservative forces from F=−∇φ and test whether it
is a *universal* force law (a rotational field F=(−y,x) as a non-conservative
counterexample); (B) test the companion winding relation q=∮∇φ·dℓ under
single-valuedness of a genuine phase; (C) check the physical scales and
dimensions. Closed-form + CODATA-gated.

## Ground truth & validation

F=−∇(k/r)=k/r² and F=−∇(½κr²)=−κr (numeric d/dr to 1e-4); ∮F·dℓ=2π and
curl=2 for F=(−y,x); ∮∇φ·dℓ=2πn for φ=nθ; κ=h/m_He4=9.97×10⁻⁸ m²/s,
Φ0=h/2e=2.068×10⁻¹⁵ Wb. All gates PASS.

## Key results

| Layer | Result |
|-------|--------|
| (A) recovery | F=−∇φ → inverse-square + Hooke — **by definition** (∇×F=0). Restatement. |
| (A) universality | **FALSE as a universal law:** F=(−y,x) has ∮F·dℓ=2π≠0 (curl 2); magnetic Lorentz qv×B & friction aren't −∇(scalar). |
| (B) winding | single-valued phase ⇒ ∮∇φ·dℓ=2πn — **topology, not the force law**. |
| (B) real? | κ=nh/m (9.97e-8), Φ0=h/2e (2.068e-15) — measured; standard Onsager–Feynman/London. |
| (C) scale | force needs an energy/amplitude coupling (κ\|Ψ\|²); winding 2πn dimensionless; scales from h,m,e (inputs). Scale-free. |

## Interpretation

The force law and the real physics must be kept separate. **`F=−∇φ` itself
is a restatement** of "conservative force" — it recovers standard forces
because that is what a potential *is*, it has no independent falsifiable
content, and taken universally it is false (non-conservative and
velocity-dependent forces exist — notably the magnetic Lorentz force, which
is ironic given the framework's phase-gradient emphasis). **The genuine,
confirmed physics — quantized circulation** — is real but belongs to a
*different* statement: single-valuedness of the phase e^{iφ} plus the
winding relation q=∮∇φ·dℓ, which is imported standard topology, scale-free,
and not derived from the force law. **What this does NOT show:** that the
phase-field picture is worthless — its winding/quantization content is
genuinely correct physics; only that the *force-law* form carries none of
that weight and isn't universal. (Original draft over-credited the force
law with the quantization; corrected after adversarial review.)

## Canon disposition — candidate SPLIT (author ruling needed, not applied)

Suggests **splitting** the EQUATIONS.md treatment rather than upgrading one
tag: (1) `F=−∇φ` stays `interpretive` and should be marked a **restatement**
of conservative-force mechanics, **not universal** (fails for magnetic/
non-conservative forces); (2) the **charge-as-phase-twist / winding** row
`q=∮∇φ·dℓ` earns "recovers quantized circulation (standard,
Onsager–Feynman/London); real & measured; scale-free — imported, not
framework-derived." **This is a canon change → routes through the ingestion
protocol for CKR's ruling; not applied here.**

## Reproduce

```
python3 calculations/phase-gradient-force/phase_gradient_force.py
```

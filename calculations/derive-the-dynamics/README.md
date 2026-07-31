---
topic: derive-the-dynamics
title: "Can we derive a dynamics from the framework's own structure, and does its fixed point force the scale?"
question: "CKR: derive the dynamics (the missing scale-forcing running). Not postulate a beta function — derive one from the framework's own structure, and see where its fixed point lands."
date: 2026-07-30
logged: 2026-07-30
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — derive the dynamics), Claude (implementation)]
status: complete
version-context: "v0.20.5. Direct follow-on to drive-running-fixed-point (which found the framework lacks a DERIVED running). This finds the framework DOES have one — the drive's gradient flow — but it is a relaxation dynamics, not the coupling-RG that forces a scale."
scripts: [derive_the_dynamics.py]
runs: [run-2026-07-30.txt]
requires: [python3, numpy]
ground-truth:
  - "the variational derivative of the Dirichlet energy: δ𝓔/δθ = −∇²θ (discrete Laplacian); finite-diff vs analytic matches to rel err 3e-10"
  - "gradient DESCENT ∂θ/∂t = +∇²θ is the heat equation; in Fourier every mode runs β_k = −k²â_k"
  - "driven diffusion ∂â_k = −k²â_k + D_k has steady state â_k* = D_k/k² (validated for k=2,3,5,6)"
verdict: "PARTIAL YES — a dynamics IS derivable from the framework (the drive's gradient flow), and it rigorously recovers the framework's own structure; BUT it is a relaxation dynamics whose fixed point forces a PATTERN, not the coupling-RG that would force a SCALE — so the scale stays the one input. WHAT WE DERIVED (not postulated): the drive is Truth=argmin 𝓕, 𝓕⊇𝓔=∫½|∇θ|², and δ𝓔/δθ=−∇²θ (validated to 3e-10) — so gradient descent on the framework's own functional IS the heat equation, and every mode runs β_k=−k²â_k. This is a genuinely DERIVED running (contrast drive-running-fixed-point, where any β was a free choice / numerology trap). ITS FIXED POINT: â_k→0 ∀k≠0 — the perfectly SYMMETRIC rest state (structure-power 64→5e-6). This recovers the framework's OWN tenet ('rest state = perfect symmetry') as the fixed point of its own dynamics — a real internal-consistency result. BUT it is the TRIVIAL fixed point: forces no scale, no value. THE DRIVEN CASE (the framework's own 'α̇≤0 unless driven' 2nd law): balancing the derived decay −k²â against a source D_k gives a NONTRIVIAL steady state â_k*=D_k/k² — which FORCES the amplitude PATTERN (∝1/k² on the allowed set, the amplitude law again, dimensionless structure) — but its SCALE = the drive strength D₀, an INPUT the framework acknowledges but does not fix. THE KEY DISTINCTION (the one thing not to over-read): this is an AMPLITUDE-relaxation dynamics (it runs the field amplitudes), NOT the COUPLING-RG (a Wilsonian β for the couplings λ, g) that asymptotic safety uses to force a dimensionless value. We derived A dynamics — and it recovers the rest state and the amplitude law — but NOT the scale-forcing coupling-RG, which remains underived. NET: 'derive the dynamics' partly succeeds — the relaxation dynamics is real, derived, self-consistent, and reproduces the framework's structure (rest state + amplitude pattern) — and the scale wall stands unchanged: the scale is the single input (the drive coupling) the derived dynamics balances against, and the coupling-RG that would force it is still missing. Structure (now including a derived relaxation dynamics and its fixed points): yes. The scale-forcing coupling-RG: still no."
canon: ["calculations/drive-running-fixed-point (found the framework lacks a derived COUPLING running — this refines it: it HAS a derived AMPLITUDE-relaxation dynamics, a different kind, which recovers its structure but doesn't force the scale)", "calculations/alignment-drive-entropy-force (the gradient flow = heat equation = entropy increase — this is the same flow, here read as the derived dynamics)", "calculations/window-amplitude-law (the driven steady state â_k*∝1/k² IS the amplitude law, recovered dynamically)", "content/framework/operator-system.md (𝓕=𝓔+λL, Truth=argmin 𝓕 — the drive whose gradient flow is derived here) + the 'Alignment-Entropy' 2nd law (the 'unless driven' clause used in part C)"]
register: "rigorous (numerical validation): δ𝓔/δθ=−∇²θ to 3e-10 (the derivation), heat relaxation to the symmetric state, and the driven steady state â_k*=D_k/k² are all validated. The load-bearing HONEST distinction — that the derived gradient flow is an amplitude-relaxation dynamics, NOT the coupling-RG that forces a scale — is stated explicitly; this is the one result most prone to being over-read as 'we derived the scale-forcing dynamics,' which it is NOT. Two numerical bugs found+fixed mid-build (explicit heat step unstable for high-k → smaller grid + stable dt; Part A validated via the variational derivative δ𝓔/δθ=−∇²θ rather than discretization-limited accumulated decay). Given the textbook physics + the distinction drawn, not separately workflow-verified; flagged for verification if wanted."
---

# Derive the dynamics — a real one, but not the scale-forcing one

## What we derived (not postulated)

The drive is Truth = argmin 𝓕, with 𝓕 ⊇ 𝓔 = ∫½|∇θ|². Its variational
derivative is **δ𝓔/δθ = −∇²θ** (validated by finite difference to rel err
**3×10⁻¹⁰**). So gradient descent on the framework's *own* functional is the
**heat equation**, and in Fourier every mode runs **β_k = −k²â_k**. This is a
genuinely *derived* running — unlike `drive-running-fixed-point`, where any β was
a free choice (the numerology trap). It comes straight out of 𝓕.

## Its fixed point — the framework's own rest state

The pure dynamics flows to **â_k → 0 ∀k≠0** — the perfectly **symmetric rest
state** (structure-power 64 → 5×10⁻⁶). That *recovers the framework's own tenet*
("rest = perfect symmetry") **as the fixed point of its own dynamics** — a real
internal-consistency result. **But it's the trivial fixed point: it forces no
scale.**

## Driven — a nontrivial fixed point that forces a pattern, not a scale

Turn on the framework's own "**α̇ ≤ 0 unless driven**" 2nd law — balance the
derived decay −k²â against a source D_k — and you get a nontrivial steady state
**â_k* = D_k/k²**, which **forces the amplitude PATTERN** (∝1/k² on the allowed
set — the amplitude law, recovered *dynamically*). **But its SCALE = the drive
strength D₀**, an input the framework acknowledges but does not fix.

## The distinction not to over-read

This is an **amplitude-relaxation** dynamics — it runs the field *amplitudes*. It
is **not** the **coupling-RG** — a Wilsonian β for the *couplings* (λ, g) — that
asymptotic safety uses to force a dimensionless value. We derived *a* dynamics,
and it recovers the rest state and the amplitude law, but **not** the
scale-forcing coupling-RG, which remains underived.

## Verdict

"Derive the dynamics" **partly succeeds**: the relaxation dynamics is real,
derived from 𝓕, self-consistent, and reproduces the framework's structure (rest
state + amplitude pattern). The **scale wall stands unchanged**: the scale is the
single input (the drive coupling) the derived dynamics *balances against*, and
the coupling-RG that would *force* it is still missing. **Structure — now
including a derived dynamics and its fixed points — yes. The scale-forcing
coupling-RG — still no.**

## Reproduce

```
python3 calculations/derive-the-dynamics/derive_the_dynamics.py
```

Deterministic, numpy only. The derivation (δ𝓔/δθ=−∇²θ), the symmetric-state
fixed point, and the driven steady state â_k*=D_k/k² are each validated.

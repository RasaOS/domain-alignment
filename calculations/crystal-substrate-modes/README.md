---
topic: crystal-substrate-modes
title: "Can an isotropic elastic or Cosserat substrate carry a helicity-±2 (plus/cross) wave, and what does the Kerr river's flow field look like?"
question: "For any stable isotropic Cauchy or Cosserat (micropolar) medium, does any eigenmode carry helicity ±2, i.e. a transverse-traceless plus/cross strain — and, for the Doran/Hamilton–Lisle Kerr river, what are the infall congruence's vorticity and far-field swirl compared with the Lense–Thirring rate?"
date: 2026-10-26
logged: 2026-10-26
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator, item #6, R1)
authors: [CKR (direction), Claude (calculator)]
status: ongoing (pre-registered; results pending)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [crystal_substrate_modes.py]
runs: []
requires: [python3, sympy, numpy, scipy]
ground-truth: [PENDING]
verdict: "PENDING"
canon: [PENDING]
register: PENDING
---

# Can an elastic or Cosserat substrate carry a plus/cross wave?

## Question

PRE-REGISTERED 2026-10-26, before any run. Spec: `files/R1-derivation.md`
§3.1–3.4 and §7 (crew file, theorist item #4). Route A1 = "substrate
waves ARE gravitational waves".

**Q-A gates.**
- **G0 (validation).** Build the 3×3 Cauchy dynamical matrix
  A(k) = (λ+2μ) k̂k̂ k² + μ (k² − k̂k̂ k²) and the 6×6 Cosserat matrix (u, φ)
  from Eringen's isotropic equations (plane wave, ∇ → ik), with mass matrix
  diag(ρ·1, ρj·1). Reproduce, symbolically and for random k numerically:
  c_L² = (λ+2μ)/ρ, c_T² = μ/ρ (Landau–Lifshitz §22); Cosserat
  c₁² = (λ+2μ+κ)/ρ, the longitudinal-microrotation branch
  ρjω² = (α+β+γ)k² + 2κ (gap ω₀² = 2κ/(ρj)), the transverse determinant
  [ρω² − (μ+κ)k²][ρjω² − γk² − 2κ] = κ²k², and its k → 0 acoustic limit
  c_T,ac² = (μ+κ/2)/ρ. Record whether the sign of κ in the coupling
  matters. Refuted if any branch differs beyond floating point.
- **G1 (the falsifiable question).** For every eigenmode, compute (a) the
  helicity content — eigenvalues of the rotation generator about k̂ on
  each eigenspace — and (b) the strain's projection on the six
  Eardley–Lee–Lightman classes in a frame with k̂ = ẑ: plus
  (ε_xx − ε_yy)/2, cross ε_xy, breathing (ε_xx + ε_yy)/2, longitudinal
  ε_zz, vectors ε_xz, ε_yz. Symbolically for arbitrary polarisation, and
  numerically over random stable moduli and random k. Prediction
  (theorist, algebra): helicities {0, ±1} only, plus = cross = 0
  identically. **Refutation: any nonzero plus or cross amplitude, or any
  helicity ±2.**
- **G2 (speed ratio).** Over random statically stable Cauchy moduli
  (μ > 0, K = λ + 2μ/3 > 0, positivity checked on the Lamé energy
  W = (λ/2)(tr ε)² + μ ε:ε): c_L/c_T > 2/√3 always, → 2/√3 only as
  K/μ → 0⁺. Also reported, not pre-judged: the ratio when only dynamical
  stability (ω² > 0) is required.

**Q-B (definition-free part; ζ itself is waiting on the lead, see below).**
- **QB0 (validation).** The Doran Kerr metric (H–L eq. 23 form, G = c = 1),
  ds² = −dt² + [ρ dr/R + (βR/ρ)(dt − a sin²θ dφ)]² + ρ²dθ² + R² sin²θ dφ²,
  ρ² = r² + a²cos²θ, R² = r² + a², β = √(2Mr)/R (Doran 2000 coefficient
  √(2Mr)/ρ — recalled, so the gate decides it): Ricci tensor = 0
  numerically at random points (< 1e-9) and a = 0 reduces to PG.
- **QB1.** The infall congruence u_μ = −∂_μ t: unit (g^{μν}u_μu_ν = −1),
  geodesic, and vorticity ω_μν = 0. Prediction: all exact (u is a unit
  gradient).
- **QB2 (exploratory, no prediction).** Far-field series of the coordinate
  swirl dφ/dt = u^φ/u^t of that congruence, compared with the
  Lense–Thirring frame-dragging rate 2J/r³ (J = Ma).
- **Not run until the lead supplies the Hamilton–Lisle definition of the
  twist ζ (H–L eq. 70–72):** ζ vs ½∇×v, I1 vs I2, the micropolar spin
  balance and κ_v. No guessed definition will be used.

**Refutation for Q-B pieces:** QB0 residual > 1e-9, or QB1 not exactly 0.

## Method

## Ground truth & validation

## Key results

## Interpretation

## Canon disposition

## Reproduce

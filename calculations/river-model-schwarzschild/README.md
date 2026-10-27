---
topic: river-model-schwarzschild
title: "Is Schwarzschild exactly flat space plus a Newtonian inflow (the river model), and is flat FRW the Hubble flow?"
question: "Does the Painlevé–Gullstrand form of Schwarzschild equal Minkowski space carried by the radial inflow v = −√(2GM/r) r̂ — acoustic-metric form, horizon at |v| = c, river acceleration Dv/Dt = −GM/r² exactly, light cones tipped inward inside r_s — and is spatially-flat FRW the same construction with the Hubble flow v = H r?"
date: 2026-10-26
logged: 2026-10-26
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator, item #3, R1)
authors: [CKR (direction), Claude (calculator)]
status: ongoing (pre-registered; results pending)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [river_model.py]
runs: []
requires: [python3, sympy, numpy, scipy]
ground-truth: [PENDING]
verdict: "PENDING"
canon: [PENDING]
register: PENDING
---

# Is Schwarzschild flat space plus a Newtonian inflow?

## Question

PRE-REGISTERED 2026-10-26, before any run.

The crystal-spacetime crew (R1) needs to know exactly what the river
model (Hamilton–Lisle 2008; Painlevé 1921, Gullstrand 1922; acoustic
metric Unruh 1981, Visser 1998) does and does not give, before any
elastic-substrate reading is built on it. Six claims, each a gate:

- **G1 (PG = Schwarzschild).** ds² = −c²dt² + (dr − v dt)² + r²dΩ² with
  v = −√(2GM/r) is Schwarzschild: the coordinate change
  t_S = t − ∫ (−v)/(c² − v²) dr pulls Schwarzschild back to it exactly;
  its Ricci tensor vanishes; its Kretschmann scalar is 48G²M²/(c⁴r⁶).
- **G2 (acoustic form).** In Cartesian coordinates the PG metric equals
  the Unruh–Visser acoustic metric
  g = (ρ/c_s)[−(c_s² − v²)dt² − 2vᵢdxⁱdt + δᵢⱼdxⁱdxʲ] with c_s = c and
  constant prefactor. Also asked (not pre-judged): is the PG flow a
  consistent fluid flow, i.e. does continuity ∇·(ρv) = 0 hold with ρ
  constant, and if not, what ρ(r) does it need and is the acoustic metric
  with that ρ still Ricci-flat?
- **G3 (horizon).** g_tt = 0 exactly where |v| = c, i.e. r = 2GM/c².
- **G4 (river acceleration).** The convective acceleration
  Dv/Dt = ∂ₜv + v ∂ᵣv equals −GM/r² exactly; the river worldline
  (dr/dt = v, t = proper time) is a geodesic of the PG metric.
- **G5 (light-cone tipping).** Radial null speeds dr/dt = v ± c: the
  outgoing one is > 0 outside r_s, 0 at r_s, < 0 inside.
- **G6 (FRW as Hubble flow).** Flat FRW ds² = −c²dt² + a(t)²dx², rewritten
  in proper radius R = a·r, equals −c²dt² + (dR − H R dt)² + R²dΩ² with
  H = ȧ/a; the river acceleration is (ä/a) R; for constant H (de Sitter)
  R_μν = Λ g_μν with Λ = 3H²/c².

**Ground truth used:** the Schwarzschild metric and its Kretschmann
scalar; Ricci-flatness of vacuum GR; Newton's g = −GM/r²; flat FRW and
de Sitter (R_μν = Λg_μν). Numerical cross-checks: free-fall time from
r₀ to 0, τ = (2/3)·r₀^{3/2}/√(2GM) (closed form), against scipy
integration of the river ODE; the coordinate-time divergence of an
ingoing Schwarzschild null ray near r_s versus a finite PG crossing.

**Refutation (written before the run):** any gate whose symbolic residual
does not simplify to 0 (or whose numerical check misses its closed form
by more than 1e-8 relative) refutes that claim as stated; the record then
says which one and why.

## Method

## Ground truth & validation

## Key results

## Interpretation

## Canon disposition

## Reproduce

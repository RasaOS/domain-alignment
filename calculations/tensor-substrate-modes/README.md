---
topic: tensor-substrate-modes
title: "Can a substrate whose local order is a symmetric rank-2 tensor carry exactly two helicity-±2 modes at c?"
question: "For a substrate whose order parameter is a symmetric rank-2 tensor (route A3), does any stable local isotropic theory leave helicity ±2 gapless with helicity 0 and ±1 gapped, and how many modes, with what dispersion, survive under the three gauge variants (full diffeomorphism, spatial-only, traceless)?"
date: <filled after the run>
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-3, item #10, R1)
authors: [CKR (direction), Claude (calculator-3)]
status: ongoing (pre-registered; not yet run)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [tensor_substrate_modes.py]
runs: [<filled after the run>]
requires: [python3, sympy, numpy, scipy]
ground-truth: [<filled after the run; planned list in "Ground truth & validation">]
verdict: "<filled after the run>"
canon: [none touched; spec is files/R1-derivation.md §8 (crew file, theorist item #7); nearest canon content/framework/alignment-laws.md:123-127 (Law 5 source conservation unestablished) is read, not edited]
register: <filled after the run>
---

# Can a tensor-order substrate carry exactly two helicity-±2 modes at c?

## Question

PRE-REGISTERED 2026-10-27, before any run. Spec: `files/R1-derivation.md` §8 (route A3, Steps
20–25 and §8.7 gates G3, G4). Route A3 = Chazz's "reoriented domains" picture with a symmetric
rank-2 tensor order parameter (assumption A8, not canon text; gap G8). Item #10 covers G3 and G4;
G5 (source decoupling) is not in this item and is not run here.

Conventions: plane waves, ∂ → ik, wave vector k along ẑ (isotropy), the kinetic metric is the
Frobenius product A·B = AᵢⱼBᵢⱼ. Helicity of an eigenvector = eigenvalue of the rotation generator
about k̂, read as h² from −(ad J_z)².

**V0 (validation, must pass before G3/G4 numbers are read).**
- V0a. Isotropic vector field (Cauchy elasticity), potential L₁k²|u|² + L₂|k·u|²: eigenvalues
  L₁k² (×2, |h| = 1) and (L₁ + L₂)k² (×1, h = 0). Landau–Lifshitz §22 with L₁ = μ, L₂ = λ + μ.
- V0b. Schur's lemma, checked numerically: the commutant of the SO(3) action on traceless
  symmetric 3×3 tensors (l = 2, 5-dim) has dimension 1; on all symmetric tensors (l = 0 ⊕ 2,
  6-dim) dimension 2.
- V0c. Maxwell, 𝓛 = −¼F_μνF^μν: gauge orbit rank 1; after complete gauge fixing (A_z = 0 at
  k ∥ ẑ) the determinant of the quadratic form has degree 4 in ω (2 modes), roots ω² = k².
- V0d. Linearized GR (massless Fierz–Pauli): the 10×10 symbol annihilates the 4 gauge directions
  p_μξ_ν + p_νξ_μ; after the complete gauge fixing kⱼhᵢⱼ = 0, kᵢh₀ᵢ = 0 the determinant has degree 4
  in ω (2 modes), roots ω² = k².

Counting rule used in V0c/V0d/G4: for a linear constant-coefficient system P(∂_t)x = 0 with
det P ≢ 0, the solution space has dimension deg det P(ω), so modes = deg/2 (standard ODE theorem).
V0c and V0d are the ground truths that the rule gives the textbook counts.

**G3 — the Schur obstruction (Steps 21–24).**
𝓛 = (I/2) Q̇ᵢⱼQ̇ᵢⱼ − (L₁/2) ∂ₖQᵢⱼ∂ₖQᵢⱼ − (L₂/2) ∂ⱼQᵢⱼ∂ₖQᵢₖ − (a/2) QᵢⱼQᵢⱼ.
Read aloud: "script L equals I over two Q-dot i-j Q-dot i-j, minus L-one over two ∂-k Q-i-j ∂-k Q-i-j,
minus L-two over two ∂-j Q-i-j ∂-k Q-i-k, minus a over two Q-i-j Q-i-j."
- G3a. Build the 5×5 dynamical matrix for traceless Q. Prediction: I ω² = L₁k² + a (×2, |h| = 2),
  (L₁ + L₂/2)k² + a (×2, |h| = 1), (L₁ + 2L₂/3)k² + a (×1, h = 0); at k = 0 all five equal a/I.
  Also check the third Landau–de Gennes term ∂ₖQᵢⱼ∂ⱼQᵢₖ has the same Fourier symbol as the L₂ term.
- G3b. **The falsifiable question:** does any stable local choice give h = ±2 gapless with h = 0
  or h = ±1 gapped? Scan random (I, L₁, L₂, a) over the stable region, plus the most general
  isotropic k⁴ terms. Also check Step 24: L₂ = −2L₁ ⇒ c₀² = −L₁/(3I); L₂ = −3L₁/2 ⇒ c₁² = L₁/(4I).
  **Refutation: any stable point with ω²(k → 0) = 0 for h = ±2 and > 0 for h = 0 or ±1.**
- G3c. Full 6-component hᵢⱼ with an added trace mass b(hₖₖ)²: at k = 0, prediction 5 eigenvalues
  equal and one shifted (only the trace gaps).

**G4 — gauge variants (Step 25).** Time-dependent gauge needs a shift multiplier Nᵢ:
Ȧᵢⱼ → Ȧᵢⱼ − ∂ᵢNⱼ − ∂ⱼNᵢ (read aloud: "A-dot i-j goes to A-dot i-j minus ∂-i N-j minus ∂-j N-i").
- G4a. Full symmetric Aᵢⱼ, gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ, potential ∓½ Aᵢⱼ εᵢₐᵦεⱼ꜀ᵈ ∂ₐ∂꜀ Aᵦᵈ
  (curl-curl; sign chosen so the TT pair is stable). Predictions (theorist): orbit rank 3; the
  curl-curl annihilates the orbit; 3 modes = h = ±2 at ω = ck plus one h = 0 transverse trace.
  The theorist states no dispersion for the scalar; a hand check by the calculator (not a result)
  suggests the curl-curl gives the transverse trace the opposite sign to TT, i.e. ω² = −c²k²
  (gradient-unstable) — the run decides. Then add the scalar constraint R⁽³⁾ ∝ ∂ᵢ∂ⱼAᵢⱼ − ∇²Aₖₖ = 0
  by a multiplier: prediction 2 modes (the GR count). **Refutation: orbit rank ≠ 3, mode count ≠ 3
  (≠ 2 with R⁽³⁾), or TT dispersion ≠ ck.**
- G4b. Traceless Aᵢⱼ, gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ − (2/3)δᵢⱼ∂ₖξₖ. Predictions: orbit rank 3,
  5 − 3 = 2 modes, both h = ±2. Solve for the gauge-invariant isotropic parity-even quadratic
  potentials order by order in k (k⁰, k², k⁴). Conjecture (theorist): none at k⁰ or k²; the lowest
  has four derivatives, giving ω ∝ k². **Refutation: a nonzero two-derivative invariant with ω = ck.**

## Method

<filled after the run>

## Ground truth & validation

Planned: V0a–V0d above (Landau–Lifshitz isotropic dispersion; Schur commutant dimensions; Maxwell
and linearized-GR mode counts via the determinant-degree theorem). <results filled after the run>

## Key results

<filled after the run>

## Interpretation

<filled after the run>

## Canon disposition

None. Calculations do not change canon. Any bearing on `content/framework/alignment-laws.md`
Law 5 (source conservation, A9) is reported to the lead.

## Reproduce

```
cd calculations/tensor-substrate-modes
python3.11 tensor_substrate_modes.py   # needs sympy (not in requirements.txt), numpy, scipy
```

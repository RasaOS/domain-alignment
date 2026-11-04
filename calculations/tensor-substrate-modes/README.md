---
topic: tensor-substrate-modes
title: "Can a substrate whose local order is a symmetric rank-2 tensor carry exactly two helicity-±2 modes at c?"
question: "For a substrate whose order parameter is a symmetric rank-2 tensor (route A3), does any stable local isotropic theory leave helicity ±2 gapless with helicity 0 and ±1 gapped, and how many modes, with what dispersion, survive under the three gauge variants (full diffeomorphism, spatial-only, traceless)?"
date: 2026-10-27
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-3, item #10, R1)
authors: [CKR (direction), Claude (calculator-3)]
status: complete (G3, G4, Hořava λ scan #17; G5 decoupling not run)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [tensor_substrate_modes.py, validate_tensor_modes.py, horava_lambda_scan.py]
runs: [run-2026-10-27.txt, run-2026-10-27-validate.txt, run-2026-10-27-lambda.txt]
requires: [python3, sympy, numpy, scipy]
ground-truth: [Landau–Lifshitz §22 isotropic vector dispersion (V0a); Schur commutant dimensions 1 (l=2) and 2 (l=0⊕2) (V0b); Maxwell 2 modes at ω = ck (V0c); linearized GR / massless Fierz–Pauli 2 modes at ω = ck (V0d); mode count = deg det P(ω) / 2 for linear constant-coefficient systems]
verdict: "No local stable isotropic tensor theory gaps h = 0, ±1 while leaving h = ±2 massless (Schur; scan 0 violations in 4710 stable draws incl. general k⁴ terms). Gauge redundancy (or a constraint, or a tuned zero-shear corner — fix-forward #17) is what removes them: full spatial gauge leaves 3 modes, TT at ω = ck plus a transverse-trace scalar at ω² = −c²k² (gradient-unstable); adding the R⁽³⁾ = 0 constraint leaves exactly 2 at ω = ck (the GR count); the traceless gauge admits no 2-derivative invariant, its lowest invariant is 4-derivative (unique up to scale) and gives 2 modes at ω² = 2k⁴/I, i.e. ω ∝ k², not at c. All 28 gates pass."
canon: [none touched; spec is files/R1-derivation.md §8 (crew file, theorist item #7); nearest canon content/framework/alignment-laws.md:123-127 (Law 5 source conservation unestablished) is read, not edited]
register: rigorous (symbolic algebra + numerical scan, validated against V0a–V0d); the identification "reoriented domains = tensor order parameter" is interpretive and not tested
---

# Can a tensor-order substrate carry exactly two helicity-±2 modes at c?

## Question

PRE-REGISTERED 2026-10-27, before any run (commit bb670e9; run captured at 56ad81a, after it). Spec: `files/R1-derivation.md` §8 (route A3, Steps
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

`tensor_substrate_modes.py` (sympy 1.12 exact algebra, numpy for the Schur commutant and the
scan; rng seed 20261027). Each theory is a quadratic Lagrangian in Fourier space with k ∥ ẑ; the
script builds the Hessian in a Frobenius-orthonormal tensor basis (5 traceless or 6 symmetric
components), diagonalises it, and labels each eigenspace by h² from the rotation generator about k̂.
Gauge variants use a shift multiplier Nᵢ (Ȧᵢⱼ → Ȧᵢⱼ − ∂ᵢNⱼ − ∂ⱼNᵢ) so time-dependent gauge is a
symmetry, then fix the gauge completely (drop the longitudinal A-components; completeness checked by
rank) and count modes as deg_ω det / 2. The G4b search writes the most general isotropic, parity-even
quadratic potential at orders k⁰, k², k⁴ (1, 2, 3 structures) and solves "W·(gauge vector) = 0" for
the coefficients. The G3b scan draws 20000 random (a, L₁, L₂, M₁, M₂, M₃), half with a = 0 exactly,
keeps the dynamically stable ones (all ω² ≥ 0 on k ∈ [0, 3]), and looks for h = ±2 gapless with
h = 0 or ±1 gapped.

## Ground truth & validation

All four validations pass before any G-number is read (run-2026-10-27.txt, "== V0"):

| Gate | Known answer | Got |
|---|---|---|
| V0a | isotropic vector: L₁k² (×2, \|h\| = 1), (L₁+L₂)k² (×1, h = 0), Landau–Lifshitz §22 | exact match |
| V0b | Schur commutant dim 1 (l = 2), 2 (l = 0 ⊕ 2) | 1, 2 |
| V0c | Maxwell: 2 modes at ω = ck | reduced det k²(k−ω)²(k+ω)²/8: degree 4, ω² = k² |
| V0d | linearized GR (massless Fierz–Pauli): 4 gauge directions, 2 modes at ω = ck | gauge annihilated, orbit rank 4, det −k⁸(k−ω)²(k+ω)²/4: degree 4, ω² = k² |

V0c/V0d show the determinant-degree counting returns the textbook counts with this gauge-fixing
procedure.

## Key results

28/28 gates pass. Units: I = 1 in G4 (so c = 1); ω² is in units of (stiffness/I)·k².

| Gate | Result |
|---|---|
| G3a | I ω² = L₁k² + a (×2, \|h\| = 2); (L₁ + L₂/2)k² + a (×2, \|h\| = 1); (L₁ + 2L₂/3)k² + a (×1, h = 0). k = 0: all five = a. Third Landau–de Gennes term has the L₂ symbol. Step 22 confirmed. |
| G3b | With the general k⁴ terms the gap of every helicity is a. Scan: 4710 stable draws of 20000, **0 violations**; max h = 0/±1 gap when h = ±2 is gapless = 0.0. Step 24: L₂ = −2L₁ ⇒ c₀² = −L₁/(3I); L₂ = −3L₁/2 ⇒ c₁² = L₁/(4I). |
| G3c | 6-component hᵢⱼ + trace mass b(hₖₖ)²: k = 0 eigenvalues a (×5), a + 3b (×1). Only the trace gaps. |
| G4a | Spatial gauge, full symmetric Aᵢⱼ: orbit rank 3 (also at 5 random k̂); curl-curl annihilates it. Curl-curl on unit TT = −k², on unit transverse trace = +k² (opposite signs). With the sign that makes TT stable: reduced det 16k⁶(k−ω)²(k+ω)²(k²+ω²) → **3 modes: TT pair at ω² = k², scalar at ω² = −k²**. |
| G4a + R⁽³⁾ | R⁽³⁾ = kᵢkⱼAᵢⱼ − k²Aₖₖ is spatially gauge-invariant; imposed by a multiplier: det −32k¹⁰(k−ω)²(k+ω)² → **2 modes, ω² = k²** (the GR count). |
| G4b | Traceless gauge: orbit rank 3; projected curl-curl not invariant (residual −2√6k³/9 on the longitudinal-traceless component). Gauge-invariant isotropic potentials: dim 0 at k⁰, **dim 0 at k²**, **dim 1 at k⁴**: V = c·[2k⁴ Q·Q − 4k² \|kQ\|² + (k·Q·k)²]. Its eigenvalues: 0 on the 3 gauge directions, 2k⁴ on TT. Reduced det (32/3)k⁶(2k⁴ − ω²)² → **2 modes, ω² = 2k⁴, i.e. ω ∝ k²**. |

Equations, read aloud:
- I ω² = L₁k² + a — "I (the orientational inertia) times ω (omega, the angular frequency) squared
  equals L-one (the first gradient stiffness) times k (the wavenumber) squared plus a (the Landau mass
  coefficient)."
- ω² = −c²k² — "ω squared equals minus c (the wave speed) squared times k squared": a negative ω²
  means the amplitude grows as e^{ckt} ("e to the c k t") instead of oscillating.
- R⁽³⁾ ∝ kᵢkⱼAᵢⱼ − k²Aₖₖ = 0 — "R-three (the linearized spatial scalar curvature) is proportional to
  k-i k-j A-i-j minus k squared times A-k-k (the trace), and is set to zero."
- V = 2k⁴ Q·Q − 4k²|kQ|² + (k·Q·k)² — "V (the potential) equals two k to the fourth Q dot Q, minus
  four k squared times the squared magnitude of k contracted with Q, plus k Q k squared."
- ω² = 2k⁴ — "ω squared equals two k to the fourth", so ω ∝ k² ("ω is proportional to k squared").

## Interpretation

What the numbers show (rigorous register, algebra validated by V0):
1. **Steps 22–24 hold.** For any local, isotropic, rotation-analytic theory of a tensor order
   parameter, h = 0 and ±1 share the h = ±2 gap (Schur, V0b; checked explicitly through k⁴). No choice
   of constitutive constants leaves only the two helicity-2 modes. A tensor substrate *as an ordinary
   medium* has three extra polarisations, all gapless when h = ±2 is.
2. **Fix-forward 2026-10-27 (item #17, files/R1-adversary.md obj 6, 9):** "only way out" is too
   strong. Within isotropic theories with all components dynamical, the ways out are gauge
   redundancy **or** a constraint (the R⁽³⁾ multiplier below) **or** Dubovsky-type tuned corners
   (literature-4 #14: Dubovsky §3.2, m₀ = 0, m₂ = 0 leaves only 2 massless TT, but m₂ = 0 is zero
   shear stiffness). Lattice anisotropy (cubic: l = 2 → E + T₂) also escapes Schur at the price of
   direction-dependent speeds (not tested here). The kinetic metric used here, Frobenius Ȧ·Ȧ, is the
   λ = 0 member of the Hořava family KᵢⱼKⁱʲ − λK² ("K i-j K i-j minus λ (lambda) K squared"; GR's
   DeWitt value is λ = 1); the ω² = −c²k² scalar below is the projectable-Hořava IR scalar at
   λ = 0, a known result, not a sharpening. The λ dependence is run in the addendum
   "Hořava λ scan". Original text follows.
   **Gauge redundancy is the only way out, and the spatial-only version is not enough — it is
   unstable.** Step 25 (G-b) said "3 modes: h = ±2 plus one scalar". The run sharpens that: the scalar
   has ω² = −c²k², a gradient instability at every k, because the curl-curl gives the transverse trace
   the opposite sign to TT. This is the linearized form of GR's conformal-mode sign. So G-b without the
   scalar constraint is not "an extra polarisation"; it is an exponentially growing mode.
3. **Adding R⁽³⁾ = 0 removes it and gives exactly 2 modes at c** — the GR count, matching V0d. In GR
   that constraint comes from time reparametrisation (the lapse). So the route reaches GR's mode
   content only by importing both GR redundancies.
4. **The traceless gauge gives 2 modes but not at c.** (Fix-forward #17, adversary obj 10: this is the Xu-type traceless/vector-charge gauge — Xu cond-mat/0602443, continuum limit in Gu–Wen 0907.1203 — not Pretko-type; Pretko 1702.07613's gauge is Aᵢⱼ → Aᵢⱼ + ∂ᵢ∂ⱼα with 5 modes. G4b is a reproduction of a known ω ∝ k² result.) No two-derivative gauge-invariant
   potential exists; the lowest is four-derivative, unique up to scale, and gives ω ∝ k². The theorist's
   conjecture holds within the class tested.

What the numbers do *not* show:
- That the substrate's order parameter is a tensor, has inertia, or that coherent reorientation is a
  gauge redundancy (gaps G8, G9, G10 for Chazz). These are inputs here, not results.
- Where the R⁽³⁾ constraint would come from in the substrate. It was imposed by hand.
- G4b uniqueness beyond parity-even, isotropic, local, quadratic potentials through k⁴ (k⁶ and
  parity-odd terms not searched). I don't know whether the ω ∝ k² result is published. (Fix-forward #17: it is — Xu 2006 soft ω ~ k²; Gu–Wen 2009 vector-constraint models.)
- G5 (a non-conserved source radiating into h = 0, ±1) was not run; the Law 5 tie (Step 27) is untested
  here.
- Nothing about Weinberg–Witten, preferred-frame bounds, or the ordered nematic phase.

## ## Canon disposition

None. Calculations do not change canon. Bearing reported to the lead, not acted on: result 2 means
a tensor-order substrate needs the scalar constraint (or full Lorentz/diffeomorphism invariance) to be
stable; `content/framework/alignment-laws.md:123-127` (Law 5 source conservation unestablished) stays
load-bearing via Step 27 and is untested until G5.

## Reproduce

```
cd calculations/tensor-substrate-modes
python3.11 tensor_substrate_modes.py   # needs sympy (not in requirements.txt), numpy, scipy
```

## Independent reproduction (validator-2, item #16)

PRE-REGISTERED 2026-10-27, before the validator's run. Script `validate_tensor_modes.py`
(numpy only; seed 16016). Route differs from the calculator's on purpose: random k directions
(never ẑ), 9-dim index space with projectors instead of a hand basis, signed helicity from the
rotation generator about k̂; gauge variants by integrating out the shift Nᵢ exactly (kinetic form
becomes |P⊥Ȧ|², P⊥ the projector off the gauge orbit), so modes are the spectrum of the potential
on the orbit complement (and on R⁽³⁾ = 0), a dimension count rather than deg_ω det; G4b by Schur on
the TT pair (any invariant is f(k)·P_TT) plus a polynomial-fit test of k²ⁿP_TT; Schur validated by
an exact icosahedral-group average; scan extended to k⁶. Validation first: W0a Landau–Lifshitz
vector, W0b Maxwell by the same projection route, W0c helicity labels of known tensors, W0d Schur.
Compared against the Key results above; tolerance 1e-10 absolute on O(1) quantities (float64
round-off ~1e-15). **Mismatch = any Key-results branch, multiplicity, helicity, mode count or
dispersion differing beyond tolerance, or a fitted invariant at k⁰/k².** The scan's stable-draw
count is not expected to match (different distribution and k-order).

**Result (run-2026-10-27-validate.txt, 23/23 gates; `/opt/homebrew/bin/python3.11
validate_tensor_modes.py`).** Match on every Key-results row, within 1e-10:
- W0 validation of the route: Landau–Lifshitz vector branches, Maxwell 2 modes at ω² = k² by orbit
  projection, helicity labels 2/1/0 of e₊e₊, sym(e₊k̂), 3k̂k̂ − 1, and the icosahedral group (order 60)
  giving commutant dimensions 1 (l = 2) and 2 (l = 0 ⊕ 2).
- G3a branches, multiplicities 2/2/1 and |h| = 2/1/0 at 20 random (k̂, a, L₁, L₂, k); third LdG term =
  L₂ symbol; k = 0 all five = a. Step 24: c₀² = −0.300000000000 = −L₁/3, c₁² = 0.225000000000 = L₁/4
  (L₁ = 0.9). G3c: a (×5), a + 3b (×1).
- G3b scan through k⁶ (calculator: k⁴): 800 stable of 4000 draws, 0 violations (largest h = 0/±1
  ω² at k = 10⁻⁴ when h = ±2 gapless: 3.25e-8, i.e. the k² term, no gap). Stable count is not
  comparable to the calculator's 4710/20000 (different distribution), as pre-registered.
- G4a: orbit rank 3, curl-curl annihilates it; spectrum on the 3-dim orbit complement, with the
  TT-stable sign: ω²/k² = +1 (×2, |h| = 2) and −1 (×1, h = 0). With R⁽³⁾ = 0 (gauge-invariant): 2 modes,
  |h| = 2, ω² = k².
- G4b: orbit rank 3; complement = the TT pair; |⟨e₀|P_T S P_T|orbit(ξ = k̂)⟩|/k³ = 0.544331053952 =
  2√6/9 (magnitude of the calculator's residual; sign is convention). Polynomial-fit residual of
  k²ⁿP_TT on traceless tensors: 0.774 (k⁰), 0.162 (k²), 1.1e-15 (k⁴) — so no invariant at k⁰ or k², one at
  k⁴, unique up to scale by Schur on the TT pair. The calculator's V equals 2k⁴P_TT and annihilates
  the orbit; modes ω² = 2k⁴.
Also re-ran the calculator's script: output identical to run-2026-10-27.txt (diff below the header).

Read aloud: "k to the 2n times P-TT (the transverse-traceless projector)"; "ω (omega) squared over
k squared equals plus one, twice, and minus one, once".

What this does not show: the same limits as the calculator's record — the G4b uniqueness argument
covers local, isotropic, parity-even quadratic potentials (now through every order, by the
projector argument, but not parity-odd); nothing on G5, the source of R⁽³⁾, or the substrate
identifications (G8–G10).

## Addendum: Hořava λ scan (item #17, calculator-2)

PRE-REGISTERED 2026-10-27, before the run. Prompted by files/R1-adversary.md obj 9 and validator-2's
#16 note: the G4a scalar sign may hinge on the kinetic metric. Question: in the G4a setup (full
symmetric Aᵢⱼ, spatial gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ, shift Nᵢ, curl-curl potential), with the kinetic
term replaced by the Hořava/DeWitt form

  𝓛_kin = ½ (KᵢⱼKᵢⱼ − λ K²),  Kᵢⱼ = Ȧᵢⱼ − ∂ᵢNⱼ − ∂ⱼNᵢ,  K = Kₖₖ

(read aloud: "script L kin equals one half of K i-j K i-j minus λ (lambda) K squared; K i-j equals
A-dot i-j minus ∂-i N-j minus ∂-j N-i; K is the trace K k-k"), what are the sign of ω² and the sign
of the kinetic coefficient of the scalar mode as functions of λ, and does the TT pair depend on λ?

Method (`horava_lambda_scan.py`, sympy exact in λ, numpy check): k ∥ ẑ, 6 symmetric components
(Frobenius-orthonormal basis), shift integrated out exactly (Schur complement over N, valid where
the N-block is invertible), modes = generalized eigenproblem C x = ω² G_eff x on the complement of the
gauge orbit; curl-curl sign fixed so TT has ω² = +k² (as in G4a). λ = 1, where the N-block is singular,
is treated separately: there the longitudinal shift drops out (an extra redundancy), and the R⁽³⁾ = 0
multiplier count is repeated.

Gates:
- **H0 (validation).** λ = 0 reproduces G4a exactly: TT ω² = k² (×2), scalar ω² = −k² (×1), 3 modes
  (run-2026-10-27.txt and run-2026-10-27-validate.txt). Refuted otherwise.
- **H1.** TT ω² is independent of λ (λ enters only through the trace). Refuted if it varies.
- **H2 (the question).** Scalar ω²(λ)/k² and kinetic coefficient G_eff(λ) on the scalar, exact in λ.
  Prediction from the literature, recalled not sourced (Blas–Pujolas–Sibiryakov 2009; Koyama–Arroja
  2009; Sotiriou 2010, via the adversary's [memory]): ω²/k² = −(λ−1)/(3λ−1), i.e. gradient-unstable
  for λ < 1/3 and λ > 1, ghost (negative kinetic coefficient) for 1/3 < λ < 1. **Refuted if the run's
  rational function differs.** Reported either way; this is a reproduction of a known result, not a
  new one.
- **H3.** λ = 1 (DeWitt/GR value): count modes with and without the R⁽³⁾ = 0 multiplier. Expectation
  (not a gate on correctness, the run decides): 2 modes at ω = ck with the constraint.

**Result (run-2026-10-27-lambda.txt, 11/11 gates; `/opt/homebrew/bin/python3.11
horava_lambda_scan.py`).**
- H0 PASS: λ = 0 gives TT ω² = k² (×2) and scalar ω² = −k², 3 modes — G4a reproduced by an
  independent construction (Schur complement over N, plus det-degree cross-checks at λ = 0, ½, 2).
- H1 PASS: TT ω² = k², kinetic coefficient 1, independent of λ.
- H2 PASS: scalar ω²/k² = −(λ−1)/(3λ−1) exactly ("ω squared over k squared equals minus λ minus one
  over three λ minus one"), kinetic coefficient (3λ−1)/(λ−1); residual against the recalled
  projectable-Hořava form 0. Table from the run:

| λ | ω²/k² | kinetic coeff. | reading |
|---|---|---|---|
| −1 | −0.5 | 2 | gradient-unstable |
| 0 (Frobenius, the G4a run) | −1 | 1 | gradient-unstable |
| ¼ | −3 | ⅓ | gradient-unstable |
| ½ | 1 | −1 | ghost |
| ⅔ | 0.333 | −3 | ghost |
| 0.9 | 0.0588 | −17 | ghost |
| 1.1 | −0.0435 | 23 | gradient-unstable |
| 2 | −0.2 | 5 | gradient-unstable |
| 10 | −0.310 | 3.22 | gradient-unstable |

  λ = ⅓ and λ = 1 are singular in this method and excluded from the table.
- H3 PASS (λ = 1, DeWitt/GR): the longitudinal shift block S^T G S loses its N_z entry. Without the
  R⁽³⁾ multiplier, det = −32k⁶ω²(k−ω)²(k+ω)²: two TT modes at ω = ck and a scalar at ω² = 0 (the
  λ → 1 limit of the formula; not propagating). With the multiplier the system is degenerate
  (det = 0); the null vector is N_z with the multiplier, because at λ = 1 the N_z equation
  (−2kω times the transverse trace) and R⁽³⁾ (−k² times the transverse trace) constrain the same
  variable. Fixing N_z = 0 (gauge choice) leaves det = −8k⁸(k−ω)²(k+ω)²: 2 modes at ω = ck, the GR
  count. Control: the same procedure at λ = 0 reproduces G4a's 2 modes at k².
- Numeric generalized-eigenvalue check at 20 random λ: max |diff| = 8.88e-16.

Deviation from the pre-registration: the first λ = 1 + R⁽³⁾ run returned det = 0 (H3 FAIL, uncaptured).
The null-vector print and the N_z = 0 fix were added before the captured run. The H3 expectation was
pre-registered as "not a gate on correctness".

**Reading (fix-forward of interpretation item 2).** The G4a scalar instability is the known
projectable-Hořava IR scalar at λ = 0, reproduced here for every λ: gradient-unstable for λ < ⅓ and
λ > 1, a ghost for ⅓ < λ < 1, and non-propagating (ω² = 0) at the GR value λ = 1, where the momentum
constraint already removes it. So "spatial gauge alone is not enough" holds for every λ ≠ 1; at λ = 1
the kinetic term is GR's own. This reproduces a known result (Hořava-gravity literature, cited from
memory in the pre-registration and not opened by the calculator); it is not a new finding. The
"linearized form of GR's conformal-mode sign" sentence in item 2 is not supported by this run and
should be read as withdrawn.

What this does not show: anything about the non-projectable (lapse-dependent) Hořava extension, the
λ flow under renormalization, or where λ, R⁽³⁾ or the shift would come from in the substrate.


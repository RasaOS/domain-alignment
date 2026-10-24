---
topic: phason-elastic-ratio
title: "The icosahedral phason ratio K2/K1 — a computed stability window, an open target the framework does NOT predict"
question: "Icosahedral quasicrystals have two independent phason elastic constants K1,K2. From the icosahedral character table, what is the dimensionless positive-definiteness (stability) window on K2/K1, where does the measured value sit, and does Alignment Theory predict it?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (run). Direct follow-up to calculations/phason-elasticity-and-dynamics, which named this calc (icosahedral-phason-elastic-tensor) as the discriminating next test and flagged that any measured K2/K1 must be sourced, not memorised."
scripts: [phason-elastic-ratio.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "icosahedral group |I| = A5 = 60; two 3D irreps T1,T2 related by the golden-ratio Galois automorphism sqrt5 -> -sqrt5"
  - "character table (E,C5,C5^2,C3,C2): T1=(3,tau,-1/tau,0,-1), T2=(3,-1/tau,tau,0,-1), G=(4,-1,-1,1,0), H=(5,0,0,-1,1); class sizes 1,12,12,20,15"
  - "phason gradient W lives in T1(x)T2 = G (+) H (4 (+) 5 = 9); exactly TWO icosahedral phason invariants (the two channel norms) => 2 independent phason constants"
  - "5 i-QC elastic constants total = 2 phonon (Lame) + 2 phason (K1,K2) + 1 phonon-phason coupling (established in the prior phason calc)"
  - "stability = positive-definiteness of the phason acoustic (Legendre-Hadamard) matrix M_jl(q)=C_ijkl q_i q_k on rank-1 gradients W_ij=q_i w_j"
  - "CITED (experimental, NOT a gate): i-AlPdMn K2/K1 ~ -0.52; i-QCs sit in ~ -0.3..-0.6 (de Boissieu group; recalled, needs primary-source check)"
verdict: "K2/K1 is a GENUINE dimensionless target with a COMPUTED O(1) stability window bracketing 0 and containing the measured ~ -0.5; the framework does NOT predict its value. Built from first principles: the icosahedral character table gives T1(x)T2 = G (+) H, hence exactly 2 phason invariants; positive-definiteness of the phason acoustic matrix on rank-1 gradients gives the window. In the symmetric convention (K2 = coefficient of the P_H - P_G channel-splitting invariant) the window is -1 < K2/K1 < 9/7, with the boundaries verified to be exactly where the minimum acoustic eigenvalue crosses 0 (lower from the 5-fold H-channel b>0; upper widened by the G-channel never being purely reached, max weight 8/9). 'K2/K1' is CONVENTION-DEPENDENT (only two invariants exist, so any K2 is a combination of the two channel norms); the literature quote 'roughly -3/4 < K2/K1 < 3/2' is a DIFFERENT choice of the second invariant (endpoint ratio -9/7 here vs -2 there), not a rescaling — the same KIND of object (an O(1) window bracketing 0), not the same numbers. The basis-free, convention-INDEPENDENT content is the channel eigenvalue spectrum: G-channel weight in [0, 8/9], H-channel weight in [1/9, 1] over the sphere. Icosahedral symmetry fixes the NUMBER of constants (2), not the RATIO; Alignment Theory's harmonic 'divide the cycle' law selects which reciprocal vectors exist and gives a diffusive phason but pins no coarse-grained stiffness ratio. To make K2/K1 a prediction the framework would need an internal-sector variational/closure principle (a specific substrate microstructure + phason free energy) it does not currently contain. This calc makes the target well-posed; it does NOT answer it. Scale-freedom wall unbroken; over-credit temptation (claiming a hit) explicitly declined."
register: "rigorous (icosahedral character-table construction + acoustic positive-definiteness, all computed & gated) for the stability window and the number-of-constants; the measured K2/K1 is a CITED experimental input (provenance-flagged); the framework read is interpretive"
---

# The icosahedral phason ratio K2/K1

## Question

Icosahedral quasicrystals have **two** independent phason elastic constants
K1, K2 (the full five i-QC constants = 2 phonon Lame + 2 phason K1,K2 + 1
phonon-phason coupling). The prior calc `phason-elasticity-and-dynamics` named
K2/K1 as the one **discriminating, dimensionless** phason handle and asked for
this follow-up: derive the phason elastic structure from the icosahedral
character table, get the positive-definiteness window bounding K2/K1, locate the
measured value, and answer honestly whether Alignment Theory predicts it.

## Key results

- **The 2-constant structure is derived, not assumed.** Built the icosahedral
  rotation group (order 60) in **both** 3D irreps — physical T1 and perp T2,
  synchronised element-by-element via the golden-ratio Galois automorphism
  `sqrt5 -> -sqrt5` (a 72 deg turn maps to a 144 deg turn). The phason gradient
  `W_ij = d_i w_j` lives in `T1 (x) T2`, which the character table decomposes as
  **G (+) H = 4 (+) 5 = 9** (gated). Exactly **two** icosahedral invariants (the
  two channel norms) ⇒ exactly **2** phason constants. All group/character/
  projector facts are computed and gated (|G|=60, class sizes 1·12·12·20·15,
  Tr P_G=4, Tr P_H=5, P_G+P_H=I).

- **A real, computed stability window.** Positive-definiteness of the phason
  **acoustic** (Legendre–Hadamard) matrix `M_jl(q)=C_ijkl q_i q_k` on rank-1
  gradients `W_ij=q_i w_j`, scanned over the sphere (high-symmetry axes + 40k
  Fibonacci points), gives — in the symmetric convention where K2 multiplies the
  `P_H - P_G` channel-splitting invariant —

  > **−1 < K2/K1 < 9/7  (≈ 1.2857)**

  with both boundaries **verified to be exactly where the minimum acoustic
  eigenvalue crosses zero** (min eig > 0 just inside, < 0 just outside each end).
  The lower bound is the pure H-channel condition (b>0, reached on a 5-fold
  axis); the upper bound is widened past the naive |K2|<K1 because the pure
  G-channel is **never** reached on a rank-1 gradient (max G-weight 8/9).

- **The convention-free content (the robust deliverable).** "K2/K1" is only
  defined relative to a chosen second invariant, and there are only two
  invariants, so any "K2" is a combination of the two channel norms — different
  textbook normalisations (Bak / Ding–Yang–Hu–Wang / Fan) give different numeric
  windows. The **basis-free** facts, gated here, are the channel eigenvalue
  spectra over the sphere:

  > **G-channel weight ∈ [0, 8/9]  ·  H-channel weight ∈ [1/9, 1]**

  The commonly-quoted **"roughly −3/4 < K2/K1 < 3/2"** is a **different choice of
  the second invariant**, not a mere rescaling of this one (the endpoint ratio
  differs — −9/7 here vs −2 there) — but it is the **same *kind* of object**: an
  O(1)-wide window bracketing 0. Only the channel spectrum above is
  convention-robust.

- **Measured value (CITED, not gated as a prediction).** i-AlPdMn **K2/K1 ≈
  −0.52**; i-QCs generally sit in **−0.3 … −0.6** (de Boissieu group, diffuse-
  scattering / MD fits). These are **experimental inputs**, printed `[CITED]`.
  **Provenance caveat** (carried from the prior calc's verifier): these decimals
  are recalled from the literature and must be checked against the primary source
  before durable quantitative use. The one thing gated is structural: −0.52 lies
  **inside** the computed window — and inside the literature-normalisation window
  (−3/4, 3/2) too, so the conclusion is convention-robust.

## Interpretation

**K2/K1 is a genuine, well-posed dimensionless target with a computed stability
window and a measured value ≈ −0.5 — and the framework does NOT predict it.**

Icosahedral symmetry (which the framework *imports* when it treats an i-QC) fixes
the **number** of independent phason constants (2), a real structural fact. It
does **not** fix the **ratio**: K2/K1 is a free material parameter set by
microscopic energetics (which tile flips cost what), bounded only by the
positivity window computed here. Alignment Theory's "only harmonics that divide
the cycle persist" law selects *which* reciprocal-space vectors exist (the tiling
/ diffraction module) and yields a diffusive phason; **neither statement pins a
coarse-grained elastic-stiffness ratio**. To turn K2/K1 into a prediction the
framework would have to supply an internal-sector variational / closure principle
— a specific substrate microstructure plus a phason free energy — that it does
not currently contain.

So this calc does exactly what the prior one asked for: it makes the target
**well-posed** (a computed, dimensionless window bracketing the measured value),
it does **not** answer it. The honest output is "here is the number to aim at and
the box it must live in," not a framework hit.

### Over-credit guard (explicit)

The tempting over-claim is "the framework's harmonic/symmetry structure predicts
K2/K1." It does not — symmetry gives the *count* (2), not the *value*. A second
temptation is to present −1 < K2/K1 < 9/7 as *the* stability window; it is the
window **in a stated convention**, and the convention-free content is the channel
spectrum [0,8/9] / [1/9,1]. Both temptations are declined in the script's printed
verdict. This continues the domain's scale-freedom line: even a *dimensionless*
ratio is out of reach without a microscopic mechanism the framework doesn't have.

## Reproduce

```
python3 calculations/phason-elastic-ratio/phason-elastic-ratio.py
```

Deterministic (fixed RNG seed for the homomorphism spot-check; the physics scan
is a fixed Fibonacci grid + exact high-symmetry axes), numpy only, no network.
Every gate touches a computed object (group order, characters, projector traces,
acoustic-eigenvalue crossings, channel-weight extrema); cited experimental values
are printed `[CITED]` and are not wrapped in gates.

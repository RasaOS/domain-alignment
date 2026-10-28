---
title: "Flavor Alignment: Resolving θ₂₃ in the Noncommutative Standard Model"
element: rasa.domain.alignment
layer: core/framework
pillar: Research mathematics
sources: [flavor-mixing-2026-07-02]
---

# Flavor Alignment

*On the Limits of Spectral Geometry in Determining Flavor Mixing —
the alignment principle's publication-grade physics instance*

The paper: the finite spectral triple of the Standard Model
geometrizes fermion **mass spectra** but does not, in the presence of
degeneracies, fix the relative **orientation** of generation
subspaces. One mixing angle — the atmospheric angle θ₂₃ — is exactly
such an orientation, and the alignment operator is the operator that
acts on it (§4 states the corrected status: the value is fixed as a
consistency construction against the measured angle, not derived). Repo:
`github.com/ChazzCoin/Yukawa-Emergence`.

---

## 1. The setting

- Sector Hermitians H_f = Y_f Y_f† (f ∈ {e, ν, u, d}): eigenvalues =
  mass spectra; **relative orientation of eigenbases = mixing
  matrices** (U_PMNS = U_e†U_ν).
- The NCG axioms (order-zero, first-order, reality) determine spectral
  data but not orientations inside degenerate eigenspaces.

## 2. Theorem 1 — the residual orientation obstruction

Whenever the effective neutrino Hermitian H_ν admits a two-dimensional
eigenspace E (exact or approximate — e.g. seesaw scenarios with
rank-one heavy Majorana masses), rotations R(θ) within E:

- leave H_ν, the spectral triple, and the spectral action invariant
  (all axioms intact — the freedom is *invisible* to spectral
  geometry);
- act nontrivially on the PMNS matrix: θ₁₂ and θ₁₃ unchanged, **θ₂₃
  shifts by θ**.

If neutrinos are Majorana, the same freedom acts on the mass matrix as
m_ν → R m_ν Rᵀ; a supplied m_ν (not only H_ν) can fix the angle.

So the finite spectral triple contains an unfixed SO(2) degree of
freedom in the μ–τ plane — *the* structural reason θ₂₃ persists
undetermined across operator-first constructions, seesaw deformations,
and basis-independent selection principles. (Numerically: a
geometry-weighted kernel construction produces the 1⊕2 block structure
dynamically, and the seesaw does not lift it — the obstruction is
generic, not an artifact.)

## 3. Theorem 2 — uniqueness of the alignment operator

Under the NCG constraints (commutant of the algebra, Dirac-stability,
spectral compatibility, first-order preservation), the space of
admissible operators collapses: nonlinear terms alter spectra, mixed
monomials fail first-order. The **unique minimal relational operator**
capable of breaking the residual SO(2) is the linear combination

```
A = αH_e + βH_ν        (up to real scaling)
```

Inside E, H_ν|_E ∝ 𝟙 (blind to orientation) while H_e|_E is
nondegenerate (m_μ ≠ m_τ) — so A|_E selects a preferred μ–τ eigenbasis.
At exact degeneracy (H_ν|_E ∝ 𝟙) β drops out and A's eigenbasis in E is that
of H_e; that selection is parameter-free and is excluded by NuFIT 6.0
(`calculations/flavor-sector-modifications/`).
Status, per the paper: a **minimal relational postulate**, not a
consequence of the spectral action — analogous to gauge fixing in an
internal multiplicity space; diagnostic, not dynamical; no new degrees
of freedom.

## 4. Theorem 3 — the alignment energy functional and θ₂₃

Define the misalignment (commutator) functional on E:

```
𝓔(θ) = ‖[H_e, R(θ)H_νR(θ)†]‖²
```

Its exact behavior, read off the operators:

- Real-analytic and π-periodic; it **vanishes iff** H_e and
  R(θ)H_νR(θ)† commute — i.e. iff the two sectors are **simultaneously
  block-diagonal** in the μ–τ plane. That configuration is the
  **co-diagonalized** one: U_e and U_ν share the μ–τ basis, so the μ–τ
  block of U_PMNS = U_e†U_ν is trivial and **θ₂₃ → 0**. The global
  minimum of 𝓔 is therefore the **aligned (minimal-mixing)**
  configuration.
- Under Theorem 2's exact premise H_ν|_E ∝ 𝟙, the rotation R(θ) acts
  trivially on H_ν (a scalar is rotation-invariant), so 𝓔(θ) is
  **θ-independent — flat**: on the exact degeneracy the functional
  selects **nothing**. A gradient appears only once the neutrino block
  is (weakly) non-degenerate, and then argmin 𝓔 → the co-diagonalized
  corner, θ₂₃ → 0.

So 𝓔 on its own does **not** derive near-maximal atmospheric mixing: on
the exact obstruction it is flat, and once it has a slope its minimum is
the aligned corner (θ₂₃ → 0) — the opposite of the observed ≈49°.

**What fixes θ₂₃ in the implementation** (`github.com/ChazzCoin/Yukawa-Emergence`,
source audit → `calculations/flavor-transport/`): the quantity the code
relaxes is a **phase-harmonic misalignment energy** on the divisor-360
circle (the code's ℤ₃₆₀ engineering modulus for the lepton phases, not
flavor space's own cycle), E = Σₙ wₙ(1 − cos(n·Δφ)) — a circle-alignment
penalty, not the
commutator 𝓔 — and the atmospheric angle is then selected by **scoring
against the measured value**: `pmns_score(…, target=(θ₁₂,θ₁₃,θ₂₃) =
(33.4°, 8.6°, 45.0°))` ranked by closeness, with a cost
c₂₃ = w₂₃((θ₂₃ − 49°)/σ)². θ₂₃ ≈ 45–49° enters as a **phenomenological
target**, not as an argmin output; run without that target, the emergent
construction yields **small, CKM-like** θ₂₃ (≈ 3–5°).

**Status (corrected — v0.20.1 source audit).** §4 is a **consistency /
fit construction**: given the measured atmospheric angle, the alignment
operator A = αH_e + βH_ν (Theorem 2) supplies the μ–τ degree of freedom
on which that angle lives, and the pipeline selects the configuration
reproducing it. It is **not** a parameter-free derivation of
near-maximal θ₂₃ — the misalignment functional's own minimum is minimal
mixing. The structural results are **unchanged**: Theorem 1's SO(2)
obstruction is real and Theorem 2's operator is its unique linear
resolver; only the earlier "the minimum sits at near-maximal mixing"
reading of Theorem 3 is **withdrawn**. Full test + code audit:
`calculations/flavor-transport/` (five gates + `CODE-AUDIT.md`).

## 5. Stability — surgical, not disruptive

Under alignment: θ₁₂ and θ₁₃ invariant (rotation acts only on μ–τ);
all mass spectra and hierarchies unchanged (unitary conjugation);
Δm² unchanged; CKM matrix and Jarlskog invariant untouched. The
mechanism modifies **only** the single degree of freedom the spectral
triple leaves undetermined.

## 6. The conceptual result

- **Masses arise from spectra; mixing arises from orientation.**
  Flavor is a two-part geometric structure: spectral determination of
  masses + orientational determination of mixing.
- The alignment mechanism is a **completion, not an extension**, of
  NCG: built solely from operators already in the triple; all axioms
  preserved; it resolves an ambiguity the spectral action is
  intentionally blind to.
- Emergent-geometry experiments (§8.3–8.4: frustrated 6-fold/5-fold
  phase couplings → graph Laplacian → three low-lying modes = an
  emergent 3D generation space) show the orientation ambiguity
  **persists** in operator-defined internal spaces generally — the
  alignment principle is needed whenever degenerate internal fibers
  arise, not just in one model.
- Scope honesty (per the paper): uniqueness is claimed among *linear
  relational* operators; the obstruction is *conditional but
  structural* (arises precisely for (near-)degenerate neutrino
  spectra — the phenomenologically relevant regime). Future
  directions: CP phases, other multiplicity structures, RG stability.

---

## Synthesis

This paper is the alignment principle landing in mainstream
mathematical physics: the same relational operator A = αH₁ + βH₂ that
[operator-system.md](operator-system.md) makes the center of the
Universal Alignment System here resolves a real open structural gap in
the noncommutative Standard Model — and the same variational move
(reality = the minimizer of a misalignment functional) is brought to
bear on a measured physical parameter (θ₂₃) as a consistency
construction (§4, corrected status). The broader spectral construction
it sits inside is [spectral-triple.md](spectral-triple.md).

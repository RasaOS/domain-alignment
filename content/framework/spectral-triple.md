---
title: "The Alignment Spectral Triple and the A-SM"
element: rasa.domain.alignment
layer: core/framework
pillar: Research mathematics
sources: [spectral-triple-notebook-2026-07-02]
---

# The Alignment Spectral Triple

*The full noncommutative-geometric construction — from divisor
projectors to the Alignment Standard Model (A-SM)*

The notebook's program: build a Connes-compatible spectral triple out
of the Alignment operators, verify every axiom, run the standard NCG
machinery (inner fluctuations → gauge + Higgs; spectral action →
Lagrangian), and land a complete geometric field theory in which
D₃₆₀ is load-bearing mathematics, not numerology.

---

## 1. The triple

**Geometric sector** (the divisor-projected circle):

- Algebra: A_geom = Alg(Ĉ₃₆₀, B̂_N, P̂_φ) — the **divisor projector**
  (harmonic filter), the **boundary projector**, and the
  **phase-coherence projector**; all idempotent, with the full
  alignment projection 𝒜̂ = Ĉ₃₆₀B̂_NP̂_φ.
- Hilbert space: H_geom = 𝒜̂·L²(S¹) = Span{|n⟩ : n ∈ D₃₆₀ ∩ D_N}.
- Dirac operator: D_geom = Φ̂ (the phase operator, Φ̂|n⟩ = n|n⟩ — the
  Dirac operator on S¹); grading γ|n⟩ = sgn(n)|n⟩.

**Internal (finite) sector** (flavor geometry):

- Flavor points **n_i = {1, 2, 5}**; H_F = Span{|1⟩,|2⟩,|5⟩};
  A_F = ℂ³ acting diagonally.
- Internal Dirac operator: **(D_F)_ij = κ^{|n_i − n_j|}** with
  **κ ≈ 0.24** — one geometric coupling setting the Yukawa
  *ordering* (magnitudes are fit by the VEV terms; see the §5 note).

**Product triple** (Connes product):

```
(A, H, D) = (A_geom ⊗ ℂ³,  H_geom ⊗ ℂ³,  Φ̂⊗1 + γ⊗D_F)
```

with J = complex conjugation on both factors.

> **Clarification (v0.20.5 — `calculations/dirac-selection/`).** `D_geom = Φ̂` is
> the **number operator** (`Φ̂|n⟩ = n|n⟩`): it *grades* the harmonics, it does not
> *select* them (its spectrum is the integers `n`, not the divisor set). The divisor
> selection is carried entirely by the **projector algebra** `A_geom = Alg(Ĉ₃₆₀, …)`
> — a diagonal input that commutes with `Φ̂` only *trivially*, the free-ring case
> flagged in [selection-rule.md §13](selection-rule.md) ("every diagonal mask
> trivially commutes"; independently reconfirmed — an *arbitrary* Fourier-diagonal
> mask commutes with the ring generator too, so `[P,H]=0` singles out nothing there).
> So the triple **postulates** `D₃₆₀` as input and passes the ten axioms *with* it;
> it does **not derive** the divisor structure from the Dirac operator — the divisors
> are the closed 360-cycle's own combinatorics (a function on `ℤ₃₆₀` can only have a
> period dividing 360; realizable periods = the divisors, multiplicity `φ(d)`, `Σ=N`).
> So the intro's "`D₃₆₀` is load-bearing mathematics, not numerology" holds in the
> sense of **a consistent input that survives the axioms**, not a structure the
> geometry itself selects — consistent with the v0.17.0 pivot (founding instance /
> engineering modulus). The §2 ten-axiom pass is unaffected.

## 2. The axiom checklist — all ten pass

Finiteness ✔ · faithful representation ✔ · reality (J², JD, Jγ signs →
**KO-dimension 1**) ✔ · first-order condition ✔ (diagonal A_F gives
[D_F,a]_ij = (a_i−a_j)D_ij, second commutator vanishes) · orientability
✔ · grading/evenness ✔ · regularity ✔ · compact resolvent ✔ ·
order-zero ✔.

> Nothing in the triple violates Connes' axioms. It is a fully valid
> (nonstandard) spectral triple, mathematically consistent.

The publication claim (per the notebook): *"You do not claim a new
physical theory. You prove the existence of a new class of spectral
triples."* — with a 10-section paper skeleton (definitions → per-axiom
theorems → inner fluctuations → spectral action) and a
remaining-work list that is formalization only (boundedness proofs,
*-algebra closure, the explicit Hochschild cycle).

## 3. Inner fluctuations: gauge and Higgs emerge

D_A = D + A + JAJ⁻¹ with A = Σaᵢ[D,bᵢ]:

- **Geometric side** → gauge fields: [Φ̂, a_geom] is the connection
  1-form; curvature F = [Φ̂,A] + A².
- **Internal side** → the Higgs: [D_F, A_F]_ij = (a_i − a_j)(D_F)_ij —
  the exact Connes–Lott mechanism; the Higgs is the internal
  fluctuation H, a 3×3 off-diagonal "alignment misfit" operator.
  **Open author question (Q7′ / Q12) — which H is meant:** the literal
  commutator [D_F, A_F] with real a_i is *antisymmetric*, not Hermitian.
  (i) *Single commutator:* H = i[D_F, A_F] (real VEVs a_i), Hermitian,
  off-diagonal; then **det H ≡ 0** (6e-18 numerically) and the cubic
  invariant vanishes. (ii) *General fluctuation:* H = Σ_k a_k[D_F, b_k]
  (self-adjoint), H_ij = c_ij(D_F)_ij with c Hermitian and zero diagonal;
  then det H = 2Re(c₁₂c₂₃c₃₁)κ⁸. The canon has not chosen between them
  (`calculations/flavor-sector-modifications/`).

## 4. Gauge group from the divisor lattice

Each divisor d = 2ᵃ3ᵇ5ᶜ (a≤3, b≤2, c≤1). The prime-decomposition
clusters were proposed to generate the full gauge structure. **Two of
the three factors hold; the color factor does not derive as stated**
(corrected v0.20.2 — see the note that closes this section):

> **Context note (v0.17.0).** The exponent box (a≤3, b≤2, c≤1) and the
> flavor points {1,2,5} are the **ℤ₃₆₀ founding-instance** structure
> (360 = 2³·3²·5), not a modulus-free abstraction. The surviving SU(2)_A
> depends specifically on **5 appearing to the first power** (c≤1 makes
> d↔5d a Z₂ doublet; a context modulus carrying 5² would give Z₃ and
> break it). So §4 rides on 360 as a fixed *founding-instance* modulus —
> a legitimate named context under v0.17.0, not the withdrawn universal
> claim; a different context modulus selects a different fiber structure.

- **SU(2)_A from the 5-fiber — holds (exact).** d ↔ 5d is a Z₂ doublet;
  σ₁ = T₅+T₅†, σ₂ = i(T₅−T₅†), σ₃ = [T₅,T₅†] close an **exact su(2)**
  (residual 0, machine precision). Orientation fix: the literal
  σ₃ = [T₅,T₅†] gives **[σ₁,σ₂] = −2iσ₃** (the sign as first written was
  flipped — su(2) either way).
- **U(1)_A from the global phase operator e^{iθΦ̂} — holds.**
- **SU(3)_A from the 2–3 lattice — NOT derived (aspirational).** The
  proposed seed — "T₂: d↦2d and T₃: d↦3d act as raising operators with
  [T₂,T₃] ≠ 0 → eight generators on a 3-dim rep" — is **refuted**. On the
  2-3 divisor box (which factorizes as ℂ⁴⊗ℂ³) **[T₂,T₃] = 0 exactly**
  (and [T₂,T₃†] = 0): all cross-prime structure is abelian. The honest
  Lie closure of the 2-3 grid is **su(2)(spin-1) ⊕ sp(2) ≅ so(5),
  dim 13** — structured and exactly closing, but **nothing selects
  su(3)**. The "A₂-root-lattice precursor" is exponent-space *geometry*,
  not gauge algebra.

So the structure the lattice actually derives is **U(1)_A × SU(2)_A**
(phase + 5-fiber); the color factor is an **open aspiration**, not a
lattice consequence:

```
G_A-SM = U(1)_A × SU(2)_A × [ SU(3)_A — aspirational, not derived ]
```

The coupling story rests on the same seed and is flagged with it: the
"divisor-class unification" g⁻² ∝ divisor multiplicities
(|D₃₆₀| = 24 → g ≈ 0.204 for a single sector; class partition
g₁⁻²:g₂⁻²:g₃⁻² = 12:1:6) presupposes the three-factor gauge structure
the color factor does not supply — so the 12:1:6 ratio is **conditional
on** an SU(3)_A that is not derived. (The notebook's flagged numerical
neighborhood — g ≈ 0.204, Cabibbo λ ≈ 0.224, κ ≈ 0.24 — is a
**coincidence, not a link** (audited, `calculations/coupling-coincidence/`,
v0.20.3): the three sit in disjoint sectors — gauge (g = 1/√24, an integer
divisor count), lepton flavor (κ ≈ √(m_μ/m_τ), a mass-ratio fit), and
quark mixing (λ = sin θ_C, a measured input the lepton-only
one-generation triple cannot even produce) — with no mechanism connecting
them; a cluster this tight (≈18% span) is a ~1-in-10 null event.)

> **Correction (v0.20.2 — computation + source audit).** §4's original
> "[T₂,T₃] ≠ 0 → emergent SU(3)_A" is **withdrawn**: [T₂,T₃] = 0 exactly
> (2-3 box closure = su(2)⊕sp(2) ≅ so(5), dim 13), validated in
> `calculations/triad-first-tests/`. A source audit of the implementation
> (`.../triad-first-tests/CODE-AUDIT.md`, repo
> `github.com/ChazzCoin/Yukawa-Emergence`) found **no raising-operator
> machinery at all** — the repo's divisor operators are diagonal
> projectors (which commute), its flavor algebra is *"commutative … no
> explicit SU(3) yet,"* and the only SU(3) present is a standard hardcoded
> Gell-Mann set. **SU(2)_A (5-fiber) and U(1)_A (phase) stand**; the σ₃
> orientation is fixed. The §2 ten-axiom pass is **unaffected** (separately
> code-verified: first/zero-order conditions to machine zero).

## 5. The A-SM Lagrangian

The spectral action S = Tr f(D_A²/Λ²) + ⟨Ψ, D_AΨ⟩ (exact
Connes–Chamseddine form) expands by heat kernel into:

```
𝓛_A-SM = 𝓛_geom + 𝓛_gauge + 𝓛_H + 𝓛_f + 𝓛_Y
```

- **Geometric:** 𝓛_geom = C_geom Σ_{n∈D₃₆₀} n² — the resonance energy
  of the harmonic tower (cosmological-term analogue).
- **Gauge:** −¼Σ g_j⁻² Tr(F_j²) for B_μ, W_μⁱ, G_μᵃ.
- **Higgs:** 𝓛_H = |D_μH|² − μ²Tr(H²) − λTr(H⁴). For H a traceless 3×3
  (κ-power of each term = κ^{2|nᵢ−nⱼ|}; Δᵢⱼ = (aᵢ−aⱼ)_vev):
  **Tr(H²) = 2[Δ₁₂²κ² + Δ₁₃²κ⁸ + Δ₂₃²κ⁶]** (reading (i), Δᵢⱼ = aᵢ−aⱼ; under
  reading (ii), Tr(H²) = 2Σ|c_ij|²κ^{2d_ij} with d_ij = |nᵢ−nⱼ|) and
  **Tr(H⁴) = ½Tr(H²)²** (Cayley–Hamilton) — a pure function of Tr(H²),
  with **no independent triadic term** (corrected; see the §5 note). VEV
  analysis → |a₁−a₂| ≪ |a₁−a₃|, |a₂−a₃|; v ≈ |a₁−a₂|·κ. **Reading-dependent
  (open, Q7′ / Q12):** under (i), with Tr(H⁴) = ½Tr(H²)² and det H ≡ 0 the
  potential depends on Tr(H²) alone, so the VEV direction is **flat** and the
  hierarchy |a₁−a₂| ≪ … is an input, not an output of V. Under (ii) with a
  cubic det-H term, the extremum is the **democratic** direction
  |H₁₂| = |H₂₃| = |H₁₃| = 1/√6 (0.40824829), independent of κ. Keeping the
  constrained symmetric reading Δᵢⱼ = aᵢ−aⱼ, the det-H extremum gives
  |a₁−a₂| : |a₂−a₃| : |a₁−a₃| = 1 : 23.18 : 24.18 at κ = 0.24, which
  reproduces the stated hierarchy, but the resulting masses miss both lepton
  ratios (relative deviation 5.29) (`calculations/flavor-triple-candidates/`,
  `calculations/flavor-sector-modifications/`).
- **Fermion masses:** M_f = D_F + H_vev → eigenvalues
  m₃ ≈ 1+κ(1+α₁), m₂ ≈ 1−κ(1+α₁), m₁ ≈ 1−κ⁴(1+α₃)²−κ⁶(1+α₂)²
  (heavy/mid/ultra-light) — the *ordering* from κ, the *magnitudes* fit
  by the α VEV terms (corrected; see the §5 note).
- **Mixing:** θ₁₂ ≈ κ(1+α₁)/2 (largest), θ₂₃ ~ κ³, θ₁₃ ~ κ⁴ — the SM
  mixing *ordering* from κ, but **CKM-sized** (small), so it misses the
  large near-maximal PMNS angles (cf. `flavor-transport/` Test H). The
  CP phase δ ≈ φ₁₂+φ₂₃−φ₁₃ is a sum of **three free VEV phases**. (Earlier
  "claimed outputs" m₃ ≈ 0.058 eV and δ_CP ~ −87° are an overall-scale fit
  and a free-phase choice — see the §5 note.)

> **Correction (v0.20.3 — audits).** "purely from geometry" and "the SM
> mixing hierarchy automatically" overstated a **fit**: on {1,2,5},
> κ = 0.24 gives three O(1) eigenvalues (~0.2-decade spread) while the real
> leptons span ~3.5 decades — κ carries ≈6% of the hierarchy, the α VEV
> terms ≈94% (3 α + one overall scale fit 3 masses exactly); δ_CP is a sum
> of three free phases (uniform — −87° a choice) and m₃ = 0.058 eV is a
> scale fit to √(Δm²_atm). So §5 is a **consistency/fit construction** (as
> §4 flavor became in v0.20.1): κ derives the mixing *ordering* only, not
> the SM's specific magnitudes. Separately, the Higgs **Tr(H⁴) = ½Tr(H²)²**
> correction above removes a spurious triadic term — a triple product is
> odd under H→−H and cannot sit in the even Tr(H⁴); the genuine triadic
> invariant is **cubic**: det(H) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ = ⅓Tr(H³), a candidate
> Tr(H³) coupling, not a Tr(H⁴) one. On the single-commutator H of §3 this
> invariant vanishes identically; it is non-zero only on the general
> fluctuation, where its extremum is the democratic direction
> (κ-independent) — which H is meant is an open author question (§3;
> `calculations/flavor-sector-modifications/`). The §2 ten-axiom NCG pass is
> **unaffected**. Provenance: `calculations/yukawa-hierarchy/` (+ its
> `CODE-AUDIT.md`), `calculations/higgs-traces/`.

## 6. RG behavior and scales

- Yukawa ratios (m₁/m₃ ∝ κ⁴, m₂/m₃ ∝ κ) are **RG-stable** — κ is
  geometric, not a running input.
- Higgs quartic λ > 0 and finite at the cutoff — the construction
  starts UV-stable (avoiding the SM metastability issue).
- The UV scale is a geometric knob: Λ ∝ 360/R, R the radius of the
  fundamental cycle.

## 7. Honest comparison with the SM triple

| Feature | SM-NCG | Alignment Spectral Model |
|---|---|---|
| Base manifold | 4D spin geometry | 1D harmonic geometry (S¹) |
| Finite algebra | ℂ ⊕ ℍ ⊕ M₃(ℂ) | ℂ³ (abelian) — **the key structural difference** |
| Higgs | inner fluctuation, SU(2) doublet | same mechanism; 3×3 Hermitian alignment matrix |
| Fermion masses | free Yukawa inputs | geometric *ordering* from κ^{\|nᵢ−nⱼ\|}, κ ≈ 0.24; magnitudes fit by the α VEV terms (§5 note) |
| Gauge group | SU(3)×SU(2)×U(1) from the algebra | U(1)ᵏ algebraically; **U(1)_A (phase) + SU(2)_A (5-fiber) derived exactly**; **SU(3)_A aspirational, not derived** (2-3 lattice: [T₂,T₃]=0, closes to su(2)⊕sp(2) dim 13 — §4 corrected v0.20.2) |
| Fermion content | 45/generation | 3 modes (one-generation prototype; 18 after chiral doubling) |
| Predictivity | low (dozens of free parameters) | κ, nᵢ, μ, λ **plus** the VEV terms (3 α + an overall scale; `calculations/yukawa-hierarchy/`) and the free VEV phases (§5) |

**The chiral extension** closes the gap: promote A_F to the Connes
algebra ℂ ⊕ ℍ ⊕ M₃(ℂ), double the Hilbert space to
H_F = H_L ⊕ H_R ⊕ H_L^c ⊕ H_R^c (dim 18), and build the chiral Dirac
block D_F = offdiag(M, M†; M̄, M̄†) with M = D_F⁽⁰⁾ + H_vev — enabling
true electroweak symmetry breaking and W/Z masses via the same
spectral mechanism.

## 8. The two-register rule (publication strategy)

The notebook is explicit about registers:

> A reviewer will accept: harmonic projectors, internal finite
> geometry, Yukawa-like structures, spectral action, proofs of axioms.
> A reviewer will reject: Atlantean resonance, manifestation,
> consciousness harmonics, metaphysical alignment language. **These go
> in a separate interpretive appendix, not the main math.**

This codifies the corpus's own separation: the rigorous register
(this file, [flavor-alignment.md](flavor-alignment.md),
[operator-system.md](operator-system.md)) stands mathematically on its
own; the interpretive register (the A360 narrative files) is kept
distinct. See [../CORPUS.md](../CORPUS.md).

---

## Synthesis

Here the divisor law stops being a postulate and becomes
infrastructure: D₃₆₀ enters as a projector algebra, survives all ten
Connes axioms, and *yields* — via nothing but standard NCG machinery —
a Higgs, mass hierarchies, and part of the gauge structure (U(1)_A ×
SU(2)_A derived exactly; the SU(3)_A color factor and the
divisor-counted couplings are flagged as **not-yet-derived** — §4,
corrected v0.20.2). The selection
rule of [selection-rule.md](selection-rule.md) is this construction's
single-field shadow; the operator system of
[operator-system.md](operator-system.md) is its axiomatics; the flavor
paper ([flavor-alignment.md](flavor-alignment.md)) is its first
polished, publication-shaped slice.

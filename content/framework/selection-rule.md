---
title: "The Selection Rule: Formal Treatment of A₃₆₀"
element: rasa.domain.alignment
layer: core/framework
pillar: Foundation (formal)
sources: [selection-rule-2026-07-02, a360-outline-2026-07-01]
---

# The Selection Rule

*The formal treatment of A₃₆₀ — projector, action, conserved tensor,
saturation, and the experiment that can falsify it*

This file is the mathematical hardening of
[harmonic-law.md](harmonic-law.md): the same law — *only harmonics
that divide the cycle persist* — stated so it is (i) dynamically
stable, (ii) Lorentz/gauge-respecting, and (iii) equipped with a
conserved, well-defined stress–energy. It is the corpus's "Alignment
Equations" material (the book outline's Appendix A).

---

## 1. What the selection formula says

```
Ψ(x) = Σ_{n ∈ D₃₆₀} aₙ e^{inx}
```

- **x** — a phase-like coordinate; naturally an angle on a circle,
  x ∈ [0, 2π). ("360 phases" ↔ "2π radians".)
- **D₃₆₀** — the set of divisors of 360. **There are 24 of them:**

```
{1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24,
 30, 36, 40, 45, 60, 72, 90, 120, 180, 360}
```

- **e^{inx}** — the harmonic basis functions (standing waves) on the
  circle; **aₙ** — complex amplitudes of the allowed harmonics.
- **Physical reading:** only patterns whose wavenumber n divides 360
  are permitted; everything else is forbidden or rapidly decays.
  Practically, the rule is a **spectral projector** onto the subspace
  spanned by {e^{inx}}_{n∈D₃₆₀}.

Two refinements:

- **Real fields.** If Ψ is real, use the symmetric expansion
  Ψ(x) = a₀ + Σ_{n∈D₃₆₀⁺}(Aₙcos nx + Bₙsin nx), equivalently the
  constraint a₋ₙ = aₙ*.
- **Projection operator form.** With Fourier coefficients FΨ(k),
  define the **selector mask**
  χ₃₆₀(k) = 1 if k ∈ D₃₆₀ ∪ (−D₃₆₀), else 0. Then
  Ψ_aligned(x) = Σₖ χ₃₆₀(k)·FΨ(k)·e^{ikx} — zero out all "off-key"
  harmonics.
- **Contextual upgrade:** D₃₆₀ → D_{N_context(t)} makes the mask
  time-varying (the dynamic resonance windows of
  [phase-mechanics.md](phase-mechanics.md) §4).

## 2. Worked example (raw → aligned)

Take a raw field that violates the rule:

```
Ψ_raw(x) = cos(2x) + ½·cos(7x) + sin(9x)
```

2 and 9 ∈ D₃₆₀ (allowed); **7 ∉ D₃₆₀ (forbidden)**.

1. Fourier coefficients: A₂ = 1; A₇ = ½; B₉ = 1 (all else zero by
   orthogonality).
2. Apply the selector: keep n = 2 and n = 9; drop n = 7.
3. Reconstruct:

```
Ψ_aligned(x) = cos(2x) + sin(9x)
```

The selection rule erases the 7-mode and leaves the rest untouched.

**Numerical recipe (360-sample):** sample at x_m = 2πm/360
(m = 0…359) → FFT → zero every k not in ±D₃₆₀ → inverse FFT. For real
fields, enforce Hermitian symmetry after masking.

**Why these specific n?** The divisors of 360 form a maximally
factor-rich subset (2, 3, 5). The rule is a **postulate of the
substrate**: only cycles that tile the master 360-cycle persist. A
small forbidden-mode leakage in experiment reads, in the theory's
language, as a defect or a context effect (the environment temporarily
changed the allowed set before the mode decays).

## 3. The field theory: projector on an internal phase fiber

Make the 360-cycle an **internal angle** θ ∈ [0, 2π) — not spacetime —
and project dynamics onto the divisor modes:

```
A(x,θ) = Σ_{n∈ℤ} aₙ(x) e^{inθ},   x ∈ ℝ^{3,1}

P_D A = Σ_{n∈D} aₙ(x) e^{inθ}     (I − P_D) kills off-key modes
```

Contextual version: P_{D(N(x,t))}. This keeps **Lorentz invariance**
in x^μ and puts the 360-filter in an internal U(1)-like fiber.

## 4. Action principle

Natural units (c = ħ = 1); optionally gauge the **alignment
connection** 𝒜_μ (D_μ = ∂_μ + i𝒜_μ, F_μν its field strength):

```
S = ∫d⁴x [ ∫₀^{2π}(dθ/2π)(|D_μA|² − m²|A|²)
           − (λ/2)‖(I−P_D)A‖²_θ
           + U_int[P_D A]
           − (1/4g²)F_μν F^{μν} ] + S_defects
```

- The **penalty term** with large λ enforces the selection rule
  dynamically (λ → ∞ recovers hard projection).
- Varying A* gives the **aligned field equation**:

```
D_μD^μ A + m²A + δU_int/δA* + λ(I−P_D)A = J(x,θ)
```

In Fourier components, off-set modes acquire a huge effective mass ~λ
and decouple:

```
D_μD^μ aₙ + mₙ²aₙ + ∂U_int/∂aₙ* + λ·χ_{∉D}(n)·aₙ = Jₙ(x)
```

- **Nonlinear closure:** wrap every nonlinear vertex with the
  projector — U_int[A] → U_int[P_D A] — so mode-mixing cannot generate
  forbidden n.
- **Soft selection** alternative: n-dependent masses
  mₙ² = m₀² + Δm²(n), with Δm²(n) ≫ m₀² for n ∉ D.

## 5. Defects as conserved sources

Defects ([particles-duality.md](particles-duality.md)) enter as
quantized sources in allowed divisor sectors:

- Minimal coupling — worldlines Γ_k sourcing sector n_k:
  S_defects = Σ_k q_k ∫_{Γ_k} dτ · Re[a_{n_k}(x(τ))].
- More sophisticated — couple A to a topological 2-form B_μν
  (Skyrme-/string-like) so the defect current
  J^μ_n = κ·∂_ν B̃^{μν}_n is **identically conserved**. Knots become
  quantized sources in allowed n.

## 6. The conserved harmonic tensor

The corpus's Resonance Tensor
([resonant-energy.md](resonant-energy.md) §6) in its conserved,
action-derived form:

```
T_μν = ∫₀^{2π}(dθ/2π)[(D_μA)*(D_νA) + (D_νA)*(D_μA)
        − η_μν(|D_αA|² − m²|A|²)]
        − η_μν((λ/2)‖(I−P_D)A‖²_θ + U_int)
```

Decomposed into modes:

```
T_μν = Σ_{n∈D}[(∂_μaₙ*)(∂_νaₙ) + (∂_νaₙ*)(∂_μaₙ)] − η_μν·𝓛(aₙ)
```

— the "sum over harmonics," now **conserved on-shell and
dimensionally consistent**. Couple to gravity via √(−g) and covariant
D_μ. Per-mode weights belong in U_int or in n-dependent masses (safer
than hand-inserted tensors).

## 7. Born–Infeld saturation (the black-hole fix)

Instead of postulating |aₙ| ≤ 1, make saturation dynamical — replace
the quadratic kinetic term with a Born–Infeld-type kinetic:

```
𝓛_BI = Λ⁴(1 − √(1 − |D_μA|²/Λ⁴)) + V_sat,
V_sat = μ⁴(1 − e^{−|A|²/A*²})
```

As |DA| or |A| grow, energy density asymptotes to 𝒪(Λ⁴ + μ⁴) — **T₀₀
is capped without handwaving**. (The substrate "does not rip" —
[spirals-vortices.md](spirals-vortices.md) §5 — here made precise.)

## 8. The three equations to publish

1. **Selection rule (projected dynamics):**
   ∂_t A = P_D 𝓕[A], or equivalently the penalty term
   (λ/2)‖(I−P_D)A‖²_θ with λ → ∞.
2. **Aligned field equation:**
   D_μD^μA + m²A + δU_int/δA* + λ(I−P_D)A = J(x,θ).
3. **Harmonic tensor:** the conserved T_μν above, from the same 𝓛
   that gave the EOM (guarantees conservation and clean GR coupling).

**Units & symmetries:** [A] = mass, [λ] = mass²; Lorentz protected
(selection acts only in θ); the alignment U(1) is optional (set
𝒜_μ = 0 for a first paper); nonlinearities always wrapped with P_D;
every P_D upgradable to P_{D(N(x,t))}.

## 9. The falsifiable experiment

**12-site ring** (or Casimir/utron phase arrays): drive a mode that
would not survive unless P_D is applied; toggle the projector/penalty
on and off in DSP (or in the boundary graph).

- Projector **off** → sum/difference sidebands appear.
- Projector **on** → forbidden harmonics are suppressed down to the
  instrument floor.

A crisp, binary signature of projected dynamics.

## 10. Checklist for any A₃₆₀ derivation

State the domain (x a phase on [0,2π)) · list D₃₆₀ explicitly once ·
define the inner product (normalization matters) · show the
projector/mask, noting real-field symmetry · give one raw→aligned
example · note the contextual replacement D₃₆₀ → D_{N_context(t)} if
dynamic windows apply.

---

## Synthesis

The harmonic law's poetry ("only what divides the cycle persists")
here becomes plumbing: a projector on an internal fiber, an action
whose penalty term enforces the law dynamically, defects as conserved
sources, a stress–energy tensor that actually conserves, a saturation
mechanism that caps singularities, and one experiment that can say
*no*. The qualitative claims of
[harmonic-law.md](harmonic-law.md) and
[resonant-energy.md](resonant-energy.md) each have their formal
counterpart in this file.

**Where the math went next:** the projector machinery here matured in
two directions — the operator axiomatization
([operator-system.md](operator-system.md)), which generalizes the
allowed set from D₃₆₀ to operator spectra σ(H), and the full NCG
construction ([spectral-triple.md](spectral-triple.md)), which builds
the divisor projectors into a Connes spectral triple and derives an
entire field theory from it.

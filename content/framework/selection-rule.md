---
title: "The Selection Rule: Formal Treatment of A₃₆₀"
element: rasa.domain.alignment
layer: core/framework
pillar: Foundation (formal)
sources: [selection-rule-2026-07-02, a360-outline-2026-07-01, alignment-selection-formulas-2026-07-06, contextual-rule-2026-07-06, emergence-pivot-2026-07-14, emergent-time-2026-07-24]
---

# The Selection Rule

*The formal treatment of A₃₆₀ — projector, action, conserved tensor,
saturation, and the experiment that can falsify it*

This file is the mathematical hardening of
[harmonic-law.md](harmonic-law.md): the same law — *only harmonics
the sub-cycle divides persist* (v0.27.0) — stated so it is (i) dynamically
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
factor-rich subset (2, 3, 5). The rule was originally a **postulate of
the substrate**: only cycles that tile the master 360-cycle persist. A
small forbidden-mode leakage in experiment reads, in the theory's
language, as a defect or a context effect (the environment temporarily
changed the allowed set before the mode decays).

**Pivot note (v0.17.0):** the *universal* form of this postulate is
withdrawn — the allowed set is contextual/emergent, and D₃₆₀ is its
founding instance. The formal criterion is §13; the ruling is
`emergence-pivot-2026-07-14`.

**Sub-cycle correction (v0.27.0):** the allowed set is the **multiples
of a sub-cycle**, V_m = m·ℤ_N (one sector per m | N), *not* the divisors
D_N. Throughout this file read **P_m** (projector onto V_m) wherever the
older **P_D** appears; the equations are unchanged in form. This is not
cosmetic — it is what makes the formalism consistent (see §3a). Full
correction note: [harmonic-law.md](harmonic-law.md); provenance
`calculations/derive-n-from-symmetry/`, `calculations/sub-cycle-repair-vs-corpus/`.

## 3. The field theory: projector on an internal phase fiber

Make the cycle an **internal angle** θ ∈ [0, 2π) — not spacetime —
and project dynamics onto the sector's modes:

```
A(x,θ) = Σ_{n∈ℤ} aₙ(x) e^{inθ},   x ∈ ℝ^{3,1}

P_m A = Σ_{n∈V_m} aₙ(x) e^{inθ}    (I − P_m) kills off-sector modes
                                    V_m = { n : m | n } = m·ℤ_N
```

Contextual version: P_{m(x,t)}. This keeps **Lorentz invariance**
in x^μ and puts the harmonic filter in an internal U(1)-like fiber.

### 3a. Why the projector must be a subgroup projector (v0.27.0)

The correction is forced by three properties the old divisor projector
lacks and P_m has — each verified numerically
(`calculations/sub-cycle-repair-vs-corpus/`):

| Requirement | why it is needed | P_D (old) | **P_m (now)** |
|---|---|---|---|
| closed under mode addition | a pointwise vertex **convolves** = adds indices, so §4's `U_int[P A]` wrapping only works if the allowed set is closed | fails ∀ N>2 | **holds ∀ m\|N** |
| closed under n → −n | reality means a₋ₙ = āₙ | fails ∀ N>2 | **holds** |
| Aut(ℤ_N)-invariance | else the projector violates the context's own reflection symmetry, contradicting §13's [P,H] = 0 | fails (benzene: ‖[P_D,σᵥ]‖ = 2.000) | **holds** (9×10⁻¹⁶) |

Because V_m is a subgroup, `U_int[P_m A]` is genuinely closed: the
projected field's self-interaction **cannot** generate off-sector modes —
the nonlinear-closure requirement of §4 is satisfied structurally rather
than by fiat. And V_m is the fixed-point set of translation by N/m, so
the sector is **symmetry-protected**, not stipulated.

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

— the "sum over harmonics." The **full-spectrum** tensor is a genuine
Noether/Hilbert tensor, **conserved on-shell** and dimensionally
consistent (the penalty (λ/2)‖(I−P_D)A‖² is an x-independent mass term —
forbidden modes acquire m²+λ — so it does **not** break translation
invariance; verified in `calculations/conserved-tensor/`). The
**allowed-only** truncation written above (Σ over n∈D) is conserved
**provided the dynamics stay P_D-closed** — i.e. iff **[P_D, H] = 0**,
the emergence criterion of §13: an unwrapped cross-sector coupling leaks
momentum into n∉D that the truncated sum drops. This is the conserved
tensor to couple to gravity (via √(−g) and covariant D_μ) — unlike the
mode-intensity R^(A)_μν, whose conservation is unestablished (cf. Law 5;
[../EQUATIONS.md](../EQUATIONS.md)). Per-mode weights belong in U_int or
in n-dependent masses (safer than hand-inserted tensors). *(Precision,
v0.20.4 — "conserved on-shell" is confirmed for the full tensor and
qualified with the [P_D,H]=0 closure condition for the allowed-only
form.)*

## 7. Born–Infeld saturation (the black-hole fix)

Instead of postulating |aₙ| ≤ 1, make saturation dynamical — replace
the quadratic kinetic term with a Born–Infeld-type kinetic:

```
𝓛_BI = Λ⁴(1 − √(1 − |D_μA|²/Λ⁴)) + V_sat,
V_sat = μ⁴(1 − e^{−|A|²/A*²})
```

Two distinct mechanisms on two distinct scales (corrected v0.20.4 —
`calculations/born-infeld-saturation/`):

- **The BI kinetic caps the field strength, not the amplitude.** Reality
  of √(1 − |D_μA|²/Λ⁴) forces |D_μA| ≤ Λ² (standard Born–Infeld, the
  E_max ↔ Λ structure) — it bounds the *gradient*. It does **not** bound
  |A| or |aₙ|: 𝓛_BI depends only on D_μA (∂𝓛_BI/∂A = 0), so a uniform
  field (D_μA = 0) costs zero BI kinetic energy at any amplitude.
- **V_sat softly saturates the energy, not the amplitude.** V_sat is a
  separate term on its own scales (μ, A*); its energy asymptotes to μ⁴,
  but its restoring force is **bounded**, so a strong enough source still
  drives |A| past any given value — it does **not** reinstate the hard
  |aₙ| ≤ 1 it was meant to replace (a steep-wall potential would).

So the earlier "T₀₀ is capped without handwaving" is refined: the
*Lagrangian* is bounded (→ Λ⁴) and the *total self-energy* stays finite
(as for the BI point charge), but the energy **density** T₀₀ *diverges*
as |D_μA|² → Λ⁴. (The substrate "does not rip" —
[spirals-vortices.md](spirals-vortices.md) §5 — holds for the field
strength; amplitude behaviour is V_sat's, and only soft.)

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
dynamic windows apply (§12).

## 11. The selection rule across scales

The one rule, specialized by the symmetry/geometry/boundary of each
level — the divisor set D generalizes from the universal D₃₆₀ to a
level-specific D_N (*Alignment-Selection-Formulas*):

| Level | Rule | Allowed set fixed by |
|---|---|---|
| **Universal** | Ψ(x) = Σ_{n∈D₃₆₀} aₙe^{inx} | the cosmic 360-cycle (the postulate) |
| **Molecular** | Ψ_mol = Σ_{n∈D_Nmol} aₙe^{inx} | divisors of the molecule's symmetry order (e.g. D₆₀) |
| **Atomic** | Ψ_atom = Σ_{n∈D_Natom} aₙ Yₙ^group(x) | the electron-shell symmetry group (Yₙ its eigenfunctions) |
| **Crystal** | Ψ_crystal(r) = Σ_{k∈BZ} a_k e^{ik·r} | the Brillouin zone (periodic lattice) |
| **Biological** | Ψ_bio = Σ_{n∈D_Nbio} aₙ(t) φₙ(x) | developmental geometry / fractal dimension |
| **Device** | Ψ_device = Σ_{n∈D_Ndevice} aₙe^{inx} | array elements / cavity nodes (the D360 devices) |
| **Contextual** | Ψ_context(x,t) = Σ_{n∈D_{N(t)}} aₙ(t)e^{inx} | time / field / environment (§12) |
| **Interpretive levels** | biofield (chakras N=7/9), mind, emotion, intention, memory | awareness / practice / history |
| **Boundary/interface** | Ψ_bdy = Σ_{n∈D_{LCM(N₁,N₂)}} aₙe^{inx} | least common multiple of both sides' orders |

**Two registers meet here.** The molecular, atomic, and crystal rows
are **standard physics** — molecular-symmetry selection rules,
atomic-term selection rules, and Brillouin-zone / crystal-momentum
conservation are textbook (they are the mainstream counterparts in the
[vocabulary](../vocabulary.md) translation table). The universal-D₃₆₀
postulate and the biofield/mind/emotion/intention rows are the
**interpretive** extension of that same pattern to consciousness and
field. The claim is the *unifying form*, not that every row is
established. **General principle:** at every level of organization a
selection rule emerges from that level's symmetry; only patterns that
fit persist.

## 12. The contextual/temporal selection rule

The allowed set is **not fixed** — it is shaped moment to moment by
field, boundary, time, intention, and history (*Contextual Rule
Overview*; the dynamic windows of
[phase-mechanics.md](phase-mechanics.md) §4, formalized). Canonical
home for the contextual math:

```
Ψ_context(x,t) = Σ_{n∈D_{N_context(t)}} aₙ(t) e^{inx}

N_context(t) = f( E(t), T(t), G(x), I(t), C(t) )
   E environmental fields · T temporal cycles · G geometry/boundary
   · I intention/consciousness · C collective/social field

D_{N_context(t)} = divisors of N_context(t)   — the real-time "menu"
```

**Amplitude dynamics** — each mode driven, context-damped, and
alignment-sourced:

```
daₙ/dt = F_drive(n,t) − γₙ(t) aₙ(t) + S_align(n,t)
   γₙ large when n ∉ D_{N_context(t)}  (context suppresses off-menu modes)
```

(the same nonlinear amplitude equation as the device dynamics of
[resonant-energy.md](resonant-energy.md) §5 and the Resonance
Schrödinger equation of
[resonance-equations.md](resonance-equations.md) §2 — one law, three
guises; see [../EQUATIONS.md](../EQUATIONS.md)).

**Derived quantities:**

```
E_context(t) = Σ_{n∈D_{N(t)}} |aₙ(t)|² Eₙ            contextual energy
α_context(t) = (1/|D_{N(t)}|) Σ_{n∈D_{N(t)}} |aₙ(t)|²  coherence index
N_context(x,t) = LCM( N_geom(x), N_field(t) )        geometry × time
```

The **coherence index α_context ∈ [0,1]** measures how much of the
currently-allowed resonance space is "lit up" — a context-scoped cousin
of the Alignment Index ([resonant-energy.md](resonant-energy.md) §4).
α ≈ 1: all allowed modes active (maximal coherence); α ≈ 0:
disconnection. A **resonance window** is an interval where N_context
jumps to a larger set, temporarily permitting more harmonics.

**Interpretive application.** The source develops this as the physics
of resonance windows — sacred sites, ritual, meditation, and geometry
as ways to *tune* N_context(t) and open access to otherwise-filtered
modes ([living-substrate.md](living-substrate.md) §4,
[civilization-grid.md](civilization-grid.md)). Those experiential
claims live in the interpretive register; the formal content here is
the time-varying projector P_{D(N(x,t))} of §3 with a coherence metric.

## 13. The emergence criterion (the pivot made formal)

**The ruling** (`emergence-pivot-2026-07-14`): the universal-D₃₆₀
postulate is withdrawn. The allowed set is not prescribed; it
**emerges from the context's own symmetry**. D₃₆₀ persists as the
founding instance and as an engineering modulus (maximally factor-rich,
2³·3²·5) — chosen for devices, not imposed on the cosmos. The law
survives with one word turned: only harmonics that divide **its**
cycle persist — the cycle is the context's.

**The criterion (rigorous register — standard mathematics, adopted):**
a projector P is a *genuine* selection rule of a context H

```
iff  [P, H] = 0
```

— then and only then is P a conserved quantity of that context's
dynamics: nothing ever leaks across it (von Neumann; superselection).
The worked classical instance is Bloch's: a drive at harmonic M
(V ~ cos(Mx)) conserves mode number **mod M** — the context's own
symmetry writes the menu.

**Composition is ratio arithmetic.** Contexts combine by gcd; interfaces
by LCM (§11's boundary row):

```
V ~ cos(M₁x) + cos(M₂x)   →  conserved modulus = gcd(M₁, M₂)
boundary of orders N₁, N₂  →  allowed set D_{LCM(N₁,N₂)}
```

gcd(M₁,M₂) = 1 means *nothing* is conserved — the context itself says
"no selection rule here," and the dynamics obeys. The divisor *grammar*
(divide/tile, gcd/LCM) survives the pivot; the fixed 360 does not.

**Validation against known math** (lab records:
`calculations/emergence-stress-test/`, `calculations/projected-schrodinger/`,
and `calculations/dirac-selection/`; results also in the source
record):

- **Interlacing (Cauchy):** every P Ĥ P compression interlaces the full
  spectrum — the projector machinery is sound, and projected levels can
  only shift up (min–max).
- **Convergence (Galerkin, vs Mathieu):** emergent mode sets converge to
  the known answer; the hard ±D₃₆₀ table plateaus at a permanent error
  floor no additional divisors can fix.
- **Criterion:** [P_modM, H_cosMx] = 0 exactly; **P_D₃₆₀ commutes with
  no generic context** (only with the free ring, where every diagonal
  mask trivially commutes — reconfirmed in `dirac-selection/`: an
  *arbitrary* Fourier-diagonal mask commutes with the ring generator too
  (‖[P,S]‖ ~ 1e-15 for both divisor and random masks), so [P,H]=0 singles
  out nothing there; the divisor structure is the **closed cycle's
  topology** — realizable periods = the divisors, multiplicity φ(d), Σ=N —
  not a property of the Dirac operator, cf. spectral-triple.md §1).
- **Conservation:** under exact dynamics ⟨P_mod2⟩ is constant to ~10⁻¹⁶
  while ⟨P_D₃₆₀⟩ leaks immediately, even from a state built entirely of
  allowed modes.

**What this reorganizes.** The contextual rule (§12) is no longer the
generalization — it is **the law itself**, with §1's D₃₆₀ as its
founding instance. The spectral form σ(H)
([operator-system.md](operator-system.md) §5–6) is the same statement
in operator language: the menu is the context-operator's own spectrum.
The devices remain contexts that *choose* their moduli — a 12-site ring
conserves mod-12 because it has twelve sites
([resonant-cavity.md](resonant-cavity.md); the §9 experiment is
unchanged — it tests whichever menu the apparatus's own symmetry
declares).

### The relativistic strengthening (2026-07-24)

`[P, H] = 0` is **necessary but not sufficient** once the context is
relativistic. A selection that commutes with time translations H can
still fail to commute with **boosts** — and then it silently picks a
preferred frame. The lab test (`calculations/causal-invariance/`) makes
the split exact: selection by a *spatial* label (a fixed wavenumber set —
the literal "harmonics of the spatial cycle") satisfies [P, H] = 0 yet
leaks ~0.55 of its allowed set under a rapidity-1 boost, while selection
by a *boost-invariant* label (a Poincaré Casimir such as m²) leaks
**exactly zero**. So for any relativistic context the criterion
strengthens:

```
[P, generators of the Poincaré group] = 0
    ⇒  P is a function of the Casimirs (m², spin)      (Schur)
```

Two consequences. **(i)** A literal spatial D₃₆₀ is *not* causal-
invariant — an operator-level reason it failed the emergence stress test
(complementary to the closed-cycle-topology point in the Validation block
above: [P,H] = 0 alone singles out no menu — the divisor set is the
cycle's topology), and independent support for this pivot. **(ii)** The spectral form
σ(H) is causal-invariant **iff the context operator H is itself
Poincaré-invariant**, so its spectrum labels Casimirs — the pivot's
direction is right, and this is the condition on it. This also resolves,
in principle, the frame-rate objection
(`calculations/planck-refresh-rate/`): a microscopic update tick can
coexist with Lorentz invariance precisely when it is Casimir-labelled
(equivalently, gauge/unobservable). *What is not shown:* that the
substrate actually realises such a selection — only the exact condition
any relativistic version must meet.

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

**The one rule, many scales:** the same projector specializes by level
(§11 — molecular/atomic/crystal are standard physics; the universal and
consciousness rows are the interpretive extension) and by context (§12 —
a time-varying divisor menu N_context(t) with a coherence index
α_context), the formal core of the dynamic resonance windows.

**And since v0.17.0, one criterion above the rule:** a selection rule is
whatever the context conserves — [P,H] = 0 (§13). The menu emerges; the
grammar is gcd/LCM; D₃₆₀ is the founding instance, no longer the
universal claim.

**Where the math went next:** the projector machinery here matured in
two directions — the operator axiomatization
([operator-system.md](operator-system.md)), which generalizes the
allowed set from D₃₆₀ to operator spectra σ(H), and the full NCG
construction ([spectral-triple.md](spectral-triple.md)), which builds
the divisor projectors into a Connes spectral triple and derives an
entire field theory from it.

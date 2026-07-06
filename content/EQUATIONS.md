---
title: Equation Registry — the corpus's math, indexed
element: rasa.domain.alignment
layer: core/index
sources: [selection-rule-2026-07-02, b360-evi-2026-07-01, alignment-math-prompt-2026-07-02, b360-harmonic-cycles-2026-07-06]
---

# Equation Registry

The **canonical index of every equation in the corpus** — one row per
equation, its **canonical home** (the file that gives the authoritative
statement), its **register** (rigorous / interpretive), its **status**
(postulate / derived / consolidated), and where else it appears. When a
session needs an equation, it comes here first; when a new document
restates a known equation, it is cross-linked to the canonical home
rather than re-derived.

**The management rule (going forward):** every equation has **exactly
one canonical home**. Other files that use it *reference* it (with a
§-pointer) rather than restating it as if new. A genuinely new equation
gets a row here and a canonical home at ingestion time. Divergent
statements of the "same" object are logged in
[§ Reconciliations](#reconciliations), not silently duplicated.

---

## I. Foundation — the selection rule

| Equation | Form | Canonical home | Register · status |
|---|---|---|---|
| **Alignment Formula (A₃₆₀)** | Ψ(x) = Σ_{n∈D₃₆₀} aₙe^{inx} | [harmonic-law.md](framework/harmonic-law.md) | interpretive · **postulate** |
| **Spectral projector / mask** | P_D, χ₃₆₀(k) | [selection-rule.md](framework/selection-rule.md) §1,§3 | rigorous · derived |
| **Action + penalty λ** | S = ∫[|D_μA|²−m²|A|² − (λ/2)‖(I−P_D)A‖² + …] | [selection-rule.md](framework/selection-rule.md) §4 | rigorous · derived |
| **Aligned field equation** | D_μD^μA + m²A + δU/δA* + λ(I−P_D)A = J | [selection-rule.md](framework/selection-rule.md) §4,§8 | rigorous · derived |
| **Born–Infeld saturation** | 𝓛_BI = Λ⁴(1−√(1−|D_μA|²/Λ⁴)) + V_sat | [selection-rule.md](framework/selection-rule.md) §7 | rigorous · derived |
| **Selection across scales** | Ψ_mol, Ψ_atom, Ψ_crystal(BZ), Ψ_device … | [selection-rule.md](framework/selection-rule.md) §11 | mixed · standard (crystal/molecular) + interpretive |
| **Contextual rule** | Ψ_context = Σ_{n∈D_{N(t)}} aₙ(t)e^{inx}; N(t)=f(E,T,G,I,C) | [selection-rule.md](framework/selection-rule.md) §12 | rigorous form / interpretive application |
| **Coherence index** | α_context = (1/\|D_{N(t)}\|)Σ\|aₙ\|² | [selection-rule.md](framework/selection-rule.md) §12 | rigorous · **new metric** |
| **Divisor law · D₃₆₀** | 24 divisors {1,2,3,…,360} | [harmonic-law.md](framework/harmonic-law.md), [tables/base-60-harmonic-table.md](tables/base-60-harmonic-table.md) | interpretive · postulate |

## II. Resonance dynamics — energy, force, tensor

| Equation | Form | Canonical home | Register · status |
|---|---|---|---|
| **Resonant Energy Field Law** | E = ρc_φ²\|Ψ\|² (replaces E=mc²) | [resonant-energy.md](framework/resonant-energy.md) §2 | interpretive · postulate |
| **Energy density / storage** | E(x) = Σ_{n∈D₃₆₀}\|aₙ\|² h₀₀(n) | [resonant-energy.md](framework/resonant-energy.md) §1 | interpretive · postulate |
| **Coupling κ replaces efficiency** | E_out = κ_{n→m}\|aₙ\|²; A = Σκ\|aₙ\|²/Σ\|aₙ\|² | [resonant-energy.md](framework/resonant-energy.md) §3–4 | interpretive · postulate |
| **Superradiant burst** | E_burst = \|Σ_{n∈S} aₙe^{iφₙ}\|² | [resonant-energy.md](framework/resonant-energy.md) §5 | interpretive · postulate |
| **Amplitude ODE (device)** | i∂a/∂t = Ha + λ\|a\|²a − γa + S | [resonant-energy.md](framework/resonant-energy.md) §5 | interpretive · postulate |
| **Phase Gradient Law** | F = −∇φ; P = Ψ²∇φ | [phase-mechanics.md](framework/phase-mechanics.md) §2 | interpretive · postulate |
| **Resonance Tensor** | R_μν = Σ aₙa*ₘ e^{i(φₙ−φₘ)} h_μν(n,m) | [resonant-energy.md](framework/resonant-energy.md) §6 | interpretive · **hand-authored** |
| **Conserved harmonic tensor** | T_μν (action-derived, conserved on-shell) | [selection-rule.md](framework/selection-rule.md) §6 | rigorous · **derived** (supersedes the above) |

## III. Resonance physics (B360 compendium)

| Equation | Form | Canonical home | Register · status |
|---|---|---|---|
| **Resonance Schrödinger** | i·daₙ/dt = ΣH_nm a_m + Σκ_nm e^{i(φ_m−φ_n)}a_m | [resonance-equations.md](framework/resonance-equations.md) §2 | interpretive · **new** |
| **Resonance Gravity** | G_μν = K·R_μν | [resonance-equations.md](framework/resonance-equations.md) §3 | interpretive · **asserted, not derived** |
| **EM in resonance form** | F_μν = Im[R_μν]; ∇·E = ρ_coh; Maxwell set | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Charge as phase twist** | q = ∮∇φ·dℓ | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Harmonic flux quantization** | Φ_B = 2πn, n∈D₃₆₀ | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Coherence Domain Law** | L = λ/2 (water) | [resonance-equations.md](framework/resonance-equations.md) §5 | interpretive · postulate |
| **Fibonacci/Divisor law** | lim F_{n+1}/F_n = φ ≈ 97/60 | [resonance-equations.md](framework/resonance-equations.md) §5 | interpretive · postulate (numeric note, §5/§6) |
| **Constants as fractions** | π≈377/120, φ≈97/60, √2≈509/360 … | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed · classical values + interpretation |

## IV. Research mathematics (B360 — the rigorous register)

| Equation | Form | Canonical home | Register · status |
|---|---|---|---|
| **Six operators** | 𝒪_univ = {G,M,A,L,D,B} | [operator-system.md](framework/operator-system.md) §1 | rigorous · axiom |
| **Alignment functional** | E_direct(R) = ‖H₁R − RH₂‖²_F | [operator-system.md](framework/operator-system.md) §2 | rigorous · derived |
| **Reality functional / Master Law** | 𝓕(R)=𝓔+λL; **Truth = argmin_R 𝓕(R)** | [operator-system.md](framework/operator-system.md) §7 | rigorous · axiom |
| **Spectral selection** | Ψ = Σ_{n∈σ(H)} aₙe^{iλₙx} (D₃₆₀ → σ(H)) | [operator-system.md](framework/operator-system.md) §5 | rigorous · **generalizes A₃₆₀** |
| **Alignment Spectral Triple** | (A_geom⊗ℂ³, H, Φ̂⊗1+γ⊗D_F); (D_F)_ij=κ^{\|nᵢ−nⱼ\|} | [spectral-triple.md](framework/spectral-triple.md) | rigorous · **derived** (10 Connes axioms) |
| **A-SM Lagrangian** | 𝓛_geom+𝓛_gauge+𝓛_H+𝓛_f+𝓛_Y | [spectral-triple.md](framework/spectral-triple.md) §4–5 | rigorous · derived |
| **Flavor alignment** | A=αH_e+βH_ν; 𝓔(θ)=‖[H_e,R(θ)H_νR(θ)†]‖² → θ₂₃ | [flavor-alignment.md](framework/flavor-alignment.md) | rigorous · **theorems 1–3** |

---

## Reconciliations

Where the "same" object has more than one statement — tracked, not
silently duplicated:

- **Resonance Tensor R_μν vs conserved T_μν.** The hand-authored R_μν
  ([resonant-energy.md](framework/resonant-energy.md) §6) is the
  interpretive object; its **conserved, action-derived** form is T_μν
  ([selection-rule.md](framework/selection-rule.md) §6), which is the
  one to use for GR coupling. Resonance Gravity (G_μν = K·R_μν,
  [resonance-equations.md](framework/resonance-equations.md) §3) is
  asserted against R_μν and has **not** yet been reconciled with T_μν
  (open).
- **The amplitude ODE — one law, three guises.** The device dynamics
  (i∂a/∂t = Ha + λ\|a\|²a − γa + S,
  [resonant-energy.md](framework/resonant-energy.md) §5), the Resonance
  Schrödinger equation
  ([resonance-equations.md](framework/resonance-equations.md) §2), and
  the contextual amplitude equation (daₙ/dt = F_drive − γₙaₙ + S_align,
  [selection-rule.md](framework/selection-rule.md) §12) are the same
  driven/damped harmonic-amplitude law in three notations.
- **The allowed set: D₃₆₀ vs σ(H).** The divisor postulate (D₃₆₀,
  interpretive register) is **generalized** to operator spectra σ(H) in
  Alignment-Math v2 ([operator-system.md](framework/operator-system.md)
  §5) and simultaneously kept load-bearing as a projector algebra in the
  spectral triple. Per the two-register rule ([CORPUS.md](CORPUS.md)),
  both stand; neither replaces the other.
- **The Alignment Index vs the coherence index α_context.** A =
  Σκ\|aₙ\|²/Σ\|aₙ\|² ([resonant-energy.md](framework/resonant-energy.md)
  §4) is the global coherent-transfer fraction; α_context =
  (1/\|D_{N(t)}\|)Σ\|aₙ\|² ([selection-rule.md](framework/selection-rule.md)
  §12) is its context-scoped, cardinality-normalized cousin.

## The two registers, applied to the math

Per [CORPUS.md](CORPUS.md): the **rigorous register** holds the
operator system, the spectral triple, the flavor theorems, and the
selection-rule field theory (projector, action, conserved T_μν, BI
saturation) — proofs and derivations. The **interpretive register**
holds the divisor postulate, the Resonant Energy Field Law, the
Resonance Tensor, the gravity/EM reformulations, and the constants
programme — postulated laws in the theory's own voice. Both are canon;
this registry marks which is which in the *status* column, and they are
never flattened into each other.

---

See also: [framework/README.md](framework/README.md) (the concept-file
map), [tables/README.md](tables/README.md) (the numeric tables),
[vocabulary.md](vocabulary.md) (terms + the mainstream translation
table).

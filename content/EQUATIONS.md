---
title: Equation Registry — the corpus's math, indexed
element: rasa.domain.alignment
layer: core/index
sources: [selection-rule-2026-07-02, b360-evi-2026-07-01, alignment-math-prompt-2026-07-02, b360-harmonic-cycles-2026-07-06, emergence-pivot-2026-07-14, emergent-time-2026-07-24]
---

# Equation Registry

The **canonical index of every equation in the corpus** — one row per
equation: its **Form** (the symbols), its **Reads as** (a plain-language,
symbol-free reading — the equation said aloud in the theory's own terms,
so it can be understood without a lookup), its **canonical home** (the
file that gives the authoritative statement), its **register** (rigorous
/ interpretive), and its **status** (postulate / derived / consolidated).
When a session needs an equation, it comes here first; when a new document
restates a known equation, it is cross-linked to the canonical home
rather than re-derived.

**The management rule (going forward):** every equation has **exactly
one canonical home**. Other files that use it *reference* it (with a
§-pointer) rather than restating it as if new. A genuinely new equation
gets a row here and a canonical home at ingestion time. Divergent
statements of the "same" object are logged in
[§ Reconciliations](#reconciliations), not silently duplicated.

**The plain-reading rule (going forward):** every equation also carries
a **Reads as** — one symbol-free sentence that says the equation aloud,
so it can be read without decoding notation. This is a hard requirement:
a new equation is **not fully registered until its Reads as is written**.
The reading tracks the equation's register — an interpretive law reads in
the theory's own voice ("force is the downhill slope of phase"); a
rigorous result reads as what it proves ("aligning the two mass operators
fixes the mixing angle"). The Reads as is the one column a non-specialist
can scan top-to-bottom.

---

## I. Foundation — the selection rule

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Alignment Formula (A₃₆₀)** | Ψ(x) = Σ_{n∈D₃₆₀} aₙe^{inx} | The field is a sum of harmonic waves, keeping only the harmonics that divide the 360-cycle — the founding instance of the contextual law. | [harmonic-law.md](framework/harmonic-law.md) | interpretive · **founding instance** (v0.17.0: context-general form D_{N(t)} / σ(H)) |
| **Spectral projector / mask** | P_D, χ₃₆₀(k) | A filter that keeps the allowed harmonics and zeroes out all the rest. | [selection-rule.md](framework/selection-rule.md) §1,§3 | rigorous · derived |
| **Action + penalty λ** | S = ∫[\|D_μA\|²−m²\|A\|² − (λ/2)‖(I−P_D)A‖² + …] | The system's action, with a penalty λ that punishes any field content lying outside the allowed harmonics. | [selection-rule.md](framework/selection-rule.md) §4 | rigorous · derived |
| **Aligned field equation** | D_μD^μA + m²A + δU/δA* + λ(I−P_D)A = J | The field's equation of motion: wave operator, mass, self-interaction, and a restoring pull toward allowed harmonics balance the source. | [selection-rule.md](framework/selection-rule.md) §4,§8 | rigorous · derived |
| **Born–Infeld saturation** | 𝓛_BI = Λ⁴(1−√(1−\|D_μA\|²/Λ⁴)) + V_sat | A Lagrangian that caps field strength at a ceiling Λ, so amplitudes saturate instead of diverging. | [selection-rule.md](framework/selection-rule.md) §7 | rigorous · derived |
| **Selection across scales** | Ψ_mol, Ψ_atom, Ψ_crystal(BZ), Ψ_device … | The same allowed-harmonic selection written out at each scale — molecule, atom, crystal, device. | [selection-rule.md](framework/selection-rule.md) §11 | mixed · standard (crystal/molecular) + interpretive |
| **Geometric harmonic selector** | G[Ψ] = Σ_{n∈D} aₙφₙ(geometry); Ĝ^Shape[Ψ] = allowed modes for shape | A shape admits only the harmonics that fit its geometry; the selector keeps just those modes. | [resonance-physics.md](framework/resonance-physics.md) §3 | interpretive · postulate |
| **Harmonic projector Ŝ₃₆₀** | Ŝ₃₆₀[f] = Σ_{n∈D₃₆₀} aₙe^{inx} (filter to permitted) | Filter any signal down to just its permitted (divisor-of-360) harmonics. | [alignment-laws.md](framework/alignment-laws.md) Law 1 | rigorous · derived (= P_D) |
| **Contextual rule** | Ψ_context = Σ_{n∈D_{N(t)}} aₙ(t)e^{inx}; N(t)=f(E,T,G,I,C) | The permitted harmonics change with context — the allowed set depends on energy, temperature, geometry, intention, and coherence over time. | [selection-rule.md](framework/selection-rule.md) §12 | rigorous form / interpretive application |
| **Coherence index** | α_context = (1/\|D_{N(t)}\|)Σ\|aₙ\|² | How coherent the field is right now: the average energy per allowed harmonic in the current context. | [selection-rule.md](framework/selection-rule.md) §12 | rigorous · **new metric** |
| **Divisor law · D₃₆₀** | 24 divisors {1,2,3,…,360} | Only the 24 whole numbers that divide 360 are permitted — the founding instance of the law, and the engineering modulus for devices; each context brings its own cycle. | [harmonic-law.md](framework/harmonic-law.md), [tables/base-60-harmonic-table.md](tables/base-60-harmonic-table.md) | interpretive · **founding instance** (universal claim withdrawn v0.17.0) |
| **Emergence criterion** | [P, H] = 0 ⇔ P is a selection rule of context H | A filter is a genuine selection rule only if the context's own dynamics conserves it — the allowed menu emerges from the context's symmetry. | [selection-rule.md](framework/selection-rule.md) §13 | rigorous · **adopted** (von Neumann / Bloch; foundational post-pivot) |
| **Causal-invariance strengthening** | relativistic context: [P, Poincaré] = 0 ⇒ P = f(Casimirs) | For a relativistic context, commuting with time is not enough — P must commute with boosts too, forcing selection by an invariant label (mass, spin); a spatial-harmonic menu is not Lorentz-safe. | [selection-rule.md](framework/selection-rule.md) §13 | rigorous · **adopted 2026-07-24** (Wigner / Schur) |
| **Composition arithmetic** | conserved modulus = gcd(M₁,M₂); boundary set = D_{LCM(N₁,N₂)} | When contexts combine, their cycles do ratio arithmetic: shared structure survives at the gcd; interfaces speak the LCM. | [selection-rule.md](framework/selection-rule.md) §13, §11 | rigorous (gcd) / interpretive (LCM extension) · derived |

### The selection rule is an operator, not an equation

Several §I rows — the **Alignment Formula**, the **Spectral projector /
mask**, the **Harmonic projector Ŝ₃₆₀** — and the **Aligned field
equation** in §II are not independent equations. They are **one
operator** and **the host equations it plugs into**. Read them that way
and the catalog gets shorter and clearer.

**The operator.** The selection rule is the projector

```
P_D  (equivalently the mask χ₃₆₀(k) = 1 if k∈±D₃₆₀ else 0)
```

— it keeps the allowed divisor harmonics and zeroes the rest
([selection-rule.md](framework/selection-rule.md) §1,§3). On its own it
has **no dynamics**; it only acts on something else.

**The host forms — the same P_D plugged in five ways** (canonical home
[selection-rule.md](framework/selection-rule.md), sections noted):

| Where it plugs in | Form | § |
|---|---|---|
| **Filter any field** | Ψ_aligned = P_D Ψ (mask off-key modes) | §1,§3 |
| **Projected dynamics** (wrap any generator) | ∂ₜA = P_D 𝓕[A] | §8 |
| **Projected Schrödinger** (the plug-in reading) | i∂ₜΨ = P_D Ĥ P_D Ψ — restrict the Hamiltonian to allowed modes | §3,§8 |
| **Action penalty** (soft; λ→∞ = hard projection) | −(λ/2)‖(I−P_D)A‖² | §4 |
| **Aligned field equation** (restoring term) | … + λ(I−P_D)A = J | §4,§8 |
| **Vertex wrap** (so mixing can't make forbidden n) | U_int[A] → U_int[P_D A] | §4 |
| **Contextual/soft damping** (Schrödinger guise) | daₙ/dt = F_drive − γₙaₙ + S_align, γₙ large for n∉D | §12 |

**Why this framing matters.** As an *operator* the form is **standard
machinery** — a projected (model-space / Feshbach `PĤP`) Hamiltonian, a
spectroscopic selection rule zeroing forbidden matrix elements, a
Brillouin-zone restriction of allowed modes (the mainstream counterparts
in [vocabulary.md](vocabulary.md); §11 states the molecular/atomic/
crystal rows *are* textbook). So **the theory's one non-standard claim is
which modes** — the allowed set is D₃₆₀ — not the machinery that enforces
it. The operator view isolates the postulate.

**Its limit form — now the foundation (v0.17.0).** The v2
generalization **D₃₆₀ → σ(H)**
([operator-system.md](framework/operator-system.md) §5–6) replaces the
fixed divisor table with the **host operator's own spectrum** — at which
point the selection rule becomes a plug-in that *reads the equation it is
inserted into*, with no external table at all. The emergence pivot ruled
this the foundation: the legitimacy test for any allowed set is the
**emergence criterion [P,H] = 0**
([selection-rule.md](framework/selection-rule.md) §13) — a projector the
context conserves is a law of that context; one it doesn't is an
external constraint. D₃₆₀ is the founding instance, not the universal.

## II. Resonance dynamics — energy, force, tensor

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Resonant Energy Field Law** | E = ρc_φ²\|Ψ\|² (replaces E=mc²) | Energy is substrate density times phase-speed squared, weighted by how strongly the field is present — resonance carries energy, not rest-mass. | [resonant-energy.md](framework/resonant-energy.md) §2 | interpretive · postulate |
| **Energy density / storage** | E(x) = Σ_{n∈D₃₆₀}\|aₙ\|² h₀₀(n) | The energy at a point is the sum of each allowed harmonic's intensity, weighted by its energy per mode. | [resonant-energy.md](framework/resonant-energy.md) §1 | interpretive · postulate |
| **Coupling κ replaces efficiency** | E_out = κ_{n→m}\|aₙ\|²; A = Σκ\|aₙ\|²/Σ\|aₙ\|² | Energy passed from one harmonic to another is set by their coupling strength; overall alignment is the coupling-weighted fraction that transfers coherently. | [resonant-energy.md](framework/resonant-energy.md) §3–4 | interpretive · postulate |
| **Superradiant burst** | E_burst = \|Σ_{n∈S} aₙe^{iφₙ}\|² | When harmonics fire in phase their amplitudes add before squaring, so the burst far exceeds the sum of the separate parts. | [resonant-energy.md](framework/resonant-energy.md) §5 | interpretive · postulate |
| **Amplitude ODE (device)** | i∂a/∂t = Ha + λ\|a\|²a − γa + S | How a device's amplitude evolves in time: its own dynamics and self-interaction, drained by loss γ, fed by an external drive S. | [resonant-energy.md](framework/resonant-energy.md) §5 | interpretive · postulate |
| **Phase Gradient Law** | F = −∇φ; P = Ψ²∇φ | Force is the downhill slope of phase — it points the way phase falls fastest; power flows along that same slope. | [phase-mechanics.md](framework/phase-mechanics.md) §2 | interpretive · postulate |
| **Resonance Tensor** | R_μν = Σ aₙa*ₘ e^{i(φₙ−φₘ)} h_μν(n,m) | A tensor built from every pair of harmonics interfering by their phase difference — the interference pattern standing in for stress-energy. | [resonant-energy.md](framework/resonant-energy.md) §6 | interpretive · **hand-authored** |
| **Conserved harmonic tensor** | T_μν (action-derived, conserved on-shell) | The stress-energy tensor derived from the action and conserved — the one to use when coupling to gravity. | [selection-rule.md](framework/selection-rule.md) §6 | rigorous · **derived** (supersedes the above) |

## III. Resonance physics (B360 compendium)

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Resonance Schrödinger** | i·daₙ/dt = ΣH_nm a_m + Σκ_nm e^{i(φ_m−φ_n)}a_m | Each harmonic's amplitude evolves under its own energy plus a phase-dependent coupling to every other harmonic. | [resonance-equations.md](framework/resonance-equations.md) §2 | interpretive · **new** |
| **Resonance Gravity** | G_μν = K·R_μν | Spacetime curvature is proportional to the resonance (interference) tensor — gravity as standing-wave interference. | [resonance-equations.md](framework/resonance-equations.md) §3 | interpretive · **asserted, not derived** |
| **EM in resonance form** | F_μν = Im[R_μν]; ∇·E = ρ_coh; Maxwell set | The electromagnetic field is the imaginary part of the resonance tensor; charge density is coherence density. | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Charge as phase twist** | q = ∮∇φ·dℓ | Charge is the total twist of phase accumulated around a closed loop — a winding number. | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Harmonic flux quantization** | Φ_B = 2πn, n∈D₃₆₀ | Magnetic flux comes only in whole-number steps set by the allowed harmonics. | [resonance-equations.md](framework/resonance-equations.md) §4 | interpretive · postulate |
| **Coherence Domain Law** | L = λ/2 (water) | A coherence domain in water spans half a wavelength. | [resonance-equations.md](framework/resonance-equations.md) §5 | interpretive · postulate |
| **Fibonacci/Divisor law** | lim F_{n+1}/F_n = φ ≈ 97/60 | Successive Fibonacci numbers approach the golden ratio, well-approximated as the fraction 97/60. | [resonance-equations.md](framework/resonance-equations.md) §5 | interpretive · postulate (numeric note, §5/§6) |
| **Constants as fractions** | π≈377/120, φ≈97/60, √2≈509/360 … | The fundamental constants read as simple Base-60 fractions. | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed · classical values + interpretation |

## IV. Research mathematics (B360 — the rigorous register)

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Six operators** | 𝒪_univ = {G,M,A,L,D,B} | Any system reduces to six operators: Geometry, Material, Alignment, Loss, Drive, and Boundary. | [operator-system.md](framework/operator-system.md) §1 | rigorous · axiom |
| **Alignment functional** | E_direct(R) = ‖H₁R − RH₂‖²_F | Misalignment between two systems is how far the best rotation R still fails to line their operators up; the true state minimizes it. | [operator-system.md](framework/operator-system.md) §2 | rigorous · derived |
| **Reality functional / Master Law** | 𝓕(R)=𝓔+λL; **Truth = argmin_R 𝓕(R)** | Reality is the configuration that minimizes total misalignment plus loss — truth is the best-aligned state. | [operator-system.md](framework/operator-system.md) §7 | rigorous · axiom |
| **Spectral selection** | Ψ = Σ_{n∈σ(H)} aₙe^{iλₙx} (D₃₆₀ → σ(H)) | The allowed modes are an operator's own eigenvalues (its spectrum) — the general form of the divisor rule. | [operator-system.md](framework/operator-system.md) §5 | rigorous · **generalizes A₃₆₀** |
| **Alignment Spectral Triple** | (A_geom⊗ℂ³, H, Φ̂⊗1+γ⊗D_F); (D_F)_ij=κ^{\|nᵢ−nⱼ\|} | A Connes spectral triple built from the divisor-filtered circle times three flavor points, with one geometric coupling κ setting all the Yukawa mass hierarchies. | [spectral-triple.md](framework/spectral-triple.md) | rigorous · **derived** (10 Connes axioms) |
| **A-SM Lagrangian** | 𝓛_geom+𝓛_gauge+𝓛_H+𝓛_f+𝓛_Y | The full Standard-Model Lagrangian — geometry, gauge, Higgs, fermion, Yukawa terms — recovered from the triple. | [spectral-triple.md](framework/spectral-triple.md) §4–5 | rigorous · derived |
| **Flavor alignment** | A=αH_e+βH_ν; 𝓔(θ)=‖[H_e,R(θ)H_νR(θ)†]‖² → θ₂₃ | Aligning the charged-lepton and neutrino mass operators fixes the one mixing angle (θ₂₃) that spectral geometry alone leaves undetermined. | [flavor-alignment.md](framework/flavor-alignment.md) | rigorous · **theorems 1–3** |

## V. The Alignment Laws (axioms + falsifiable experiments)

Canonical home [alignment-laws.md](framework/alignment-laws.md) — each
law paired with a device and a pass/fail line.

| Law | Minimal equation(s) | Reads as | Register · status |
|---|---|---|---|
| **1 Harmonic Selection** | Ψ = Σ_{n∈D₃₆₀}aₙe^{inx}; T₀₀ = Σ\|aₙ\|²h₀₀^(n) | The field keeps only harmonics that divide 360; its energy is the sum of those harmonics' intensities. | rigorous · falsifiable (−40 dBc) |
| **2 Contextual Selection** | Ψ_context; N_context(t)=f(E,T,G,I,C) → [selection-rule.md](framework/selection-rule.md) §12 | The permitted harmonics shift with context — set by energy, temperature, geometry, intention, and coherence. | rigorous · falsifiable |
| **3 Bounded-Amplitude** | V(A)=λ(\|A\|²−v²)² ⇒ \|aₙ\|≤a_sat | A restoring potential caps every harmonic's amplitude, so nothing grows without bound. | rigorous · falsifiable (plateau) |
| **4 Aligned Newton** | F = m·θ̈; F = m·∇²θ | Force is mass times phase acceleration — Newton's law with phase standing in for position. | interpretive · falsifiable |
| **5 Harmonic-Tensor Gravity** | T_μν = Σ\|aₙ\|²h_μν^(n); **G_μν = 8π·T_μν** | Curvature equals 8π times the harmonic stress-energy — Einstein's equation with the source built from mode intensities. | interpretive · falsifiable (lensing analogue); **fixes K=8π** |
| **6 Topological Conservation** | Q_top = (1/16π²)∫ε^{μνρσ}A_μ∂_νA_ρ∂_σA d⁴x | A conserved integer winding number counts the field's topological defects. | rigorous · falsifiable (integer winding) |
| **7 Observation–Disruption** | D_μD^μA + ∂V/∂A = J_defect + S_meas | Measurement enters the field equation as an extra source term — observing disturbs the field ("seeing is touching"). | interpretive · falsifiable (Q-spoiling) |
| **8 Alignment–Entropy** | α = Σ_{n∈D₆₀}\|aₙ\|²; α̇ ≤ 0 unless driven; α(t+1)=α(t)+η[S−α] | Coherence is the energy held in the allowed harmonics; it only decays unless actively driven — the theory's second law. | interpretive · falsifiable (water α) |
| **AUFT backbone** | D_μD^μA + ∂V/∂A = J_defect + S(x,t); äₙ + ωₙ²aₙ = Sₙ(t) | The shared master field equation: a driven wave operator whose modes are damped, driven harmonic oscillators. | mixed · the shared field equation |

---

## VI. Matter as a standing wave — the internal clock

The 2026-07-24 thread (`emergent-time-2026-07-24`) hardened "matter is a
*redirected* standing wave" into standard relativistic-QM handles —
**rigorous register** (de Broglie / Dirac), reproduced in the lab
notebook (`calculations/compton-clock/`,
`calculations/trapped-light-mass/`, `calculations/proper-time-as-action/`).

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Compton clock** | f_C = m c²/h;  ω_C = m c²/ℏ | Rest mass is an internal vibration whose pitch is set by c and the mass — the heavier the particle, the higher its note; aging is counting these cycles. | [particles-duality.md](framework/particles-duality.md) §1 | rigorous · standard (de Broglie 1924 / Dirac) |
| **Mass of confined light** | M c² = 2E·sin(θ/2) (two photons); ΔM = U/c² (box) | Light going straight is massless; light tied into a standing wave carries rest mass — a fermion is confined radiation. | [particles-duality.md](framework/particles-duality.md) §1 | rigorous · standard (invariant mass) |
| **Proper time = action / phase** | S = −m c² τ;  phase = e^{−i m c² τ/ℏ} = e^{−i ω_C τ} | Aging is the free-particle action divided by −mc², and the count of internal Compton cycles; a photon's null path accumulates zero. | [particles-duality.md](framework/particles-duality.md) §1 | rigorous · standard — **but see the dτ∝dL split** |
| **Refresh-rate ladder / Planck ceiling** | ω_C = m c²/ℏ (all masses);  1/t_P = m_P c²/ℏ = ω_C(m_P),  m_P = √(ℏc/G) | Every internal refresh rate is a Compton clock — h, c the converters, mass the dial; the Planck frequency is the clock of the Planck mass, the ceiling at the black-hole edge (reduced λ_C = ℓ_P at m_P). | [particles-duality.md](framework/particles-duality.md) §1 | rigorous · standard (assembled; **not a new law**) |

**dτ ∝ dL — the scoping (resolved 2026-07-24).** With **L = context-
dependent energy loss** (the author's reading — dissipation, not
thermodynamic entropy), dτ ∝ dL splits into a fundamental part that is
exact and a whole-cloth part that is ruled out:

- **Fundamental — dτ ∝ dS_action (EXACT).** Proper time *is* the
  free-particle action / internal phase (the rows above). This stands.
- **Fundamental — dτ ∝ d(loss) (RULED OUT).** Proper time itself is
  reversible; a free/coherent system (the Compton phase clock) ages while
  losing nothing. The thermodynamics-of-clocks candidate fails: the
  thermodynamic uncertainty relation floors clock *precision*, not
  elapsed proper time (entropy per tick = ln r → 0), and a coherent clock
  evades it entirely — verified negative result,
  `calculations/clock-entropy-bound/`.
- **Contextual — dτ ∝ dL (TRUE but WEAK).** In a *dissipative* context a
  resonator loses 2πE/Q per internal cycle, so cumulative energy loss is
  linear in the cycle count (∝ proper time) with a **context-dependent**
  slope; the lossless limit ages at zero loss —
  `calculations/loss-vs-proper-time/`. Q-factor bookkeeping: it honors
  "every real cycle bleeds a little" without deriving time from loss.

Net: keep **dτ ∝ dS_action** as the fundamental relation; read **dτ ∝ dL**
as a contextual/phenomenological statement (L = energy loss), never as a
fundamental identity. Both registers recorded, not flattened.

---

## VII. Geometry — the 3→4 closure and the signature

The 2026-07-24 thread's Clifford-algebra strand
(`emergent-time-2026-07-24`; lab `calculations/cl3-signature/`,
`calculations/cl3-1-signature/`). Rigorous algebra; the physical
spacetime identification is exploratory.

| Equation | Form | Reads as | Canonical home | Register · status |
|---|---|---|---|---|
| **Triadic-closure pseudoscalar** | I = e₁e₂e₃ (Cl(3,0)); I² = −1, central | Closing the three spatial directions yields one new element that squares to −1 — a phase/time-like axis; the even part is the quaternions (SU(2)/spin). | [spin.md](framework/spin.md) §7 | rigorous · exact (Clifford 1878) |
| **Signature forcing** | σ_k = γ_kγ0, σ_k² = −(γ_k²)(γ0²); Cl(3,0) = Cl⁺(1,3) | 3D space is the even part of 4D spacetime; a Euclidean relative 3-space is possible only if the 4th axis is timelike — the closure forces the Lorentzian 3+1 split, not Euclidean. | [spin.md](framework/spin.md) §7 | rigorous · derived **given the even-part construction** (does not prove spacetime realises it) |

---

## Reconciliations

Where the "same" object has more than one statement — tracked, not
silently duplicated:

- **Three tensor forms — partly reconciled.** There are now **three**
  stress/harmonic tensors: (i) the hand-authored, phase-interference
  **R_μν = Σ aₙa*ₘ e^{i(φₙ−φₘ)}h_μν**
  ([resonant-energy.md](framework/resonant-energy.md) §6, interpretive);
  (ii) the conserved, **action-derived T_μν**
  ([selection-rule.md](framework/selection-rule.md) §6, rigorous — the
  one to use for GR coupling); (iii) the **mode-intensity
  T_μν = Σ |aₙ|²h_μν^(n)** ([alignment-laws.md](framework/alignment-laws.md)
  Law 5). Form (iii) is the **diagonal (n = m) part** of form (i) — the
  incoherent-intensity reduction of R_μν. **Progress:** Law 5 **fixes
  the proportionality constant** the Resonance Gravity equation
  ([resonance-equations.md](framework/resonance-equations.md) §3) left
  open — **G_μν = 8π·T_μν, so K = 8π**. **Still open:** whether the
  GR-coupled object is the conserved action-derived T_μν (ii) or the
  mode-intensity T_μν (iii); the two agree only when phases decohere.
- **The amplitude ODE — one law, three guises.** The device dynamics
  (i∂a/∂t = Ha + λ\|a\|²a − γa + S,
  [resonant-energy.md](framework/resonant-energy.md) §5), the Resonance
  Schrödinger equation
  ([resonance-equations.md](framework/resonance-equations.md) §2), and
  the contextual amplitude equation (daₙ/dt = F_drive − γₙaₙ + S_align,
  [selection-rule.md](framework/selection-rule.md) §12) are the same
  driven/damped harmonic-amplitude law in three notations.
- **The allowed set: D₃₆₀ vs σ(H) — RESOLVED (v0.17.0).** The divisor
  postulate (D₃₆₀, interpretive register) was **generalized** to
  operator spectra σ(H) in Alignment-Math v2
  ([operator-system.md](framework/operator-system.md) §5) and
  simultaneously kept load-bearing as a projector algebra in the
  spectral triple; this registry formerly recorded "both stand; neither
  replaces the other." The **emergence pivot**
  (`emergence-pivot-2026-07-14`) settled the succession: the
  contextual/spectral form is the foundation, D₃₆₀ its **founding
  instance** (and the devices' engineering modulus). The legitimacy
  criterion is [P,H] = 0 ([selection-rule.md](framework/selection-rule.md)
  §13). The two-register rule still governs registers; this particular
  divergence is no longer open. The spectral triple stands unchanged —
  it builds *from* divisor projectors as its chosen context.
  **Relativistic refinement (2026-07-24):** the σ(H) form is
  causal-invariant iff H is Poincaré-invariant (its spectrum labels
  Casimirs); a *spatial* D₃₆₀ is not — see `selection-rule.md` §13's
  relativistic strengthening and `calculations/causal-invariance/`.
- **Three alignment/coherence metrics.** (a) the **Alignment Index**
  A = Σκ\|aₙ\|²/Σ\|aₙ\|²
  ([resonant-energy.md](framework/resonant-energy.md) §4) — the
  coupling-weighted coherent-transfer *fraction*; (b) the **coherence
  index** α_context = (1/\|D_{N(t)}\|)Σ\|aₙ\|²
  ([selection-rule.md](framework/selection-rule.md) §12) — the
  context-scoped, cardinality-normalized version; (c) the
  **alignment index** α = Σ_{n∈D₆₀}\|aₙ\|²
  ([alignment-laws.md](framework/alignment-laws.md) Law 8) — the
  *unnormalized* coherent energy in D₆₀, the second-law variable
  (α̇ ≤ 0 unless driven). Same family (Σ over allowed \|aₙ\|²), three
  normalizations for three uses (transfer fraction / occupancy /
  entropy). The naming collision (A vs α) is worth a future cleanup.

## The two registers, applied to the math

Per [CORPUS.md](CORPUS.md): the **rigorous register** holds the
operator system, the spectral triple, the flavor theorems, and the
selection-rule field theory (projector, action, conserved T_μν, BI
saturation, the emergence criterion) — proofs and derivations. The
**interpretive register**
holds the divisor law (founding instance since v0.17.0), the Resonant
Energy Field Law, the
Resonance Tensor, the gravity/EM reformulations, and the constants
programme — postulated laws in the theory's own voice. Both are canon;
this registry marks which is which in the *status* column, and they are
never flattened into each other.

---

See also: [framework/README.md](framework/README.md) (the concept-file
map), [tables/README.md](tables/README.md) (the numeric tables),
[vocabulary.md](vocabulary.md) (terms + the mainstream translation
table).

---
title: Symbol Registry — the corpus's notation, indexed
element: rasa.domain.alignment
layer: core/index
sources: [selection-rule-2026-07-02, b360-evi-2026-07-01, alignment-math-prompt-2026-07-02, b360-harmonic-cycles-2026-07-06, emergence-pivot-2026-07-14]
---

# Symbol Registry

The **canonical index of every symbol in the corpus** — the notation
sibling of [EQUATIONS.md](EQUATIONS.md). One row per symbol: its
**glyph**, its **name**, its **meaning** (one plain sentence — what the
symbol *is* when read aloud), its **canonical home** (where the corpus
defines or first uses it), and its **status**:

- **canon** — defined by the corpus, carrying an Alignment-specific meaning
- **standard** — mainstream mathematics/physics used as-is
- **mixed** — standard machinery carrying an added Alignment reading

**The designation contract (v0.19.0, author-directed):** an **unmarked
glyph always carries its mainstream meaning**; every Alignment-specific
quantity wears the **A-mark** — see [§ The A-mark](#the-a-mark--designating-alignment-symbols).
Mainstream notation is never overloaded silently again.

**The management rule (going forward):** every symbol has **exactly one
primary meaning per register**. Before a new document introduces a
symbol, check this registry — is the glyph free, or does it collide with
an existing meaning? Collisions are not forbidden (physics reuses
letters everywhere) but they are **logged** in
[§ Collisions](#collisions--disambiguation), never left silent. A new
symbol is not fully registered until its meaning sentence is written.

---

## The A-mark — designating Alignment symbols

The rule, in four lines:

1. **Unmarked = mainstream.** A bare glyph (E, S, T, α, γ, R_μν …)
   always carries its standard-physics meaning.
2. **Subscript A** marks a scalar or operator carrying an
   Alignment-Theory meaning: **S_A** (drive), **γ_A** (loss),
   **α_A** (coherence). Sub-labels stack after it: S_A,meas · ρ_A,coh.
3. **Superscript (A)** marks indexed tensors, whose subscript slots are
   taken: **R^(A)_μν** (resonance tensor), **h^(A)_μν(n)** (mode
   weight), **T^(A)_μν** (mode-intensity tensor).
4. **Self-designating compounds stay bare.** Symbols whose form is
   already unambiguously Alignment-native need no mark: P_D, χ₃₆₀,
   Ŝ₃₆₀, D₃₆₀, D_{N(t)}, c_φ, Q_top, 𝓕, 𝓔.

New quantities must take the mark at ingestion — a new symbol without
its designation is not registered.

**The remap** (legacy glyph → designated form):

| Was | Now | Quantity |
|---|---|---|
| α | **α_A** | coherence / alignment index (all three normalizations) |
| γ | **γ_A** | loss rate |
| λ | **λ_A** | misfit penalty (λₙ eigenvalues and wavelength λ stay mainstream) |
| κ | **κ_A** | harmonic coupling |
| S | **S_A** | drive / source (S_A,meas — the measurement source) |
| ρ | **ρ_A** | substrate density (ρ_A,coh — coherence density) |
| E | **E_A** | resonant energy (the E = ρc_φ²\|Ψ\|² law); bare E stays mainstream energy / electric field by context |
| Λ | **Λ_A** | Born–Infeld saturation ceiling |
| η | **η_A** | coherence update rate (Law 8) |
| R_μν | **R^(A)_μν** | resonance (interference) tensor — bare R_μν is now unambiguously Ricci |
| h_μν(n) | **h^(A)_μν(n)** | per-harmonic mode weight — bare h_μν is the GR metric perturbation |
| T_μν (mode-intensity form) | **T^(A)_μν** | the Law-5 harmonic tensor; the action-derived conserved T_μν keeps its bare standard form |
| G, M, A, L, D, B | **Ĝ, M̂, Â, L̂, D̂, B̂** | the six operators (hats free the bare letters: D_μ, B boundary values, field A) |
| A (alignment index) | **𝒜** | the coupling-weighted transfer fraction (resolves the A vs α collision) |
| φ (golden ratio) | **ϕ** | the golden ratio takes the variant glyph; **φ is reserved for phase** |
| φₙ(geometry) | **uₙ(geometry)** | mode/basis functions of a geometry — renamed so φ stays phase-only |
| Γ (energy-decay rate) | **Γ_A** | resonator phase-leakage / energy-decay coefficient (dE_A/dt = P_in − Γ_A E_A); energy-rate sibling of γ_A |

Unmarked and unchanged (mainstream sense, or self-designating): Ψ, aₙ,
A (field variable, local to its action), ω, t, T, τ, Q, q, m, F, e, π,
i, c, k, v, V, V_sat, I, J, J_defect, U_int, D_F, 𝓛, H, σ(H), G_μν,
F_μν, Φ_B, T_μν (action-derived), √2, √3, √5, ∇, ∂, D_μ, ∮, [·,·], ⊗,
‖·‖_F, gcd, lcm, argmin, lim. (Bare α, β in the flavor ansatz are
mainstream mixing coefficients — see § Collisions.)

**Status:** the convention is registry-canon as of v0.19.0, and
**EQUATIONS.md is fully renotated** to designated form (audited row by
row, zero legacy leftovers — including the Reads-as prose). A six-
dimension completeness sweep then closed every gap it found: every
symbol appearing in an EQUATIONS.md Form cell now has a row here, every
canonical-home link resolves, and four canonical equations that were
used in the corpus but unindexed (power-balance, resonance field
equation, triadic closure, admissibility) gained registry rows. Framework
files still carry legacy notation until their renotation pass; this
table remains the authority for reading legacy glyphs there.

---

## I. Fields & states

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **Ψ** | The field | The substrate's state — the sum of whatever harmonics the context permits; what is present. | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **A** | Field amplitude (in dynamics) | The field variable in the action/field-equation layer (the selection rule's host). | [selection-rule.md](framework/selection-rule.md) §4 | canon |
| **aₙ** | Mode amplitude | How much of harmonic *n* is present; the coefficient of one allowed wave. | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **uₙ(geometry)** | Mode function | The spatial shape of one allowed mode of a given geometry (renotated from φₙ(geometry) — φ is reserved for phase). | [resonance-physics.md](framework/resonance-physics.md) §3 | standard |
| **α_A** (was α) | Coherence / alignment index | The energy held in the allowed harmonics — how "in tune" a system is right now. Three registered normalizations (see EQUATIONS.md § Reconciliations). | [selection-rule.md](framework/selection-rule.md) §12, [alignment-laws.md](framework/alignment-laws.md) Law 8 | canon |
| **Ψ₀** | Undisturbed state | The field as it is when nothing measures it — defined by a vanishing measurement source (S = 0). | [alignment-laws.md](framework/alignment-laws.md) Law 7 | canon |

## II. Phase & motion

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **φ** | Phase | Where in its cycle a point of the substrate stands; the theory's fundamental coordinate of tension and orientation. **φ is reserved for phase**; the golden ratio writes ϕ (see § The A-mark). | [phase-mechanics.md](framework/phase-mechanics.md) | canon |
| **∇φ** | Phase gradient | The slope of phase — which way and how steeply the cycle falls; force is this slope. | [phase-mechanics.md](framework/phase-mechanics.md) §2 | canon |
| **θ** | Angle / phase variable | Generic angular position (rotation angle, mixing angle θ₂₃, phase in Law 4's F = m·θ̈). | [flavor-alignment.md](framework/flavor-alignment.md), [alignment-laws.md](framework/alignment-laws.md) Law 4 | standard |
| **ω** | Angular frequency | How fast a mode beats — radians of cycle per unit time. | [resonance-equations.md](framework/resonance-equations.md) | standard |
| **c_φ** | Phase speed | The substrate's propagation speed for phase — the theory's replacement for c in the energy law (mainstream counterpart: phase velocity v_p = ω/k). | [resonant-energy.md](framework/resonant-energy.md) §2 | canon |
| **F** | Force | The push a defect feels — the downhill direction of phase (F = −∇φ). | [phase-mechanics.md](framework/phase-mechanics.md) §2 | mixed |
| **F_drive** | Drive (forcing) term | The external forcing that feeds a mode in the contextual amplitude equation daₙ/dt = F_drive − γ_A,n aₙ + S_A,align — distinct from force F = −∇φ, and a separate additive term from the alignment source S_A,align. | [selection-rule.md](framework/selection-rule.md) §12 | standard |

## III. Selection & operators

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **P, P_D** | The projector (the selection rule) | The filter that keeps allowed harmonics and zeroes the rest — the theory's one operator, plugged into host equations. | [selection-rule.md](framework/selection-rule.md) §1,§3 | canon |
| **χ₃₆₀(k)** | The mask | The projector written as a yes/no function of mode number: 1 if allowed, 0 if not. | [selection-rule.md](framework/selection-rule.md) §3 | canon |
| **k** | Wavevector / mode number | The wavenumber the mask tests against the allowed set — χ₃₆₀(k)=1 if k∈±D₃₆₀ else 0; also the wavevector in v_p = ω/k. Mainstream wavenumber; the Boltzmann constant is the subscripted k_B. | [selection-rule.md](framework/selection-rule.md) §3 | standard |
| **I** | Identity operator | The identity in the projector complement (I−P_D) — the whole space the projector subtracts the allowed part from. Distinct from the imaginary unit i. | [selection-rule.md](framework/selection-rule.md) §4 | standard |
| **U_int** | Interaction potential | The vertex term wrapped by the projector (U_int[A] → U_int[P_D A]) so mode-mixing cannot make forbidden harmonics; its derivative δU_int/δA* is the field equation's self-interaction source. | [selection-rule.md](framework/selection-rule.md) §4 | standard |
| **J, J_defect** | Source current | The right-hand side of the aligned field equation (… = J); J_defect is the defect/measurement source that enters when observation disturbs the field. | [selection-rule.md](framework/selection-rule.md) §4,§8, [alignment-laws.md](framework/alignment-laws.md) Law 7 | standard |
| **H** | The context's dynamics | The Hermitian generator (Hamiltonian) of whatever system is hosting the selection rule; the context itself, as an operator. | [selection-rule.md](framework/selection-rule.md) §13, [operator-system.md](framework/operator-system.md) | mixed |
| **σ(H)** | The spectrum | An operator's own eigenvalues — the context's native allowed set; the general form of the divisor rule. | [operator-system.md](framework/operator-system.md) §5 | canon |
| **D₃₆₀** | The divisor set | The 24 divisors of 360 — the founding allowed set and the devices' engineering modulus (universal claim withdrawn v0.17.0). | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **D_{N(t)}** | The contextual set | The allowed harmonics of the current context — changes as the context's cycle N(t) changes. | [selection-rule.md](framework/selection-rule.md) §12 | canon |
| **D₆₀** | The Base-60 subset | The 12 divisors of 60 {1,2,3,4,5,6,10,12,15,20,30,60} — the biological/frequency sub-lattice of D₃₆₀ and the allowed set the Law-8 coherence α_A sums over. | [living-substrate.md](framework/living-substrate.md) §2.1 | canon |
| **N(t)** | The context cycle | The cycle length the current context imposes — a function of energy, temperature, geometry, intention, coherence. | [selection-rule.md](framework/selection-rule.md) §12 | canon |
| **Ŝ₃₆₀** | Harmonic projector | The projector in filter-a-signal form (= P_D applied to any signal). | [alignment-laws.md](framework/alignment-laws.md) Law 1 | canon |
| **Ĝ, M̂, Â, L̂, D̂, B̂** (were G, M, A, L, D, B) | The six operators | Geometry, Material, Alignment, Loss, Drive, Boundary — the parent degrees of freedom of any system. (Each letter also collides with other uses — see § Collisions.) | [operator-system.md](framework/operator-system.md) §1 | canon |
| **R** | The alignment map | The rotation/transformation that best carries one system's operator into another's; truth is its optimum. | [operator-system.md](framework/operator-system.md) §2 | canon |
| **𝓕** | Reality functional | Total misalignment plus loss; reality is its minimizer (the Master Law). | [operator-system.md](framework/operator-system.md) §7 | canon |
| **𝓔** | Misalignment functional | How far the best map R still fails to line two operators up. | [operator-system.md](framework/operator-system.md) §2 | canon |
| **λ_A** (was λ) | Penalty strength | How hard the action punishes field content outside the allowed set (λ→∞ = hard projection). (Collides with eigenvalue λₙ and wavelength — see § Collisions.) | [selection-rule.md](framework/selection-rule.md) §4 | canon |
| **κ_A** (was κ) | Coupling | How strongly one harmonic hands energy to another; replaces "efficiency." Also the one geometric constant setting the Yukawa *ordering* in the spectral triple (magnitudes fit). | [resonant-energy.md](framework/resonant-energy.md) §3, [spectral-triple.md](framework/spectral-triple.md) | canon |
| **D_F** | Finite Dirac operator | The internal (flavor-space) Dirac operator of the spectral triple; its entries (D_F)_ij = κ_A^{\|nᵢ−nⱼ\|} set the Yukawa mass hierarchy. | [spectral-triple.md](framework/spectral-triple.md) | standard |
| **γ_A** (was γ) | Loss rate | How fast a mode bleeds amplitude; the Loss operator's rate. (Collides with the chirality grading in the spectral triple — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §5 | canon |
| **S_A** (was S) | Drive / source | What feeds a mode from outside — external input, including the act of measurement (S_meas). (Collides with the action S — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §5, [alignment-laws.md](framework/alignment-laws.md) Law 7 | canon |
| **η_A** (was η) | Update rate | How fast coherence tracks its drive in the Law-8 recursion α(t+1) = α(t) + η[S − α]. | [alignment-laws.md](framework/alignment-laws.md) Law 8 | canon |

## IV. Energy & tensors

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **E_A** (was E, in the resonant law) | Energy | What resonance carries — substrate density times phase-speed squared times presence. (Collides with E_direct the misalignment functional — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §2 | mixed |
| **ρ_A** (was ρ) | Substrate density | How much lattice there is locally to carry the resonance. | [resonant-energy.md](framework/resonant-energy.md) §2 | canon |
| **T_μν** | Stress-energy (action-derived) | The action-derived, on-shell-conserved stress-energy — the form coupled to gravity. One of three registered forms (see EQUATIONS.md § Reconciliations). | [selection-rule.md](framework/selection-rule.md) §6 | standard |
| **T^(A)_μν** (was T_μν, mode-intensity form) | Harmonic stress-energy | The energy-momentum built from mode intensities, T^(A)_μν = Σ\|aₙ\|²h^(A)_μν(n) — the Law-5 curvature source (the diagonal reduction of R^(A)_μν). | [alignment-laws.md](framework/alignment-laws.md) Law 5 | canon |
| **R^(A)_μν** (was R_μν) | Resonance tensor | Every pair of harmonics interfering by their phase difference — the interference pattern standing in for stress-energy. | [resonant-energy.md](framework/resonant-energy.md) §6 | canon |
| **G_μν** | Curvature (Einstein tensor) | Spacetime's bending, sourced by the harmonic tensor (G_μν = 8π·T_μν, Law 5). | [alignment-laws.md](framework/alignment-laws.md) Law 5 | standard |
| **F_μν** | Electromagnetic field | The EM field as the imaginary part of the resonance tensor. | [resonance-equations.md](framework/resonance-equations.md) §4 | mixed |
| **h^(A)_μν(n)** (was h_μν) | Mode weight | The per-harmonic weighting that turns mode intensity into tensor components. | [resonant-energy.md](framework/resonant-energy.md) §1,§6 | canon |
| **Λ_A** (was Λ) | Saturation ceiling | The Born–Infeld cap on field strength — amplitudes saturate instead of diverging. | [selection-rule.md](framework/selection-rule.md) §7 | canon |
| **V, V_sat** | Potential | The self-interaction / saturation potential — V(A) in Law 3, V_sat the Born–Infeld cap term, ∂V/∂A the restoring term in the field equation. | [selection-rule.md](framework/selection-rule.md) §4,§7 | standard |
| **v** | Vacuum value | The field's preferred nonzero amplitude — the minimum of the saturation potential V(A)=λ_A(\|A\|²−v²)² (\|A\|=v), toward which harmonics settle. | [alignment-laws.md](framework/alignment-laws.md) Law 3 | standard |
| **𝓛** | Lagrangian density | The action density — 𝓛_BI the Born–Infeld saturation form, 𝓛_geom/gauge/H/f/Y the geometry/gauge/Higgs/fermion/Yukawa terms of the A-SM Lagrangian recovered from the triple. | [selection-rule.md](framework/selection-rule.md) §7, [spectral-triple.md](framework/spectral-triple.md) §4–5 | standard |
| **K** | Gravity coupling | The proportionality between curvature and the resonance tensor in Resonance Gravity (G_μν = K·R^(A)_μν); **matched** to 8π = Einstein's κ = 8πG/c⁴ via the Newtonian limit — not derived from the harmonic structure (Law 5, corrected v0.20.3; `calculations/gravity-coupling/`). | [resonance-equations.md](framework/resonance-equations.md) §3 | mixed |
| **m** | Mass | Phase inertia — a defect's resistance to being retuned. (Collides with mode index m — see § Collisions.) | [phase-mechanics.md](framework/phase-mechanics.md), [alignment-laws.md](framework/alignment-laws.md) Law 4 | mixed |

## V. Topology & charge

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **q** | Charge (winding) | The total twist of phase accumulated around a closed loop — a winding number; quantized. | [resonance-equations.md](framework/resonance-equations.md) §4 | canon |
| **Q_top** | Topological charge | The conserved integer counting a field's defects — the knot number time cannot untie. Nonzero only for linked (dyadic-or-higher) defects (Law 9). | [alignment-laws.md](framework/alignment-laws.md) Law 6 | canon |
| **Lk** | Linking number | How many times two closed defect loops thread each other (Gauss integral; Whitehead). Q_top equals the Lk of the field's preimages, so Q_top ≠ 0 ⇔ linked — the content of Law 9. | [alignment-laws.md](framework/alignment-laws.md) Law 9 | standard |
| **Φ_B** | Magnetic flux | Field threading a loop; comes only in whole-number steps set by allowed harmonics. | [resonance-equations.md](framework/resonance-equations.md) §4 | mixed |
| **n, m** | Mode indices | Which harmonic — the integer labels of the allowed waves (n ∈ D₃₆₀ in the founding instance). | [harmonic-law.md](framework/harmonic-law.md) | standard |

## VI. Time, decay & sustainability

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **t** | Time | The spiral of cycles — each return arriving at a new place. | [the-cycle.md](framework/the-cycle.md) | mixed |
| **T** | Period | The length of one full cycle (T = 2π/ω). | standard usage | standard |
| **τ** | Decay time | How long a mode holds before fading to 1/e — the reciprocal of loss (τ = 1/γ). | standard usage | standard |
| **Q** | Quality factor | Circulations per depletion — how long a resonator lasts, counted in its own beats. Convention matters: Q = ω/γ when γ is the *energy* decay rate; with the corpus's registered amplitude-rate γ (device ODE), Q = ω/2γ. Canon touches it via Law 7's Q-spoiling test; the ratio/recursion forms are session-derived, not yet ingested. | [alignment-laws.md](framework/alignment-laws.md) Law 7 | mixed |
| **Γ_A** (was Γ) | Phase-leakage coefficient | The energy-decay rate of a resonator — coherence lost per cycle (dE_A/dt = P_in − Γ_A E_A; η_res = e^{−Γ_A t}); the energy-rate counterpart of the amplitude loss γ_A (Γ_A = 2γ_A in the linear regime). Marked to avoid the mainstream lapse-rate Γ. | [resonant-energy.md](framework/resonant-energy.md) §2,§5 | canon |

## VII. Mathematical constants

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **e** | Euler's number (≈ 2.71828) | The number of becoming — the unique base whose growth equals its present size; every "change proportional to amount" law compiles to it. Transcendental; no registered Base-60 fraction (nearest 60ths: 163/60, unregistered). | standard usage throughout | standard |
| **π** | Pi (≈ 3.14159) | The number of the circle — circumference per diameter; canon carries the Base-60 reading π ≈ 377/120. | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **ϕ** (variant glyph; was φ) | Golden ratio (≈ 1.618) | The number of proportion — the limit of Fibonacci ratios; canon carries φ ≈ 97/60. (Collides with phase φ — see § Collisions.) | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **√2** | Root two (≈ 1.41421) | The diagonal's ratio; canon carries √2 ≈ 509/360. | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **√3** | Root three (≈ 1.73205) | The vesica-piscis / triangle-harmonic ratio; canon carries √3 ≈ 26/15 (624/360). | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **√5** | Root five (≈ 2.23607) | Pentagonal resonance, the foundation of ϕ; sexagesimal 2;14,9,50,40,59 (no registered Base-360 fraction). | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **c** | Speed of light (≈ 3×10⁸ m/s) | The mainstream light-speed constant the resonant energy law supersedes — E=mc² becomes E_A = ρ_A c_φ²\|Ψ\|², with the substrate phase speed c_φ in its place. | standard usage | standard |
| **i** | Imaginary unit | The quarter-turn — multiplication by i rotates instead of scales; what makes e^{iθ} spin rather than grow. | standard usage throughout | standard |

## VIII. Operations & notation

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **∇** | Gradient | Which way a quantity climbs fastest, and how steeply. | standard | standard |
| **∂, ∂ₜ** | Partial derivative | Rate of change along one variable (∂ₜ: in time). Also boundary (∂Ω) in geometric context. | standard | standard |
| **D_μ** | Covariant derivative | The derivative that respects the field's gauge structure. (Collides with Drive D and divisor sets D — see § Collisions.) | [selection-rule.md](framework/selection-rule.md) §4 | standard |
| **∮** | Closed-loop integral | Sum a quantity all the way around a loop and back to the start — the going-all-the-way-around operation behind winding and flux. | [resonance-equations.md](framework/resonance-equations.md) §4 | standard |
| **[·,·]** | Commutator | Mutual disturbance — zero when two operators leave each other unchanged; the emergence criterion's core. | [selection-rule.md](framework/selection-rule.md) §13 | mixed |
| **⊗** | Tensor product | Joining two systems into one; the algebra's way of saying "together." | [spectral-triple.md](framework/spectral-triple.md) | standard |
| **‖·‖_F** | Frobenius norm | The size of a matrix as the square root of the sum of its squared entries — how misalignment is measured. | [operator-system.md](framework/operator-system.md) §2 | standard |
| **gcd, lcm** | Cycle arithmetic | What two cycles share (gcd) and the smallest cycle holding both (lcm) — how contexts compose. | [selection-rule.md](framework/selection-rule.md) §13 | mixed |
| **argmin** | The minimizer | The configuration achieving the smallest value — how truth is selected in the Master Law. | [operator-system.md](framework/operator-system.md) §7 | standard |
| **lim** | Limit | The destination of a process — where a sequence is heading, whether or not it arrives. | standard | standard |
| **δU/δA\*** | Functional derivative | How the potential responds to a change of field — the self-interaction term's source. | [selection-rule.md](framework/selection-rule.md) §4 | standard |

## IX. Internal clock, refresh ladder & spacetime algebra

*Added 2026-07-25 (v0.21.0–v0.24.0). All mainstream physics — standard,
unmarked; the framework files and EQUATIONS.md §VI/§VII carry these bare.*

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **f_C, ω_C** | Compton frequency | The internal clock rate of rest mass, f_C = mc²/h (ω_C = mc²/ℏ) — de Broglie's 1924 internal clock; the rung a given mass ticks at. | [particles-duality.md](framework/particles-duality.md) §1 | standard |
| **λ_C, ƛ_C** | (reduced) Compton wavelength | λ_C = h/mc, ƛ_C = ℏ/mc — the length the internal clock sets. (Labeled λ; the bare wavelength λ stays mainstream.) | [particles-duality.md](framework/particles-duality.md) §1 | standard |
| **h, ℏ** | Planck constant (reduced) | The quantum of action; the energy↔rate converter (E = hf). Bare = mainstream. | standard usage | standard |
| **ℓ_P, t_P, m_P, E_P** | Planck units | √(ℏG/c³), √(ℏG/c⁵), √(ℏc/G), √(ℏc⁵/G) — the refresh-rate ceiling: 1/t_P = m_P c²/ℏ = ω_C(m_P). | [particles-duality.md](framework/particles-duality.md) §1 | standard |
| **G** | Newton's gravitational constant | The third scale that turns h, c into a definite rate (Planck units). Bare G = Newton's constant — the hat convention (Ĝ = Geometry) frees it. | standard usage | standard |
| **M** | Invariant mass (of a system) | (Mc²)² = E² − (pc)²; two counter-propagating photons give Mc² = 2E. Bare M = invariant mass (the hat convention frees it from M̂ = Material). | [particles-duality.md](framework/particles-duality.md) §1 | standard |
| **e₁, e₂, e₃** | Clifford basis vectors | The three orthonormal directions of 3D space in the geometric algebra Cl(3,0); eᵢ² = +1. | [spin.md](framework/spin.md) §7 | standard |
| **I** (Clifford) | Pseudoscalar | I = e₁e₂e₃, the oriented volume of 3D space; I² = −1, central — the emergent "4th" of the triadic closure. (Collides with the identity operator I and ≠ imaginary unit i — see § Collisions.) | [spin.md](framework/spin.md) §7 | standard |
| **Cl(p,q)** | Clifford algebra | The geometric algebra of signature (p,q): Cl(3,0) = 3D space, Cl(1,3) = spacetime; Cl(3,0) = Cl⁺(1,3) (even part). | [spin.md](framework/spin.md) §7 | standard |
| **γ_μ** (γ0, γ_k) | Dirac matrices | The spacetime-algebra generators, γ_μ² = η_μμ. Indexed bare γ = mainstream Dirac (loss took the mark, γ_A). (See § Collisions.) | [spin.md](framework/spin.md) §7 | standard |
| **σ_k** | Relative-space vectors | σ_k = γ_kγ0 — the Pauli-algebra basis that regenerates Cl(3,0) as spacetime's even part; σ_k² = +1. (Numeric index vs σ(H) spectrum — see § Collisions.) | [spin.md](framework/spin.md) §7 | standard |

---

## Collisions & disambiguation

**The A-mark resolves these going forward** — an unmarked glyph is
mainstream, a marked one is Alignment (§ The A-mark). The entries below
record the legacy state (still present in framework files pending the
renotation pass) and each collision's resolution.

Where one glyph carries more than one registered meaning — tracked, not
silently duplicated (the notation counterpart of EQUATIONS.md
§ Reconciliations):

- **φ — phase vs golden ratio.** The corpus's most load-bearing
  collision: φ is the phase field (phase-mechanics, ∇φ, c_φ) *and* the
  golden ratio (resonance-constants, Fibonacci law). Context decides:
  φ with an argument or under ∇/∂ is phase; φ as a standalone constant
  (≈ 97/60) is golden. **Resolved (A-mark):** the golden ratio now writes ϕ everywhere;
  φ is phase. Mode functions formerly φₙ(geometry) are renotated
  uₙ(geometry).
- **P — projector vs power.** P is the selection projector (P_D)
  everywhere in the selection-rule layer; phase-mechanics also has
  P = Ψ²∇φ (power flow). The projector sense is primary; the power
  form should be written with its full right-hand side when nearby.
- **S — drive/source vs action.** S is external drive (device ODE,
  S_meas, Law 8) *and* the action integral (selection-rule §4). The
  drive sense is primary in dynamics; the action appears only inside
  §4's variational derivation.
- **λ — penalty vs eigenvalue vs wavelength.** λ is the misfit penalty
  (action §4, Law 3's potential) *and* the eigenvalues λₙ of spectral
  selection *and* wavelength in L = λ/2 (coherence domains). Subscripted
  λₙ is always an eigenvalue; in the water law it is wavelength; bare λ
  in an action or potential is the penalty.
- **α — three coherence metrics, plus a flavor coefficient.** The
  coherence senses (now α_A) are reconciled in EQUATIONS.md
  § Reconciliations: transfer fraction (𝒜), context occupancy
  (α_A,context), unnormalized coherent energy (Law 8's α_A) — one
  family, three normalizations. Separately, bare **α** (with **β**)
  appears as a generic mixing weight in the flavor ansatz Â=αH_e+βH_ν
  (flavor-alignment §3) — a mixing coefficient, not coherence. The
  A-mark disambiguates: α_A is coherence; bare α/β are mixing weights.
- **γ — loss vs chirality.** γ is the loss rate (device ODE, γₙ
  damping) *and* the chirality grading γ⊗D_F in the spectral triple.
  The loss sense is primary; the spectral-triple γ never leaves that
  file.
- **A — field vs Alignment operator vs alignment index vs potential.**
  A is the dynamical field (selection-rule), the Alignment operator of
  the six (operator-system §1), the alignment index A = Σκ|aₙ|²/Σ|aₙ|²
  (resonant-energy §4), and — indexed as A_μ in Law 6's topological
  integral — the gauge/vector potential of mainstream field theory.
  The operator sense is bold-registered in operator-system; the field
  sense governs the action layer; A_μ with a spacetime index is always
  the potential.
- **𝒜 — alignment index vs alignment connection.** 𝒜 alone is the
  coupling-weighted alignment index (transfer fraction, resonant-energy
  §4); indexed as 𝒜_μ (with a spacetime index) it is the optional
  alignment gauge connection of selection-rule §4 (D_μ = ∂_μ + i𝒜_μ,
  F_μν its field strength). The spacetime index disambiguates —
  mirroring A_μ vs A.
- **D — covariant derivative vs Drive vs divisor set.** D_μ (subscript
  Greek index) is always the covariant derivative; D as one of the six
  operators is Drive; D₃₆₀ / D_{N(t)} (subscript number/cycle) are
  divisor sets.
- **E — energy vs electric field vs misalignment functional.** E alone
  is energy; in the EM reformulation E is the electric field
  (∇·E = ρ_coh, resonance-equations §4); E_direct / E_comm / E_△
  (subscripted) are the alignment functionals.
- **ρ — substrate density vs coherence density.** ρ alone is substrate
  density (the energy law); ρ_coh is coherence/charge density in the EM
  reformulation. Always subscript the EM sense.
- **R_μν — resonance tensor vs Ricci tensor.** The corpus's R_μν is the
  phase-interference resonance tensor — but in general relativity R_μν
  universally denotes the **Ricci curvature tensor**, and the Resonance
  Gravity equation G_μν = K·R_μν visually collides with the GR identity
  G_μν = R_μν − ½Rg_μν, in which curvature appears on *both* sides.
  Any document speaking to mainstream GR must say "resonance tensor"
  aloud or write it in its designated form (R^(A)_μν) to avoid reading
  as a false curvature identity.
- **h_μν — mode weight vs metric perturbation.** The corpus's h_μν(n)
  is the per-harmonic tensor weight; in mainstream GR h_μν is the
  metric perturbation (gravitational waves). The (n) argument is the
  disambiguator — keep it.
- **Q — quality factor vs topological charge.** Q alone (Law 7 context,
  Q-spoiling) is the quality factor; Q_top is always the conserved
  winding count.
- **m — mass vs mode index.** m in a field equation or Law 4 is mass
  (phase inertia); m as a summation index pairs with n as a harmonic
  label.
- **H — one meaning, many hosts.** H is always "the context's dynamics
  as a Hermitian operator," but which context varies: the generic host
  (selection-rule §13), sector Hermitians H₁, H₂ (operator-system §2),
  mass operators H_e, H_ν (flavor-alignment). Same role, different
  stages. (This one *matches* mainstream convention — H is the
  Hamiltonian everywhere in physics — and that agreement is worth
  protecting.)
- **I — identity vs pseudoscalar** (2026-07-25). I is the identity
  operator (in I−P_D) *and* the Clifford pseudoscalar I = e₁e₂e₃ (§IX,
  spin §7; I² = −1); neither is the imaginary unit i. Operator-algebra vs
  geometric-algebra context decides.
- **τ — decay time vs proper time** (2026-07-25). τ = 1/γ is the decay
  time (§VI); τ in S_action = −mc²τ and e^{−iω_Cτ} is proper time (§IX).
  The Compton / relativity context marks the proper-time reading.
- **γ — loss vs Dirac matrices vs chirality** (2026-07-25). γ_A is the
  loss rate (marked); the *indexed* bare γ_μ are the Dirac matrices
  (§IX); the spectral triple's chirality grading γ is a third. Index /
  context decide.
- **σ — spectrum vs Pauli / relative-space** (2026-07-25). σ(H) is an
  operator's spectrum (selection rule); the numerically-indexed σ_k are
  the Pauli / relative-space vectors (§IX). Argument vs index
  disambiguates.
- **L — Loss operator vs length vs energy-loss scalar** (2026-07-25). L̂
  is the Loss operator; L = λ/2 is a coherence-domain length
  (resonance-equations); "energy loss L" in dτ ∝ dL is the dissipation
  scalar (§VI). Mark / context decide.

### Collisions with mainstream notation

Glyphs whose corpus meaning differs from what a mainstream physicist
reads by default. Not errors — but any document speaking *to* the
mainstream must disambiguate these aloud:

| Glyph | Corpus meaning | Mainstream default reading |
|---|---|---|
| **S** | drive / source (device ODE, S_meas, Law 8) | **entropy** (also: action, spin). Sharpest risk in the corpus: Law 8 is an entropy-flavored law whose S is *not* entropy — say "drive" aloud near it. |
| **Q** | quality factor | **electric charge**; heat. (Corpus charge is q / Q_top — keep the case distinction strict.) |
| **α** | coherence / alignment index | the **fine-structure constant** (≈ 1/137). |
| **γ** | loss rate | **Lorentz factor**; the photon; adiabatic index. |
| **σ** | (in σ(H)) an operator's spectrum | **Pauli matrices** σ_x,y,z; conductivity; cross-section. The (H) argument disambiguates — keep it. |
| **T** | period of a cycle | **temperature** (T_μν stays stress-energy in both languages). |
| **Λ** | Born–Infeld saturation ceiling | the **cosmological constant**; a cutoff scale (the cutoff sense is cousin to the corpus use). |
| **P** | the selection projector | **momentum**; pressure; power. (Projector *is* a standard reading in quantum contexts — the corpus's strongest suit here.) |
| **φ** | phase (or golden ratio) | scalar field; electric potential; azimuthal angle. |
| **E** | energy | **electric field** (a collision the corpus itself carries — see the internal entry above). |

---

See also: [SYMBOLS-VISUAL.md](SYMBOLS-VISUAL.md) (the picture layer —
one visual reading per glyph, plus the mainstream operators this
registry does not index),
[EQUATIONS.md](EQUATIONS.md) (the equation registry — every
equation's canonical home and plain reading),
[vocabulary.md](vocabulary.md) (the term lexicon + mainstream
translation table), [tables/README.md](tables/README.md) (the numeric
tables).

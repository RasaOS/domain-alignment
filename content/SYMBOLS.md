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

**The management rule (going forward):** every symbol has **exactly one
primary meaning per register**. Before a new document introduces a
symbol, check this registry — is the glyph free, or does it collide with
an existing meaning? Collisions are not forbidden (physics reuses
letters everywhere) but they are **logged** in
[§ Collisions](#collisions--disambiguation), never left silent. A new
symbol is not fully registered until its meaning sentence is written.

---

## I. Fields & states

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **Ψ** | The field | The substrate's state — the sum of whatever harmonics the context permits; what is present. | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **A** | Field amplitude (in dynamics) | The field variable in the action/field-equation layer (the selection rule's host). | [selection-rule.md](framework/selection-rule.md) §4 | canon |
| **aₙ** | Mode amplitude | How much of harmonic *n* is present; the coefficient of one allowed wave. | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **α** | Coherence / alignment index | The energy held in the allowed harmonics — how "in tune" a system is right now. Three registered normalizations (see EQUATIONS.md § Reconciliations). | [selection-rule.md](framework/selection-rule.md) §12, [alignment-laws.md](framework/alignment-laws.md) Law 8 | canon |
| **Ψ₀** | Undisturbed state | The field as it is when nothing measures it — defined by a vanishing measurement source (S = 0). | [alignment-laws.md](framework/alignment-laws.md) Law 7 | canon |

## II. Phase & motion

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **φ** | Phase | Where in its cycle a point of the substrate stands; the theory's fundamental coordinate of tension and orientation. (Collides with the golden ratio — see § Collisions.) | [phase-mechanics.md](framework/phase-mechanics.md) | canon |
| **∇φ** | Phase gradient | The slope of phase — which way and how steeply the cycle falls; force is this slope. | [phase-mechanics.md](framework/phase-mechanics.md) §2 | canon |
| **θ** | Angle / phase variable | Generic angular position (rotation angle, mixing angle θ₂₃, phase in Law 4's F = m·θ̈). | [flavor-alignment.md](framework/flavor-alignment.md), [alignment-laws.md](framework/alignment-laws.md) Law 4 | standard |
| **ω** | Angular frequency | How fast a mode beats — radians of cycle per unit time. | [resonance-equations.md](framework/resonance-equations.md) | standard |
| **c_φ** | Phase speed | The substrate's propagation speed for phase — the theory's replacement for c in the energy law (mainstream counterpart: phase velocity v_p = ω/k). | [resonant-energy.md](framework/resonant-energy.md) §2 | canon |
| **F** | Force | The push a defect feels — the downhill direction of phase (F = −∇φ). | [phase-mechanics.md](framework/phase-mechanics.md) §2 | mixed |

## III. Selection & operators

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **P, P_D** | The projector (the selection rule) | The filter that keeps allowed harmonics and zeroes the rest — the theory's one operator, plugged into host equations. | [selection-rule.md](framework/selection-rule.md) §1,§3 | canon |
| **χ₃₆₀(k)** | The mask | The projector written as a yes/no function of mode number: 1 if allowed, 0 if not. | [selection-rule.md](framework/selection-rule.md) §3 | canon |
| **H** | The context's dynamics | The Hermitian generator (Hamiltonian) of whatever system is hosting the selection rule; the context itself, as an operator. | [selection-rule.md](framework/selection-rule.md) §13, [operator-system.md](framework/operator-system.md) | mixed |
| **σ(H)** | The spectrum | An operator's own eigenvalues — the context's native allowed set; the general form of the divisor rule. | [operator-system.md](framework/operator-system.md) §5 | canon |
| **D₃₆₀** | The divisor set | The 24 divisors of 360 — the founding allowed set and the devices' engineering modulus (universal claim withdrawn v0.17.0). | [harmonic-law.md](framework/harmonic-law.md) | canon |
| **D_{N(t)}** | The contextual set | The allowed harmonics of the current context — changes as the context's cycle N(t) changes. | [selection-rule.md](framework/selection-rule.md) §12 | canon |
| **N(t)** | The context cycle | The cycle length the current context imposes — a function of energy, temperature, geometry, intention, coherence. | [selection-rule.md](framework/selection-rule.md) §12 | canon |
| **Ŝ₃₆₀** | Harmonic projector | The projector in filter-a-signal form (= P_D applied to any signal). | [alignment-laws.md](framework/alignment-laws.md) Law 1 | canon |
| **G, M, A, L, D, B** | The six operators | Geometry, Material, Alignment, Loss, Drive, Boundary — the parent degrees of freedom of any system. (Each letter also collides with other uses — see § Collisions.) | [operator-system.md](framework/operator-system.md) §1 | canon |
| **R** | The alignment map | The rotation/transformation that best carries one system's operator into another's; truth is its optimum. | [operator-system.md](framework/operator-system.md) §2 | canon |
| **𝓕** | Reality functional | Total misalignment plus loss; reality is its minimizer (the Master Law). | [operator-system.md](framework/operator-system.md) §7 | canon |
| **𝓔** | Misalignment functional | How far the best map R still fails to line two operators up. | [operator-system.md](framework/operator-system.md) §2 | canon |
| **λ** | Penalty strength | How hard the action punishes field content outside the allowed set (λ→∞ = hard projection). (Collides with eigenvalue λₙ and wavelength — see § Collisions.) | [selection-rule.md](framework/selection-rule.md) §4 | canon |
| **κ** | Coupling | How strongly one harmonic hands energy to another; replaces "efficiency." Also the one geometric constant setting Yukawa hierarchies in the spectral triple. | [resonant-energy.md](framework/resonant-energy.md) §3, [spectral-triple.md](framework/spectral-triple.md) | canon |
| **γ** | Loss rate | How fast a mode bleeds amplitude; the Loss operator's rate. (Collides with the chirality grading in the spectral triple — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §5 | canon |
| **S** | Drive / source | What feeds a mode from outside — external input, including the act of measurement (S_meas). (Collides with the action S — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §5, [alignment-laws.md](framework/alignment-laws.md) Law 7 | canon |
| **η** | Update rate | How fast coherence tracks its drive in the Law-8 recursion α(t+1) = α(t) + η[S − α]. | [alignment-laws.md](framework/alignment-laws.md) Law 8 | canon |

## IV. Energy & tensors

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **E** | Energy | What resonance carries — substrate density times phase-speed squared times presence. (Collides with E_direct the misalignment functional — see § Collisions.) | [resonant-energy.md](framework/resonant-energy.md) §2 | mixed |
| **ρ** | Substrate density | How much lattice there is locally to carry the resonance. | [resonant-energy.md](framework/resonant-energy.md) §2 | canon |
| **T_μν** | Harmonic stress-energy | The energy-momentum content built from mode intensities; the source of curvature (three registered forms — see EQUATIONS.md § Reconciliations). | [selection-rule.md](framework/selection-rule.md) §6 | mixed |
| **R_μν** | Resonance tensor | Every pair of harmonics interfering by their phase difference — the interference pattern standing in for stress-energy. | [resonant-energy.md](framework/resonant-energy.md) §6 | canon |
| **G_μν** | Curvature (Einstein tensor) | Spacetime's bending, sourced by the harmonic tensor (G_μν = 8π·T_μν, Law 5). | [alignment-laws.md](framework/alignment-laws.md) Law 5 | standard |
| **F_μν** | Electromagnetic field | The EM field as the imaginary part of the resonance tensor. | [resonance-equations.md](framework/resonance-equations.md) §4 | mixed |
| **h_μν(n)** | Mode weight | The per-harmonic weighting that turns mode intensity into tensor components. | [resonant-energy.md](framework/resonant-energy.md) §1,§6 | canon |
| **Λ** | Saturation ceiling | The Born–Infeld cap on field strength — amplitudes saturate instead of diverging. | [selection-rule.md](framework/selection-rule.md) §7 | canon |
| **m** | Mass | Phase inertia — a defect's resistance to being retuned. (Collides with mode index m — see § Collisions.) | [phase-mechanics.md](framework/phase-mechanics.md), [alignment-laws.md](framework/alignment-laws.md) Law 4 | mixed |

## V. Topology & charge

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **q** | Charge (winding) | The total twist of phase accumulated around a closed loop — a winding number; quantized. | [resonance-equations.md](framework/resonance-equations.md) §4 | canon |
| **Q_top** | Topological charge | The conserved integer counting a field's defects — the knot number time cannot untie. | [alignment-laws.md](framework/alignment-laws.md) Law 6 | canon |
| **Φ_B** | Magnetic flux | Field threading a loop; comes only in whole-number steps set by allowed harmonics. | [resonance-equations.md](framework/resonance-equations.md) §4 | mixed |
| **n, m** | Mode indices | Which harmonic — the integer labels of the allowed waves (n ∈ D₃₆₀ in the founding instance). | [harmonic-law.md](framework/harmonic-law.md) | standard |

## VI. Time, decay & sustainability

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **t** | Time | The spiral of cycles — each return arriving at a new place. | [the-cycle.md](framework/the-cycle.md) | mixed |
| **T** | Period | The length of one full cycle (T = 2π/ω). | standard usage | standard |
| **τ** | Decay time | How long a mode holds before fading to 1/e — the reciprocal of loss (τ = 1/γ). | standard usage | standard |
| **Q** | Quality factor | Circulations per depletion — how long a resonator lasts, counted in its own beats. Convention matters: Q = ω/γ when γ is the *energy* decay rate; with the corpus's registered amplitude-rate γ (device ODE), Q = ω/2γ. Canon touches it via Law 7's Q-spoiling test; the ratio/recursion forms are session-derived, not yet ingested. | [alignment-laws.md](framework/alignment-laws.md) Law 7 | mixed |

## VII. Mathematical constants

| Symbol | Name | Meaning | Canonical home | Status |
|---|---|---|---|---|
| **e** | Euler's number (≈ 2.71828) | The number of becoming — the unique base whose growth equals its present size; every "change proportional to amount" law compiles to it. Transcendental; no registered Base-60 fraction (nearest 60ths: 163/60, unregistered). | standard usage throughout | standard |
| **π** | Pi (≈ 3.14159) | The number of the circle — circumference per diameter; canon carries the Base-60 reading π ≈ 377/120. | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **φ** | Golden ratio (≈ 1.618) | The number of proportion — the limit of Fibonacci ratios; canon carries φ ≈ 97/60. (Collides with phase φ — see § Collisions.) | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
| **√2** | Root two (≈ 1.41421) | The diagonal's ratio; canon carries √2 ≈ 509/360. | [tables/resonance-constants.md](tables/resonance-constants.md) | mixed |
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

---

## Collisions & disambiguation

Where one glyph carries more than one registered meaning — tracked, not
silently duplicated (the notation counterpart of EQUATIONS.md
§ Reconciliations):

- **φ — phase vs golden ratio.** The corpus's most load-bearing
  collision: φ is the phase field (phase-mechanics, ∇φ, c_φ) *and* the
  golden ratio (resonance-constants, Fibonacci law). Context decides:
  φ with an argument or under ∇/∂ is phase; φ as a standalone constant
  (≈ 97/60) is golden. Papers that need both in one expression should
  write the golden ratio as ϕ or spell "the golden ratio."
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
- **α — three coherence metrics.** Already reconciled in EQUATIONS.md
  § Reconciliations: transfer fraction (A), context occupancy
  (α_context), unnormalized coherent energy (Law 8's α). One family,
  three normalizations.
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
  aloud or subscript it (R^res_μν) to avoid reading as a false
  curvature identity.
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

See also: [EQUATIONS.md](EQUATIONS.md) (the equation registry — every
equation's canonical home and plain reading),
[vocabulary.md](vocabulary.md) (the term lexicon + mainstream
translation table), [tables/README.md](tables/README.md) (the numeric
tables).

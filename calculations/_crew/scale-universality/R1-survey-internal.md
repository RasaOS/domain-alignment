# R1 — Internal survey: what the Alignment corpus says about scale, dimension, frequency and layering

Item #2 (R1, survey/audit), literature-2, 2026-10-25. Read-only survey of worktree
`crew/scale-and-universality-bridge-d25f` at e094647. Paths are repo-relative; line numbers are from that commit.
Every equation has a symbol form and a read-aloud form (Chazz's standing rule).

## 1. TL;DR

- **Partly answered.** The corpus has two separate scale stories that never meet. (a) An **interpretive** one: scale is
  relative and cyclical, "too big cycles back to the small" (`absolute-relativity.md`). It has **no equation anywhere**.
  (b) A **rigorous** one inside a single context: the sub-cycle sectors V_m give a ladder of superstructure periods N/m,
  composed by gcd/LCM (`harmonic-law.md:20-58`, `selection-rule.md:96-135, 391-401`).
- **The lab notebook has hit one result many times: the framework is scale-free.** It fixes dimensionless ratios and never
  an absolute scale. Topics: `kk-tower-selection`, `can-structure-force-scale`, `standing-wave-synthesis`,
  `ghc-dimensional-basis`, `defect-gravity-and-transmutation`, `drive-running-fixed-point`, `derive-coupling-rg`.
- **Dimension is an input, not an output** (`spectral-dimension`). The one dimensionless scale signature on offer is the
  discrete scale ratio φ³ (an Efimov-type limit cycle, `defect-gravity-and-transmutation`).
- **Canon says nothing** on the following: Kepler/Coulomb/Bohr (no hits anywhere in `content/` or in the calc READMEs);
  the RG and universality classes as a bridge; scale-dependent dimension; wavelets and Pontryagin duality; and how two
  layers share one space beyond orthogonal sectors.
- Notation is stale in several places after v0.27.0 (D_N where V_m is now meant; pre-pivot "cosmic cycle" wording). I flag
  these in §6 and do not correct them.

## 2. Inside the repo

### 2a. Interpretive register: scale is relative (canon, no math)

| Where | What it says (verbatim where load-bearing) |
|---|---|
| `content/PHILOSOPHY.md:90-95` | "Time is not a line but a spiral of cycles … And scale itself is relative: too big cycles back to the small, too small cycles back to the large, so physics is the art of mapping relationships, not absolutes." |
| `content/PHILOSOPHY.md:112` | Domain VI, Universal coherence (300°–360°): "Time is a spiral of cycles; scale is forever relative." |
| `content/framework/absolute-relativity.md:15-35` | §1–2: "scale itself is not absolute, but cyclical, spiraling, and forever relative"; macro "echo[es]" micro, "self-similar, like a spiral whose arms never close"; "a Möbius strip of scale". |
| `absolute-relativity.md:37-50` | §3: "There is no absolute scale — only relationships." "Scale is a story, not a fact." |
| `absolute-relativity.md:52-60` | §4 hyper-scale: "1 is 360 … governs not just time and energy, but size itself"; "Expansion and contraction are … turns in the same spiral." |
| `absolute-relativity.md:62-70` | §5: "The constants of nature, the scales of structure … all are local harmonies." |
| `content/framework/the-cycle.md:77-92` | "cycles within cycles"; heat death = "one cycle giving way to another, on a higher or broader scale"; "Time is not an independent dimension — it is the experience of cycling." |
| `content/framework/spirals-vortices.md:27-55, 88-95` | "Universality across scales": the spiral is 2-D and the vortex is "a spiral awakened in the third dimension". This is geometric dimensionality, not a dimension count. |
| `content/framework/resonance-physics.md:49-67` | "Resonance map of scales": subatomic (Platonic solids) → molecular (φ, spiral) → cellular → organism ("octave ladders") → planetary ("orbital ratios … orbital locks") → cosmic → consciousness. Principle (l.65): "only patterns that fit the cosmic cycle can exist". |
| `content/framework/harmonic-law.md:183-184` | Alignment Tree: "cycles → harmonics → matter → consciousness. Each layer is the previous layer's resonance". This is the corpus's only explicit **layering** statement, and it is interpretive. |
| `content/vocabulary.md:66-81` | "Time, entropy & scale" lexicon. 1 is 360, Absolute relativity (counterpart: "no direct standard analogue"), Alignment relativity, Hyper-scale, Möbius strip of scale, "We are made inside the defect". |

Verdict for 2a: the claims are stated and they are canon. **None has a formal counterpart, and none is testable as
written.** Nothing in the corpus defines a modulus for "1 is 360 applied to size". There is no map from scale to phase and no
operator for a scale cycle.

### 2b. Rigorous register: scale inside one context (sectors, superstructure, composition)

**Sub-cycle sectors** (`harmonic-law.md:20-58`, `selection-rule.md:96-135`):

    V_m = { n : m | n } = m·ℤ_N ,   one sector per m | N

Read aloud: "V sub m (the allowed set of sector m) equals the set of n such that m divides n, which equals m times ℤ sub N
(the integers mod N); there is one sector for each m that divides N."

- There are d(N) sectors ("d of N", the number of divisors of N). Sector m holds N/m modes. On ℤ₃₆₀ ("Z sub 360", the
  integers mod 360) that is 24 sectors (`harmonic-law.md:51-53`).
- V_m is the fixed-point set of translation by N/m (`selection-rule.md:134-135`). So a surviving field has **period
  N/m**: a commensurate superstructure. Canon names the mainstream counterparts itself: "Bloch folding / reduced
  Brillouin zone, CDW lock-in, umklapp selection, … ℤ_N discrete time crystals" (`harmonic-law.md:54-58`).
- **This is the corpus's only rigorous within-context ladder of length scales**: periods N/m for m | N, nested by
  divisibility. Canon does not call it "scale" or "layers". That reading would be an extension, and only Chazz can make it
  (§6).

**Composition, now a theorem** (`harmonic-law.md:48-49`):

    V_{m₁} ∩ V_{m₂} = V_{lcm(m₁,m₂)} ,   V_{m₁} + V_{m₂} = V_{gcd(m₁,m₂)}

Read aloud: "V sub m-one intersect V sub m-two equals V sub (the least common multiple of m-one and m-two); V sub m-one
plus V sub m-two (the span of both) equals V sub (the greatest common divisor of m-one and m-two)."

Dynamic form (`selection-rule.md:391-401`): a drive V ~ cos(M₁x) + cos(M₂x) ("V varies as cosine of M-one x plus cosine
of M-two x") conserves mode number mod gcd(M₁, M₂). An interface between orders N₁ and N₂ passes the LCM. When
gcd = 1, nothing is conserved.

**Emergence criterion** (`selection-rule.md:378-389`):

    P is a selection rule of context H  ⇔  [P, H] = 0

Read aloud: "P (a projector) is a selection rule of context H (the context's Hamiltonian) if and only if the commutator of
P and H, meaning P H minus H P, equals zero." Relativistic strengthening (`selection-rule.md:437-468`): P must commute with
all the Poincaré generators, so P is a function of the Casimirs (m², spin). Mass squared is a boost-invariant label. A
fixed spatial wavenumber set is not (it leaked about 0.55 under a rapidity-1 boost, `calculations/causal-invariance/`).

**Across-scales table** (`selection-rule.md:283-311`). There is one rule per level: universal, molecular, atomic, crystal
(Brillouin zone), biological ("fractal dimension", l.295), device, contextual, interpretive, and boundary (LCM). Canon
marks the registers itself (l.301-311): the molecular, atomic and crystal rows are standard physics; the universal and
consciousness rows are interpretive. "The claim is the *unifying form*, not that every row is established." EQUATIONS.md
row "Selection across scales" is tagged "mixed · standard (crystal/molecular) + interpretive" (`EQUATIONS.md:61`).

**Contextual rule with a time-varying cycle** (`selection-rule.md:321-358`, `EQUATIONS.md:64-65`):

    N_context(x,t) = LCM( N_geom(x), N_field(t) )

Read aloud: "N sub context of x and t (the context's cycle at place x and time t) equals the least common multiple of N sub
geom of x (the geometry's order at x) and N sub field of t (the field's order at time t)."

    α_context(t) = (1/|D_{N(t)}|) Σ_{n∈D_{N(t)}} |aₙ(t)|²

Read aloud: "alpha sub context of t (the coherence index) equals one over the size of D sub N of t (the allowed set at time
t), times the sum, over n in that allowed set, of the absolute value of a sub n of t, squared (the intensity of mode n)."
EQUATIONS.md tags it "rigorous · new metric".

**Spectral-triple scale knob** (`spectral-triple.md:208-215`):

    Λ ∝ 360/R

Read aloud: "Lambda (the UV cutoff scale) is proportional to 360 divided by R (the radius of the fundamental cycle)." Also
stated there: Yukawa ratios m₁/m₃ ∝ κ⁴ and m₂/m₃ ∝ κ ("m-one over m-three is proportional to kappa to the fourth; m-two
over m-three is proportional to kappa") are "RG-stable — κ is geometric, not a running input".

Verdict for 2b: **partly done.** The math of nesting and composition within one context is rigorous and verified. Nothing
connects it to physical length or energy scales across contexts. The atom-to-planet bridge R1 asks about is not there.

### 2c. The lab notebook: topics on scale and dimension (all `status: complete`)

| Topic (`calculations/<t>/README.md`, frontmatter l.4 question, l.15–18 verdict) | Verdict (quoted) | Bearing on R1 |
|---|---|---|
| `kk-tower-selection` | "NULL … selection is byte-identical for R=1 and R=1000 (only masses rescale) … the rule CANNOT fix R (it is scale-free) and is silent on N." | The selection rule is scale-free. |
| `can-structure-force-scale` | "NO." l_P = 1.616e-35 m and L_H = 1.37e26 m are inputs; their ratio "N~10^61" is the cosmological-constant problem; "φ^292, 2^202, 3^128, e^140 all hit 10^61" is numerology; the only route is "FIXED-POINT + RUNNING", which the framework lacks. | Planck-to-Hubble span not derived. |
| `standing-wave-synthesis` | "E_rest = ℏω = mc² = 2E_photon"; "c²=1/(μ₀ε₀)=K/ρ"; "ω/ω_P = m/m_P"; it fixes ratios but "leaves the SCALE m a free input". | One relation, no scale. |
| `refresh-rate-ladder` | "One object, one dial … the MASS is the dial." "1/t_P = m_P c²/ℏ, rel 0.0". | The Compton clock ω_C = mc²/ℏ is the frequency–scale map (standard physics). |
| `ghc-dimensional-basis` (V l.28–37) | G, ħ, c form a "COMPLETE, invertible basis for MECHANICS (M,L,T) — \|det\|=2"; Planck monomials match CODATA "to <1%"; "SCALE, not STRUCTURE." | Dimensional analysis, done in the repo. |
| `charge-coupling-not-dimension` (V l.32–46) | "Charge is a missing COUPLING, not a missing DIMENSION." "e=√(ħc) with G-exponent EXACTLY 0". | Buckingham-π style: α is the dimensionless group. |
| `drive-running-fixed-point` | Route "REAL and validated, but the framework does NOT supply it." Transmutation "Λ=μ0·exp(-1/(2 b0 g0²))", Banks–Zaks "g*=√(b0/b1)"; selection is kinematic, "d(allowed)/d ln μ = 0". | No RG flow in the theory itself. |
| `derive-coupling-rg` (V l.59) | "NO." Quadratic drive ⇒ "FREE (Gaussian) field theory ⇒ β=0"; Bost–Connes "Z(β)=ζ(β) … β_c=1" is a "GENUINE-but-incomplete LEAD" but "a DIFFERENT OBJECT from the Wilsonian coupling-RG". | No universality classes inside the theory. |
| `defect-gravity-and-transmutation` (l.14–15) | Scale-freedom "UNBROKEN"; φ-self-similarity is "a DISCRETE-scale LIMIT CYCLE (pins the ratio φ³, not a scale)"; "THE ONE HONEST SALVAGE: … a log-periodic φ³≈4.236 signature the framework could own". | The only candidate scale signature, and it is testable. |
| `spectral-dimension` | "HARD-CODED for the static substrate": divisor-lattice embedding dimension = ω(n) = #distinct primes ("d_s: 360→2.95, 2160→2.89"; "2520 … → 4-D"); dynamical emergence (CDT d_s 2→4, percolation 4/3) is real, "but none of those forces THREE". | Dimension is an input. |
| `extra-dimensional-gravity` | ADD "Real, testable, currently DISFAVORED"; for M_*=1 TeV, N=2 → 2.4 mm; Eöt-Wash forces "M_* > 6.8 TeV"; "N is a FREE parameter". | Extra dimensions, done. |
| `prime-dimension-ladder` | "7 is NOT a bridge"; minimal superspace dimension "φ(p)=p−1"; physical tiling stays 2-D. | Dimension ladder (superspace). |
| `mackay-nested-shells` | Real Mackay icosahedral cluster; "grows by SCALE, not primes"; tiling "self-similates by ×φ³"; "Fills flat 3-space (measured slope ≈3)". | Nested shells: a geometric layering, measured. |
| `space-from-triple` | Connes distance = geodesic "to 3×10⁻⁸"; R/360 is the finest line-element quantum but "NOT a point-to-point distance floor". | Metric is recovered from the spectrum. |
| `fourier-module-selection` | Quasicrystal bright peaks ⟺ ℤ[φ] units; "bright∩divisor overlap = 0"; "substrate DICHOTOMY". | Fourier module ≠ divisors in a φ-context. |
| `planck-refresh-rate` | "1/t_P ≈ 1.855e43 Hz"; a naive lattice with linear-order Lorentz violation is "DISFAVORED (Fermi-LAT … E_QG,1 > ~1.2 E_Planck)"; "the tick must be gauge… or in mode space". Open. | Tick/scale test is open. |

Equations from these topics, read aloud:
- ω_C = mc²/ℏ: "omega sub C (the Compton angular frequency) equals m (mass) times c (speed of light) squared, divided by
  h-bar (the reduced Planck constant)."
- Λ = μ₀·exp(−1/(2 b₀ g₀²)): "Lambda (the generated scale) equals mu-nought (the reference scale) times the exponential of
  minus one over two times b-nought (the first β-function coefficient) times g-nought (the coupling at mu-nought)
  squared."
- g* = √(b₀/b₁): "g-star (the fixed-point coupling) equals the square root of b-nought over b-one (the first and second
  β-function coefficients)."
- x → φ³x: "x maps to phi (the golden ratio) cubed times x", a discrete scale transformation of ratio about 4.236.

Keyword sweep of `calculations/*/README.md`: **no hits** for Runge, Kepler, Bohr, Hausdorff, fractal, wavelet or
Pontryagin. "Scale invariance" appears only as "discrete scale invariance" (`defect-gravity-and-transmutation` l.14).
"Self-similar" appears in fourier-module-selection, quasicrystal-recovery-and-contact, six-d-embedding-icosahedral,
mackay-nested-shells, field-formula-golden-ratio-consistency, divisor-window-diffraction, window-amplitude-law and
self-consistency-engine. All of those are φ-context self-similarity. In `content/`, the only "Kepler" is Kepler–Poinsot
polyhedra (`sacred-geometry.md:65`). That is geometry, not orbits.

**Overall verdict for §2: partly.** Rigorous within-context nesting exists, and so does a strong negative result
(scale-free; dimension is an input). The quantum↔astro bridge itself is **not** done, and canon's scale-relativity tenet
has no formal statement to test.

## 3. Outside the repo

Out of scope for this item. Item #1 (`files/R1-survey-mainstream.md`) covers the mainstream literature. I opened no
external pages. The calc topics above cite these standard results as their own ground truth: Kleinert / Katanaev–Volovich
1992 (defect geometry); Deser–Jackiw–'t Hooft 2+1 gravity; Efimov limit cycles; Bost–Connes; ADD and Eöt-Wash; Fermi-LAT
GRB Lorentz-violation bounds; CDT spectral dimension. **I did not open any of them.**

## 4. Standard counterparts (`content/vocabulary.md`)

| Ask term | Vocabulary has | Status |
|---|---|---|
| scale relativity | "Absolute relativity" → "Scale relativity (no direct standard analogue)" (l.77) | Mapped, but no counterpart given |
| hyper-scale | → "Cosmic expansion (reinterpreted)" (l.79) | Mapped |
| frequency / Fourier | "The Alignment Formula" → "Fourier decomposition / wavefunction (divisor-restricted)" (l.94) | Mapped, but still says divisor-restricted (pre-v0.27.0) |
| composition | gcd/LCM (l.119) | Mapped |
| coherence index | → "Normalized spectral occupancy" (l.122) | Mapped |
| sub-cycle sector V_m | **no entry** | Missing |
| superstructure period N/m | **no entry** | Missing |
| nested-geometry stack | → "Nested resonator hierarchy" (l.256) | Mapped |
| layer (Alignment Tree) | **no entry** | Missing |
| dimension | **no entry** | Missing |

Proposed entries (not added):
- **Sub-cycle sector (V_m = m·ℤ_N)** ↔ subgroup of ℤ_N; symmetry-protected sector; reduced Brillouin zone / Bloch folding.
- **Superstructure period (N/m)** ↔ commensurate superstructure; CDW lock-in; period-multiplying discrete time crystal.
- **Discrete scale ratio (φ³)** ↔ discrete scale invariance / RG limit cycle (Efimov), log-periodic corrections.
- **Scale-free selection** ↔ the rule fixes only dimensionless ratios; the absolute scale is an input, as with
  dimensional transmutation's μ.

## 5. Known answers to check against

All of these are already in the repo as ground truth:
- Sector counts: exhaustive closure over 2^N subsets gives ℤ₆ → 4, ℤ₈ → 4, ℤ₁₂ → 6 sectors (= d(N)) (`harmonic-law.md:45-46`).
- Reality test: max|Im| = 0.683 for the old P_D on ℤ₁₂ versus 8×10⁻¹⁶ for a subgroup projector. Benzene:
  ‖[P_D, σᵥ]‖ = 2.000 (`harmonic-law.md:35-38`).
- ⟨P_mod2⟩ is conserved to about 10⁻¹⁶ under exact dynamics (`selection-rule.md:422-424`).
- Connes distance equals the geodesic to 3×10⁻⁸ (`space-from-triple`).
- 1/t_P = m_P c²/ℏ to relative error 0.0 (`refresh-rate-ladder`). 1/t_P ≈ 1.855e43 Hz (`planck-refresh-rate`).
- Spectral dimension of the divisor lattice: d_s(360) ≈ 2.95, d_s(2160) ≈ 2.89; embedding dimension = ω(n)
  (`spectral-dimension`).
- Mackay magic numbers 1, 13, 55, 147, 309, 561; φ³ self-similarity; fill slope ≈ 3 (`mackay-nested-shells`).
- KK selection is identical for R = 1 and R = 1000 (`kk-tower-selection`). Use this as a null control for any claimed
  scale prediction.

## 6. Open points only Chazz can settle

1. **What is "too big cycles back to the small" formally?** Canon has no equation for it. Candidate readings: (a) discrete
   scale invariance / a limit cycle. φ³ is the only computed instance, so this would make scale a log-periodic ℤ_N
   context. (b) A UV/IR duality of the R ↔ 1/R kind. (c) Interpretive only. Each reading makes a different claim. None is
   in the sources.
2. **Is "hyper-scale: 1 is 360 applied to size" a context with a cycle?** If it is, what is its modulus, given the
   projector-context rule that 360 is not universal (`CLAUDE.md`; `alignment-laws.md:24-38`)?
3. **May the sector ladder (periods N/m) be read as the theory's "layers"?** That would mean two layers share one space
   as orthogonal sectors that compose by gcd/LCM. It is a natural extension, and it is not stated anywhere.
4. **Is dimension meant to be emergent?** The lab says it is hard-coded (`spectral-dimension`). Canon is silent. The
   spirals-vortices "2-D → 3-D" language is geometric, not a dimension count.
5. **Kepler/Coulomb/Bohr.** The corpus never mentions them. The "planetary: orbital ratios / orbital locks" row
   (`resonance-physics.md:61`) is the only astro entry, and it is interpretive. Should the bridge be framed through it?
6. **Stale text to rule on (flagged, not corrected):**
   - `selection-rule.md:289-299` (§11 table) and `:321-328` (§12) still write D_N / D_{N(t)}. `selection-rule.md:96-99` says
     to read P_m there, so the rows are stale in form.
   - `resonance-physics.md:65` says "fit the cosmic cycle", which is pre-pivot wording.
   - `spectral-triple.md:214` has Λ ∝ 360/R with no declared context. That touches the projector-context rule.
   - `vocabulary.md:94` ("divisor-restricted") and `vocabulary.md:157` ("n sectors → n-simplex", corrected in v0.20.4 to
     K_n/(n−1)-simplex per `triadic-simplex/`) are stale too.

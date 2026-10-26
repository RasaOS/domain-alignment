# R1 — Survey (mainstream): the mathematics that links scales

Item #1, crew scale-and-universality-bridge-d25f, role literature. Read-only survey.
Date 2026-10-25. Branch crew/scale-and-universality-bridge-d25f at e094647.

Source marks used below:
- **[opened]** I fetched and read the page or PDF.
- **[abstract]** I read only the arXiv abstract page, not the paper.
- **[search]** I saw it only in a search result.
- **[textbook, not opened]** A standard result I am stating from knowledge. I did not open a source for it this session. The calculator should check it before relying on it.

---

## 1. TL;DR

1. **Not answered as one bridge, in the repo or outside it.** Each of the five strands (a)–(e) is established mainstream physics or mathematics. Each has a clean core equation and published ground truth. Sections 3 and 5 give them.
2. **The repo already covers parts of (b) and (c).** Topics: `spectral-dimension`, `kk-tower-selection`, `extra-dimensional-gravity`, `derive-coupling-rg`, `drive-running-fixed-point`, `ghc-dimensional-basis`, `space-from-triple`. Strands (a) Kepler/Coulomb SO(4), (d) Pontryagin/wavelets and (e) Fock/EFT decoupling have **no topic** and **no vocabulary row**.
3. **One mainstream fact maps exactly onto the canon's sub-cycle sectors.** On ℤ_N, a field whose Fourier support lies in m·ℤ_N is exactly a field of period N/m. This is Pontryagin duality on a finite cyclic group, and it is a checkable known answer (§5.6). [textbook, not opened]
4. The vocabulary row "Absolute relativity ↔ Scale relativity (no direct standard analogue)" is partly wrong as written. A research program with exactly that name exists: Nottale, 1984 on. It is not mainstream. See §4 and §6.
5. Mainstream answer to "why do systems at different scales share structure": (i) the same symmetry group (Kepler and hydrogen both have SO(4)); (ii) the same RG fixed point (universality classes); (iii) dimensionless ratios (Buckingham π). Scale enters only through dimensionful constants: ħ, G, or a cutoff Λ.

---

## 2. Inside the repo (looked at first)

The internal canon survey (PHILOSOPHY, selection-rule, laws) is item #2. This section only records what the lab notebook already settled for the five mainstream strands.

| Strand | Repo topic (index line in `calculations/README.md`) | What it already settled |
|---|---|---|
| (b) RG / fixed points | `derive-coupling-rg` (l.108) | The framework's functional 𝓕 = 𝓔 + λL is quadratic, so the theory is free (Gaussian). Its β-function is zero, so there is no running and no nontrivial fixed point. The only native nonlinearity is gcd/LCM composition. The honest frontier is a Bost–Connes KMS critical point, not a Wilsonian RG. |
| (b) RG / fixed points | `drive-running-fixed-point` (l.110) | Validated the asymptotic-freedom and Banks–Zaks mechanisms. Selection is kinematic, so there is no intrinsic running. Choosing a fixed point by hand is the "RG numerology trap". |
| (b) dimensional analysis | `ghc-dimensional-basis` (l.138) | {G, ℏ, c} has \|det\| = 2 over (M, L, T), so it is a complete basis and yields the Planck units. Its rank over (M, L, T, Q) is 3, so charge is the missing axis. "They define the scale, not the structure." |
| (b) dimensional analysis | `dimensional-analysis-mhz-per-tesla-vs-degrees` (l.169) | MHz/T is not dimensionless, so treating it as degrees is a category error. |
| (b) scale-freedom | `content/tables/sm-parameters.md:36`, `:132` | The scale-freedom theorem: the framework cannot derive any dimensionful quantity; all of them are relabels. |
| (c) spectral dimension | `spectral-dimension` (l.148; record README l.1–58) | Heat-kernel estimator d_s = −2 d ln P / d ln t, validated on ring, torus, grid and 4-torus. Exact theorem: the divisor lattice of n is a grid, so its dimension is ω(n), the number of distinct primes (360 → 3, 2520 → 4). It also notes that CDT's d_s flows from 2 to 4. |
| (c) KK towers | `kk-tower-selection` (l.171) | The rule maps onto a KK tower but is scale-free: selection is identical for R = 1 and R = 1000, so it cannot fix R. |
| (c) extra dimensions | `extra-dimensional-gravity` (l.172) | ADD is real, testable and disfavored. N is a free parameter. |
| (c)/(d) finest length | `space-from-triple` (l.197) | The spectral triple reconstructs the circle metric. R/360 is the line-element quantum, not a point-distance floor. |
| (d) Fourier on a quasicrystal | `fourier-module-selection` (l.128) | On a quasicrystal, persistence is a theorem: model-set diffraction, unit elements of ℤ[φ]. Divisors do not light up. |
| (a) Kepler/Bohr/SO(4) | none | `grep -ril runge content calculations` finds nothing. |
| (d) Pontryagin, wavelets/MRA | none | `grep -ril pontryagin` and `grep -ril wavelet` find nothing. |
| (e) Fock space, EFT decoupling | none | No topic. The only "universality" hits are `content/framework/spirals-vortices.md:44` ("Universality across scales", which is interpretive: golden spiral and vortices) and `content/framework/symmetry.md:125`. |
| (c) fractal dimension | none as a topic | The only hit is `content/vocabulary.md:256`, "Nested-geometry stack … fractal core", which is not Hausdorff dimension. |

**Verdict: partly done.** (b) and (c) are substantially covered by audited topics, and the calculator should reuse them, not redo them. (a), (d) and (e) are not covered. `content/EQUATIONS.md` has no Kepler, Bohr, Fock, Buckingham or fractal rows (grep returned nothing).

---

## 3. Outside the repo

Each strand gives: core equation, then read-aloud, then what is established and what is speculative, then sources.

### (a) Kepler vs Coulomb vs Bohr: one symmetry, one scale knob

**Core equation 1, the Laplace–Runge–Lenz (LRL) vector:**

`A = p × L − m k r̂`

Read aloud: "**A** (the Laplace–Runge–Lenz vector) equals **p** (the momentum vector) cross **L** (the angular-momentum vector), minus m (the mass) times k (the force-strength constant) times r-hat (the unit vector pointing along the radius)."

Plain meaning: for any inverse-square central force this vector is conserved. The orbit does not precess.

**Core equation 2, the hydrogen-like spectrum from the same symmetry (Pauli 1926):**

`Eₙ = − m k² / (2 ħ² n²)`

Read aloud: "E sub n (the energy of level n) equals minus m (mass) times k (force strength) squared, divided by two times ħ (h-bar, the reduced Planck constant) squared times n (the principal quantum number) squared."

**Core equation 3, the unique length (Bohr radius):**

`a = ħ² / (m k)`

Read aloud: "a (the Bohr radius) equals ħ (h-bar) squared divided by m (mass) times k (force strength)."

For hydrogen, k = kₑe², which reads "k sub e (Coulomb's constant) times e (the elementary charge) squared". That gives a₀ ≈ 5.29 × 10⁻¹¹ m and E₁ ≈ −13.6 eV.

**Established:**
- Kepler (k = G M m, "G (Newton's constant) times big M (the central mass) times m (the orbiting mass)") and Coulomb/hydrogen (k = kₑ Z e²) are the same Hamiltonian with a different k.
- Both conserve A. The bound-state symmetry group is SO(4) ("S-O four, the rotations of four-dimensional space") for E < 0, and SO(3,1) (the Lorentz group) for E > 0.
- Fock (1935): the bound quantum Kepler problem is equivalent to a free particle on the 3-sphere in four-dimensional space.
- The n² degeneracy ("n squared") comes from A connecting different ℓ multiplets. Here ℓ ("ell") is the orbital angular-momentum quantum number.
- Correspondence: classical results return when ħ → 0 ("h-bar goes to zero") or when action ≫ ħ ("action is much greater than h-bar"). At large n the emitted frequency approaches the classical orbital frequency.

**Scale knob.** Once m and k are fixed, ħ is the only extra constant, and a is the only length that m, k and ħ can make. This is Buckingham π applied to the problem. So "planet vs atom" is one dimensionless number: n ≈ L/ħ ("n is about L, the angular momentum, divided by h-bar").

My own hand arithmetic, not a committed run: Earth's orbit has L/ħ ≈ 2.5 × 10⁷⁴. The calculator should log this before anyone quotes it.

**Classical scaling symmetry.** r → λ² r and t → λ³ t ("r goes to lambda squared r; t goes to lambda cubed t"). This gives Kepler's third law, T² ∝ a³ ("T, the period, squared is proportional to a, the semi-major axis, cubed"). [textbook, not opened: Landau & Lifshitz, *Mechanics*, §10, mechanical similarity.] ħ breaks this symmetry. That is why atoms have a size and planetary orbits do not.

**Speculative or analogy only:**
- Bohr's "solar system" picture is an analogy. The Bohr page itself says so ("analogous to the structure of the Solar System, but with attraction provided by electrostatic force").
- Gravitationally bound *quantum* atoms do exist as a mainstream proposal. Axion clouds bound to spinning black holes are called "gravitational atoms", with hydrogen-like levels. This is predicted, not observed.

**Sources:**
- Laplace–Runge–Lenz vector, Wikipedia — https://en.wikipedia.org/wiki/Laplace%E2%80%93Runge%E2%80%93Lenz_vector [opened]. Source for A, Pauli 1926, SO(4)/SO(3,1), Fock 1935, Eₙ, n².
- Bohr model, Wikipedia — https://en.wikipedia.org/wiki/Bohr_model [opened]. Source for mₑvr = nħ, r₁ = ħ²/(kₑe²mₑ) ≈ 52.9 pm, E ≈ −13.6 Z²/n² eV.
- Correspondence principle, Wikipedia — https://en.wikipedia.org/wiki/Correspondence_principle [opened]. Bohr 1920; the ħ → 0 / action ≫ ħ limit.
- Arvanitaki, Baryakhtar, Huang, "Discovering the QCD Axion with Black Holes and Gravitational Waves", Phys. Rev. D 91, 084011 (2015), arXiv:1411.2263 [abstract]. Gravitational-atom terminology.
- Fock 1935 and Pauli 1926 originals [not opened; known via the LRL page].

### (b) Dimensional analysis, scaling, RG, fixed points, universality

**Core equation 1, Buckingham π:**

`p = n − k`, with `F(π₁, …, π_p) = 0` and `πᵢ = q₁^{a₁} ⋯ qₙ^{aₙ}`

Read aloud:
- "p (the number of dimensionless groups) equals n (the number of physical variables) minus k (the rank of the dimension matrix)."
- "Capital F (some function) of π₁ through π sub p (pi one through pi p, the dimensionless groups) equals zero."
- "π sub i (the i-th group) equals q₁ (the first variable) raised to a₁ (a sub one, a rational exponent), times … times q sub n raised to a sub n."

Pendulum example: π = g τ² / ℓ ("pi equals g (gravitational acceleration) times τ (tau, the period) squared, over ℓ (ell, the length)"). So the period does not depend on the mass.

**Core equation 2, the RG β-function and its fixed points:**

`β(g) = ∂g / ∂ ln μ`, with fixed point `β(g*) = 0`

Read aloud: "β of g (beta of g, the beta function) equals the partial derivative of g (the coupling) with respect to the natural log of μ (mu, the energy scale)." Then: "β of g-star equals zero. At g* (g-star, the fixed-point coupling) the coupling stops changing with scale."

**Core equation 3, critical scaling near a fixed point:**

`ξ ∝ |t|^{−ν}`, `M ∝ |t|^{β}`

Read aloud: "ξ (xi, the correlation length) is proportional to the absolute value of t (the reduced temperature, (T − T_c)/T_c) raised to minus ν (nu, the correlation-length exponent)." Then: "M (the order parameter) is proportional to |t| raised to β (beta, the order-parameter exponent)." In this equation β is the critical exponent, not the β-function.

[textbook, not opened as a formula. The exponent values below were read on the Ising page.]

**Established:**
- RG explains universality. Operators are classified as relevant (they grow with scale), irrelevant (they shrink) or marginal.
- Microscopic differences live in irrelevant directions. Systems that flow to the same fixed point share critical exponents. The Wikipedia RG page puts it this way: "differences in phenomena among individual fine-scale components are determined by irrelevant observables, while the relevant observables are shared in common."
- Concrete case: liquid–gas critical opalescence and uniaxial ferromagnets near the Curie point share the 3D Ising class. 3D Ising exponents from the conformal bootstrap: ν = 0.62997097(12) and β = 0.32641871(75). 2D Ising values are exact. For d ≥ 4 the exponents are mean-field.
- History: Kadanoff block spins (1966), Wilson (1971), Nobel Prize 1982.

**Scope limit.** Universality is about long-distance behavior near a fixed point. It does not say that two systems are the same at all scales.

**Speculative:** none in this strand. It is settled physics.

**Sources:**
- Buckingham π theorem, Wikipedia — https://en.wikipedia.org/wiki/Buckingham_%CF%80_theorem [opened]. Bertrand 1878 proved it first; Vaschy 1892, Riabouchinsky 1911, Buckingham 1914.
- Renormalization group, Wikipedia — https://en.wikipedia.org/wiki/Renormalization_group [opened].
- Universality (dynamical systems), Wikipedia — https://en.wikipedia.org/wiki/Universality_(dynamical_systems) [opened]. Also covers Feigenbaum 1975 universality in iterated maps.
- Ising critical exponents, Wikipedia — https://en.wikipedia.org/wiki/Ising_critical_exponents [opened]. 3D values cited there to the bootstrap: Chang et al. 2025, Komargodski & Simmons-Duffin 2016, Reehorst 2022. I did not open those originals.

### (c) Dimension as scale-dependent

**Core equation 1, spectral dimension from the diffusion return probability (Ambjørn–Jurkiewicz–Loll 2005, Eq. 8):**

`D_S(σ) = −2 d log P(σ) / d log σ`

Read aloud: "D sub S of σ (the spectral dimension at diffusion time sigma) equals minus two times the derivative of the log of P of σ (the return probability after diffusion time sigma) with respect to the log of σ."

In flat d-dimensional space, P(σ) = 1/σ^{d/2} ("P equals one over sigma to the d over two"), so D_S = d exactly (paper Eq. 5).

**Core equation 2, the CDT measurement (AJL Eqs. 11, 14, 15):**

`D_S(σ) = 4.02 − 119/(54 + σ)`; `D_S(∞) = 4.02 ± 0.1`; `D_S(0) = 1.80 ± 0.25`

Read aloud: "D sub S of σ equals four point zero two minus one hundred nineteen over fifty-four plus σ. D sub S at σ equals infinity is four point zero two, plus or minus zero point one. D sub S at σ equals zero is one point eight zero, plus or minus zero point two five."

**Core equation 3, Hausdorff dimension of a self-similar set:**

`D = log N / log(1/r)`

Read aloud: "D (the self-similarity dimension) equals the log of N (the number of copies) divided by the log of one over r (the scaling factor)."

Values: Koch curve log 4 / log 3 ≈ 1.26; Sierpinski triangle ln 3 / ln 2 ≈ 1.58; Cantor set ln 2 / ln 3 ≈ 0.63.

**Core equation 4, effective dimension under confinement (free-electron density of states):**

`D₁(E) ∝ (E − E₀)^{−1/2}`, `D₂(E) = π / c_k` (constant), `D₃(E) ∝ (E − E₀)^{1/2}`

Read aloud:
- "D-one of E (the 1D density of states at energy E) is proportional to E minus E-nought (E₀, the band edge) to the minus one-half."
- "D-two of E equals π (pi) over c sub k (the dispersion coefficient), a constant."
- "D-three of E is proportional to E minus E-nought to the one-half."

Confinement in a quantum well, wire or dot switches which form applies below the first subband gap.

**Core equation 5, Kaluza–Klein tower on a circle of radius R** [textbook, not opened as an equation; the Wikipedia KK page does not state it]:

`mₙ = |n| / R` (natural units, ħ = c = 1)

Read aloud: "m sub n (the mass of the n-th KK mode) equals the absolute value of n (the integer mode number) divided by R (the radius of the extra dimension)."

At energies E ≪ 1/R ("E much less than one over R") only n = 0 is reachable, and the world looks lower-dimensional. The repo's `kk-tower-selection` already uses this tower.

**Established:**
- Hausdorff and self-similarity dimension (mathematics).
- Spectral dimension on fractals. Sierpinski: D_S ≈ 1.3652, which differs from its Hausdorff ≈ 1.585. Different "dimensions" disagree on the same object. Branched polymers have D_S = 4/3, cited in AJL.
- The confinement density of states (condensed matter, measured).
- The KK spectrum as mathematics.

**Speculative or model-dependent:**
- That *spacetime* flows to D_S ≈ 2 at short distances. This is a numerical result inside CDT (AJL 2005), found also in asymptotic-safety Einstein–Hilbert truncations (Lauscher–Reuter 2005: "spectral dimension equals 2 microscopically, … 4 on macroscopic scales"). Carlip reviews it as a "common thread … a hint" across approaches.
- No experiment has measured it.
- Extra dimensions themselves are unobserved; see the repo's `extra-dimensional-gravity`.
- AJL themselves note a "dimensional transmutation" to physical units is still needed.

**Sources:**
- Ambjørn, Jurkiewicz, Loll, "Spectral Dimension of the Universe", PRL 95, 171301 (2005), arXiv:hep-th/0505113 [opened, PDF pp. 1–8]. Eqs. (3), (5), (7), (8), (10)–(15) read directly.
- Lauscher & Reuter, "Fractal Spacetime Structure in Asymptotically Safe Gravity", JHEP 0510:050 (2005), arXiv:hep-th/0508202 [abstract].
- Carlip, "Dimension and Dimensional Reduction in Quantum Gravity", arXiv:1705.05417 (Class. Quantum Grav. 2017 per the DOI note) [abstract].
- Spectral dimension, Wikipedia — https://en.wikipedia.org/wiki/Spectral_dimension [opened]. Sierpinski value is t^0.6826 → 1.3652. The page does not give the heat-kernel formula; AJL does.
- Hausdorff dimension, Wikipedia — https://en.wikipedia.org/wiki/Hausdorff_dimension [opened].
- Density of states, Wikipedia — https://en.wikipedia.org/wiki/Density_of_states [opened].
- Kaluza–Klein theory, Wikipedia — https://en.wikipedia.org/wiki/Kaluza%E2%80%93Klein_theory [opened]. It gives Klein's λ₅ ∼ hG^{1/2}/(cq) ∼ 10⁻³⁰ cm, but **not** mₙ = |n|/R.
- Csaki, "TASI Lectures on Extra Dimensions and Branes", arXiv:hep-ph/0404096 [abstract]. It is the standard pedagogical source for the KK tower; I did not read the body.

### (d) Scale vs frequency

**Core equation 1, Pontryagin duality:**

`G ≅ Ĝ̂`, with `ℤ̂ ≅ 𝕋`, `𝕋̂ ≅ ℤ`, `ℝ̂ ≅ ℝ`, `(ℤ/Nℤ)^ ≅ ℤ/Nℤ`

Read aloud:
- "G (a locally compact abelian group) is isomorphic to G-hat-hat (the dual of its dual)."
- "The dual of ℤ (the integers) is 𝕋 (the circle group). The dual of the circle is the integers. ℝ (the real line) is self-dual. The dual of ℤ mod N is ℤ mod N."

Plain meaning: Fourier analysis is the duality between a group of positions and its group of frequencies. A periodic world (the circle) has discrete frequencies (the integers), and a discrete periodic world (ℤ_N) has N frequencies.

**Core equation 2, dispersion relation:**

`ω = ω(k)`, `v_p = ω/k`, `v_g = dω/dk`

Read aloud: "ω (omega, angular frequency) is a function of k (the wavenumber). v sub p (the phase velocity) equals ω over k. v sub g (the group velocity) equals the derivative of ω with respect to k."

Examples:
- Light in vacuum: ω = ck ("ω equals c, the speed of light, times k").
- Matter waves: ω ≈ m₀c²/ħ + ħk²/2m₀ ("ω approximately equals m-nought c squared over ħ, plus ħ k squared over two m-nought"), where m₀ (m-nought) is the rest mass.
- Deep water: ω = √(gk) ("ω equals the square root of g times k").

The dispersion relation is the bridge that turns a length scale (k = 2π/λ, "k equals two pi over lambda, the wavelength") into a frequency scale. The bridge is different in each medium.

**Core equation 3, multiresolution analysis (MRA, the wavelet "layers"):**

`{0} ⊂ … ⊂ V₁ ⊂ V₀ ⊂ V₋₁ ⊂ … ⊂ L²(ℝ)`, `V₋₁ = V₀ ⊕ W₀`, `f(x) ∈ V_k ⇒ f(2^{k−l} x) ∈ V_l`

Read aloud:
- "The zero space is contained in … V-one, contained in V-nought, contained in V-minus-one, … all contained in L-two of ℝ (the square-integrable functions on the line)." Each V sub j is a resolution level.
- "V-minus-one equals V-nought direct-sum W-nought (the wavelet detail space at that level)."
- "If f of x is in V sub k, then f of 2 to the (k minus l) times x is in V sub l." Each layer is the previous one dilated by 2.

Plain meaning: a signal splits exactly into orthogonal layers, one per octave of scale.

**Established:** all three are mathematics, and the MRA dates to Mallat and Meyer 1988/89.

**Standard consequence relevant to the canon's ℤ_N contexts** [textbook, not opened]:
- The subgroups of ℤ_N are m·ℤ_N, one for each divisor m | N ("m divides N").
- Under the duality, the annihilator of the subgroup (N/m)·ℤ_N is m·ℤ_N.
- So a function on ℤ_N whose Fourier coefficients vanish outside m·ℤ_N is exactly a function invariant under shifts by N/m, that is, of period N/m.
- This is the mainstream counterpart of "V_m = m·ℤ_N, surviving field has period N/m". It is the finite-group Poisson-summation / Bloch-folding statement. See §5.6 for a numerical check.

**Speculative:** reading the MRA layers or the Fourier sectors as *physical* strata ("dimensions") goes beyond the mathematics. Both are decompositions of one function space, not separate spaces.

**Sources:**
- Pontryagin duality, Wikipedia — https://en.wikipedia.org/wiki/Pontryagin_duality [opened].
- Dispersion relation, Wikipedia — https://en.wikipedia.org/wiki/Dispersion_relation [opened].
- Multiresolution analysis, Wikipedia — https://en.wikipedia.org/wiki/Multiresolution_analysis [opened]. Original Mallat 1989 and Meyer papers [not opened].
- Annihilator / subgroup duality on ℤ_N [textbook, not opened]. Any finite-abelian-group Fourier text covers it, e.g. Terras, *Fourier Analysis on Finite Groups and Applications*. I did not open it, so the calculator should verify by computation.

### (e) How two things share one space

**Core equation 1, linear superposition and orthogonal modes:**

`ψ = Σₙ cₙ φₙ`, `⟨φₘ, φₙ⟩ = δₘₙ`

Read aloud: "ψ (psi, the state) equals Σ (sigma, the sum) over n of c sub n (the n-th amplitude) times φ sub n (phi n, the n-th mode)." Then: "The inner product of φ sub m with φ sub n equals δ sub m n (Kronecker delta: one if m equals n, zero otherwise)."

Orthogonal modes coexist in one space without exchanging energy, as long as the dynamics is linear. [textbook, not opened]

**Core equation 2, Fock space:**

`F_ν(H) = ⊕_{n=0}^{∞} S_ν H^{⊗n}`, basis `|n₀, n₁, …⟩`

Read aloud: "F sub ν of H (the Fock space built on the single-particle Hilbert space H) equals the direct sum, for n from zero to infinity, of S sub ν (the symmetrizer for bosons, ν = plus, or antisymmetrizer for fermions, ν = minus) applied to H tensored with itself n times." The basis is "ket n-nought, n-one, and so on": occupation numbers per mode. Fermions have nᵢ ∈ {0, 1}; bosons have nᵢ ∈ {0, 1, 2, …}.

Plain meaning: many particles in many modes share one Hilbert space by occupation counting. Fock introduced it in 1932.

**Core equation 3, EFT and decoupling of scales** [textbook form, not opened in the Burgess body]:

`L_eff = L_{d≤4} + Σᵢ cᵢ Oᵢ / Λ^{dᵢ−4}`

Read aloud: "L sub eff (the effective Lagrangian) equals L with operators of dimension at most four, plus Σ (the sum) over i of c sub i (a dimensionless coefficient) times O sub i (an operator of mass dimension d sub i), divided by Λ (Lambda, the heavy scale) raised to d sub i minus four."

Heavy physics at Λ shows up at low energy E only as corrections suppressed by (E/Λ)^{dᵢ−4} ("E over Lambda to the d-i minus four"). That is why each scale can be described without knowing the next one down.

**Established:**
- Superposition and Fock space (QM/QFT).
- EFT power counting, per Burgess: "tools for exploiting the existence of hierarchies of scale".
- The Appelquist–Carazzone decoupling theorem: heavy fields decouple from low-energy physics under its conditions. Known exception class: masses from spontaneous symmetry breaking or large Yukawa couplings can fail to decouple. That exception is from my knowledge; I did not open a page for it.

**Limits:**
- Superposition is exact only for linear dynamics. Nonlinearity mixes modes.
- The repo already notes that gcd/LCM composition is the canon's native nonlinearity (`derive-coupling-rg`, l.108). The canon states that the d(N) sector sets are exactly the mode sets closed under nonlinear mixing (CLAUDE.md, sub-cycle correction).

**Sources:**
- Fock space, Wikipedia — https://en.wikipedia.org/wiki/Fock_space [opened].
- Burgess, "Introduction to Effective Field Theory", Ann. Rev. Nucl. Part. Sci. 57:329–362 (2007), arXiv:hep-th/0701053 [abstract].
- Appelquist & Carazzone, "Infrared Singularities and Massive Fields", Phys. Rev. D 11, 2856 [search only]. One search snippet dated it 1974; volume 11 is the 1975 volume. Year unconfirmed. The Wikipedia "Decoupling_theorem" URL returned 404.

---

## 4. Standard counterparts and the vocabulary table

**What `content/vocabulary.md` already maps:**

| Line | Alignment term | Standard counterpart in the table | Note |
|---|---|---|---|
| l.94 | Alignment Formula | "Fourier decomposition / wavefunction (divisor-restricted)" | Good. Strand (d) gives it a precise home: Pontryagin duality on ℤ_N. |
| l.87 | The Harmonic Law (v0.27.0: V_m = m·ℤ_N, d(N) sectors) | "Mode selection / boundary conditions (loosely); conserved quantities" | CLAUDE.md itself names "Bloch folding, CDW lock-in" as the standard physics, but **the table row does not**. Gap. |
| l.115 | Selection rule across scales | "Selection rules (group theory / solid state) generalized" | OK. |
| l.77 | Absolute relativity | "Scale relativity (no direct standard analogue)" | The *name* "scale relativity" belongs to Nottale's program (1984 on), which Wikipedia says "has not attracted wide acceptance". The row should not imply that the name is free, or that it is mainstream. |
| l.78 | Alignment relativity | "Frame-dependence (generalized to scale)" | OK as written. |
| l.159 | Alignment Spectral Triple | Connes real even spectral triple | OK. Spectral dimension (strand c) is a related but different notion of "dimension". |
| l.256 | Nested-geometry stack (fractal core) | (nested resonators) | "Fractal" here is not Hausdorff dimension. Worth a note. |

**What the table lacks.** These are proposed entries. I have not added them.

| Proposed Alignment-side term | Proposed standard counterpart | Basis |
|---|---|---|
| Sub-cycle sector V_m / superstructure period N/m | Subgroup–annihilator duality on ℤ_N (Pontryagin); Bloch/zone folding; commensurate superstructure / CDW lock-in | §3(d); CLAUDE.md wording |
| Scale (as "forever relative") | Dimensionless ratios (Buckingham π); scale invariance broken by dimensionful constants (ħ, G, Λ); RG flow | §3(b); repo `ghc-dimensional-basis`, scale-freedom theorem |
| "Same law at every scale" | Shared symmetry group (e.g. SO(4) for Kepler and hydrogen); universality class (shared RG fixed point) | §3(a), §3(b) |
| Layer / level (of the cycle) | Resolution level in a multiresolution analysis; EFT tower | §3(d), §3(e) |
| Dimension (if the canon uses it scale-dependently) | Spectral dimension (diffusion return probability) vs Hausdorff dimension vs embedding dimension. These are distinct, and they disagree on fractals. | §3(c); repo `spectral-dimension` |
| Coexistence of harmonics in one substrate | Linear superposition of orthogonal modes; Fock occupation | §3(e) |
| Absolute relativity (rename of the counterpart) | "No mainstream analogue. Nottale's 'scale relativity' (fringe) shares the name." | Nottale page |

---

## 5. Known answers a method can be checked against

1. **Hydrogen.** a₀ = ħ²/(mₑ kₑ e²) ≈ 5.29 × 10⁻¹¹ m; E₁ ≈ −13.6 eV; Eₙ ∝ 1/n²; degeneracy n² (2n² with spin). [Bohr page, LRL page, opened]
2. **Kepler.** T² ∝ a³ from the scaling r → λ²r, t → λ³t. [textbook, not opened] The LRL vector is conserved exactly for 1/r², so a test should show that a perturbed 1/r^{2+ε} force makes it precess. That last claim is my inference, not a page I read.
3. **Buckingham π.** The pendulum gives one group, gτ²/ℓ. {G, ℏ, c} over (M, L, T) has rank 3, consistent with the repo's `ghc-dimensional-basis`.
4. **Exponents.** 2D Ising exact: β = 1/8, ν = 1, γ = 7/4, η = 1/4. 3D Ising: ν = 0.62997097(12), β = 0.32641871(75). Mean-field (d ≥ 4): β = 1/2, ν = 1/2. A universality test should reproduce 2D Ising from different microscopic lattices (square vs triangular). That expectation is standard; I did not read it on a page this session.
5. **Spectral dimension.**
   - Flat ℝ^d gives D_S = d (AJL Eq. 5).
   - Sierpinski gasket D_S ≈ 1.3652 vs Hausdorff ≈ 1.585.
   - Branched polymers D_S = 4/3.
   - CDT: D_S(∞) = 4.02 ± 0.1 and D_S(0) = 1.80 ± 0.25.
   - The repo's estimator is already validated: ring 1.08, 8³ grid 2.88, 4-torus 4.02 (`calculations/spectral-dimension/README.md:40–41`).
6. **ℤ_N sector / period duality** (for checking V_m = m·ℤ_N). [textbook, not opened; verify numerically] For N = 12 and m = 3: a random field with DFT support only on {0, 3, 6, 9} must satisfy f(x + 4) = f(x) for all x, with period N/m = 4. Conversely, any period-4 field has DFT support inside {0, 3, 6, 9}. The number of such sectors is d(12) = 6. The check takes a few lines of numpy, and its pass condition is exact equality to machine precision.
7. **Density of states.** DOS ∝ E^{−1/2} in 1D, constant in 2D, ∝ E^{1/2} in 3D. A confined-box spectrum should cross over between these as box aspect ratios change.
8. **KK tower.** mₙ = |n|/R. Selection on the tower is R-independent, already shown in the repo (`kk-tower-selection`).
9. **MRA.** Haar wavelets on a length-2^J signal: Σ_j ‖W_j-component‖² + ‖V_coarse‖² = ‖f‖² (Parseval across layers). Standard, not opened.

---

## 6. Open points only Chazz can settle

1. **What "bridge" means in the theory.** Is the claim that atom and solar system share a *symmetry* (mainstream: they do, SO(4))? A *spectrum*, meaning quantized orbits at astronomical scale (mainstream: no, n ~ 10⁷⁴ makes it continuous)? Or a *selection rule* (the canon's own claim)? These are different tests, and the canon text does not say which.
2. **"Scale is forever relative".** Does it mean dimensionless-ratio physics (mainstream-compatible, and already the repo's scale-freedom theorem)? Or that large and small are literally identified (the Möbius strip of scale, vocabulary l.80), which has no mainstream counterpart? This decides which vocabulary entry is right.
3. **Whether the canon wants the name collision with Nottale's "scale relativity"** acknowledged in the translation table.
4. **"Dimension" in the canon.** Embedding count (the repo's ω(n) theorem), spectral dimension, or something else. The repo's `spectral-dimension` flagged a candidate canon input that was not applied.
5. **Whether the sub-cycle sectors are meant as "layers" in the MRA sense** (orthogonal resolution levels in one space), or as separate physical strata. Mainstream supports only the former.

`done`. File: `files/R1-survey-mainstream.md`. Verdict: partly done in the repo. (b) and (c) are covered by audited topics; (a), (d) and (e) are not.

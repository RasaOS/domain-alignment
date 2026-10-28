# R1 derivation — item #4: spec for Q-A (elastic mode content vs GW/PPN walls) and Q-B (Kerr river twist as Cosserat microrotation); item #7 (§8): route A3, tensor-order substrate

Theorist, crew crystal-spacetime-elastic-substr-0b38, 2026-10-26. Plan stage: this file pre-registers the
questions and the gates. No numbers were run. Statements are tagged **[theory]** (given by canon),
**[algebra]** (derived here, checkable by the calculator), **[mainstream]** (standard result, cited; to be
reproduced as a validation gate), **[memory]** (from my background knowledge, NOT opened this session —
literature must verify before anything leans on it), **[conjecture]** (my expectation, labelled so the
run can refute it).

Every equation is given in symbol form, then read aloud symbol by symbol.

Revision note (item #7): §1–§7 are the item-#4 spec unchanged except Step 18, whose first sentence was
garbled and is now corrected (the GP river is compressible; see Step 18). §8 is new.

---

## 1. The statement

In the theory's own words: "were spacetime a simple fluid, the Earth would fall endlessly. But the
substrate is elastic — capable of supporting the planet as it twists the fabric into a golden,
progressing spiral" (`content/framework/spirals-vortices.md:106-110`). Fermions are "topological
defects — twists and knots that cannot be smoothed away" (`content/PHILOSOPHY.md:86`). Chazz's stated
picture for this crew (lead audit, `files/R1-audit.md`): the substrate is a **solid crystal** (shear
rigidity), not a superfluid.

Two questions are set up here.

**Q-A.** If the substrate is a linear elastic solid — plain (Cauchy) isotropic, or Cosserat/micropolar
(with an independent microrotation) — what waves does it carry, at what speeds, with what
polarisations? Do those waves pass the gravitational-wave walls (two transverse-traceless polarisations
at c; no extra scalar/vector modes, or extra modes decoupled), and, if the medium has a rest frame, the
PPN preferred-frame walls on α₁ (alpha-one) and α₂ (alpha-two)? State the exact allowed-region question.

**Q-B.** The Hamilton–Lisle river model writes Kerr as a flow with a velocity and a "twist". Cosserat
media carry exactly a velocity plus a microrotation. Is the Kerr twist a Cosserat microrotation rate,
and which balance (equilibrium) equations must the identified field satisfy? What would be new?

---

## 2. Assumptions (each with the file that states it)

| # | Assumption | Where stated | Status |
|---|---|---|---|
| A1 | The substrate is elastic (not a simple fluid). | `content/framework/spirals-vortices.md:99-110` | [theory], interpretive register; no moduli given |
| A2 | The substrate is a solid crystal with shear rigidity. | `files/R1-audit.md` (Chazz's stated picture, relayed by lead) | Chazz's ruling for this crew; not yet canon text |
| A3 | Matter = topological defects (twists/knots). | `content/PHILOSOPHY.md:86`; `content/vocabulary.md:26`; `content/framework/alignment-laws.md:132-143` (Law 6) | [theory] |
| A4 | Lorentz invariance is protected (the cycle lives in an internal fiber, not spacetime). | `content/vocabulary.md:108`; `content/vocabulary.md:120` (causal invariance); `content/framework/spin.md:138-145` | [theory] |
| A5 | Linear (small-strain) elasticity; isotropic at linear order. | Not stated in canon. Isotropy is *computed*, not canon, for an icosahedral lattice: 2 phonon constants (`calculations/phason-elasticity-and-dynamics/`, survey item k). | **Working assumption** — see Gap G3 |
| A6 | Gravity is curvature sourced per Law 5 (G_μν = 8π T^(A)_μν). | `content/framework/alignment-laws.md:112-130`; `content/EQUATIONS.md:176` | [theory], interpretive · falsifiable; 8π matched not derived |
| A7 | Phase propagation velocity c_φ is "analogous to c". | `content/framework/resonant-energy.md:40-48`; `content/EQUATIONS.md:127` | [theory], interpretive · postulate |

No canon file names the substrate's symmetry group, its elastic constants, or whether it has an
observable rest frame (survey §5, §7). Those are gaps, not assumptions I may fill (§6).

---

## 3. The derivation

### 3.1 Q-A, plain isotropic elasticity

**Step 1 [mainstream]** (Landau–Lifshitz, *Theory of Elasticity* §22). Equation of motion:

  ρ üᵢ = μ ∇²uᵢ + (λ + μ) ∂ᵢ(∇·u)

Read aloud: "ρ (rho, the density) times u-double-dot sub i (the second time derivative of the
displacement u, component i) equals μ (mu, the shear Lamé modulus) times ∇² (nabla squared, the
Laplacian) of u sub i, plus (λ (lambda, the first Lamé modulus) plus μ) times ∂ sub i (the partial
derivative along direction i) of ∇·u (nabla dot u, the divergence of the displacement)."

**Step 2 [algebra].** Insert a plane wave u = e·exp(i(k·x − ωt)).

  u = e · exp(i(k·x − ωt))

Read aloud: "u equals e (the polarisation vector) times the exponential of i (the imaginary unit)
times (k (the wave vector) dot x (position) minus ω (omega, the angular frequency) times t (time))."

Splitting e along and across k gives two branches:

  longitudinal (e ∥ k), 1 polarisation:  ω² = c_L² k²,  c_L² = (λ + 2μ)/ρ
  transverse  (e ⊥ k), 2 polarisations: ω² = c_T² k²,  c_T² = μ/ρ

Read aloud: "ω squared equals c sub L (the longitudinal speed) squared times k squared, where c sub L
squared equals λ plus two μ, over ρ." And: "ω squared equals c sub T (the transverse speed) squared
times k squared, where c sub T squared equals μ over ρ."

Three modes per k; non-dispersive.

**Step 3 [mainstream] stability.** Positive elastic energy requires μ > 0 and K = λ + 2μ/3 > 0.

  μ > 0,  K = λ + (2/3)μ > 0

Read aloud: "μ is greater than zero, and K (the bulk modulus) equals λ plus two-thirds μ, which is
greater than zero."

**Step 4 [algebra] speed-ratio bound.** From Steps 2–3:

  c_L²/c_T² = (λ + 2μ)/μ = K/μ + 4/3 > 4/3,  so  c_L > (2/√3) c_T ≈ 1.155 c_T

Read aloud: "c sub L squared over c sub T squared equals λ plus two μ over μ, which equals K over μ
plus four-thirds, which is greater than four-thirds; so c sub L is greater than two over the square
root of three times c sub T, which is approximately one point one five five times c sub T."

Consequence [algebra]: a stable isotropic solid cannot have both its branches at the same speed. If
the transverse branch runs at c, the longitudinal branch is strictly superluminal. (This is the
nineteenth-century elastic-aether problem: Green took c_L → ∞, incompressible; Cauchy took K → 0⁻ at
the stability edge, the "contractile aether" — [memory] for the history.)

**Step 5 [algebra] helicity content — the decisive structural point.** The displacement u is a
3-vector. Under rotations about k it decomposes into helicities h = 0 (longitudinal) and h = ±1
(transverse). There is **no h = ±2 mode**.

  h ∈ {0, +1, −1}

Read aloud: "h (the helicity) is an element of the set zero, plus one, minus one."

What a detector would see [algebra]: the strain of a mode is

  εᵢⱼ = (i/2)(kᵢeⱼ + kⱼeᵢ) · exp(i(k·x − ωt))

Read aloud: "ε (epsilon, the strain tensor) sub i-j equals i over two, times (k sub i e sub j plus
k sub j e sub i), times the same plane-wave exponential."

Every component carries one factor of k, so the strain is never transverse-traceless. In the
six-polarisation classification of metric theories (Eardley–Lee–Lightman 1973 [memory]): the
longitudinal mode gives the **longitudinal scalar** strain k̂k̂ ("k-hat k-hat", the unit wave
direction tensored with itself); the transverse modes give the two **vector** strains k̂e + ek̂. The
**plus** and **cross** tensor polarisations never appear.

GW ground truth: GW170817 gives the speed of gravity equal to c within about 10⁻¹⁵
(`files/R1-literature.md` §3.11); detector-network polarisation tests (GW170814, LIGO–Virgo PRL 119,
141101, 2017) favour pure tensor over pure vector and pure scalar by large Bayes factors [memory —
literature to verify the numbers].

**Result of Q-A for "substrate waves ARE gravitational waves" (route A1):** the polarisation gate
fails structurally, for every value of (λ, μ, ρ). There is no allowed region. [algebra]

### 3.2 Q-A, Cosserat (micropolar) elasticity

**Step 6 [mainstream]** (Eringen, *Microcontinuum Field Theories I*, 1999; Nowacki 1986). Fields: the
displacement u and an independent microrotation φ (phi). Isotropic linear equations, Eringen's moduli:

  (λ + 2μ + κ) ∇(∇·u) − (μ + κ) ∇×∇×u + κ ∇×φ = ρ ü
  (α + β + γ) ∇(∇·φ) − γ ∇×∇×φ + κ ∇×u − 2κ φ = ρ j φ̈

Read aloud, first line: "λ plus two μ plus κ (kappa, the micropolar coupling modulus), times ∇ of
∇·u (the gradient of the divergence of u), minus (μ plus κ) times ∇×∇×u (the curl of the curl of u),
plus κ times ∇×φ (the curl of the microrotation φ), equals ρ times u-double-dot."
Second line: "α plus β plus γ (alpha, beta, gamma, the three couple-stress moduli), times ∇ of ∇·φ,
minus γ times ∇×∇×φ, plus κ times ∇×u, minus two κ times φ, equals ρ times j (the microinertia, a
length squared) times φ-double-dot (the second time derivative of φ)."

Convention warning: index order and the sign of the κ coupling differ between authors. The
calculator fixes the convention by reproducing Step 7 (Gate G0).

**Step 7 [algebra, standard result to reproduce].** Plane waves, six modes per k:

  (i) longitudinal displacement, 1 pol.:  ω² = c₁² k²,  c₁² = (λ + 2μ + κ)/ρ

Read aloud: "ω squared equals c-one squared times k squared, where c-one squared equals λ plus two μ
plus κ, over ρ."

  (ii) longitudinal microrotation, 1 pol., gapped:  ρ j ω² = (α + β + γ) k² + 2κ

Read aloud: "ρ times j times ω squared equals (α plus β plus γ) times k squared, plus two κ."
Cut-off at k = 0: ω₀² = 2κ/(ρj). Read aloud: "ω-nought squared (the cut-off frequency squared) equals
two κ over ρ j."

  (iii) transverse, coupled u–φ, 2 pol. per branch, acoustic + optical branches:
  [ρω² − (μ + κ)k²] · [ρjω² − γk² − 2κ] = κ² k²

Read aloud: "the bracket (ρ ω squared minus (μ plus κ) times k squared) times the bracket (ρ j ω
squared minus γ k squared minus two κ) equals κ squared times k squared."

Long-wave limit of the acoustic transverse branch [algebra]: as k → 0 the second bracket → −2κ, so

  c_T,ac² = (μ + κ/2)/ρ

Read aloud: "c sub T acoustic squared equals (μ plus κ over two), over ρ."

**Step 8 [algebra].** Both fields u and φ are 3-vectors (φ axial). Six modes, helicities {0, ±1} for
u and {0, ±1} for φ. Again **no helicity ±2**. The microrotation adds two gapped optical transverse
modes and one gapped optical longitudinal mode; it adds no tensor mode.

**Result of Q-A for Cosserat, route A1:** same structural failure as 3.1. [algebra] The extra
Cosserat modes are gapped at ω₀ (omega-nought); they "decouple" from low-frequency GW bands only if
ω₀ is above the band — that is a statement about the optical modes, not a cure for the missing ±2.

### 3.3 Q-A, route A2: the substrate is a medium living on a GR metric

If the spin-2 is the metric's own (Law 5 keeps Einstein's G_μν, A6), the elastic substrate is matter
with a rest frame, and the walls become bounds on how strongly that frame shows.

**Step 9 [mainstream, opened by literature].** Einstein-aether (a unit timelike vector u^μ, couplings
c₁…c₄) is the minimal "medium with a frame" on GR. Tensor speed (Oost–Mukohyama–Wang 2018, via
`files/R1-literature.md:271`):

  c_T² = 1/(1 − c₁₃)

Read aloud: "c sub T squared (the speed of the spin-2 wave, squared) equals one over (one minus
c-one-three), where c-one-three means c-one plus c-three."

Bounds: −3×10⁻¹⁵ < c_T − 1 < 7×10⁻¹⁶; |α₁| ≤ 10⁻⁴, |α₂| ≤ 10⁻⁷; Cherenkov c_S², c_V², c_T² ≳ 1
(`files/R1-literature.md:277`).
Read aloud: "c sub T minus one lies between minus three times ten to the minus fifteen and seven times
ten to the minus sixteen; the absolute value of α-one is at most ten to the minus four, of α-two at
most ten to the minus seven; and the scalar, vector and tensor speeds squared are at least about one."

**Step 10 [memory — mapping, NOT yet verified].** An aether is a *vector* medium; a *solid* is
described by three scalar comoving-coordinate fields φ^I (phi-superscript-I, I = 1, 2, 3). Coupled to
GR, a solid's shear modulus gives the spin-2 graviton a Lorentz-violating **mass** (Dubovsky 2004,
"Phases of massive gravity"; Endlich–Nicolis–Wang 2013, "solid inflation"). If that holds, the
crystal-substrate wall on route A2 is the **graviton-mass bound**, with m_g² ∝ μ/M_P² up to a
convention factor [memory]:

  m_g² ∝ μ / M_P²

Read aloud: "m sub g (the graviton mass) squared is proportional to μ (the substrate shear modulus)
divided by M sub P (the reduced Planck mass) squared."

I do not know the PPN α₁, α₂ formulas for a solid on GR (as opposed to the aether's). Literature item.

**Step 11 [algebra] the tension.** Survey numbers (`calculations/substrate-vacuum-and-lorentz/`):
Planck stiffness ~4.6×10¹¹³ Pa (pascals) as input. If μ is of Planck size, the Step-10 mass would be of
Planck size — a fully massive graviton, flatly excluded. A crystal on route A2 survives only if its
shear modulus is tiny, by roughly the ratio (m_g,bound/M_P)² — i.e., the substrate is "elastic" in
canon's sense (A1) but with essentially no shear rigidity *as seen by gravity*. **This contradicts A2
unless the shear couples to gravity only through some protecting symmetry.** [conjecture that the
numbers come out this way — the calculator must check the factor; the direction of the tension is
algebra once Step 10 is verified.]

### 3.4 Q-B, the river and the Cosserat kinematics

**Step 12 [mainstream, opened].** Schwarzschild as a river (Gullstrand–Painlevé, Hamilton–Lisle eq. 1–2):

  ds² = −dt_ff² + (dr + β dt_ff)² + r²(dθ² + sin²θ dφ²),  β = (2GM/r)^{1/2}

Read aloud: "ds² (the squared line element) equals minus dt-ff squared (the free-fall time) plus (dr
plus β (beta, the river speed) times dt-ff) squared, plus r squared times (dθ squared (theta, the
polar angle) plus sine squared θ times dφ squared (phi, the azimuth)); and β equals the square root of
two G (Newton's constant) M (the mass) over r."

River velocity v = −β r̂. **[algebra]** It obeys pressure-free Newtonian free fall exactly:
(v·∇)v = −(GM/r²) r̂, since d(β²/2)/dr = −GM/r². And it is irrotational: ∇×(f(r) r̂) = 0.

  (v·∇)v = −(GM/r²) r̂,  ∇×v = 0

Read aloud: "(v dot ∇) v (the convective acceleration of the flow) equals minus G M over r squared,
times r-hat (the radial unit vector); and the curl of v equals zero."

**Step 13 [mainstream, opened via summary].** Kerr (Doran form, Hamilton–Lisle eq. 23):

  ds² = −dt_ff² + [ρ dr/R + (βR/ρ)(dt_ff − a sin²θ dφ_ff)]² + ρ² dθ² + R² sin²θ dφ_ff²

Read aloud: "ds² equals minus dt-ff squared, plus the square of [ρ (rho, here the Kerr radial function,
not density) times dr over R (the cylindrical radius function), plus β R over ρ times (dt-ff minus a
(the spin per unit mass) times sine squared θ times dφ-ff)], plus ρ squared dθ squared, plus R squared
sine squared θ dφ-ff squared."

River field (eq. 72):

  ω_km = α_k β_m − α_m β_k + ε_0kmi ζⁱ

Read aloud: "ω (omega) sub k-m (the river's Lorentz-generator field) equals α (alpha) sub k times β
sub m minus α sub m times β sub k, plus ε (epsilon, the Levi-Civita symbol) sub zero-k-m-i times ζ
(zeta, the twist) superscript i."

Hamilton–Lisle verbatim: the river "falls inward with no azimuthal swirl at all. Instead, the river has
at each point not only a velocity but also a rotation, or twist." (`files/R1-literature.md:212`).
The definitions of α_k and the explicit ζ(r, θ) for Kerr are not in our files — Gap G7.

**Step 14 [mainstream] Cosserat kinematics** (Eringen). Displacement u, microrotation φ. Asymmetric
strain and wryness (curvature-twist):

  εᵢⱼ = ∂ⱼuᵢ − ε_ijk φ_k,  κᵢⱼ = ∂ⱼφᵢ

Read aloud: "ε sub i-j (the Cosserat strain) equals ∂ sub j of u sub i, minus ε sub i-j-k (the
Levi-Civita symbol) times φ sub k; and κ sub i-j (kappa, the wryness tensor — not the modulus κ)
equals ∂ sub j of φ sub i."

Macrorotation (the ordinary rotation of the continuum): Ω = ½∇×u. Read aloud: "Ω (capital omega, the
macrorotation) equals one half the curl of u." Rates: velocity v = u̇ ("v equals u-dot"), spin
w = φ̇ ("w equals φ-dot, the microrotation rate"), vorticity ½∇×v.

**Step 15 — the identification (proposal, [conjecture]).** Two candidates; the run decides between them.

  (I1)  v ↔ river velocity β-field,   w ↔ ζ
  (I2)  v ↔ river velocity β-field,   w − ½∇×v ↔ ζ

Read aloud: "(I1): v corresponds to the river velocity field, and w corresponds to ζ, the twist.
(I2): v corresponds to the river velocity, and w minus one half the curl of v (the spin relative to
the local vorticity) corresponds to ζ."

Only (I2), or (I1) with ζ ≠ ½∇×v, carries Cosserat content. If the Doran twist equals half the river's
vorticity, an ordinary fluid already carries it and the microrotation is redundant.

**Step 16 [algebra] — a solid cannot carry a steady river.** A steady flow in a solid means
u = v t, so the strain grows without bound:

  u(x, t) = v(x) t  ⇒  εᵢⱼ = t ∂ⱼvᵢ − ε_ijk φ_k

Read aloud: "u of x and t equals v of x times t, which implies the strain ε sub i-j equals t times
∂ sub j of v sub i minus ε sub i-j-k φ sub k" — growing linearly in t whenever v has a gradient
(and β(r) does).

So the balance equations the river field must satisfy are those of a **micropolar fluid** (Eringen
1966), not a Cosserat solid. In a crystal, sustained flow is plastic flow, i.e. defect motion
(dislocation glide/climb) — this links Q-B to A3 but is not in canon. Gap G5.

**Step 17 [mainstream] the balance laws.** Linear and angular momentum, general (solid or fluid):

  ∂ⱼσᵢⱼ + fᵢ = ρ Dvᵢ/Dt
  ∂ⱼmᵢⱼ + ε_ijk σⱼₖ + lᵢ = ρ j Dwᵢ/Dt

Read aloud: "∂ sub j of σ sub i-j (sigma, the asymmetric force-stress) plus f sub i (the body force)
equals ρ times Dv sub i over Dt (the material time derivative of the velocity)." And: "∂ sub j of m
sub i-j (the couple stress) plus ε sub i-j-k times σ sub j-k (the antisymmetric part of the stress,
which exerts a torque) plus l sub i (the body couple) equals ρ j times Dw sub i over Dt."

Micropolar fluid, incompressible, isotropic (Eringen 1966 — [memory] for the exact form; calculator
must verify against the source before use):

  ρ Dv/Dt = −∇p + (μ_v + κ_v)∇²v + κ_v ∇×w + f
  ρ j Dw/Dt = γ_v ∇²w + (α_v + β_v)∇(∇·w) + κ_v ∇×v − 2κ_v w + l

Read aloud: "ρ Dv over Dt equals minus ∇p (the pressure gradient) plus (μ-v plus κ-v, the shear and
vortex viscosities) times the Laplacian of v, plus κ-v times the curl of w, plus f." And: "ρ j Dw over
Dt equals γ-v times the Laplacian of w, plus (α-v plus β-v, the spin viscosities) times the gradient
of the divergence of w, plus κ-v times the curl of v, minus two κ-v times w, plus l."

**Step 18 [algebra] what the equations then demand.** The GP river is **compressible**:

  ∇·v = −(3/2) β / r ≠ 0,  ∇²v = ∇(∇·v) ≠ 0

Read aloud: "the divergence of v equals minus three-halves β over r, which is not zero; and the
Laplacian of v equals the gradient of the divergence of v, which is not zero."

So the incompressible form above does not apply as written; the compressible micropolar form (with a
bulk viscosity) is needed, and the river satisfies the linear-momentum equation with f = −∇Φ (Phi, the
Newtonian potential) only in the **inviscid, pressure-free** limit — any shear viscosity spoils exact
free fall. [algebra] For the spin equation: the antisymmetric coupling term κ_v(∇×v − 2w) relaxes w
toward ½∇×v. A sustained relative spin (I2-type ζ ≠ 0) therefore needs either **κ_v = 0** (spin
decoupled from flow) or a **body couple l = 2κ_v(w − ½∇×v)** sourced by the spinning mass.
[algebra, given the Step-17 form]

**Step 19 [conjecture, falsifiable].** At large r (r ≫ M, a), the Kerr twist ζ reduces to the
Lense–Thirring frame-dragging rate, a dipole field

  Ω_LT = (G / c² r³) [3(J·r̂)r̂ − J]

Read aloud: "Ω sub L-T (the Lense–Thirring precession rate) equals G over c squared r cubed, times
(three times (J dot r-hat) times r-hat, minus J), where J is the angular momentum of the source."
(Convention factors vary between "frame rotation" and "gyroscope precession"; the run fixes them
against Gravity Probe B's frame-dragging prediction, 39.2 mas/yr — milliarcseconds per year — [memory,
verify].)

Outside the source this field is divergence-free and curl-free, hence harmonic: ∇·Ω = 0, ∇×Ω = 0,
∇²Ω = 0 ("the divergence, the curl, and the Laplacian of Ω are all zero") [algebra]. If ζ ≈ Ω_LT, all
spin-viscosity terms in Step 17 vanish identically, and the spin equation collapses to the single
condition from Step 18. Combined with Maitra–Tromp (1PN Einstein–Cartan → Cosserat with *decoupled*
spin fields, `files/R1-literature.md:281`), my expectation is κ_v = 0 — labelled conjecture.

---

## 4. Register

| Result | Register | Why |
|---|---|---|
| Isotropic elastic modes: 1 L at c_L, 2 T at c_T; c_L > (2/√3)c_T | rigorous (mainstream) once Gate G0/G2 reproduce it | textbook; algebra |
| Cosserat modes: 1 LA, 1 LO (gap 2κ/ρj), 2 TA + 2 TO coupled | rigorous (mainstream) once G0 reproduces it | Eringen; algebra |
| No helicity-±2 mode in any vector (u, φ) medium | rigorous (algebra), validated by G1 | representation content of 3-vectors |
| Route A1 ("substrate waves are GWs") fails the polarisation wall for all moduli | rigorous once G1 passes; the mapping "substrate wave = GW" itself is interpretive | the gate is algebra; the identification being tested is the theory's |
| Route A2 graviton mass ∝ shear modulus; tension with a Planck-stiff crystal | **unverified** ([memory]) — neither register until literature confirms Step 10 | |
| Solid cannot carry steady river; GP river compressible; balance laws are micropolar-fluid | rigorous (algebra) for the kinematic statements | Steps 16, 18 |
| ζ ↔ Cosserat spin (I1/I2); κ_v = 0; ζ → Ω_LT | **conjecture** | to be computed |
| Any positive Q-B result | **interpretive / analog** at most | the river model is a rewriting of Kerr (H-L §III.9: "the flat background has no physically observable meaning"); an identification is a kinematic dictionary, not a derivation of Einstein's equations |

---

## 5. EQUATIONS.md rows touched (propose; no edits)

| Row | Current status | What a result here would mean |
|---|---|---|
| `EQUATIONS.md:143` Resonance Gravity G_μν = K·R^(A)_μν | interpretive · asserted, K not given | Q-A route A1 failing says R^(A) cannot be built from elastic displacement waves alone. No change proposed until Chazz rules on Gap G1. |
| `EQUATIONS.md:176` Law 5 Harmonic-Tensor Gravity | interpretive · falsifiable; 8π matched | Route A2 *keeps* Law 5 (metric supplies spin-2) and adds a substrate-matter term. If confirmed, a reconciliation note would be warranted: "elastic substrate on Law 5 metric; shear modulus bounded by m_g". Proposal only. |
| `EQUATIONS.md:127` E = ρ c_φ² \|Ψ\|² | interpretive · postulate | If c_φ is identified with an elastic speed (A7, Gap G4), Step 4 says c_L ≠ c_T: the row would need to name *which* speed. Question, not edit. |
| `EQUATIONS.md:135` Conserved harmonic tensor | rigorous · derived | Unaffected; it is the Weinberg–Witten object (literature §3.10). |
| New rows (elastic mode speeds; Cosserat dispersion) | — | Mainstream equations; would need a canon home. Do not add unless Chazz makes the elastic substrate canon (Gap G1/G2). |

---

## 6. Gaps — questions for Chazz

- **G1. Is the substrate's displacement wave the gravitational wave (route A1), or does the substrate
  sit on a metric that carries gravity (route A2)?** Canon has both readings: spirals-vortices.md:106-110
  (elastic substrate holds the Earth) vs Law 5 (Einstein's tensor sourced by mode intensities). A1 is
  closed by Step 5 for any vector medium. A2 is open but bounded.
- **G2. Rest frame: yes or no?** vocabulary.md:108 and :120 protect Lorentz invariance; a crystal at rest
  defines a frame. If no observable frame, the crystal cannot be a literal medium in space (route A2
  bounds become irrelevant; another mechanism is needed).
- **G3. Which context / symmetry?** Under the projector-context rule, the substrate's point group must be
  named. Isotropic at linear order follows from icosahedral symmetry (computed in
  `calculations/phason-elasticity-and-dynamics/`) but cubic gives 3 constants and direction-dependent
  speeds (a Lorentz-violating anisotropy). Canon names none.
- **G4. Is c_φ an elastic speed, and which one** (c_L, c_T, or the Cosserat c_T,ac)?
- **G5. A crystal cannot carry a steady river (Step 16).** Is the river flow, in the theory, plastic
  flow (defect motion), or is the substrate fluid-like on large scales and solid only at the defect
  core? This bears directly on Chazz's "solid crystal" picture.
- **G6. "Twist" meaning** (literature §6.4): spin.md:36/65 and particles-duality.md:158 use "twist".
  Is a defect's twist a dislocation (torsion), a disclination (curvature), a phase winding, or a
  Cosserat microrotation? Q-B would add the fourth option to the list; canon does not choose.
- **G7. Literature, not Chazz:** Hamilton–Lisle definitions of α_k and the explicit Kerr ζ(r, θ); Doran
  2000; the PPN α₁, α₂ for a solid (not aether) on GR; Dubovsky/solid-inflation graviton mass; Eringen
  1966 micropolar-fluid equations in exact (compressible) form; Pretko flag below.

**Pretko flag (for literature, item requested by lead).** Pretko–Radzihovsky, "Fracton-elasticity
duality", PRL 120, 195301 (2018) [memory]: 2D elasticity is dual to a symmetric tensor gauge theory;
disclinations map to fractons, dislocations to dipole-like (vector) charges. Pretko, "Emergent gravity
of fractons: Mach's principle revisited", PRD 96, 024051 (2017) [memory]. Relevance: it is the one known
route where elasticity yields a *symmetric tensor gauge field* — the right object type for spin-2.
Caveat I believe holds but have not checked: in the duality the dual tensor field's propagating modes
*are* the phonons (same count, same helicities), so the duality relabels rather than adds a helicity-2
mode. Literature should confirm or refute this, and check the 3D version. (§8 Step 28 develops this.)

---

## 7. Setup for the calculator

Gates first; each must pass before the next is interpreted.

**G0 (validation, ground truth = textbooks).** Build the 3×3 (Cauchy) and 6×6 (Cosserat) dynamical
matrices for wave vector k. Reproduce: c_L² = (λ+2μ)/ρ, c_T² = μ/ρ; Cosserat c₁², the gap
ω₀² = 2κ/(ρj), the transverse determinant of Step 7, and the k→0 limit c_T,ac² = (μ+κ/2)/ρ. Fix the
κ sign convention here. Refuted if any branch differs from Landau–Lifshitz §22 / Eringen beyond
floating-point.

**G1 (the Q-A question — the one falsifiable question).** *For any stable (λ, μ, κ, α, β, γ, ρ, j),
does any eigenmode of the Cauchy or Cosserat medium carry helicity ±2, i.e. produce a
transverse-traceless strain (plus/cross)?* Method: for each eigenvector, apply a rotation by angle χ
(chi) about k and read the phase e^{ihχ}; independently decompose the strain εᵢⱼ into the six
Eardley polarisation classes. Prediction (algebra, Step 5/8): helicities {0, ±1} only; strain content
= longitudinal-scalar + two vector classes; plus/cross components identically zero. **Refutation:** any
nonzero plus/cross amplitude. If the prediction holds, route A1 is closed for every moduli value and
the "allowed region" on A1 is empty.

**G2 (stability bound).** Scan random stable moduli; confirm c_L/c_T > 2/√3 always, and that it
approaches 2/√3 only as K/μ → 0⁺.

**Q-A allowed-region question on route A2 (deferred until literature verifies Step 10):** for a solid
of shear modulus μ on a GR metric, what is the largest μ consistent with the graviton-mass bound and
with |α₁| ≤ 10⁻⁴, |α₂| ≤ 10⁻⁷, and how does it compare with the Planck stiffness 4.6×10¹¹³ Pa?
Ground truth: Einstein-aether windows (Oost–Mukohyama–Wang 2018) as the method check.

**Q-B question (after G0–G2).** From the Doran Kerr tetrad, to first order in a/r and M/r: compute the
river velocity v, its vorticity ½∇×v, and the twist ζ. Ground truth: Schwarzschild limit (a = 0) gives
ζ = 0 and ∇×v = 0, and ∇·v = −(3/2)β/r; far field compared with Ω_LT and the GP-B frame-dragging
prediction (convention fixed there). Falsifiable question: *is ζ = ½∇×v (no Cosserat content), or
ζ ≠ ½∇×v (independent microrotation required)?* If the latter, does (v, w = ζ + ½∇×v under I2, or
w = ζ under I1) satisfy the compressible micropolar-fluid spin balance with l = 0 for some κ_v ≥ 0?
Prediction (conjecture): only κ_v = 0. **Refutation of the conjecture:** a κ_v > 0 solution with
l = 0, or ζ falling off other than as r⁻³.

**What would be new:** a far-field identification of the Kerr twist with a micropolar spin field
satisfying stated balance laws, with a stated constraint on the coupling (e.g. κ_v = 0) — the
literature survey found no paper doing this. Register even if it works: interpretive/analog (§4).

---

## 8. Route A3 (item #7): a substrate whose local order is a symmetric rank-2 tensor

### 8.1 Statement

Chazz's "reoriented domains" picture (relayed by the lead, item #7): the substrate's local order is not
a displacement vector but an orientation of domains, carried by a **symmetric rank-2 tensor** — a
nematic Q-tensor (Kleinert–Zaanen "world nematic crystal", `files/R1-literature.md:86-111`) or a
Pretko-type tensor gauge field. Such a field carries helicities up to ±2, so the Step-5 obstruction
does not apply. Question: can **exactly two helicity-±2 modes propagate at c**, with the helicity-0
and ±1 content gapped, decoupled, or pure gauge? Which constitutive terms are needed? Does
Weinberg–Witten bite, and does the route require a preferred frame?

### 8.2 Assumptions added

| # | Assumption | Where stated | Status |
|---|---|---|---|
| A8 | Local order = symmetric rank-2 tensor ("reoriented domains"). | Lead item #7 (Chazz's picture, relayed). Canon: PHILOSOPHY.md:86 (twists/knots) and vocabulary.md:26 name defects, not an order-parameter type. | Chazz's picture for this crew; not canon text — Gap G8 |
| A9 | The Law 5 source T^(A) is not established as conserved: "∇^μT^(A) = 0 is unestablished". | `content/framework/alignment-laws.md:123-127` | [theory], verbatim — load-bearing in Step 27 |
| A10 | The tensor field has inertial (wave) dynamics. | Not stated anywhere. Real liquid-crystal Q dynamics is relaxational/overdamped (Landau–Khalatnikov) [memory]. | **Working assumption** — Gap G9 |

### 8.3 Derivation

**Step 20 [algebra] helicity content.** A spatial symmetric tensor hᵢⱼ has 6 components = trace
(SO(3) spin l = 0) + traceless part (l = 2, 5 components). Relative to the wave direction k̂:

  h = 0:  δᵢⱼ − k̂ᵢk̂ⱼ (transverse trace),  k̂ᵢk̂ⱼ (longitudinal)
  h = ±1: k̂ᵢeⱼ + eᵢk̂ⱼ,  e ⊥ k̂
  h = ±2: e⁺ᵢⱼ, e×ᵢⱼ (transverse-traceless: "plus" and "cross")

Read aloud: "helicity zero: δ sub i-j (delta, the identity) minus k-hat sub i k-hat sub j, the
transverse trace; and k-hat sub i k-hat sub j, the longitudinal part. Helicity plus-or-minus one:
k-hat sub i e sub j plus e sub i k-hat sub j, with e perpendicular to k-hat. Helicity plus-or-minus
two: e-plus sub i-j and e-cross sub i-j, the transverse-traceless tensors."

Count: 2 + 2 + 2 = 6. The traceless Q-tensor (5) carries one h = 0 (the combination
k̂k̂ − δ/3, "k-hat k-hat minus one-third delta"), two h = ±1, two h = ±2.

**Step 21 [algebra] most general local, rotation-invariant, quadratic theory of a traceless Q in a
preferred frame** (Landau–de Gennes gradient terms plus an inertia; A10):

  𝓛 = (I/2) Q̇ᵢⱼQ̇ᵢⱼ − (L₁/2) ∂ₖQᵢⱼ ∂ₖQᵢⱼ − (L₂/2) ∂ⱼQᵢⱼ ∂ₖQᵢₖ − (a/2) QᵢⱼQᵢⱼ

Read aloud: "𝓛 (script L, the Lagrangian density) equals I (the orientational inertia) over two times
Q-dot sub i-j Q-dot sub i-j (the squared time derivative of the order tensor Q), minus L-one over two
times ∂ sub k Q sub i-j times ∂ sub k Q sub i-j, minus L-two over two times ∂ sub j Q sub i-j times
∂ sub k Q sub i-k (the squared divergence of Q), minus a (the Landau mass coefficient) over two times
Q sub i-j Q sub i-j."

The third Landau–de Gennes term ∂ₖQᵢⱼ∂ⱼQᵢₖ ("∂ sub k Q sub i-j times ∂ sub j Q sub i-k") equals the
L₂ term up to a total derivative in the linear theory [algebra: integrate by parts twice], so two
gradient constants are complete at quadratic order. (Cubic/chiral terms and anisotropic terms are
excluded by the assumptions isotropy + parity + quadratic.)

**Step 22 [algebra] dispersion, by helicity** (normalised so QᵢⱼQᵢⱼ = 1 for each basis tensor):

  h = ±2:  I ω² = L₁ k² + a
  h = ±1:  I ω² = (L₁ + L₂/2) k² + a
  h = 0:   I ω² = (L₁ + 2L₂/3) k² + a

Read aloud: "for helicity plus-or-minus two, I times ω squared equals L-one times k squared plus a;
for helicity plus-or-minus one, I ω squared equals (L-one plus L-two over two) times k squared plus a;
for helicity zero, I ω squared equals (L-one plus two-thirds L-two) times k squared plus a."

(The factors ½ and ⅔ come from |kⱼqᵢⱼ|² = k²/2 for the unit h = ±1 tensor and (2/3)k² for the
unit h = 0 tensor; |kⱼqᵢⱼ|² = 0 for TT. "the squared magnitude of k sub j q sub i-j".)

**Step 23 [algebra] — the Schur obstruction (local gapping is impossible).** At k = 0 the dynamical
matrix commutes with all rotations, and the five components of Q form one irreducible l = 2
multiplet, so by Schur's lemma all five share one frequency, ω²(0) = a/I ("ω squared at zero equals a
over I"). If the h = ±2 branch is gapless (a = 0), the h = ±1 and h = 0 branches of the same multiplet
are gapless too. This holds for **any** local, rotation-invariant theory whose dispersion is analytic
at k = 0, not only for Step 21. **No local mass term can gap h = 0, ±1 while leaving h = ±2 massless.**
(For the full 6-component hᵢⱼ, the trace is a separate l = 0 irrep and *can* be gapped on its own; the
l = 2 obstruction remains.)

**Step 24 [algebra] — gradient terms cannot remove them either.** From Step 22, speeds
c₂² = L₁/I, c₁² = (L₁ + L₂/2)/I, c₀² = (L₁ + 2L₂/3)/I ("c-two, c-one, c-nought squared"). Then:
- c₂ = c₁ = c₀ only if L₂ = 0: all five modes at the same speed — three extra polarisations at c.
- Making h = ±1 dispersionless (L₂ = −2L₁) forces c₀² = −L₁/(3I) < 0: unstable.
- Making h = 0 dispersionless (L₂ = −3L₁/2) leaves c₁² = L₁/(4I) > 0 and a flat h = 0 zero mode —
  still present, not removed.
So no stable choice of local constitutive constants leaves only the two h = ±2 modes. [algebra]

**Step 25 [mainstream] what does remove them: gauge redundancy plus constraints.** Two variants.

(G-a) Lorentz-invariant: a symmetric 4-tensor h_μν with linearized diffeomorphism invariance
h_μν → h_μν + ∂_μξ_ν + ∂_νξ_μ. Massless Fierz–Pauli = linearized general relativity: 10 components,
minus 4 gauge, minus 4 constraints = 2 physical modes, h = ±2, ω = ck. [mainstream; uniqueness of the
consistent massless spin-2 (Weinberg, Deser self-coupling) — memory]

  h_μν → h_μν + ∂_μξ_ν + ∂_νξ_μ,   10 − 4 − 4 = 2

Read aloud: "h sub mu-nu goes to h sub mu-nu plus ∂ sub mu ξ (xi, the gauge vector) sub nu plus
∂ sub nu ξ sub mu; ten minus four minus four equals two."

(G-b) Preferred frame, spatial gauge only: full symmetric Aᵢⱼ (6), gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ (3),
with its Gauss law ∂ⱼΠᵢⱼ = 0 ("∂ sub j of Π (Pi, the conjugate momentum) sub i-j equals zero").
[algebra] The gauge orbit at k ≠ 0 spans exactly k̂k̂ (ξ ∥ k) and the two h = ±1 tensors (ξ ⊥ k), so
6 − 3 = 3 physical modes remain: **h = ±2 plus the h = 0 transverse trace**. The gauge-invariant
two-derivative potential is ½ Aᵢⱼ (εᵢₐᵦ εⱼ꜀ᵈ ∂ₐ∂꜀ Aᵦᵈ), the linearized 3D Einstein (Kröner
incompatibility) operator, which gives ω = c k [algebra; sign convention fixed so TT energy is
positive]. Read aloud: "one half A sub i-j times (ε sub i-a-b times ε sub j-c-d times ∂ sub a ∂ sub c
of A sub b-d)", the curl-curl of A.

Removing the last scalar needs one more scalar constraint (the linearized spatial curvature
R⁽³⁾ ∝ ∂ᵢ∂ⱼAᵢⱼ − ∇²Aₖₖ = 0, "R-three, the spatial scalar curvature, proportional to ∂ sub i ∂ sub j
A sub i-j minus the Laplacian of the trace, equals zero"). In GR that constraint comes from
time-reparametrization (the lapse h₀₀). Without it, one extra scalar polarisation propagates — the
Hořava-type situation [memory].

Traceless variant (Pretko/Rasmussen–You–Xu type, [memory]): traceless Aᵢⱼ with the trace-projected
gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ − (2/3)δᵢⱼ ∂ₖξₖ leaves 5 − 3 = 2 modes, both h = ±2. **But** [algebra]
the curl-curl operator does not annihilate the pure-trace piece: εᵢₐᵦεⱼ꜀ᵦ ∂ₐ∂꜀ f = δᵢⱼ∇²f − ∂ᵢ∂ⱼf ≠ 0,
so the two-derivative potential above is *not* invariant under this gauge. [conjecture] The lowest
invariant potential then has four derivatives, giving ω ∝ k² — quadratic, not "at c". Calculator
question G4(b).

**Step 26 [algebra] — "decoupled" means "conserved source".** Couple the tensor to matter by
∫ hᵢⱼTᵢⱼ. Under the gauge shift δhᵢⱼ = ∂ᵢξⱼ + ∂ⱼξᵢ the coupling changes by

  δ∫ hᵢⱼTᵢⱼ d³x = −2 ∫ ξᵢ ∂ⱼTᵢⱼ d³x

Read aloud: "the change in the integral of h sub i-j T sub i-j over three-space equals minus two times
the integral of ξ sub i times ∂ sub j of T sub i-j." So the h = 0, ±1 modes decouple from matter
**if and only if** the source is conserved, ∂ⱼTᵢⱼ = 0 (∂_μT^μν = 0 in G-a). A non-conserved source
radiates into the extra polarisations.

**Step 27 [theory + algebra] — the canon tie.** Law 5's source T^(A) is stated by canon as *not*
established to be conserved (A9, alignment-laws.md:123-127). On route A3, that open question becomes
load-bearing: if T^(A) is not conserved, the h = 0, ±1 modes couple and are physical extra
polarisations, excluded by the GW polarisation tests; if it is replaced by the conserved Noether
tensor (EQUATIONS.md:135, conserved on-shell, and for the allowed-only truncation iff [P_D, H] = 0),
the decoupling holds.

**Step 28 [mainstream/memory] — what the crystal itself supplies.** Elasticity already contains the
GR-type gauge structure in statics: Kröner's stress function χᵢⱼ ("chi") with
σᵢⱼ = εᵢₐᵦ εⱼ꜀ᵈ ∂ₐ∂꜀ χᵦᵈ makes ∂ⱼσᵢⱼ = 0 an identity (the linearized Bianchi identity), with gauge
χ → χ + ∂ξ + ∂ξ; Kleinert–Zaanen's disclination density *is* the Einstein tensor
(`files/R1-literature.md:95`). Read aloud: "σ sub i-j (the stress) equals ε sub i-a-b ε sub j-c-d ∂ sub
a ∂ sub c χ sub b-d, the curl-curl of the stress function." But [algebra] the count 6 − 3 = 3 equals the
phonon count (helicities 0, ±1): the dual gauge field carries the phonons, not new helicity-2 waves
(this is my reading of the fracton–elasticity duality; [memory], literature to confirm). **The tensor
gauge structure is present in the crystal; helicity-2 waves need the tensor to be an independent
dynamical field (A8, A10), not the dual of the displacement.**

**Step 29 [mainstream] — Weinberg–Witten.** WW forbids massless |h| = 2 in a theory with a conserved,
Lorentz-covariant, gauge-invariant T_μν (`files/R1-literature.md:224`).
- G-a evades it exactly as GR does: the graviton's own stress tensor is not gauge-invariant. Then the
  substrate *is* linearized GR at low energy; the content of the route is entirely in where the
  diffeomorphism redundancy comes from.
- G-b evades it by having no Lorentz covariance: a preferred frame. Then (i) c₂ = c must hold to
  ~10⁻¹⁵ with no symmetry enforcing equality with the photon cone (naturalness: radiative corrections
  feed the mismatch back, `files/R1-literature.md:259`); (ii) the leftover scalar (if no R⁽³⁾
  constraint) faces the α₁/α₂ and Cherenkov walls of Step 9; (iii) it conflicts with A4 (Lorentz
  invariance protected).
- An *ordered* nematic (Q = S(nn − δ/3), "S times n n minus one-third delta", n the director) breaks
  rotations: its Goldstones are director rotations, the spectrum is anisotropic, and helicity relative
  to k is not a good label. That is a direction-dependent Lorentz violation. Only the isotropic phase
  or a gauge theory is a candidate.

### 8.4 Register

| Result | Register |
|---|---|
| Helicity content of symmetric tensors (Step 20) | rigorous (algebra) |
| Step-22 dispersion; Schur obstruction (Step 23); no local stable choice leaves only h = ±2 (Step 24) | rigorous (algebra), to be validated by G3 |
| Gauge counts: G-a = 2 (linearized GR); G-b = 3 (h = ±2 + one scalar) | G-a mainstream; G-b algebra, to be validated by G4(a) |
| Traceless-gauge variant gives 2 modes but ω ∝ k² | count: algebra; dispersion: **conjecture**, G4(b) |
| Decoupling ⇔ conserved source; Law 5 conservation becomes load-bearing | rigorous (algebra) for the equivalence; the application to T^(A) is a statement about canon (A9) |
| Crystal's stress-function gauge field carries phonons only | **[memory]**, literature to confirm |
| "Reoriented domains = tensor order → gravity" as a physical identification | interpretive, whatever the gates show |

### 8.5 EQUATIONS.md (propose; no edits)

- `EQUATIONS.md:176` (Law 5): Step 27 would add to the existing note "∇^μT^(A) = 0 is unestablished"
  the consequence "on a tensor-order substrate this decides whether extra GW polarisations radiate".
  Proposal for the Reconciliations section only, after G5.
- `EQUATIONS.md:135` (conserved harmonic tensor): would become the source that route A3 requires.
  No status change.
- `EQUATIONS.md:143` (Resonance Gravity, K unspecified): route G-a reduces it to linearized Einstein;
  nothing new to record until Gap G10 is answered.

### 8.6 Gaps — questions for Chazz

- **G8. What is the order parameter of a "reoriented domain"?** A symmetric tensor (orientation without
  sign, nematic-like), a rotation (Cosserat φ, §3.2 — vector, no h = ±2), or a full frame (triad)?
  Only the first carries h = ±2.
- **G9. Do domain orientations have inertia** (propagating waves, A10) or relax (overdamped, as real
  nematics do)? Overdamped dynamics gives no waves at all.
- **G10. Is a coherent reorientation of the form ∂ᵢξⱼ + ∂ⱼξᵢ physically distinguishable?** This is the
  crux. If the theory says such a reorientation (a smooth relabelling of domains) changes nothing
  observable, it is a gauge redundancy and routes G-a/G-b open. If it is a physical state, Steps 23–24
  apply and three extra polarisations exist.
- **G11. Preferred frame** (same as G2): G-b requires one; G-a does not, but then the substrate is GR.
- **G12. Is the Law 5 source conserved** (A9)? Step 27 makes this the deciding condition; canon
  currently says unestablished.

### 8.7 Setup for the calculator

**G3 (validation + the obstruction).** For the Step-21 Lagrangian, build the 5×5 dynamical matrix at
wave vector k; reproduce the three Step-22 branches with degeneracies 2/2/1. Ground truth: at k = 0 all
five eigenvalues equal a/I. Then scan (I, L₁, L₂, a) over the stable region. **The one falsifiable
question:** *does any stable local choice give h = ±2 gapless (ω → 0 as k → 0) with h = 0 and h = ±1
gapped?* Prediction: no (Step 23). **Refutation:** any such point. Repeat for the 6-component hᵢⱼ with
an added trace mass (only the trace should gap).

**G4 (gauge counts).** (a) Full symmetric Aᵢⱼ, spatial gauge: rank of the gauge orbit at generic k
(expect 3); physical modes with the curl-curl potential (expect h = ±2 and one h = 0, ω = ck for the
TT pair). Ground truths: Maxwell (A_i, 1 gauge → 2 modes, ω = ck); linearized GR in ADM form with lapse
and shift (2 modes, ω = ck). (b) Traceless Aᵢⱼ with the trace-projected gauge: confirm 2 physical
modes; find the lowest-derivative gauge-invariant quadratic potential and its dispersion.
Prediction (conjecture): four derivatives, ω ∝ k². **Refutation:** a two-derivative invariant with
ω = ck.

**G5 (decoupling).** For a test source with ∂ⱼTᵢⱼ ≠ 0 and one with ∂ⱼTᵢⱼ = 0, compute the radiated
amplitude into each helicity. Prediction: non-conserved source radiates into h = 0, ±1 (in G-b with
gauge fixed); conserved source radiates only into h = ±2 (plus the scalar in G-b if no R⁽³⁾
constraint).

**What would be new.** The counting facts (Fierz–Pauli, ADM, Hořava-type extra scalar, rank-2 gauge
theories) are mainstream, so G3–G5 are mainly validations. New for the corpus: an explicit statement
of exactly what the "reoriented domains" picture must supply to give GR-type gravitational waves — a
tensor order parameter with inertia (G8, G9), a gauge redundancy of the form ∂ᵢξⱼ + ∂ⱼξᵢ (G10), a
scalar constraint or Lorentz invariance (G11), and a conserved source (G12, tied to the canon's own
open Law 5 note). Possibly new beyond the corpus: the G4(b) dispersion result, if the conjecture
holds — I don't know whether it is published. Register: the counting is rigorous; the identification
of domains with the tensor field is interpretive.

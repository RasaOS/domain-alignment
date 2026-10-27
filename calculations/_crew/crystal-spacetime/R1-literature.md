# R1 literature: crystal spacetime / elastic-substrate gravity

Literature member, crew crystal-spacetime-elastic-substr-0b38, item #1 (survey, audit stage). 2026-10-26.
Citation tags: **OPENED** means I read the page or PDF and the text quoted here comes from that reading. **OPENED (abstract)** means I read only the abstract page. **SEARCH-ONLY** means the claim comes from a search-result snippet, so I did not read the source and the claim must not be quoted as checked.
Each equation is given twice: in symbols, then read aloud symbol by symbol.

---

## 1. TL;DR

1. **Partly answered in the repo.** `calculations/defect-gravity-and-transmutation/` already covers the defect↔geometry dictionary (disclination → curvature, dislocation → torsion). It found that the dictionary gives gravity's kinematic shape and does not give its dynamics or its strength G. `substrate-vacuum-and-lorentz/` already covers the Planck stiffness and the Fermi-LAT preferred-frame test. `aether-elasticity-density-G/` shows that elasticity/density equals c², not G.
2. **Mainstream position.** The defect geometry is a proved theorem-level dictionary: Kondo 1952, Bilby–Bullough–Smith 1955, Kröner 1960, Katanaev–Volovich 1992. Acoustic and river metrics reproduce black-hole *kinematics* exactly, Kerr included. Analogue Hawking radiation has been measured (Steinhauer 2016 and 2019).
3. **What is missing in the mainstream.** No one has derived the dynamics, meaning the nonlinear Einstein equations with a massless spin-2 graviton, from an elastic medium. Kleinert gets Newton's law only by *matching* the core energy to G. Weinberg–Witten forbids a Lorentz-covariant emergent graviton.
4. **Hard observational walls.** The gravitational-wave speed equals c to about 10⁻¹⁵ (GW170817). Preferred-frame parameters: |α₁| ≲ 10⁻⁴ and |α₂| ≲ 10⁻⁷. Linear energy-dependent photon speed is excluded to 1.2 E_Planck (Fermi-LAT GRB 090510). Any elastic substrate must pass all three.
5. **Most tractable new work.** (a) Kerr's river "twist" read as a Cosserat microrotation field. (b) Mode-speed and polarization constraints, run as a pass/fail filter on an elastic substrate model. Deriving the dynamics and the strength G is the least tractable item, and the repo already found G blocked.

---

## 2. Inside the repo (looked at first)

| Where | What it already establishes | Bearing on R1 |
|---|---|---|
| `calculations/defect-gravity-and-transmutation/README.md` lines 14–15 (frontmatter), 29–44, 69–80 | Validated Gauss–Bonnet ∫K = δ and the Burgers integral ∮du = b. Warp and twist are the Kleinert/Katanaev–Volovich Riemann–Cartan geometry: analog/effective, kinematics only, coupling = elastic moduli (input). 2+1 gravity δ = 8πGm is degenerate. Strength G is blocked (transmutation moves the wall; the phason Goldstone forbids the needed coupling). Salvage: a φ³ log-periodic ratio. **Open there (lines 71–74):** 3+1 Einstein–Cartan and frame-dragging, both "not computed". | **Partly done.** The 3+1 dynamics and the frame-drag/Kerr question are the open seams. |
| `calculations/substrate-vacuum-and-lorentz/README.md` lines 14–17, 33–48, 75–77 | Planck density about 5.2×10⁹⁶ kg/m³ and stiffness about 4.6×10¹¹³ Pa (input, K = ρc²). CC problem about 10¹²³. Fermi-LAT GRB 090510 excludes linear Planck granularity, so the substrate must be Lorentz-invariant. Spin-0/1 ≠ spin-2 (§5). | Preferred-frame test done for photon dispersion only. Not done: GW speed, PPN α₁/α₂, Einstein-aether mode speeds. |
| `calculations/aether-elasticity-density-G/README.md` (index row `calculations/README.md:158`) | elasticity/density has units m²·s⁻², so it gives c², not G. G lies outside the span of {modulus, density}. | Done. Wave speed only. |
| `calculations/maxwell-c-from-mu0-epsilon0/` (index :163), `standing-wave-synthesis/` (:166) | c² = 1/(μ₀ε₀) = K/ρ | The medium wave-speed relation, already ground-truthed. |
| `calculations/gravity-coupling/` (index :189) | 8π is matched to Einstein's κ = 8πG through the Newtonian limit, not derived. | Same status as Kleinert's ε_c (see §3). |
| `calculations/gravitoelectromagnetism/` (:173) | Gravity Probe B frame-dragging 37 mas/yr. Structural parallel, not identity. | Frame-drag ground truth. |
| `calculations/phason-elasticity-and-dynamics/` (:130), `phason-elastic-ratio/` (:140), `substrate-symmetry-and-piezo/` (:139) | Icosahedral symmetry forces isotropic phonon elasticity (2 constants). Phason constants: 2. K₂/K₁ is not predicted. | If the substrate is icosahedral, its long-wave elasticity is isotropic: the input to any Lamé-based model. |
| `calculations/spectral-dimension/` (:148) | For the static substrate, dimension is hard-coded (ω(n) primes). | A 3D-versus-4D crystal choice is an input. |
| `content/EQUATIONS.md:135` | Conserved harmonic tensor T_μν (Noether). Conserved on-shell. | Relevant to Weinberg–Witten (it needs a conserved, Lorentz-covariant T). |
| `content/EQUATIONS.md:143`, `:176` | Resonance Gravity G_μν = K·R^(A)_μν (asserted); Law 5 G_μν = 8π T^(A)_μν (8π matched) | The canon's gravity equations. Neither is elastic. |
| `content/vocabulary.md:23, 26, 51, 55, 74, 236, 237` | Substrate; Defect; Gravity as the spiral's invitation (↔ geodesics); E = m and substrate elasticity; Time dilation as path complexity; Resonance Gravity Equation; Charge as phase twist (↔ winding number) | See §4 for what is missing. |
| `content/framework/spin.md:36, 65`; `particles-duality.md:123–158` | Spin and fermions as a lattice "twist" or "torsional misalignment" | This uses the word "twist" and not the torsion/dislocation dictionary. Ambiguity flagged in §6. |
| `content/reference/sources/SOURCES.md` | No crystal-spacetime or elastic-gravity source is registered (grep: only the founding document title and device/quasicrystal hits). | No canon source for this ask yet. |

**Verdict: partly answered.** The kinematic dictionary, the G-strength wall and the photon-dispersion Lorentz test are done. Not done: 3+1 dynamics, Weinberg–Witten, GW speed and extra polarizations, PPN preferred-frame parameters, and the Kerr twist / frame-dragging case.

---

## 3. Outside the repo

### 3.1 Kondo (1952), Bilby–Bullough–Smith (1955), Kröner (1959–60): dislocations are torsion
- **SEARCH-ONLY.** Snippets via Unzicker, [arXiv:gr-qc/0011064](https://arxiv.org/abs/gr-qc/0011064) (abstract OPENED; body not read), and [Kondo natural-philosophy essay arXiv:0712.0641](https://arxiv.org/pdf/0712.0641) (not opened). Snippet claims: Kondo (1952) identified Cartan torsion with dislocation density through a surface element. Bilby, Bullough & Smith (1955, Proc. R. Soc.) found the same independently and applied non-Riemannian geometry "with vanishing Riemann–Christoffel curvature" (pure dislocations ⇒ teleparallel). Kröner built the full continuum theory. I did not open the primary papers.
- **Proved:** a crystal with only dislocations is a space with torsion and zero curvature (Weitzenböck/teleparallel).
- **Breaks / limits:** static, 3D Euclidean, and no dynamics for the defects themselves.

### 3.2 Katanaev–Volovich (1992) and Katanaev's review (2005): the geometric theory of defects
- Katanaev & Volovich, "Theory of defects in solids and three-dimensional gravity", *Ann. Phys.* 216 (1992) 1. **SEARCH-ONLY** (citation confirmed by search; paper not opened; my DOI guess 404'd).
- Katanaev, "Geometric theory of defects", *Phys. Usp.* 48 (2005) 675, [arXiv:cond-mat/0407469](https://arxiv.org/abs/cond-mat/0407469). **OPENED** (ar5iv HTML, through a fetch summarizer; equation numbers as reported).

Torsion (eq. 125):

T_μν^i = ∂_μ e_ν^i − ∂_ν e_μ^i − ω_μ^{ij} e_νj + ω_ν^{ij} e_μj

Read aloud: "T (torsion) sub mu nu, superscript i, equals partial-mu (∂_μ, the derivative along coordinate μ, mu) of e (the vielbein, the local frame field) sub nu superscript i, minus partial-nu (ν, nu) of e sub mu superscript i, minus ω (omega, the SO(3) rotation connection) sub mu superscript i-j times e sub nu j, plus omega sub nu superscript i-j times e sub mu j."

Curvature (eq. 126):

R_μν^{ij} = ∂_μ ω_ν^{ij} − ∂_ν ω_μ^{ij} + ω_μ^{ik} ω_νk^j − ω_ν^{ik} ω_μk^j

Read aloud: "R (curvature) sub mu nu, superscript i-j, equals partial-mu of omega sub nu i-j, minus partial-nu of omega sub mu i-j, plus omega sub mu i-k times omega sub nu k-j, minus omega sub nu i-k times omega sub mu k-j."

Burgers vector (sec. 3, postulate):

bⁱ = ∬_S dx^μ ∧ dx^ν T_μν^i

Read aloud: "b superscript i (the Burgers vector, the closure failure of a loop around a dislocation) equals the double integral over surface S of dx-mu wedge (∧, the oriented area product) dx-nu times T sub mu nu superscript i (torsion)."

Frank vector (eq. 17):

Ω^{ij} = ∬ dx^μ ∧ dx^ν R_μν^{ij}

Read aloud: "Ω (capital omega, the Frank vector, the rotation angle around a disclination) superscript i-j equals the double integral of dx-mu wedge dx-nu times R sub mu nu superscript i-j (curvature)."

Free energy (eq. 26):

L/e = −κ R̃ + 2γ R^A_{ij} R^{A ij}

Read aloud: "L (the Lagrangian, free-energy density) divided by e (the determinant of the vielbein) equals minus κ (kappa, a constant) times R-tilde (the Hilbert–Einstein scalar curvature built from the vielbein), plus 2 times γ (gamma, a second constant) times R-A sub i-j times R-A superscript i-j (the antisymmetric part of the Ricci tensor, squared)."

- **Proved:** dislocation and disclination densities are exactly torsion and curvature of a Riemann–Cartan geometry. In the elastic gauge, the free-energy equations reproduce nonlinear elasticity for the displacement. In the Lorentz gauge ∂_μ ω_μj^i = 0, the defect-free case gives the principal chiral SO(3) field (eqs. 28–34).
- **Breaks:** static configurations only, 3D Euclidean (+++). κ and γ are free constants (moduli, input). It is *3D gravity with torsion*, not 3+1 GR. The summarizer reported the paper says this; I did not check the wording myself.

### 3.3 Kleinert: the world-crystal model of gravity (and Kleinert–Zaanen, world *nematic* crystal)
- Kleinert & Zaanen, "World nematic crystal model of gravity explaining the absence of torsion", [arXiv:gr-qc/0307033](https://ar5iv.arxiv.org/html/gr-qc/0307033). **OPENED** (ar5iv; abstract and key sentences quoted verbatim by the fetch).
- Abstract: "We attribute the gravitational interaction between sources of curvature to the world being a crystal which has undergone a quantum phase transition to a nematic phase by a condensation of dislocations. The model explains why spacetime has no observable torsion and predicts the existence of curvature sources in the form of world sheets…"

Elastic energy (eq. 1):

E = ∫ d³x [ μ u_ij² + (λ/2) u_ii² ]

Read aloud: "E (energy) equals the integral over d-cubed-x (three-dimensional volume) of μ (mu, the shear Lamé modulus) times u sub i-j squared (the strain tensor squared), plus λ (lambda, the second Lamé modulus) over 2 times u sub i-i squared (the trace of the strain, i.e. the volume change, squared)."

Defect dictionary (verbatim): "The dislocation density α_ij is equal to α_ij = ϵ_ikl S_klj" and "The disclination density θ_ij is the Einstein tensor θ_ij = R_ji − (1/2) g_ji R."

Read aloud: "α (alpha, dislocation density) sub i-j equals ε (epsilon, the Levi-Civita antisymmetric symbol) sub i-k-l times S (the torsion tensor) sub k-l-j." Then: "θ (theta, disclination density) sub i-j equals R (Ricci tensor) sub j-i minus one-half g (the metric) sub j-i times R (the scalar curvature)", meaning the Einstein tensor.

Effective energy after dislocation condensation (eq. 20):

E ≈ ∫ d³x ( ½ ε_c G_ij (1/(−∂²)) G_ij + i h_ij η Ω_ij )

Read aloud: "E approximately equals the integral over three-volume of: one-half ε_c (epsilon sub c, the defect core energy) times G sub i-j (the Einstein tensor) times one over minus ∂² (partial-squared, the Laplacian, so the inverse Laplacian) times G sub i-j, plus i (the imaginary unit) times h sub i-j (the metric perturbation) times η (eta) times Ω sub i-j."

Verbatim: "the energy (20) produces the correct Newton law if the core energy is ε_c = 8πG, where G is Newton's constant."

Read aloud: "ε_c (the core energy) equals 8 π (pi) G (Newton's constant)."

- Verbatim: "Our model will be formulated as before in three euclidean dimensions, for simplicity. The generalization to four dimensions is straightforward."
- **Proved within the model:** dislocation condensation (melting into a nematic) removes torsion and leaves Riemann geometry with curvature–curvature interaction, which explains the absence of observable torsion. Kleinert's other work, [arXiv:1209.2155](https://arxiv.org/pdf/1209.2155) (not opened; SEARCH-ONLY), relates the defect crystal to Plebanski gravity. Search snippet: "Einstein's gravitation has zero torsion as a special gauge… zero connection is another… teleparallelism."
- **Breaks:** G is *matched* through the core energy, not derived. This is the same status as the repo's `gravity-coupling` result (8π matched). The construction is 3D Euclidean, and the 4D Lorentzian generalization is asserted as "straightforward", not shown in this paper. Check flag: the dimensions of "ε_c = 8πG" depend on the paper's units. I quote it verbatim and did not audit it.

### 3.4 MacCullagh (1839): the rotationally elastic aether
- **SEARCH-ONLY.** Snippets: [Wikipedia: James MacCullagh](https://en.wikipedia.org/wiki/James_MacCullagh), [arXiv:hep-ph/0012061](https://arxiv.org/pdf/hep-ph/0012061) (Jackson–Okun, historical roots of gauge invariance), [arXiv:2007.02004](https://arxiv.org/pdf/2007.02004). Primary source: Whittaker, *History of the Theories of Aether and Electricity* (1951), pp. 142 ff and 280, cited in a snippet, not opened.
- Snippet claims: MacCullagh's aether has potential energy depending *only on the local rotation*, the curl of the displacement, not on compression or shear. FitzGerald (1878) showed that identifying displacement with magnetic force and curl-displacement with dielectric displacement reproduces Maxwell's energies for free fields in anisotropic media.

Standard form (my reconstruction; **not quoted from an opened source**; label it so if used):

U = ½ K ∫ |∇×u|² d³x

Read aloud: "U (potential energy) equals one-half K (a rotational stiffness) times the integral over three-volume of the squared norm of ∇×u (nabla cross u, the curl of the displacement u)."

- **Proved:** free Maxwell waves come from a rotationally elastic medium.
- **Breaks:** such a medium is not a conventional elastic solid. The energy is not rotationally invariant in the usual Cauchy sense, which is the historical objection (search-level). Sources and charges are not covered. It also has a preferred rest frame.

### 3.5 Volovik: the superfluid vacuum
- *The Universe in a Helium Droplet* (OUP 2003), [OUP page](https://academic.oup.com/book/11557). **SEARCH-ONLY** (book not opened).
- Search snippets: superfluid ³He-A most closely represents the quantum vacuum. Near topological Weyl points, tetrads, Weyl fermions and gauge fields *emerge together*. Relativistic fermions and gauge bosons near the Weyl point obey the same effective metric.
- Nissinen & Volovik, "Elasticity tetrads, mixed axial-gravitational anomalies, and (3+1)-d quantum Hall effect", [arXiv:1812.03175](https://arxiv.org/abs/1812.03175). **SEARCH-ONLY** (abstract text from the search result). In crystals, "elasticity tetrad fields E_μ^a(r,t) which are gradients of crystalline U(1) phase fields". Dislocations give Callan–Harvey anomaly inflow. This is the closest mainstream object to "spacetime frame = crystal phase gradients".

Elasticity tetrad (form as described, not verified on the page):

E_μ^a = ∂_μ X^a

Read aloud: "E (the elasticity tetrad) sub mu superscript a equals partial-mu of X superscript a (the a-th crystal phase field, which counts lattice planes)."

- **Proved:** emergent effective metric and tetrad; Lorentz invariance emerges at low energy near the Weyl point.
- **Breaks:** the effective gravity is not Einstein dynamics. The emergent "gravitons" are not dynamically Einsteinian (search-level). Volovik's own claims I did not open.

### 3.6 Unruh (1981): the acoustic metric
- W. G. Unruh, "Experimental Black-Hole Evaporation?", *PRL* 46, 1351 (1981). **OPENED** (PDF, pp. 1351–1353 read as images).

Acoustic metric, verbatim from p. 1352:

ds² = (ρ₀/c(ρ₀)) { [c²(ρ₀) − v₀·v₀] dt² + 2 dt v₀·dx − dx·dx }

Read aloud: "ds² (the squared line element) equals ρ₀ (rho-nought, the background density) over c (the sound speed, a function of rho-nought), times: open brace, c-squared minus v₀ dot v₀ (the background flow velocity dotted with itself) all times dt-squared, plus 2 dt times v₀ dot dx, minus dx dot dx, close brace."

Sonic horizon: v₀ʳ = −c + α(r − R) + O((r−R)²). Read aloud: "v₀ superscript r (the radial flow velocity) equals minus c, plus α (alpha, the velocity gradient) times r minus R (the horizon radius), plus terms of order (r minus R) squared."

Temperature, p. 1353:

T = (ℏ / 2πk) ∂vʳ/∂r |_horizon

Read aloud: "T (temperature) equals ℏ (h-bar, the reduced Planck constant) over 2 π (pi) k (Boltzmann's constant), times ∂vʳ/∂r (the radial derivative of the radial flow velocity) evaluated at the horizon."

For comparison, the black hole: T = ℏc³/(8πkGM). Read aloud: "T equals h-bar c-cubed over 8 pi k G (Newton's constant) M (the black-hole mass)."

- Unruh's estimate: T ≈ (3×10⁻⁷ K)[c/(300 m/s)](1 mm/R). Read aloud: "T approximately equals 3 times 10 to the minus 7 kelvin, times c over 300 metres per second, times 1 millimetre over R."
- His own limits, verbatim in substance: the fluid equations break down at about 10⁻⁸ cm (atomic scale), "just as in gravity one expects the concept of a smooth space-time… to breakdown at scales of 10⁻³³ cm". Footnote 6: the time τ "has no physical significance except for the small-amplitude sonic motions".

### 3.7 Barceló–Liberati–Visser, "Analogue Gravity", *Living Rev. Rel.* 8:12 (2005; v4 2024)
- [arXiv:gr-qc/0505065](https://arxiv.org/abs/gr-qc/0505065). **OPENED** (abstract page plus ar5iv body through a fetch summarizer; equation numbers as reported).

Eq. 35:

ds² = (ρ₀/c_s) [ −c_s² dt² + (dxⁱ − v₀ⁱ dt) δ_ij (dxʲ − v₀ʲ dt) ]

Read aloud: "ds² equals ρ₀ over c_s (c sub s, the sound speed), times: minus c_s squared dt-squared, plus (dx-i minus v₀-i dt) times δ_ij (delta, the Kronecker identity) times (dx-j minus v₀-j dt)."

Surface gravity (eq. 65):

g_H = ½ ∂(c_s² − v²)/∂n |_H

Read aloud: "g_H (surface gravity at the horizon) equals one-half the normal derivative (∂/∂n) of c_s squared minus v squared, at the horizon H."

Temperature (eq. 67):

k T_H = ℏ g_H / (2π c_H)

Read aloud: "k T_H (Boltzmann's constant times the Hawking temperature) equals h-bar g_H over 2 pi c_H (the sound speed at the horizon)."

- **Key "what it does not do"** (§2.4, per summarizer): the acoustic metric is tied to matter *algebraically*, through the fluid variables, not by the Einstein–Hilbert differential equations. So it is kinematics without Einstein dynamics. §7.6 per summarizer: the Weinberg–Witten obstruction to emergent gravitons. §3.2.10 and §5.1.2: modified (trans-Planckian) dispersion. I did not read §7.6 directly, so treat the summarizer's wording as unverified.

### 3.8 Hamilton–Lisle, "The river model of black holes", *Am. J. Phys.* 76, 519 (2008) (Kerr via Doran)
- [arXiv:gr-qc/0411060](https://arxiv.org/abs/gr-qc/0411060). **OPENED** (abstract verbatim; ar5iv body via summarizer).

Eq. 1, Gullstrand–Painlevé:

ds² = −dt_ff² + (dr + β dt_ff)² + r²(dθ² + sin²θ dφ²)

Read aloud: "ds² equals minus dt-ff squared (the free-fall time) plus (dr plus β, beta, the river velocity, times dt-ff) squared, plus r² times (dθ² (theta) plus sine-squared theta dφ² (phi))."

Eq. 2:

β = (2GM/r)^{1/2}

Read aloud: "β (beta) equals the square root of 2 G M over r", the Newtonian escape velocity in units of c.

Kerr, Doran form (eq. 23):

ds² = −dt_ff² + [ρ dr/R + (βR/ρ)(dt_ff − a sin²θ dφ_ff)]² + ρ² dθ² + R² sin²θ dφ_ff²

Read aloud: "ds² equals minus dt-ff squared, plus [ρ (rho) dr over R, plus β R over ρ times (dt-ff minus a (spin per unit mass) sine-squared theta dφ-ff)] squared, plus ρ² dθ², plus R² sine-squared theta dφ-ff squared."

River field (eq. 72):

ω_km = α_k β_m − α_m β_k + ε_0kmi ζⁱ

Read aloud: "ω (omega, the river's Lorentz-generator field) sub k-m equals α (alpha) sub k β (beta) sub m minus α sub m β sub k, plus ε (epsilon, the Levi-Civita symbol) sub 0-k-m-i times ζ (zeta, the twist) superscript i."

- Abstract, verbatim: "the river does not spiral inward… but rather falls inward with no azimuthal swirl at all. Instead, the river has at each point not only a velocity but also a rotation, or twist." "The river is thus a Lorentz river, characterized by all six generators of the Lorentz group."
- **Caveat, verbatim §III.9:** "the flat background has no physically observable meaning. It is simply a fictitious construct that somehow emerges from the mathematics."
- Doran 2000 (Kerr in PG-like coordinates): **SEARCH-ONLY**. I know it only through Hamilton–Lisle eq. 23.
- **Bearing:** a medium carrying velocity plus *microrotation* has exactly the Cosserat (micropolar) degrees of freedom. Kerr's "twist" is the natural slot. The literature I read does not connect the two. This is the gap flagged in §6.

### 3.9 Steinhauer: analogue Hawking radiation in a BEC
- Steinhauer, *Nat. Phys.* 12, 959 (2016), [arXiv:1510.00621](https://arxiv.org/abs/1510.00621). **OPENED (abstract):** "approximately thermal distribution"; "high energy pairs are entangled, while the low energy pairs are not."
- Muñoz de Nova, Golubkov, Kolobov, Steinhauer, *Nature* 569, 688 (2019), [arXiv:1809.00913](https://arxiv.org/abs/1809.00913). **OPENED (abstract):** the correlation spectrum is thermal at the Hawking temperature implied by the analogue surface gravity, in the linear-dispersion regime.
- **Breaks:** there is a published critique ("Questioning the recent observation of quantum Hawking radiation", Leonhardt 2018). **SEARCH-ONLY**: title seen in results, not opened. The analog tests the *kinematics* (horizon ⇒ thermal emission), not gravitational dynamics.

### 3.10 Weinberg–Witten (1980): the no-go
- Weinberg & Witten, *Phys. Lett. B* 96, 59 (1980). **SEARCH-ONLY** for the paper. [Wikipedia statement](https://en.wikipedia.org/wiki/Weinberg%E2%80%93Witten_theorem) **OPENED**.
- Verbatim (Wikipedia): "A 3+1D QFT with a non-zero conserved stress–energy tensor which is Poincaré covariant does not admit massless particles with helicity |h| > 1." The companion statement: a conserved Poincaré-covariant 4-current forbids charged massless |h| > ½.
- Loopholes (Wikipedia): GR itself (diffeomorphisms; covariant conservation ∇_μT^μν = 0, not ∂_μT^μν = 0); non-Lorentz-covariant theories, "Acoustic metric theories and analog gravity models evade the constraint since they lack Lorentz covariance, though this typically creates other problems"; Yang–Mills; strings.

Covariant conservation:

∇_μ T^{μν} = 0

Read aloud: "∇ sub mu (nabla, the covariant derivative) of T (stress-energy tensor) superscript mu nu equals zero."

- **Bearing:** an emergent massless spin-2 graviton from an elastic substrate needs either (i) a non-Lorentz-covariant underlying T, which means a preferred frame and the bounds in 3.11 apply, or (ii) emergent diffeomorphism invariance, or (iii) holography or extra dimensions. Repo cross-check: `EQUATIONS.md:135`, a conserved Noether T_μν, is exactly the object the theorem is about.

### 3.11 Lorentz-violation and preferred-frame bounds
- **Fermi-LAT, Abdo et al., *Nature* 462, 331 (2009), GRB 090510.** [PDF](https://www.openu.ac.il/personal_sites/yoni-granot/papers/GRB090510_Nature.pdf) **OPENED** (pp. 331–333 read as images).

Dispersion:

|v_ph/c − 1| ≈ (E_ph / M_QG,n c²)ⁿ

Read aloud: "the absolute value of v_ph (photon speed) over c minus 1 approximately equals (E_ph, photon energy, over M_QG,n, the quantum-gravity mass for order n, times c²) to the power n."

Linear case:

Δt = ±(ΔE / M_QG,1 c²) D/c

Read aloud: "Δt (delta-t, the arrival-time difference) equals plus-or-minus ΔE (delta-E, the energy difference) over M_QG,1 c², times D (distance) over c."

- Table 1: |Δt/ΔE| < 30 ms GeV⁻¹ ⇒ ξ₁ = M_QG,1/M_Planck > 1.22 (limit a, either sign). |Δt| < 859 ms ⇒ ξ₁ > 1.19 (limit b, subluminal). Less secure: ξ₁ > 3.42, 5.12, 10.0, 102. Read aloud for the definition: "ξ₁ (xi sub one) equals M_QG,1 over M_Planck." Photon: 31 GeV at 0.829 s; z = 0.903. Verbatim: "Our results disfavour quantum-gravity theories in which the quantum nature of space–time on a very small scale linearly alters the speed of light." n = 2 (quadratic) is *not* significantly constrained, per the paper.
- **Mattingly, "Modern tests of Lorentz invariance", *Living Rev. Rel.* 8:5 (2005).** [arXiv:gr-qc/0502097](https://ar5iv.arxiv.org/html/gr-qc/0502097) **OPENED** (through summarizer, §3.1 and §4.3).

Eq. 14:

E² = m² + p² + E_Pl f_i^(1) pⁱ + f_ij^(2) pⁱpʲ + (f_ijk^(3)/E_Pl) pⁱpʲpᵏ + …

Read aloud: "E² (energy squared) equals m² (mass squared) plus p² (momentum squared), plus E_Pl (the Planck energy) times f-one sub i times p-i, plus f-two sub i-j p-i p-j, plus f-three sub i-j-k over E_Pl times p-i p-j p-k, plus higher terms."

  §4.3 naturalness: radiative corrections feed Planck-suppressed LV into low-dimension operators that low-energy experiments rule out. A protecting symmetry or fine-tuning is required.
- **Einstein-aether bounds after GW170817: Oost, Mukohyama, Wang, *PRD* 97, 124023 (2018).** [arXiv:1802.04303](https://arxiv.org/abs/1802.04303) **OPENED** (ar5iv through summarizer).

Action:

S = (1/16πG_æ) ∫ √(−g) d⁴x [R + L_æ],
L_æ = −M^{αβ}_{μν} (D_α u^μ)(D_β u^ν) + λ(g_αβ u^α u^β + 1)

Read aloud: "S (the action) equals 1 over 16 pi G-aether, times the integral of the square root of minus g (the metric determinant) d⁴x, of R (scalar curvature) plus L-aether. L-aether equals minus M (the coupling tensor, built from c₁…c₄) times D_α u^μ (the covariant derivative of the unit timelike aether vector u) times D_β u^ν, plus λ (lambda, a Lagrange multiplier) times (u·u plus 1), which forces u to be unit timelike."

Mode speeds:

c_T² = 1/(1 − c₁₃)
c_V² = [2c₁ − c₁₃(2c₁ − c₁₃)] / [2c₁₄(1 − c₁₃)]
c_S² = c₁₂₃(2 − c₁₄) / [c₁₄(1 − c₁₃)(2 + c₁₃ + 3c₂)]

Read aloud: "c_T squared (tensor, spin-2 speed squared) equals 1 over 1 minus c₁₃ (c-one-three, meaning c₁ plus c₃)." The vector speed c_V² and scalar speed c_S² are the stated ratios of the couplings, where c₁₄ means c₁ + c₄ and c₁₂₃ means c₁ + c₂ + c₃.

  Bounds: −3×10⁻¹⁵ < c_T − 1 < 7×10⁻¹⁶ ⇒ |c₁₃| ≲ 10⁻¹⁵. Cherenkov: c_{S,V,T}² ≳ 1. PPN: |α₁| ≤ 10⁻⁴, |α₂| ≤ 10⁻⁷ (strong-field: |α̂₁| ≤ 10⁻⁵, |α̂₂| ≤ 10⁻⁹). Read aloud: "α₁, α₂ (alpha-one, alpha-two) are the post-Newtonian preferred-frame parameters; hatted versions are their strong-field pulsar counterparts." Allowed: 0 < c₁₄ ≤ 2.5×10⁻⁵, etc.
  **This is the most directly usable ground truth for an "aether/elastic substrate with a rest frame".** A generic elastic solid has distinct transverse and longitudinal speeds plus extra polarizations. Einstein-aether is the mainstream minimal "medium with a frame" coupled to GR, and its extra modes are squeezed to these windows.

### 3.12 2020–2026 work on emergent / elastic gravity
- Maitra & Tromp, "Cosserat elasticity as the weak-field limit of Einstein–Cartan relativity", *PRD* 109, 104052 (2024), [arXiv:2405.12188](https://arxiv.org/abs/2405.12188). **OPENED (abstract):** at 1PN, Einstein–Cartan reduces to Cosserat (micropolar) elasticity with decoupled spin fields. At 1.5PN it gives gravitational torque and a "dynamic mass moment density". This is the reverse direction (GR ⇒ elasticity), and it is a clean check target.
- Izabel, "Weyl Cosserat Elasticity and Gravitational Memory", *Eur. Phys. J. Plus* 141, 488 (2026), [arXiv:2605.02975](https://arxiv.org/abs/2605.02975). **OPENED (abstract):** the Weyl tensor's electric and magnetic parts correspond to micropolar medium kinematics. Gravitational memory corresponds to the topological charge of an effective dislocation field: displacement memory ↔ edge (Burgers), spin memory ↔ screw. The paper explicitly says "an effective coarse-grained description rather than a modification of classical GR". It is a recent single-author paper, and I did not assess its reception.
- Verlinde, "Emergent gravity and the dark universe", *SciPost Phys.* 2, 016 (2017), [arXiv:1611.02269](https://arxiv.org/abs/1611.02269). **OPENED (abstract):** an extra "dark" force as the "'elastic' response due to the entropy displacement" in de Sitter space. It is pre-2020 but sits in the elastic-gravity line. Its observational status was not researched.
- Nissinen–Volovik 2019 (3.5) and Kleinert 1209.2155 (3.3): see above, SEARCH-ONLY.
- **Not covered (gap in this survey):** a systematic 2020–2026 scan, for example fracton–elasticity duality (Pretko–Radzihovsky 2018, which ties dislocations to fractons and has a "fracton gravity" line), and Zaanen/Beekman dual gauge theory of quantum liquid crystals (Phys. Rep. 2017). I know these exist from background knowledge only. I did not open them, so they are **unverified leads**, not citations.

### 3.13 Ranked open problems, by tractability (most to least)

| Rank | Open problem | Why tractable / not | Ground truth to check against |
|---|---|---|---|
| 1 | Reproduce the defect ↔ Riemann–Cartan dictionary numerically in 3+1 (Burgers = ∬T, Frank = ∬R) | Kinematic, exact identities; the repo already did it in 2D (Gauss–Bonnet, Burgers loop) | Katanaev eqs. 17, 125–126 |
| 2 | Run an elastic-substrate model through the mode-speed / polarization / preferred-frame filter | Algebra on dispersion relations; the bounds are numbers | c_T − 1 window, c² ≳ 1, α₁/α₂ bounds, ξ₁ > 1.22 |
| 3 | Kerr "twist" as Cosserat microrotation: does a micropolar flow (velocity + rotation) reproduce Doran/Hamilton–Lisle ω_km? | Exact metric known (eqs. 23, 72); a concrete identification test; **no paper found doing it** | Hamilton–Lisle eq. 72; GP-B frame-dragging (repo `gravitoelectromagnetism`) |
| 4 | Weak-field: recover Cosserat ⇄ Einstein–Cartan at 1PN (Maitra–Tromp) from the substrate side | Known answer exists in one direction | arXiv:2405.12188 |
| 5 | Why no torsion: dislocation-condensation (nematic) mechanism | Model exists (Kleinert–Zaanen) but in 3D Euclidean | gr-qc/0307033 |
| 6 | Nonlinear Einstein dynamics (G_μν = 8πG T_μν) from an elastic action in 3+1 Lorentzian signature | Not achieved in the literature I read; Kleinert has a linear curvature–curvature form only | Newton law, perihelion, Shapiro, GW quadrupole |
| 7 | Massless spin-2 graviton consistent with Weinberg–Witten | Requires preferred frame (then rank 2 bites) or emergent diffeomorphisms | WW statement; GW170817 |
| 8 | The value of G (strength) | The repo found it blocked (`defect-gravity-and-transmutation`); Kleinert matches ε_c | n/a: input |

---

## 4. Standard counterparts

The ask's terms against `content/vocabulary.md`:

| Ask's term | Mainstream counterpart | In vocabulary.md? |
|---|---|---|
| Substrate (crystal spacetime) | World crystal (Kleinert); elastic medium; superfluid vacuum (Volovik); aether (Einstein-aether) | Row :23 exists ("Substrate (the lattice)"); its counterpart cell is truncated in my grep. Does not name world crystal, aether, or superfluid vacuum. |
| Defect | Topological defect: dislocation (translational, Burgers b) / disclination (rotational, Frank Ω) | Row :26 exists. No split into dislocation vs disclination. |
| Twist (spin.md, particles-duality.md) | Ambiguous: torsion (dislocation density) **or** disclination/Frank rotation **or** winding number | :237 maps "charge as phase twist" to winding number only |
| Warp / bending of substrate | Curvature = disclination density (Einstein tensor in 3D, Kleinert) | :51 maps gravity to geodesics; no curvature ↔ disclination row |
| Elasticity / stiffness | Lamé moduli μ, λ; K = ρc² | :55 mentions "substrate's elasticity", counterpart not elastic moduli |
| Frame-dragging / swirl | Gravitomagnetism; Kerr river twist; Cosserat microrotation | Not present |
| Medium flow | Acoustic metric; Gullstrand–Painlevé river | Not present |
| Preferred frame of the substrate | Einstein-aether u^μ; LIV / SME | :108 says the internal fiber protects Lorentz invariance; no preferred-frame row |

**Proposed entries (not added):**
1. *Dislocation ↔ torsion*: substrate translational defect; standard counterpart "dislocation (Burgers vector) = torsion surface density (Kondo/Kröner/Katanaev)".
2. *Disclination ↔ curvature*: substrate rotational defect; counterpart "disclination (Frank vector) = curvature surface density".
3. *Substrate flow*: counterpart "acoustic metric (Unruh) / Gullstrand–Painlevé river (Hamilton–Lisle)".
4. *Substrate rest frame*: counterpart "Einstein-aether u^μ / preferred frame; bounded by α₁, α₂, c_T".
5. *Substrate microrotation*: counterpart "Cosserat/micropolar rotation; Kerr river twist ζ".
6. *Substrate melting (no torsion)*: counterpart "dislocation condensation → nematic (Kleinert–Zaanen)".

---

## 5. Known answers to check a method against

- Unruh: T = (ℏ/2πk) ∂vʳ/∂r|_H, and the numeric T ≈ 3×10⁻⁷ K for c = 300 m/s, R = 1 mm (PRL 46 p. 1353).
- BLV: k T_H = ℏ g_H/(2π c_H), with g_H = ½ ∂_n(c_s² − v²)|_H.
- Hawking black hole: T = ℏc³/(8πkGM) (Unruh p. 1353).
- GP river: β = √(2GM/r); β = 1 at r = 2GM/c² (the horizon). Read aloud: "beta equals one at r equals 2 G M over c squared."
- Kerr river: ω_km = α_kβ_m − α_mβ_k + ε_0kmi ζⁱ, with zero azimuthal swirl of the velocity (Hamilton–Lisle abstract).
- Defects: b = ∬T; Ω = ∬R; the 2D repo check Gauss–Bonnet ∫K = δ (`defect-gravity-and-transmutation`).
- 2+1 gravity: δ = 8πGm (repo). Read aloud: "δ (delta, the deficit angle) equals 8 pi G m (mass)."
- Kleinert: ε_c = 8πG gives Newton's law (matched).
- Medium wave speed: c² = K/ρ = 1/(μ₀ε₀) (repo `maxwell-c-from-mu0-epsilon0`). Read aloud: "c squared equals K (bulk/stiffness modulus) over ρ (rho, density), equals 1 over μ₀ (mu-nought, vacuum permeability) times ε₀ (epsilon-nought, vacuum permittivity)."
- Bounds: −3×10⁻¹⁵ < c_T − 1 < 7×10⁻¹⁶; |α₁| ≤ 10⁻⁴; |α₂| ≤ 10⁻⁷; ξ₁ > 1.22 (n = 1, either sign); GP-B frame-dragging 37 mas/yr (repo).
- Maitra–Tromp: 1PN EC ⇒ Cosserat elasticity (decoupled spin fields).

---

## 6. Open points only Chazz can settle

1. **Solid or superfluid?** A *crystal* has shear rigidity (two Lamé moduli, transverse plus longitudinal phonons). A *superfluid vacuum* (Volovik) has no shear. Which does canon mean by "substrate"? This decides whether transverse elastic waves exist, and the extra polarizations then have to meet the c_T, Cherenkov and α₁/α₂ bounds.
2. **Preferred frame: yes or no?** A medium at rest defines a frame. `vocabulary.md:108` says Lorentz invariance is protected by the internal fiber. The repo's `substrate-vacuum-and-lorentz` §3 says the substrate must be Lorentz-invariant. Does canon accept an observable rest frame (Einstein-aether class, tightly bounded) or require emergent exact Lorentz invariance (then Weinberg–Witten needs another loophole)?
3. **Which crystal: a 3D spatial crystal evolving in time (aether), or a 4D spacetime crystal (Kleinert world crystal)?** Under the projector-context rule, the context and its symmetry group must be named before any allowed set is derived.
4. **"Twist" meaning.** In `spin.md` and `particles-duality.md`, is a fermion's "twist" a dislocation (torsion, Burgers), a disclination (curvature, Frank), or a phase winding? The three map to different geometry, and only the first is torsion.
5. **Target register.** Is the goal an *analog/effective* geometry, the mainstream-safe tier the repo already reached, or a *fundamental* claim that gravity *is* substrate elasticity? The second must face open problems 6–7 in §3.13.
6. **Torsion's absence.** Does canon want torsion to exist (Einstein–Cartan, spin-sourced), or to be melted away (Kleinert–Zaanen nematic)?

---

Sources opened: Unruh 1981 (full); Fermi-LAT Nature 2009 (full, 3 pp.); Hamilton–Lisle (abstract + body via summarizer); BLV Living Review (abstract + body via summarizer); Katanaev 2005 (body via summarizer); Kleinert–Zaanen gr-qc/0307033 (abstract + key sentences verbatim); Mattingly (body via summarizer); Oost–Mukohyama–Wang (body via summarizer); Weinberg–Witten Wikipedia; abstracts of 1510.00621, 1809.00913, 2405.12188, 2605.02975, 1611.02269, gr-qc/0011064.
Search-only: Katanaev–Volovich 1992; Kondo; Bilby–Bullough–Smith; Kröner; MacCullagh/Whittaker/FitzGerald; Volovik book; Nissinen–Volovik; Kleinert 1209.2155; Weinberg–Witten original; Doran 2000; Leonhardt critique.
Unverified leads (background knowledge, not opened): Pretko–Radzihovsky fracton–elasticity; Beekman–Zaanen et al. dual gauge theory.

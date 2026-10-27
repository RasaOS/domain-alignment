---
topic: crystal-substrate-modes
title: "Can an isotropic elastic or Cosserat substrate carry a helicity-±2 (plus/cross) wave, and what does the Kerr river's flow field look like?"
question: "For any stable isotropic Cauchy or Cosserat (micropolar) medium, does any eigenmode carry helicity ±2, i.e. a transverse-traceless plus/cross strain — and, for the Doran/Hamilton–Lisle Kerr river, what are the infall congruence's vorticity and far-field swirl compared with the Lense–Thirring rate?"
date: 2026-10-26
logged: 2026-10-26
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator, item #6, R1)
authors: [CKR (direction), Claude (calculator)]
status: ongoing (Q-A and Q-B complete; only H–L eq 77–79, frame dragging from gradients of ω, is unrun: equation text not sourced)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [crystal_substrate_modes.py, kerr_river_twist.py]
runs: [run-2026-10-26.txt (Q-A + definition-free Q-B), run-2026-10-27.txt (Q-B twist, item #12)]
requires: [python3, sympy, numpy, scipy]
ground-truth: [Landau–Lifshitz §22 isotropic dispersion c_L² = (λ+2μ)/ρ, c_T² = μ/ρ; Eringen isotropic micropolar dispersion (Step 7 of files/R1-derivation.md, reproduced as a determinant identity); Lamé energy positivity μ > 0, K > 0; Kerr (Doran form) Ricci-flatness and its a = 0 Painlevé–Gullstrand limit; Hamilton–Lisle eq 31–36 vierbein, eq 71–73 river field and eq 76 gradient velocity (reproduced, T0–T2)]
verdict: "Route A1 (substrate waves ARE gravitational waves) is ALGEBRA-CONFIRMED CLOSED: no Cauchy or Cosserat eigenmode has helicity ±2 and the plus/cross strain amplitude is identically 0 for every polarisation and every moduli value (symbolic), confirmed on 200 random moduli × 6 modes (numeric 0.0); stable solids have c_L/c_T > 2/√3. Kerr river (definition-free part): the Doran infall congruence is unit, geodesic and has zero 4-vorticity, its velocity is purely radial (dφ/dt = 0), yet ½∇×v taken in the t = const slice equals the Lense–Thirring dipole exactly at first order in a (post-hoc, exploratory; fix-forward #17: v_i = −g_ti, so this is the textbook GEM dipole of the shift, a validation, not a river/substrate finding). Twist (run-2026-10-27): H–L eq 71–73 reproduced exactly (tetrad connection = −∂ω/∂x at 1e-15, ε_0123 = +1, coordinate derivative); the velocity is a flat-background gradient (curl 0), so I1 and I2 coincide and ζ ≠ ½∇×v; ζ ~ (2/3)a√(2M) r^(−3/2) (not r^(−3) like Lense–Thirring); the steady micropolar spin balance with no body couple has only the all-zero solution, so the theorist's 'κ_v = 0 only' conjecture is refuted in the stronger direction — no coefficients at all work with l = 0."
canon: [none touched; feeds files/R1-derivation.md §3.1–3.4/§7 (crew); content/framework/spirals-vortices.md interpretive elastic prose is the nearest canon and was not read as input]
register: rigorous (G0–G2, QB0–QB1, T0–T4: symbolic + numerical validation) / exploratory (QB2, QB3, T5)
---

# Can an elastic or Cosserat substrate carry a plus/cross wave?

## Question

PRE-REGISTERED 2026-10-26, before any run (commit 9f9df08). Spec: `files/R1-derivation.md`
§3.1–3.4 and §7 (crew file, theorist item #4). Route A1 = "substrate
waves ARE gravitational waves".

**Q-A gates.**
- **G0 (validation).** Build the 3×3 Cauchy dynamical matrix
  A(k) = (λ+2μ) k̂k̂ k² + μ (k² − k̂k̂ k²) and the 6×6 Cosserat matrix (u, φ)
  from Eringen's isotropic equations (plane wave, ∇ → ik), with mass matrix
  diag(ρ·1, ρj·1). Reproduce, symbolically and for random k numerically:
  c_L² = (λ+2μ)/ρ, c_T² = μ/ρ (Landau–Lifshitz §22); Cosserat
  c₁² = (λ+2μ+κ)/ρ, the longitudinal-microrotation branch
  ρjω² = (α+β+γ)k² + 2κ (gap ω₀² = 2κ/(ρj)), the transverse determinant
  [ρω² − (μ+κ)k²][ρjω² − γk² − 2κ] = κ²k², and its k → 0 acoustic limit
  c_T,ac² = (μ+κ/2)/ρ. Record whether the sign of κ in the coupling
  matters. Refuted if any branch differs beyond floating point.
- **G1 (the falsifiable question).** For every eigenmode, compute (a) the
  helicity content — eigenvalues of the rotation generator about k̂ on
  each eigenspace — and (b) the strain's projection on the six
  Eardley–Lee–Lightman classes in a frame with k̂ = ẑ: plus
  (ε_xx − ε_yy)/2, cross ε_xy, breathing (ε_xx + ε_yy)/2, longitudinal
  ε_zz, vectors ε_xz, ε_yz. Symbolically for arbitrary polarisation, and
  numerically over random stable moduli and random k. Prediction
  (theorist, algebra): helicities {0, ±1} only, plus = cross = 0
  identically. **Refutation: any nonzero plus or cross amplitude, or any
  helicity ±2.**
- **G2 (speed ratio).** Over random statically stable Cauchy moduli
  (μ > 0, K = λ + 2μ/3 > 0, positivity checked on the Lamé energy
  W = (λ/2)(tr ε)² + μ ε:ε): c_L/c_T > 2/√3 always, → 2/√3 only as
  K/μ → 0⁺. Also reported, not pre-judged: the ratio when only dynamical
  stability (ω² > 0) is required.

**Q-B (definition-free part; ζ itself is waiting on the lead, see below).**
- **QB0 (validation).** The Doran Kerr metric (H–L eq. 23 form, G = c = 1),
  ds² = −dt² + [ρ dr/R + (βR/ρ)(dt − a sin²θ dφ)]² + ρ²dθ² + R² sin²θ dφ²,
  ρ² = r² + a²cos²θ, R² = r² + a², β = √(2Mr)/R (Doran 2000 coefficient
  √(2Mr)/ρ — recalled, so the gate decides it): Ricci tensor = 0
  numerically at random points (< 1e-9) and a = 0 reduces to PG.
- **QB1.** The infall congruence u_μ = −∂_μ t: unit (g^{μν}u_μu_ν = −1),
  geodesic, and vorticity ω_μν = 0. Prediction: all exact (u is a unit
  gradient).
- **QB2 (exploratory, no prediction).** Far-field series of the coordinate
  swirl dφ/dt = u^φ/u^t of that congruence, compared with the
  Lense–Thirring frame-dragging rate 2J/r³ (J = Ma).
- **Not run until the lead supplies the Hamilton–Lisle definition of the
  twist ζ (H–L eq. 70–72):** ζ vs ½∇×v, I1 vs I2, the micropolar spin
  balance and κ_v. No guessed definition will be used.

**Refutation for Q-B pieces:** QB0 residual > 1e-9, or QB1 not exactly 0.

### Q-B addendum (item #12) — PRE-REGISTERED 2026-10-27, before the run

Definitions now sourced (`files/R1-literature-G7-A3.md`, literature-3
reading Hamilton–Lisle gr-qc/0411060 pp1-13): Doran-Cartesian coordinates
x = R sinθ cosφ, y = R sinθ sinφ, z = r cosθ on a flat background η;
α_μ = (1, ay/R², −ax/R², 0) (eq 32); β^μ = (βR/ρ)(0, −xr/(Rρ), −yr/(Rρ),
−zR/(rρ)) (eq 31); vierbein e_m^μ = δ_m^μ + α_m β^μ (eq 36); river field
Γ_kmn = −∂ω_km/∂x^n (eq 71), ω_km = α_kβ_m − α_mβ_k + ε_0kmi ζⁱ (eq 72),
ζⁱ = (0, 0, 0, ζ), ζ = a ∫_r^∞ β dr/R² (eq 73); β_i = −∂ψ/∂xⁱ,
ψ = −∫_r^∞ β dr (eq 76). Script `kerr_river_twist.py`, capture
`run-2026-10-27.txt`.

- **T0 (validation).** The eq-36 vierbein metric
  g^{μν} = η^{mn} e_m^μ e_n^ν, mapped to (t, r, θ, φ), equals the QB0-validated
  Doran metric (numeric, < 1e-9).
- **T1.** β_i = −∂ψ/∂xⁱ and the flat curl of β is 0 (symbolic).
- **T2 (reproduction of eq 71–73).** The tetrad connection of the eq-36
  vierbein, Γ_kmn = g(e_k, ∇_{e_n} e_m), equals −∂ω_km/∂xⁿ with ζ from eq 73,
  at random points (< 1e-9). Conventions scanned and reported: overall sign
  (Γ_kmn vs Γ_mkn), ε_0123 = ±1, ∂/∂xⁿ along the coordinate vs along e_n.
  **Refuted as transcribed** if no convention matches.
- **T3.** Far field ζ = (2/3) a √(2M) r^{−3/2} + higher order (symbolic series).
- **T4 (I1 vs I2).** In the flat background ½∇×v = 0 (T1), so I1 and I2
  coincide (w = ζ ẑ) and ζ ≠ ½∇×v wherever a ≠ 0.
- **T5 (exploratory; the κ_v conjecture).** Steady micropolar-fluid spin
  balance with l = 0, flat-background derivatives:
  ρj (v·∇)w = γ_v ∇²w + (α_v+β_v) ∇(∇·w) + κ_v(∇×v − 2w), with w = ζ ẑ.
  Null space of the linear system in (ρj, γ_v, α_v+β_v, κ_v) over many
  points. Theorist's conjecture: only κ_v = 0. **Refutation:** a null vector
  with κ_v > 0 (and the others ≥ 0).
- **Not run:** H–L eq 77–79 (frame dragging from gradients of ω): the
  equation text is not in the sourced notes; asked of the lead.

## Method

`crystal_substrate_modes.py` (sympy 1.12, numpy, scipy; rng seed 20261026).

**Q-A.** Plane waves u, φ ∝ exp(i(k·x − ωt)), so ∇ → ik. Cauchy: 3×3
dynamical matrix A(k) = (λ+2μ)kkᵀ + μ(k²𝟙 − kkᵀ). Cosserat: 6×6 Hermitian
A(k) on (u, φ) from Eringen's equations (Step 6 of the spec), off-diagonal
blocks −iκ[k×], mass matrix diag(ρ𝟙, ρj𝟙); the κ-coupling sign s = ±1 is
run both ways. Generalised eigenproblem det(A − ω²M) = 0 checked
symbolically (k along z) against the Step-7 closed forms, then numerically
(scipy `eigh`) for 200 random moduli and random k. Helicity: the rotation
generator about k̂, (J_k)_bc = −i k̂_a ε_abc (epsilon, the Levi-Civita
symbol), acting on u and φ, diagonalised inside each degenerate eigenspace.
Polarisation classes: in a frame with k̂ = ẑ, plus = (ε_xx − ε_yy)/2,
cross = ε_xy (symmetric part), breathing, longitudinal ε_zz, vectors
ε_xz, ε_yz — for the symmetric strain, the asymmetric Cosserat strain
∂ⱼuᵢ − ε_ijk φ_k and the wryness ∂ⱼφᵢ.

**Q-B.** Doran Kerr metric (G = c = 1) built from the H–L eq. 23 form with
β = √(2Mr)/R; Christoffels and Ricci symbolic (unsimplified), evaluated
numerically at 12 random (M, a, r, θ). The infall congruence u_μ = −∂_μ t.

**Post-hoc addition (QB3).** After the first dry run showed dφ/dt = 0, a
fourth Q-B piece was added before the captured run, not pre-registered:
the river velocity vⁱ = uⁱ/uᵗ, its curl in the t = const slice metric hᵢⱼ,
(∇×v)ⁱ = εⁱʲᵏ∂ⱼv_k/√h, to first order in a, against the Lense–Thirring
dipole. It is exploratory. The same dry run also failed G0c/G0d only
because sympy did not know κ > 0 (limits returned Piecewise); the script
now takes the limits with positive dummy symbols.

## Ground truth & validation

| Gate | Ground truth | Result (`run-2026-10-26.txt`) |
|---|---|---|
| G0a | Cauchy det = −ρ³(ω² − c_L²k²)(ω² − c_T²k²)² | exact |
| G0b | Cosserat det = [L][L_φ][T]², both κ signs | exact (expand residual 0, s = ±1); dispersion depends only on κ² |
| G0c | k → 0 acoustic transverse: ω²/k² → (μ + κ/2)/ρ | exact |
| G0d | optical gap ω₀² = 2κ/(ρj) | exact |
| G0e | numeric eigenvalues vs closed forms, 200 samples | max rel err 2.29e-13 |
| G2a | Lamé energy W = (λ/2)(tr ε)² + μ ε:ε positive definite iff μ > 0, K > 0 | all 20 000 samples |
| QB0a | Kerr is Ricci-flat | max |Ricci| 1.42e-14 at 12 points |
| QB0b | a = 0 gives PG: −dt² + (dr + √(2M/r) dt)² + r²dΩ² | exact |

Read aloud:
- G0a: "c sub L squared (the longitudinal speed squared) equals (λ (lambda,
  first Lamé modulus) plus two μ (mu, shear modulus)) over ρ (rho, density);
  c sub T squared (transverse speed squared) equals μ over ρ."
- G0b, the transverse factor: "(ρ ω (omega, angular frequency) squared
  minus (μ plus κ (kappa, the micropolar coupling)) k squared) times (ρ j
  (the microinertia) ω squared minus γ (gamma, a couple-stress modulus) k
  squared minus two κ) equals κ squared k squared."
- G0c: "c sub T-acoustic squared equals (μ plus κ over two) over ρ."
- G0d: "ω-nought squared equals two κ over ρ j."
- QB0b: "d s squared equals minus d t squared plus (d r plus the square
  root of two M over r, times d t) squared plus r squared d Omega squared."

## Key results

**Q-A (route A1).**

| Test | Result |
|---|---|
| G1a symbolic, arbitrary polarisation e (Cauchy strain), (e, q) (Cosserat strain), q (wryness), k ∥ ẑ | plus = 0, cross = 0, breathing = 0 identically; nonzero only ε_zz, ε_xz, ε_yz (+ the antisymmetric xy part −q₃ of the Cosserat strain, which is axial, not a tensor polarisation) |
| G1b rotation symmetry | max ‖[M⁻¹A, J_k]‖/‖A‖ = 1.40e-14 |
| G1c helicities over 200 samples × 6 modes | {−1, 0, +1}; no ±2 |
| G1d plus/cross amplitude, all modes, strain + wryness | 0.00e+00 |
| G2b min c_L/c_T over 20 000 stable samples (K/μ ∈ [1e-8, 1e4]) | 1.154700542711 at K/μ = 1e-8 vs 2/√3 = 1.154700538379 |
| G2 symbolic | c_L²/c_T² = K/μ + 4/3 |
| INFO: dynamical stability only (μ > 0, λ + 2μ > 0, K < 0 allowed) | ratio drops below 2/√3 (min 0.008579 in 6 742 K < 0 samples) |
| INFO: Cosserat long-wave ratio | c₁²/c_T,ac² = 4/3 + (λ + (2μ+κ)/3)/(μ + κ/2) (identity residual 0) |

Read aloud:
- "c sub L squared over c sub T squared equals K (the bulk modulus) over μ
  plus four-thirds."
- "c sub one squared over c sub T-acoustic squared equals four-thirds plus
  (λ plus (two μ plus κ) over three) divided by (μ plus κ over two)."
- Plus amplitude: "(ε (epsilon, the strain) sub x-x minus ε sub y-y) over
  two"; cross: "ε sub x-y".

**Q-B (definition-free; G = c = 1).**

| Test | Result |
|---|---|
| QB1a g^{μν}u_μu_ν for u = −dt | −1 exactly (g^tt = −1) |
| QB1b acceleration u^μ∇_μu_ν | max 1.78e-15 (geodesic) |
| QB1c 4-vorticity ∇_[μ u_ν] | 0 exactly |
| QB2 coordinate swirl dφ/dt = u^φ/u^t | 0 identically (all r, θ) |
| QB3 river velocity | vⁱ = (−√(2Mr)·√(r²+a²)/(r² + a²cos²θ), 0, 0): purely radial |
| QB3 t = const slice | NOT flat: max |³Ricci| = 2.39 at the sample points |
| QB3 ½∇×v at first order in a, orthonormal components | r̂: 2Ma cosθ/r³, θ̂: Ma sinθ/r³ — identical to the Lense–Thirring dipole (J/r³)[3(Ĵ·r̂)r̂ − Ĵ], J = Ma; magnitude ratio = 1 |

Read aloud:
- QB1c: "nabla (the covariant derivative) sub [mu, then u sub nu], the
  antisymmetrised derivative of u, equals zero."
- QB3 velocity: "v super r equals minus the square root of two M r, times
  the square root of r squared plus a (the spin per unit mass) squared,
  over (r squared plus a squared cos squared θ (theta))."
- QB3 curl: "one half the curl of v equals J (the angular momentum, M
  times a) over r cubed, times (three times (J-hat dot r-hat) r-hat minus
  J-hat)" — at first order in a, all orders in M.

### Q-B addendum results (item #12, `kerr_river_twist.py`, `run-2026-10-27.txt`)

Validation first: the implicit gradient of r(x, y, z) matches central
differences (1.9e-9); **T0** the eq-36 vierbein metric pulled back to
(t, r, θ, φ) equals the QB0-validated Doran metric (max diff 5.68e-14).
One dry-run miss before the capture: T1 residuals did not simplify to 0
until the spheroid constraint (x² + y²)/R² + z²/r² = 1 was imposed by
substituting the spheroidal parametrisation; the run checks it that way
and numerically (4.6e-16). A symbolic metric inverse that hung was
replaced by numeric inversion, ∂g = −g(∂g⁻¹)g.

| Gate | Result |
|---|---|
| T1a β_i = −∂ψ/∂xⁱ, dψ/dr = β (eq 76) | exact on the surface; numeric 4.6e-16 |
| T1b flat curl of β | 0 exactly |
| T2 tetrad connection Γ_kmn = g(e_k, ∇_{e_n} e_m) vs −∂ω_km/∂xⁿ (eq 71–73) | match 1.1e-15 with ε_0123 = +1, Γ_kmn as defined, ∂ along the coordinate xⁿ; every other convention misses by O(1) (0.64–2.0) |
| T3 ζ(r) series | ζ = (2/3)a√(2M) r^(−3/2) − (3√2/7)√M a³ r^(−7/2) + (15√2/44)√M a⁵ r^(−11/2) + …; matches quadrature of eq 73 to < 1e-9 at r ≥ 100M (M = 1, a = 0.7: ζ(100) = 6.599455409784e-4, ζ(1000) = 2.086996121596e-5) |
| T4 I1 vs I2 | flat ½∇×v = 0 ⇒ I1 ≡ I2, w = ζẑ; ζ ≠ 0 = ½∇×v at every sampled point with a ≠ 0 (the run's label says "ζ > 0"; for a < 0, ζ < 0 — the test uses |ζ|) |
| T5 steady spin balance, l = 0 (exploratory) | 120 equations (40 points × 3 components) in (ρj, γ_v, α_v+β_v, κ_v): column-normalised singular values 1.777, 0.791, 0.459, 0.079 — full rank, null space trivial |

Read aloud:
- T1a: "β sub i (the river velocity, lower index) equals minus the partial
  derivative of ψ (psi, the velocity potential) with respect to x super i,
  where ψ equals minus the integral from r to infinity of β d r."
- T2: "Γ sub k-m-n (gamma, the tetrad connection) equals minus the partial
  derivative of ω sub k-m (omega, the river field) with respect to x super
  n; ω sub k-m equals α sub k (alpha, the azimuthal vector) β sub m minus α
  sub m β sub k, plus ε sub zero-k-m-i (the Levi-Civita symbol) ζ super i
  (zeta, the twist)."
- T3: "ζ equals a (the spin per unit mass) times the integral from r to
  infinity of β over R squared, d r, which goes as two-thirds a times the
  square root of two M (the mass), times r to the minus three-halves."
- T5: "ρ j (density times microinertia) times (v dot ∇) w (the spin carried
  along the flow) equals γ-v (spin viscosity) ∇² w plus (α-v plus β-v)
  times the gradient of the divergence of w, plus κ-v (the vortex
  viscosity) times (the curl of v minus two w)."

**What these show.** The H–L river field is reproduced exactly from their
own vierbein, which fixes the convention (ε_0123 = +1, coordinate
derivative). In H–L's flat background the Kerr river's velocity is a pure
gradient, so its vorticity is zero for any spin, and the twist is a
separate field: ζ ≠ ½∇×v, I1 and I2 are the same identification. ζ falls
as r^(−3/2), so the twist itself is not the Lense–Thirring r^(−3) dipole.
Taken as a micropolar spin w = ζẑ in a steady flow with no body couple,
no nonzero set of (ρj, γ_v, α_v+β_v, κ_v) satisfies the spin balance.
So "κ_v = 0 only" is refuted. It fails more strongly than predicted: even
κ_v = 0 needs a body couple l ≠ 0, or a different w.

**What they do not show.** Frame dragging from gradients of ω (H–L eq
77–79) is not computed (equation text not sourced). T5 uses the
flat-background derivatives and the Eringen form as transcribed from a
secondary source (arXiv 2209.13747 via the crew notes; Eringen 1966 not
opened). Its smallest singular value, 0.079 in column-normalised units, is
far from zero but is not a margin I calibrated. H–L say the flat
background has no observable meaning (§III.I per the notes), so the
I1 ≡ I2 statement holds in that background only. The run-2026-10-26 QB3
result (curl in the curved slice = Lense–Thirring at O(a)) stays
exploratory and uses a different metric for the curl.

## Interpretation

**What the numbers show.**
- **Route A1 is algebra-confirmed closed.** A substrate whose only fields
  are a displacement 3-vector u (Cauchy) or u plus a microrotation 3-vector
  φ (Cosserat) has helicities {0, ±1} only. Every strain-type tensor built
  linearly from one plane-wave mode carries one factor of k, so with k
  along z its xx, yy, xy components vanish: plus = cross = 0 for any
  polarisation and any moduli. This is kinematic: it holds before any
  moduli enter, so no tuning of (λ, μ, κ, α, β, γ, ρ, j) opens an allowed
  region. Substrate sound waves can produce only longitudinal-scalar and
  vector strain classes.
- Stable isotropic solids cannot have the two acoustic branches at one
  speed: c_L > (2/√3)c_T. The bound needs **static** stability (K > 0);
  with only dynamical stability (K < 0, the "contractile" region) the
  ratio can fall below it.
- **Kerr river.** The Doran infallers form a unit, geodesic,
  vorticity-free congruence whose coordinate velocity has no azimuthal
  component — the computed form of Hamilton–Lisle's "no azimuthal swirl".
  The same radial v, lowered with the slice's r–φ cross term, has a curl
  whose half equals the Lense–Thirring dipole exactly at O(a).
  **Fix-forward 2026-10-27 (item #17, files/R1-adversary.md obj 1):** this
  is the standard gravitoelectromagnetic (GEM) dipole, not a property of the
  river or the substrate. run-2026-10-26.txt line 56 prints
  `v_i + g_ti = [0, 0, 0]`: the lowered velocity is minus the shift
  covector, v_i = −g_ti ("v sub i equals minus g sub t-i, the time–space
  metric component"), so ½∇×v here is ½∇×(−g_ti), which is how GEM defines
  the gravitomagnetic field from the vector potential A_g ∝ g_0i. Read QB3
  as a reproduction of that known field (validation of the setup), not as
  "frame dragging hidden in a vorticity-free flow": the flat-background
  curl of v is 0 (run-2026-10-27, T1/T4) and the two curls differ only in
  which metric lowers the index.

**What the numbers do NOT show.**
- Nothing here bears on route A2 (a crystal living on a GR metric) or on
  any medium with a rank-2 tensor field (e.g. the Pretko fracton route);
  A1's closure is for vector-field substrates only.
- QB3 is post-hoc and covers first order in a only; it compares with the
  LT dipole in one normalisation and does not fix the "frame rotation vs
  gyroscope precession" factor against Gravity Probe B.
- "½∇×v in the slice" is not Hamilton–Lisle's twist ζ: settled by the
  Q-B addendum (run-2026-10-27): ζ ~ r^(−3/2), and in H–L's flat background
  ½∇×v = 0.
- My recollection that the Doran slices are flat was wrong (QB3: they are
  not). No result depends on that recollection.

## Canon disposition

No canon touched. The A1 closure and the river-curl result go to the lead
for the crew's R1 synthesis; any canon reading (e.g. against
`content/framework/spirals-vortices.md`'s elastic prose) is CKR's call.

## Reproduce

    cd calculations/crystal-substrate-modes
    python3.11 crystal_substrate_modes.py   # needs sympy (not in requirements.txt), numpy, scipy

Runs in ~15 s. Expected: 19 `[PASS]` lines, last line `SUMMARY: all gates pass`.

    python3.11 kerr_river_twist.py           # Q-B twist addendum, ~5 s; 9 [PASS], SUMMARY: all gates pass

---
topic: river-model-schwarzschild
title: "Is Schwarzschild exactly flat space plus a Newtonian inflow (the river model), and is flat FRW the Hubble flow?"
question: "Does the Painlevé–Gullstrand form of Schwarzschild equal Minkowski space carried by the radial inflow v = −√(2GM/r) r̂ — acoustic-metric form, horizon at |v| = c, river acceleration Dv/Dt = −GM/r² exactly, light cones tipped inward inside r_s — and is spatially-flat FRW the same construction with the Hubble flow v = H r?"
date: 2026-10-26
logged: 2026-10-26
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator, item #3, R1)
authors: [CKR (direction), Claude (calculator)]
status: complete
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [river_model.py, validate_river.py]
runs: [run-2026-10-26.txt, run-2026-10-27-validate.txt]
requires: [python3, sympy, numpy, scipy, mpmath (validator)]
ground-truth: [Schwarzschild metric + Kretschmann 48G²M²/(c⁴r⁶), Ricci-flatness of vacuum GR, Newton g = −GM/r², free-fall time (2/3)r₀^{3/2}/√(2GM), Schwarzschild ingoing-null coordinate time (log form), flat-FRW Friedmann tensor G^t_t = −3H²/c², de Sitter R_μν = (3H²/c²)g_μν]
verdict: "YES on all six pre-registered gates, exactly (symbolic residuals 0): Schwarzschild is Minkowski plus the inflow v = −√(2GM/r), the river is in free fall with Dv/Dt = −GM/r², the horizon is |v| = c, and flat FRW is the Hubble flow v = HR. One limit found: the PG flow is NOT a consistent constant-density fluid — continuity forces ρ ∝ r^(−3/2), and the acoustic metric with that ρ is only conformal to Schwarzschild (Ricci scalar ≠ 0)."
canon: [none — drew from nothing in content/; feeds the crystal-spacetime R1 crew (files/R1-literature.md river-model row); no canon file touched]
register: rigorous (symbolic validation of textbook GR; no Alignment claim tested)
---

# Is Schwarzschild flat space plus a Newtonian inflow?

## Question

PRE-REGISTERED 2026-10-26, before any run (commit a5fb1b3).

The crystal-spacetime crew (R1) needs to know exactly what the river
model (Hamilton–Lisle 2008; Painlevé 1921, Gullstrand 1922; acoustic
metric Unruh 1981, Visser 1998) does and does not give, before any
elastic-substrate reading is built on it. Six claims, each a gate:

- **G1 (PG = Schwarzschild).** ds² = −c²dt² + (dr − v dt)² + r²dΩ² with
  v = −√(2GM/r) is Schwarzschild: the coordinate change
  t_S = t − ∫ (−v)/(c² − v²) dr pulls Schwarzschild back to it exactly;
  its Ricci tensor vanishes; its Kretschmann scalar is 48G²M²/(c⁴r⁶).
- **G2 (acoustic form).** In Cartesian coordinates the PG metric equals
  the Unruh–Visser acoustic metric
  g = (ρ/c_s)[−(c_s² − v²)dt² − 2vᵢdxⁱdt + δᵢⱼdxⁱdxʲ] with c_s = c and
  constant prefactor. Also asked (not pre-judged): is the PG flow a
  consistent fluid flow, i.e. does continuity ∇·(ρv) = 0 hold with ρ
  constant, and if not, what ρ(r) does it need and is the acoustic metric
  with that ρ still Ricci-flat?
- **G3 (horizon).** g_tt = 0 exactly where |v| = c, i.e. r = 2GM/c².
- **G4 (river acceleration).** The convective acceleration
  Dv/Dt = ∂ₜv + v ∂ᵣv equals −GM/r² exactly; the river worldline
  (dr/dt = v, t = proper time) is a geodesic of the PG metric.
- **G5 (light-cone tipping).** Radial null speeds dr/dt = v ± c: the
  outgoing one is > 0 outside r_s, 0 at r_s, < 0 inside.
- **G6 (FRW as Hubble flow).** Flat FRW ds² = −c²dt² + a(t)²dx², rewritten
  in proper radius R = a·r, equals −c²dt² + (dR − H R dt)² + R²dΩ² with
  H = ȧ/a; the river acceleration is (ä/a) R; for constant H (de Sitter)
  R_μν = Λ g_μν with Λ = 3H²/c².

**Ground truth used:** the Schwarzschild metric and its Kretschmann
scalar; Ricci-flatness of vacuum GR; Newton's g = −GM/r²; flat FRW and
de Sitter (R_μν = Λg_μν). Numerical cross-checks: free-fall time from
r₀ to 0, τ = (2/3)·r₀^{3/2}/√(2GM) (closed form), against scipy
integration of the river ODE; the coordinate-time divergence of an
ingoing Schwarzschild null ray near r_s versus a finite PG crossing.

**Refutation (written before the run):** any gate whose symbolic residual
does not simplify to 0 (or whose numerical check misses its closed form
by more than 1e-8 relative) refutes that claim as stated; the record then
says which one and why.

## Method

`river_model.py` (sympy 1.12, plus numpy/scipy for numerical cross-checks).
Coordinates (t, r, θ, φ), signature (−,+,+,+), G, M, c kept symbolic,
r_s = 2GM/c². A hand-written Christoffel → Riemann → Ricci → Kretschmann
chain, and a `pullback(g, X_old, old(new), X_new)` = Jᵀ g J coordinate
change. Each gate prints its residual; a gate passes only if the residual
simplifies to exactly 0 (numerical gates: relative error < 1e-8). Numerical
checks use GM = c = 1.

The metric under test (PG / river form):

    ds² = −c² dt² + (dr − v dt)² + r² dΩ²,   v = −√(2GM/r)

Read aloud: "d s squared (the squared spacetime interval) equals minus c
(the speed of light) squared times d t squared, plus the square of (d r
minus v (the river velocity) times d t), plus r squared times d Omega
squared (the round-sphere angle element); v equals minus the square root of
two times G (Newton's constant) times M (the mass) divided by r (the
radius)." Plain meaning: flat space, with space itself flowing inward at
the Newtonian escape speed.

Two script bugs were caught in dry runs before the captured run (not
physics): `pullback` first did not substitute the old coordinates into the
old metric (G2a showed a spurious residual), and `solve_ivp` integrated to
r → 0 overshot into r < 0; it now stops at r_f = 10⁻³r₀ against the closed
form to r_f. A third dry-run miss (G1b) was a sympy simplification issue
fixed by declaring r positive. The captured run is the corrected script.

## Ground truth & validation

All validation is against textbook GR; this topic tests no Alignment claim.
From `run-2026-10-26.txt`:

| Gate | Ground truth | Result |
|---|---|---|
| G1a | Schwarzschild pulled back by T = t + ∫ v/(c²−v²) dr | residual 0 |
| G1b | closed-form time shift F(r) differentiates to v/(c²−v²) (r > r_s branch) | residual 0 |
| G1c | Ricci tensor of PG = 0 | 0 |
| G1d | Kretschmann = 48G²M²/(c⁴r⁶) | exact |
| G4d | free-fall time r₀ = 10 → 0: (2/3)r₀^{3/2}/√2 = 14.907119849998596 | quad rel 1.2e-16; solve_ivp (to r_f) rel 1.5e-14 |
| G5c | Schwarzschild ingoing-null T(2r_s → r_s(1+ε)) = (2r_s − r) + r_s ln(r_s/(r − r_s)) | rel ≤ 5.5e-12 for ε = 1e-2, 1e-4, 1e-6 |
| G6d | flat FRW: G^t_t = −3H²/c², G^R_R = −(2Ḣ + 3H²)/c² | exact |
| G6e | de Sitter: R_μν = (3H²/c²) g_μν | residual 0 |

Read aloud, G1a's shift: "T (Schwarzschild time) equals t (river time)
plus the integral of v divided by (c squared minus v squared), d r."
G1d: "K (the Kretschmann scalar, curvature squared) equals forty-eight
times G squared times M squared, over c to the fourth times r to the sixth."
G6e: "R sub mu nu (the Ricci tensor) equals three H (the Hubble rate)
squared over c squared, times g sub mu nu (the metric)" — i.e. Λ (lambda,
the cosmological constant) = 3H²/c².

## Key results

| Claim | Result |
|---|---|
| PG = Schwarzschild (G1) | exact: pullback residual 0, Ricci 0, Kretschmann exact |
| Acoustic form (G2a) | g_PG in Cartesian = −(c² − v²)dt² − 2vᵢdxⁱdt + δᵢⱼdxⁱdxʲ exactly, c_s = c, prefactor ρ/c_s = 1 |
| Fluid consistency (G2b–d) | constant ρ violates continuity: ∇·(ρv)/ρ = −(3/2)√(2GM)/r^{3/2} ≠ 0; continuity needs ρ = C₁ r^{−3/2}; with that ρ the acoustic metric has Ricci scalar 9(6GM + c²r)/(8c²r^{3/2}) (at C₁ = 1) ≠ 0 |
| Horizon (G3) | g_tt = −(c² − v²) = 0 only at r = 2GM/c², the same r where |v| = c |
| River acceleration (G4a–c) | Dv/Dt = −GM/r² exactly; river worldline has g(u,u) = −c² and is a geodesic (residual 0) |
| Light cones (G5) | radial null speeds dr/dt = v ± c; outgoing/c at r/r_s = 4, 2, 1, 0.5, 0.25: +0.5, +0.2929, 0, −0.4142, −1.0 |
| Finite crossing (G5c) | ingoing light 2r_s → r_s(1+ε): Schwarzschild T = 11.19, 20.42, 29.63 (ε = 1e-2, 1e-4, 1e-6, diverging as ln ε) vs PG t = 1.0860, 1.0960, 1.0961 (converging); PG t for 2r_s → r_s/2 = 1.557867236374 |
| FRW (G6a–c) | flat FRW in proper radius R = a r_c is exactly −c²dt² + (dR − HR dt)² + R²dΩ²; Dv/Dt = (ä/a)R; g_tt = 0 at R = c/H |

Read aloud:
- G2a: "g (the acoustic metric) equals minus (c squared minus v squared) d t
  squared, minus two v sub i d x super i d t, plus delta sub i j (the
  Kronecker delta, 1 when i equals j) d x super i d x super j."
- G2b: "the divergence of rho (the fluid density) times v, divided by rho,
  equals minus three halves times the square root of two G M, over r to the
  three-halves." Plain: a constant-density river would pile up mass.
- G2c: "rho equals C one (a constant) times r to the minus three-halves."
- G3: "g sub t t equals minus (c squared minus v squared), which is zero at
  r equals two G M over c squared."
- G4a: "D v over D t (the acceleration following the flow) equals partial t
  of v plus v times partial r of v, equals minus G M over r squared" —
  Newton's gravity, exactly, at every r including inside r_s.
- G5: "d r over d t equals v plus or minus c."
- G6a: "d s squared equals minus c squared d t squared plus (d R minus H R
  d t) squared plus R squared d Omega squared", with H = ȧ/a, "H equals a
  dot (the time-derivative of the scale factor a) over a."
- G6b: "D v over D t equals a double-dot over a, times R."

## Interpretation

**What the numbers show.** The river model is exact, not an analogy in the
Schwarzschild case: the textbook Schwarzschild geometry is, in PG
coordinates, flat space with a radial inflow at the Newtonian escape speed,
and the inflow's convective acceleration is Newton's −GM/r² with no
correction at any radius. The horizon is the surface where the inflow
reaches c; inside it both radial light speeds are negative (the "tipped
cone"); light crosses r_s in finite PG time while Schwarzschild time
diverges logarithmically. Flat FRW is the same construction with
v = HR, its flow acceleration is the cosmic deceleration (ä/a)R, and the
Friedmann tensor comes out unchanged in river coordinates.

**What the numbers do NOT show.**
- That the river is a *material* flow. G2b–d: the PG velocity field is not
  a consistent constant-density fluid (continuity fails), and making it
  consistent (ρ ∝ r^{−3/2}) turns the acoustic metric into a non-vacuum,
  merely conformal cousin of Schwarzschild. The exact identity is a
  statement about the metric, not about a conserved substrate density.
  This matches the known acoustic-analog limit (Visser 1998); the record
  does not claim the citation's wording, only the computed numbers.
- Anything about an elastic or crystalline substrate: no elastic moduli,
  no defect, no stress enter. The flow is kinematic; its "Newtonian"
  acceleration is put in by choosing v = −√(2GM/r).
- Rotation (Kerr / Doran river with twist) and non-flat FRW: not run.
- Whether the Hubble sphere R = c/H is an event horizon: g_tt = 0 there
  only marks where the flow reaches c (apparent/Hubble sphere), not a
  causal boundary in general.

## Canon disposition

No canon touched; no content/ file read as an input. The result is
textbook GR validated for the crew's use. Whether the river reading is
adopted as an interpretive picture of the substrate ("space flows") is
CKR's call via the lead, not this record's.

## Reproduce

    cd calculations/river-model-schwarzschild
    python3.11 river_model.py      # needs sympy (not in requirements.txt), numpy, scipy

Runs in ~25 s. Expected last line: `SUMMARY: all gates pass`.

## Independent reproduction (validator, item #5)

PRE-REGISTERED 2026-10-26, before the validator script was written or run.

**Route (independent of `river_model.py`).** Cartesian coordinates
(t, x, y, z) throughout, not spherical; no coordinate pullback; curvature
by **numerical finite differences of the metric at 60-digit precision**
(mpmath), not symbolic simplification; the conformal-metric curvature by the
**closed-form conformal identity** R̃ = −6 Ω⁻³ □Ω, not by recomputing
Riemann. Read aloud: "R tilde (the Ricci scalar of the rescaled metric)
equals minus six times Omega (the conformal factor) to the minus three,
times box Omega (the wave operator of the original metric acting on
Omega)." Valid for g̃ = Ω² g in four dimensions when g is Ricci-flat.

- **V1** Ricci tensor of the Cartesian PG metric = 0 and Kretschmann =
  48G²M²/(c⁴r⁶) at three off-axis points, two (GM, c) pairs; plus
  Birkhoff: spherically symmetric + Ricci-flat ⇒ Schwarzschild, mass read
  from the Kretschmann scalar. Also ds² equality for random displacement
  vectors mapped by dT = dt + v/(c² − v²) dr.
- **V2** continuity in Cartesian: ∇·(ρv) for ρ = const and ρ = r^(−3/2);
  Ricci scalar of r^(−3/2) g_PG by the conformal identity, compared to the
  record's 9(6GM + c²r)/(8c²r^(3/2)), and by finite differences at one point.
- **V3** g_tt root by numerical root-finding vs 2GM/c².
- **V4** (v·∇)v = −GM x/r³ in vector form; numerical geodesic integration
  from a river initial condition, compared to the closed-form free fall
  r(τ) = (r₀^(3/2) − (3/2)√(2GM) τ)^(2/3).
- **V5** radial null speeds by numerical roots of the null quadratic.
- **V6** river form with vⁱ = H(t)xⁱ in Cartesian: G_μν u^μ u^ν = 3H²
  and Ricci scalar = 6(Ḣ + 2H²)/c² (the flat-FRW values); constant H:
  R_μν = (3H²/c²) g_μν.

**Tolerances.** Symbolic: residual exactly 0. Finite differences: relative
1e-15 (the scheme's truncation error is ~1e-24 at the chosen steps, so a
miss of 1e-15 is a real discrepancy, not noise). ODE integration: relative
1e-8, as the record's own numerical gates.

**Refutation.** Any V-check missing its target by more than its tolerance
is a mismatch, reported to the lead with both numbers.

**Result (run `run-2026-10-27-validate.txt`, 26 PASS, 0 FAIL).** Every
Key result above is reproduced by the independent route:

| Record claim | Validator check | Agreement |
|---|---|---|
| G1 Ricci 0, K = 48G²M²/(c⁴r⁶) | V1: FD Ricci + Kretschmann, Cartesian, 3 points (one inside r_s) × (GM, c) = (1, 1), (1.3, 1.7) | max\|Ric\|/K ≤ 5e-25; K rel ≤ 3e-25 |
| G1 PG = Schwarzschild | V1: ds² for 20 random displacements per (GM, c), mapped by dT = dt + v/(c²−v²)dr | rel ≤ 8e-31 (30-digit arithmetic) |
| G2b constant ρ fails continuity | V2a: ∇·v = −(3/2)√(2GM)/r^(3/2) | exact, same expression |
| G2c ρ ∝ r^(−3/2) | V2b: ∇·(r^(−3/2) v) = 0 | exact |
| G2d Ricci scalar 9(6GM + c²r)/(8c²r^(3/2)) | V2c: conformal identity, on- and off-axis; V2d: FD at r = 4.218 | exact; FD rel ≤ 2e-25 |
| G3 horizon at 2GM/c² where \|v\| = c | V3: findroot of g_tt | rel < 1e-25 (25 digits shown equal) |
| G4 Dv/Dt = −GM/r², river is a geodesic | V4a: (v·∇)v = −GM x/r³ exact; V4b: integrated geodesic vs closed-form r(τ), r₀ = 10, τ to 14 | exact; rel ≤ 6.7e-13, t = τ, radial to 1e-15 |
| G5 null speeds v ± c, table | V5: numerical roots | same five rows to 9 digits |
| G6 FRW = Hubble flow, de Sitter | V6: Cartesian vⁱ = H(t)xⁱ: Ricci scalar 6(Ḣ + 2H²)/c², G(u,u) = 3H², R_μν = (3H²/c²)g_μν at constant H | exact |

Read aloud: "R (the Ricci scalar) equals six times (H dot, the time-derivative
of the Hubble rate, plus two H squared), over c squared"; "G of u u (the
Einstein tensor along the flow velocity u) equals three H squared" — the
first Friedmann equation's left side.

Tolerances as pre-registered: exact for symbolic, 1e-15 relative for
finite differences (achieved ~1e-25), 1e-8 for the ODE (achieved 7e-13).

**What this does not check.** G1b's closed-form time shift F(r) and G5c's
coordinate-time log divergence were not re-derived (V1 uses the
differential shift dT = dt + v/(c²−v²)dr only, so it covers r > r_s);
G6a's explicit comoving-to-proper-radius pullback was not redone — V6
instead shows the river form has the flat-FRW invariants. Both routes rely
on sympy 1.12; the finite-difference curvature does not.

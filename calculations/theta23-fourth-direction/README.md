---
topic: theta23-fourth-direction
title: "3+1 fourth direction (R1-T4, candidate D4): does the exact 3+1 apparatus hold before any flavor question is asked?"
question: "GATE (item #31): is the 3+1 unitary parametrization U = R34 R24 R14 R23 R13 R12 unitary with the fourth-column closure |U_e4|^2+|U_mu4|^2+|U_tau4|^2+|U_s4|^2 = 1; is the active 3x3 block N non-unitary with N N† = 1 − |u4><u4| to 1e-12; and does the full four-flavour P(ν_μ→ν_e) reduce to 4|U_e4|^2|U_μ4|^2 sin^2(Δm41^2 L/4E) in the SBL limit? The T4 question is not run."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #31 / R1-T4)
authors: [CKR (direction), calculator-5 (implemented)]
status: complete (gate #31, T4 question #32 run)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [fourth_direction_gate.py, t4_question.py, validate-t4.py]
runs: [run-2026-10-23.txt, run-2026-10-23-t4.txt, run-2026-10-23-t4-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: [unitarity of a product of unitary rotations; fourth-column closed form (s14, c14 s24, c14 c24 s34, c14 c24 c34) from R34 R24 R14 acting on e4; reduction to the standard PDG 3x3 PMNS when s14 = s24 = s34 = 0; row/column unitarity of U ⇒ N N† = 1 − |u4><u4|; the SBL two-term amplitude identity (3-flavour phases = 0 ⇒ P = 4|U_α4|^2|U_β4|^2 sin^2)]
verdict: "Gate passed. D4 fails: (a) exactly, since a 4D mass-state operator is inert on E (P_E Q4 P_E = 0 to 2.7e-17); (b) since H_e(4) needs the free x, which moves psi0 by a median 4.1 deg only for the x scale I scanned (0..10 m_tau^2, not the pre-registered [0, 5] eV^2; at the eV^2 scale the shift is ~1e-18 deg and ~1 deg needs x ~ 1.8 m_tau^2, validator-2 7833e0b), so the structural point is that psi0 depends on x, not the 4.1 deg magnitude. The operator that is non-inert (Q_act, median 16-23x the eps-term at m4^2 = 1 eV^2) picks a frame that lands theta23 in the 3-sigma window at 0.57-1.03x the random-frame rate, never above the pre-registered 2x; these PART B numbers are not validated by a second route (scope trimmed)."
canon: [files/R1-plan.md 'T4 = D4' (gate spec); no content/ change]
register: rigorous for PART A and the PART B identities (exact algebra checked at 1e-14 to 1e-17); exploratory for the PART B Monte Carlo (the PrGlo17 box as a uniform prior, the 2x threshold and the random-frame null are choices); the literature table is relayed, not primary-read
---

# T4 (D4 3+1 fourth direction): gate and question

## T4 question: pre-registration (item #32, calculator-5, 2026-10-23, written before the run)

**Literature inputs for gate (iv)** (relayed from the Flavor worktree's
`analysis/data/sterile_3p1_bounds.csv` at b9e5ea0 and the paper crew's
`R1-literature-T4.md`, via the lead's plan; the values came through a summarising web tool and were **not read in primary tables**, by me or by the relayers):

| source | Δm41² [eV²] | \|U_e4\|² | \|U_μ4\|² | \|U_τ4\|² | level |
|---|---|---|---|---|---|
| Gariazzo et al. 2017 (PrGlo17) | ≈ 1.7 | 0.011–0.032 | 0.0016–0.0051 | < 0.071 | 3σ |
| Dentler et al. 2018 | | | ≲ 1e-2 (qualitative) | < 0.13 / < 0.17 | 90% / 99% |
| IceCube 2024 | | | < 0.053 | < 0.035–0.057 | 90% |
| Super-K | | | | < 0.18 | |
| KATRIN | exclusion only | | | | |

**Objects.** Index order (e, μ, τ, s). 4D real U (δ13 ∈ {0°, 180°}; real case first) = the
gate's U4 with the NuFIT 6.0 central θ12, θ13, θ23 of the four variants (relayed through
T3's table), active–sterile angles from |U_a4|². E4 = span(cols 2, 3). Active block N,
n_i = N[:,i], u4 = U[:3,3]. H_ν(t) = m1²P1 + m̄²P_E + (d/2)(ν₃(t)ν₃(t)ᵀ − ν₂(t)ν₂(t)ᵀ)
+ m4²P4 with ν₂(t) = cos t ν₂ − sin t ν₃, ν₃(t) = sin t ν₂ + cos t ν₃, d = m3² − m2².
H_e(4) = diag(m_e², m_μ², m_τ², x). Q4 = |ν4⟩⟨ν4|.

**PART A (exact algebra, then numerical verification).** (A1) P_E Q4 P_E = 0 to 1e-15.
(A2) Rotating columns 2–3: the fourth column is unchanged exactly; (U_s2, U_s3)
rotates; the label-level ratio |N_μ3|/|N_τ3| changes (it is not measurable at ε = 0;
frame-independent objects are P_E, P_1, P_4, |N_a1|, |N_a4|). (A3) Tr(H_e(4)H_ν(t)) is
const + c·Amp·cos 2(t + ψ₀) with h = P_E H_e P_E, D = h₂₂ − h₃₃, Amp = √(D² + 4h₂₃²),
ψ₀ = ½ atan2(2h₂₃, D); D = D0 + x(|s₂|² − |s₃|²), h₂₃ = h0₂₃ + x s₂s₃ (real), s = (N_s2,
N_s3), so ψ₀ depends on the free x unless s = 0 or s is an eigenvector of h0. This is the
compression class (functionals of P_E Q P_E); full-space functionals carry a cos 4t term
with its own phase (stated as the E-restriction, D3). Checks C1–C5 of the plan
amendment: C1 single cosine, no cos 4t, ψ₀(x), Amp(x), ψ₀ constant at s = 0; C2 words in
P_1, P_4 are scalar on E (n = 3..6); C3 N → N diag(1, R, 1) keeps columns 1, 4 and P_E;
C4 FFT of the full commutator norm and Tr(H_e S H_e S): cos 4t with phase ≠ ψ₀; C5 a
random Hermitian η not a function of H_ν compresses non-scalar with its own frame.
x is scanned over [0, 5] eV² as an illustration only (x is undefined).

**PART B (consistency check, not a flavor prediction).** Q_act = m4² P_E^act |u4⟩⟨u4| P_E^act,
P_E^act = projector onto span(n₂, n₃) in the active space. Quantities: (B1) ‖Q_act‖/‖ε-term‖
with ε-term = (d/2)(n₃n₃ᵀ − n₂n₂ᵀ), d = Δm31² of the variant, m4² ∈ {1, 1.7} eV², over the
null region; (B2) the measured |N_a1|, |N_a4| are invariant under the in-E rotation (to
1e-14); (B3) ⟨n₂|u4⟩ = −U_s2* U_s4 exactly (1e-15), and P_E u4 ∥ n₃ iff U_s2 = 0 (U_s4
≠ 0); (B4) the frame the operator picks: rotate within E4 so n₃′ ∥ P_E u4 (option A3) or
n₂′ ∥ P_E u4 (option A2); read θ23′ = atan(|N′_μ3|/|N′_τ3|), and report θ12′, θ13′
(the labels move, T0). **Null:** 200000 draws (seed fixed), |U_e4|² ~ U[0.011, 0.032],
|U_μ4|² ~ U[0.0016, 0.0051], |U_τ4|² ~ U[0, 0.071] (PrGlo17 intervals as a box, not a joint
fit), component signs random; the fraction landing θ23′ in the NuFIT 3σ window per variant
and δ, vs the fraction a uniform random frame angle t gives for the same E4 (the
within-E frame null). No θ12/θ13 windows were relayed, so those are reported as shifts in
degrees only.

**Refutation.** D4 fails on (a) if the 4D mass-state operator is inert on E (A1) and on (b)
if H_e(4) needs the free x (A3: ψ₀ moves with x for generic s). D4 is alive only if a 4D
operator is non-inert on E and oriented by measured fourth-column elements with a
null fraction in the window well above the within-E random-frame fraction (stated
threshold: > 2× the random-frame fraction in all four variants). η (N = (1 − η/2)U, η ~
Y_ν M⁻² Y_ν†) is the one structurally new object; its E-frame needs Y_ν, which is not
supplied; the seesaw compression is not built. **Logged for Chazz:** *is η in the
relational class, and does the theory define H_e on the sterile direction (x)?*


## Question

Before any flavor statement about a fourth mass state, does the exact 3+1
apparatus hold: unitary parametrization with closure, the non-unitary active block,
and the short-baseline limit? No flavor verdict is given here.

## Method

`fourth_direction_gate.py` (numpy; deterministic, seed 20261023). U = R34 R24(δ24)
R14(δ14) R23 R13(δ13) R12 as 4×4 complex rotations, index order (e, μ, τ, s). 2000
random draws (active angles uniform on (0, π/2), active-sterile angles on (0, 0.4)
rad, phases on (0, 2π)).
- **(i)** U U† = U†U = 1; |fourth column| against the closed form; closure sum;
  reduction to the standard 3×3 PMNS (independent closed-form matrix) at s14 = s24 =
  s34 = 0.
- **(ii)** N = U[:3,:3], u4 = U[:3,3]: N N† vs 1 − |u4><u4|; the column-side
  companion; a control that N N† ≠ 1; Tr N N† = 3 − Σ|U_a4|².
- **(iii)** Full amplitude A = Σ_i U*_{μi} U_{ei} e^{−i m_i² L/2E}, P = |A|², vs
  4|U_e4|²|U_μ4|² sin²(Δm41² L/4E). Phase constant 1.26693 (Δm²[eV²] L[km]/E[GeV] =
  Δm² L/4E in radians). Exact comparison at Δm21 = Δm31 = 0; then finite Δm21 =
  7.4e-5, Δm31 = 2.5e-3 eV² (illustrative values chosen here, not a fit), Δm41² = 1
  eV², deviation measured over L/E ≤ 0.2, 0.5, 1, 2 km/GeV.
- **(iv)** placeholder table only; not computed or fetched.

## Ground truth & validation

All checks PASS (`run-2026-10-23.txt`, exit 0). The gate is the validation; no
flavor number is quoted.

## Key results

| Check | Result |
|---|---|
| (i) unitarity, 2000 draws | max 6.7e-16 |
| (i) fourth-column moduli and closure sum = 1 | max 4.4e-16 |
| (i) θ14, θ24, θ34 → 0 gives PMNS | max 3.1e-16 |
| (ii) N N† = 1 − \|u4><u4\| | max 6.7e-16 (tolerance 1e-12) |
| (ii) N†N companion; Tr N N† | 5.6e-16; 8.9e-16 |
| (ii) control: N N† ≠ 1 | min over draws of max\|N N† − 1\| = 5.5e-4 > 0 |
| (iii) Δm21 = Δm31 = 0 | max \|P_full − P_SBL\| = 5.9e-17 (exact) |
| (iii) finite Δm21, Δm31, L/E ≤ 0.2 / 0.5 / 1 / 2 km/GeV | 4.9e-5 / 3.2e-4 / 1.1e-3 / 1.3e-3 (absolute, 300 draws, small active-sterile angles so max P_SBL ≤ 0.073) |

Regime stated: the SBL formula is exact when the three-flavour phases vanish; with
the illustrative Δm31 the absolute deviation is ≤ 1.1e-3 for L/E ≤ 1 km/GeV
(Δm31 phase ≤ 0.0063 rad). The check threshold I wrote (2e-2) is loose compared with
the measured 1.1e-3; the measured value is the claim.

Gate (iv), literature bounds on |U_α4|² at Δm41² ~ 1 eV²: **empty placeholder
table** in the capture (PART 4). The paper crew's relayed values go there, with
their source and "via summarising tool, not read in primary tables" caveat, in a
later run or record edit; they are not computed here.

## Interpretation

**Shows:** the parametrization is unitary with closed-form fourth column and
closure; the active block is non-unitary exactly as N N† = 1 − |u4><u4| (so the
non-unitarity size is Σ|U_a4|² per row structure); and the standard SBL
appearance formula is the Δm21 = Δm31 = 0 limit of the full amplitude.

**Does not show:** anything about θ23, ε-terms, or any flavor mechanism; no
global-fit values; the finite-Δm results depend on my illustrative Δm21, Δm31 and on
the small-active-sterile-angle draws (max P_SBL ≤ 0.073), so the 1e-3 deviation is
not a bound for large mixing. Phases δ13, δ14, δ24 placement follows the stated
ordering; other conventions differ by rephasing.

## T4 question: results (item #32, calculator-5, run 2026-10-23)

Run `run-2026-10-23-t4.txt` (`t4_question.py`, exit 0, validation PASS first). Pre-registration
a7cc8a3 precedes it. **Dry-run history** (uncaptured or overwritten, none committed): the first
run failed C2 at n = 3 (my test put P_4 on a column of E; n = 3 now has no P_4) and used
Δm21 and Δm3l in mixed units (fixed: dsplit(), 1e-5 and 1e-3 eV²); the next two failed C1
at 2.5e-12 and 5.0e-12 from rounding, because the physical d ≈ 2.5e-3 makes the cosine
small against the constant (C1 is d-independent, so it is now run at d = 1; the physical
d enters PART B only). The capture is the run after those fixes.

**PART A (exact):**
- A1: P_E Q4 P_E = 0, max 2.7e-17 (4 variants × 2 δ × 200 draws). (a) fails exactly for any operator of the fourth mass state.
- A2: column 1 and the fourth column unchanged under the cols 2–3 rotation, 0.0; (U_s2, U_s3) rotates by R(t), 0.0. Label-level θ23 = atan(|N_μ3|/|N_τ3|) for one draw (NO IC19, δ 0) runs 50.59° → 63.44° → 76.86° → 88.73° at t = 0, 15, 30, 45°; U_s2 = −0.248 → −0.360 over the same t. The frame-label problem persists in 3+1.
- A3/C1: Tr(H_e(4)H_ν(t)) = const − (d/2) Amp cos 2(t + ψ₀) to 9.1e-15 (relative); harmonics ≥ 2 vanish to 5.0e-15. The sign is minus in my rotation convention ν₂(t) = cos t ν₂ − sin t ν₃; the plan wrote plus, a convention shift of ψ₀ by 90°. ψ₀ and Amp depend on x: one draw, ψ₀ = −41.68, −41.88, −43.55, −53.68° at x = 0, 0.1, 1, 10 m_τ²; Amp 0.831, 0.835, 0.878, 1.410 m_τ². ψ₀ is x-independent at s = 0 (spread 0.0) and when s is an eigenvector of h0 (algebra test, spread 0.0), not otherwise (generic s: −46.80, −44.13, +8.00°). Sterile content on E in the test draws (|angles| < 0.35 rad): median 0.067. Over the PrGlo17 box (2000 draws, NO IC19 δ 0), |ψ₀(x = 10) − ψ₀(0)| has median 4.11°, 90% 12.98°, max 16.31°. (b) fails: x is undefined and ψ₀ moves with it.
- C2 (words in P_1, P_4 scalar on E, n = 3..6) 1.3e-15; C3 (columns 1, 4 and P_E kept) 0.0 / 2.8e-16.
- C4: full-space functionals carry cos 4t. NO IC19: ‖[H_e,S]‖² has cos 4t/cos 2t = 8.1e-3 with phase 42.4° from ψ₀ (mod 90°); Tr(H_e S H_e S) 1.1e-2, −2.6°. NO IC24: 0.13 / −37.5° and 5.7e-3 / +7.5°. The cos 4t phase is not ψ₀ (differences 2.6–42.4°).
- C5: a random Hermitian η compresses to E non-scalar with its own eigenframe (three draws, 53.96°–74.24° from the (ν₂, ν₃) frame).

**PART B (consistency check):**
- B2: |N_a1|, |N_a4| invariant under the in-E rotation, 0.0. B3: ⟨n_i|u4⟩ = −U_si U_s4 to 1.7e-16; rotating to U_s2 = 0 makes P_E u4 ∥ n₃ to 3.3e-15. Measured elements are unchanged by the frame choice; the operator is non-inert but sets only the E-frame.
- ‖Q_act‖/‖ε-term‖ over the PrGlo17 box (5/50/95%): m4² = 1 eV²: 0.79–3.08 / 16.2–23.0 / 51.2–53.7; m4² = 1.7: 1.34–5.23 / 27.5–39.1 / 87.0–91.2 (across the 8 cells). Plan's 1–30× is the right order.
- θ23′ in the 3σ window (200000 draws per cell): picked-frame option A3 (n₃′ ∥ P_E u4) 0.0756–0.0999; A2 (n₂′ ∥ P_E u4) 0.0524–0.1040; random frame 0.0927–0.1066. Ratios A3/random 0.789–0.968; A2/random 0.566–1.031. The pre-registered threshold (> 2× random in all cells) is NOT met.
- Labels move: the median θ12′ shift is −2.7 to −12.5° and the θ13′ shift +7.6 to +19.1° at option A3 (δ 0 smaller than δ 180). No θ12/θ13 windows were relayed, so these are shifts, not window fractions.

## Interpretation

**Shows (rigorous, A and B identities).** A 4D operator built from the fourth mass state is inert on E exactly. The one non-inert 4D object, the compression Q_act, has median 16–23× the ε-term norm at m4² = 1 eV² (5–95%: 0.8–54×) and sets an E-frame (eigenvector P_E u4), but it changes no measured element, and H_e(4) orients E only through the undefined x. U_s2 = 0 is the exact condition for P_E u4 ∥ ν₃.

**Shows (exploratory, Monte Carlo).** If that frame is read as θ23′, it lands in the NuFIT 3σ window at 0.57–1.03 of the random-frame rate (random ≈ 0.09–0.11, roughly the window width over the θ23 range), so no enrichment appears.

**Does not show.** Nothing about complex phases (real U, δ ∈ {0°, 180°}); the PrGlo17 intervals as a uniform box are a choice (not a joint fit, and the literature values are summarising-tool relays); the η object (N = (1 − η/2)U) is not computed because its E-frame needs Y_ν, which is not supplied; the seesaw compression is not built. θ23′ is read from the label-level N columns, which at ε = 0 is not measurable.

**Verdict.** D4 fails as a data-fixed θ23 mechanism: (a) exactly for mass-state operators, (b) via the free x, and the operator that works as a frame-setter does not beat a random frame. The "alive" condition (a non-inert operator oriented by measured fourth-column elements with a null fraction above 2× random) is not met.

**Open questions for Chazz** (reworded, see Review edits item 1): *does a multi-state seesaw η (rank > 1) belong to the relational class, and does the theory define H_e on the sterile direction (x)?*

**Independent reproduction (validator-2, item #33; scope: the gate + PART A, per the lead's note; PART B and C4
not reproduced).** `validate-t4.py` (`run-2026-10-23-t4-validate.txt`, exit 0, all checks PASS) imports no
calculator code.

*Exact layer.* Sympy is not installed in the crew venv, so every identity is checked in exact rational
arithmetic. Rotations use Pythagorean-rational cos/sin and phases use unit Gaussian rationals, so each matrix is
exactly unitary and a residual is exactly 0 or not. Each identity is tested at 12 random rational points.

- **Gate (complex δ13, δ14, δ24).** Exactly 0:
  - U U† = U†U = 1;
  - the fourth-column moduli equal the closed form, with closure sum 1;
  - the reduction to an own closed-form PDG PMNS ⊕ 1;
  - N N† = 1 − |u4⟩⟨u4| and N†N = 1 − |s⟩⟨s|;
  - Tr N N† = 3 − Σ|U_a4|²;
  - the SBL amplitude at Δm21 = Δm31 = 0, P = 4|U_e4|²|U_μ4|² sin²(φ4/2).
- **Gate, finite Δm.** Own draws with the same spec give 3.9e-5 / 2.4e-4 / 9.7e-4 / 1.6e-3 at L/E ≤ 0.2 / 0.5 / 1 /
  2 km/GeV, against the capture's 4.9e-5 / 3.2e-4 / 1.1e-3 / 1.3e-3. These are maxima over random draws, so they
  agree within the pre-set factor 2.
- **PART A (real case).** Exactly 0:
  - A1: P_E Q4 P_E = 0.
  - A2: columns 1 and 4 are unchanged under the 2–3 rotation, and (U_s2, U_s3) rotates by R(t). The label-level
    |N_μ3/N_τ3| changes, which is an exact inequality at 12 of 12 points.
  - A3/C1: Tr(H_e(4)H_ν(t)) = K0 + (d/2)(−D cos 2t + 2h₂₃ sin 2t) exactly. This is the record's
    const − (d/2) Amp cos 2(t + ψ₀) with ψ₀ = ½ atan2(2h₂₃, D), and **the minus sign is confirmed** in the
    convention ν₂(t) = c ν₂ − s ν₃. There is no cos 4t term.
  - D = D0 + x(s₂² − s₃²) and h₂₃ = h0₂₃ + x s₂s₃.
  - The x-slope condition for constant ψ₀, h0₂₃(s₂² − s₃²) − D0 s₂s₃ = 0, is identically minus the condition
    that s is an eigenvector of h0. So "s = 0 or s an eigenvector of h0" is exactly the condition (ψ₀ constant
    mod 90°; constant outright for the same-sign eigenvector). For generic s, ψ₀ moves (12 of 12).
  - C2: words in P_1, P_4 are scalar on E, n = 3..6.
  - C3: the active projector onto span(n₂, n₃) is unchanged.

*Float layer (own builder and sampler, seed 33).*
- **Null region.** The 200000-draw box reproduces the sampled |U_a4|² to 5.6e-17, and its edges are the record's
  literature-table PrGlo17 3σ intervals (0.011–0.032, 0.0016–0.0051, 0–0.071). It matches the stated inputs.
- **x-leverage.** |ψ₀(x = 10 m_τ²) − ψ₀(0)| has median 3.82°, 90% 13.08° and max 16.60° over 200000 draws. The
  capture's 2000-draw values are 4.11° / 12.98° / 16.31°. The capture lies inside the 5–95% spread of a 2000-draw
  estimate, which is [3.49, 4.24] for the median and [12.91, 13.22] for the 90% quantile, so the difference is MC
  noise.
- **C5.** A random complex-Hermitian η compresses non-scalar in all 5000 draws, with eigenframe angle 13–76° (5–95%).

**Finding (x scale).** The pre-registration scans x over [0, 5] eV². The run scans x in units of m_τ² (0–10 m_τ²),
a change from the pre-registration that the record does not state. At the pre-registered scale the leverage
vanishes. From the validated closed form for dψ₀/dx, |ψ₀(5 eV²) − ψ₀(0)| has median 8.6e-19° and max 5.1e-18°. A
1° median shift needs x ≈ 1.8 m_τ² (linear order). The structural (b) failure stands, since x is undefined and
ψ₀ depends on it for generic s. The quoted magnitude ("median 4.1°") holds only if H_e(4)'s sterile entry is of
order m_τ² or larger, which is a choice and not an input. Logged with the existing open question for Chazz:
*does the theory define H_e on the sterile direction (x), and at what scale?*

## Disclosures (item #46, calculator-5)

1. **x scale deviates from the pre-registration.** The pre-registration scans x over [0, 5] eV²; the run scanned x in
   units of m_τ² (0, 0.1, 1, 10 m_τ², and the PrGlo17-box x-leverage at 0 vs 10 m_τ²), without saying so at the time. The
   validator's independent run (7833e0b) finds that at the registered eV² scale ψ₀ moves by ~1e-18°, and that a 1° shift
   needs x ≈ 1.8 m_τ². The "median 4.1° (90% 13.0°, max 16.3°) over x = 0..10 m_τ²" in the results is therefore a function of
   the chosen scale (x up to 10 m_τ² ≈ 3e7 MeV²), not a bound. What stands structurally: ψ₀ depends on x through
   D = D0 + x(|s₂|² − |s₃|²) and h₂₃ = h0₂₃ + x s₂s₃, and is x-independent only at s = 0 or s an eigenvector of h0.
2. **PART B numbers are not validated by a second route.** The validator's scope was the gate and PART A (the lead's
   trimmed scope). The ‖Q_act‖/‖ε-term‖ ratios (median 16–23× at m4² = 1 eV²; 5–95%: 0.8–54×), the 3σ-window fractions
   (A3 0.0756–0.0999, A2 0.0524–0.1040, random 0.0927–0.1066; ratios 0.57–1.03), and the θ₁₂′/θ₁₃′ shifts rest on my
   run alone. PART A (A1–A3, C1–C3, B2, B3 identities) was reproduced in exact arithmetic by the validator.

## Review edits (item #50, from adversary-4's challenge `R1-T4-challenge`; captures untouched)

Citations below come from the challenge and are **unfetched**; they are marked (unverified).

1. **η in 3+1.** By the gate's own identity N N† = 1 − |u4⟩⟨u4| (exact), with N = (1 − η/2)·U_unit and η Hermitian, the polar decomposition gives
   1 − η/2 = (N N†)^{1/2}, so η = 2(1 − √(1 − |u4|²)) |û4⟩⟨û4| ≈ |u4⟩⟨u4|: **rank one along u4**. Its compression on E is P_E u4 u4ᵀ P_E = Q_act/m4², so
   η's E-frame is exactly the Q_act frame PART B tested (eigenvector P_E u4). In 3+1 no Y_ν is needed. The Chazz question is reworded
   accordingly: *the 3+1 η adds nothing beyond Q_act; does a multi-state seesaw (rank > 1 η) belong in the relational class,
   and does the theory define H_e on the sterile direction (x)?* Verified numerically (`eta_rank_one.py`, `run-2026-10-23-eta.txt`, 4000 draws over 4 variants × 2 δ): (N N†)^{1/2} equals 1 − η/2 with the closed-form η to 3.6e-15 (target 1e-12); η is rank one (σ₂/σ₁ ≤ 2.6e-16); P_E η P_E ∝ the Q_act compression to 3.8e-14. This closes the 3+1 half of the η question (manager-adopted); the rank > 1 seesaw half stays with Chazz.
2. **x and the natural H_e(4).** For a gauge singlet with no charged partner the structure-given extension is H_e ⊕ 0, i.e. x = 0
   (a reading, Chazz can overrule). At x = 0 ψ₀ is definite and set by H_e and the sterile content of E, a functional of (H_e, H_ν) in 4D;
   (b) would then rest on T0's relational-class result, not on x being free. This is recorded as the **alternative reading**, not a new verdict: D4 fails (b) either way (x free: ψ₀ depends on x; x = 0: T0). The x scan stays a sensitivity illustration only.
3. **PART B is a consistency check, not a scored test.** θ₂₃′ is read from label-level N columns (not measurable at ε = 0),
   and the same picked frame moves θ₁₃′ by +7.6 to +19.1° (median, option A3) against data θ₁₃ ≈ 8.5°. If the labels are physical the frame is excluded by θ₁₃
   regardless of θ₂₃′; if not, a window score compares a label to data. The 2×-random threshold therefore decides nothing. The A2/random = 0.57–0.63 deficit at δ = 180 in every variant is a structured feature, not interpreted here.
4. **Operators.** C5 already shows any Hermitian operator that is not a function of H_ν orients E with its own frame, so (a) is not the obstruction
   for general operators; the question is which operator is *measured*. Candidates named by the challenge, acting on propagation rather than the vacuum frame and bounded near zero
   (matter NSI ε_αβ; the non-unitarity-induced zero-distance terms; degenerate with the θ₂₃ octant): cite once verified (unverified).
5. **The PrGlo17 box** is an exploratory non-null region: that fit is in appearance/disappearance tension (Dentler et al. 2018, unverified) and its |U_τ4|² edge 0.071 exceeds the IceCube 2024 range quoted in the pre-registration (0.035–0.057).
   PART B magnitudes depend on the box.
6. **PART A is standard 3+1 non-unitarity bookkeeping** (N N† = 1 − |u4⟩⟨u4|, the SBL limit, the four-column parametrization; Antusch et al. hep-ph/0607020 and
   Fernández-Martínez et al. hep-ph/0703098, unverified). A1 is the one-line statement that a projector orthogonal to E vanishes on E; A2 is the T0 frame-label fact in 4D.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-fourth-direction/fourth_direction_gate.py
python3 calculations/theta23-fourth-direction/t4_question.py   # loads R, U4 from the gate and NUFIT from theta23-harmonic-label (AST)
```

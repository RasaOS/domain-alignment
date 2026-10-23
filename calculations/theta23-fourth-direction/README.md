---
topic: theta23-fourth-direction
title: "3+1 fourth direction (R1-T4, candidate D4): does the exact 3+1 apparatus hold before any flavor question is asked?"
question: "GATE (item #31): is the 3+1 unitary parametrization U = R34 R24 R14 R23 R13 R12 unitary with the fourth-column closure |U_e4|^2+|U_mu4|^2+|U_tau4|^2+|U_s4|^2 = 1; is the active 3x3 block N non-unitary with N N† = 1 − |u4><u4| to 1e-12; and does the full four-flavour P(ν_μ→ν_e) reduce to 4|U_e4|^2|U_μ4|^2 sin^2(Δm41^2 L/4E) in the SBL limit? The T4 question is not run."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #31 / R1-T4)
authors: [CKR (direction), calculator-5 (implemented)]
status: ongoing (gate complete; T4 question pre-registered, run pending)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [fourth_direction_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [unitarity of a product of unitary rotations; fourth-column closed form (s14, c14 s24, c14 c24 s34, c14 c24 c34) from R34 R24 R14 acting on e4; reduction to the standard PDG 3x3 PMNS when s14 = s24 = s34 = 0; row/column unitarity of U ⇒ N N† = 1 − |u4><u4|; the SBL two-term amplitude identity (3-flavour phases = 0 ⇒ P = 4|U_α4|^2|U_β4|^2 sin^2)]
verdict: "Gate passed; T4 question pending."
canon: [files/R1-plan.md 'T4 = D4' (gate spec); no content/ change]
register: rigorous (exact algebra checked numerically at 1e-15 to 1e-12); the gate-(iv) literature table is empty and is not computed here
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

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-fourth-direction/fourth_direction_gate.py
```

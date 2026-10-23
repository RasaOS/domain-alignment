---
topic: theta23-fourth-direction
title: "3+1 fourth direction (R1-T4, candidate D4): does the exact 3+1 apparatus hold before any flavor question is asked?"
question: "GATE (item #31): is the 3+1 unitary parametrization U = R34 R24 R14 R23 R13 R12 unitary with the fourth-column closure |U_e4|^2+|U_mu4|^2+|U_tau4|^2+|U_s4|^2 = 1; is the active 3x3 block N non-unitary with N N† = 1 − |u4><u4| to 1e-12; and does the full four-flavour P(ν_μ→ν_e) reduce to 4|U_e4|^2|U_μ4|^2 sin^2(Δm41^2 L/4E) in the SBL limit? The T4 question is not run."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #31 / R1-T4)
authors: [CKR (direction), calculator-5 (implemented)]
status: ongoing (gate complete; T4 question pending the lead)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [fourth_direction_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [unitarity of a product of unitary rotations; fourth-column closed form (s14, c14 s24, c14 c24 s34, c14 c24 c34) from R34 R24 R14 acting on e4; reduction to the standard PDG 3x3 PMNS when s14 = s24 = s34 = 0; row/column unitarity of U ⇒ N N† = 1 − |u4><u4|; the SBL two-term amplitude identity (3-flavour phases = 0 ⇒ P = 4|U_α4|^2|U_β4|^2 sin^2)]
verdict: "Gate passed; T4 question pending."
canon: [files/R1-plan.md 'T4 = D4' (gate spec); no content/ change]
register: rigorous (exact algebra checked numerically at 1e-15 to 1e-12); the gate-(iv) literature table is empty and is not computed here
---

# T4 (D4 3+1 fourth direction): gate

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

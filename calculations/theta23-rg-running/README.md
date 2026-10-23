---
topic: theta23-rg-running
title: "Does one-loop RG running from a μ–τ-symmetric seed (SM / MSSM) fix θ₂₃ − 45° by data, scorable against NuFIT 6.0? (R1-T1, candidate D1)"
question: "From a μ–τ-symmetric m_ν at the seesaw scale, does one-loop running of the Weinberg operator κ to M_Z (SM; MSSM, tan β ∈ {5,10,30,50}) generate a θ₂₃ − 45° whose sign is fixed by data and whose size reaches NuFIT 6.0 at allowed Σm_ν, and does it pass criteria (a)–(e) of R1-plan with E = ν₂–ν₃ lifted?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-2, item #8 / R1-T1)
authors: [CKR (direction), calculator-2 (implemented)]
status: complete
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [rg_running.py, validate-rg-running.py]
runs: [run-2026-10-23.txt, run-2026-10-23-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: [Antusch–Kersten–Lindner–Ratz, NPB 674 (2003) 401, hep-ph/0305273: Eq. (10) dθ₂₃/dt, Eq. (8) dθ₁₂/dt, Eq. (15c) dm₃/dt at θ₁₃=0 to <1e-6 relative; Eq. (9) dθ₁₃/dt with its O(θ₁₃) remainder vanishing linearly (2.8e-4 at θ₁₃=1e-6 rad); one-loop gauge running vs the closed form 1/g²(t) (<1e-9); the ODE for κ vs its exact solution E κ₀ E (<1e-8); the universal α term factors out of the angles (<1e-9°); paper Eqs. (19)–(20) magnitudes (within 25%)]
verdict: "Fails as a data-fixed θ₂₃ mechanism, scoped to one-loop running below the lightest seesaw scale from a μ–τ permutation-symmetric seed (PDG rephasing). SM leg: the sign is fixed by data. dθ₂₃/dt (running up) has sign −sign(C)·sign(Δm²_atm), so θ₂₃(M_Z) − 45° has sign +sign(C)·sign(Δm²_atm) (corrected #12; run-2026-10-23-validate.txt), and C = −3/2 gives NO the lower octant. The size is about three orders too small: |Δθ₂₃| ≤ 0.0026° within ΛCDM-allowed Σm_ν, against NuFIT 6.0 3σ θ₂₃ ranges spanning several degrees (NO IC19 41.0–50.5°). MSSM leg (C = +1, NO upper octant): the sign is a model input, not mixing-angle data. The size reaches the NO-IC19 1σ window [+2.6, +4.2]° only at tan β = 50 with Σ = 0.12 eV (23/64 phase points), the most collider-constrained tan β with the loosest cosmology bound. Under DESI DR1/DR2 it tops out at +2.03° / +1.79°. Threshold effects (seesaw or SUSY) enter through Y_ν, whose orientation is not data, so they fail criterion (b) by construction. Consistency check, known: the permutation seed has θ₁₃ = 0, and running reaches at most θ₁₃(M_Z) = 1.78° against the measured 8.5°."
canon: [drew from content/framework/flavor-alignment.md §4 (v0.20.1 restatement) via files/R1-plan.md criteria; no content/ change]
register: rigorous (numerical; gate-validated against the paper's analytic RGEs) for the running and the angle/sign results; the test design (μ–τ seed, E = ν₂–ν₃, null, criteria (a)–(e)) is the manager's operationalization (R1-plan.md), not canon; the M_Z coupling inputs are transcribed literature values, not re-fetched
---

# Does one-loop RG running from a μ–τ-symmetric seed fix θ₂₃ − 45° by data?

## Question

R1-plan T1 (candidate D1, RG scale). The no-go (paper v2) leaves the ν₂–ν₃
orientation free in the ε → 0 limit. D1 asks whether a scale (the seesaw scale)
plus Standard Model or MSSM running supplies the missing orienting operator.
The operator is Q = C Y_e†Y_e in κ's one-loop RGE. The running starts from a
μ–τ-symmetric m_ν (θ₂₃ = 45°, θ₁₃ = 0) at M₁ and goes down to M_Z.

Written before the run (R1-plan.md, T1). The candidate is **refuted if** |Δθ₂₃| from running is far
below the data width at allowed Σm_ν, **or** its sign is set by a free choice
(phases, tan β) rather than data. Pass criteria (a)–(e) are those of R1-plan "Reshape after T0", with
E = the ν₂–ν₃ pair lifted to its data value. The solar pair (R2a) is reported too.
**Null:** random μ–τ-breaking seeds of matched norm at the high scale.

## Method

`rg_running.py` (numpy + scipy, deterministic, rng seed 20261023).

- **RGE.** Antusch et al. Eq. (3): 16π² dκ/dt = C(Y_e†Y_e)ᵀκ + Cκ(Y_e†Y_e) + ακ, with C = −3/2 (SM)
  and +1 (MSSM) [Eq. (4)]. The basis has Y_e diagonal, and κ = U* D U† with
  U = V(θ₁₂,θ₁₃,θ₂₃,δ)·diag(e^{−iφ₁/2}, e^{−iφ₂/2}, 1) [Eq. (6), App. B]. Y_e†Y_e is diagonal, so
  the exact one-loop solution is κ(M_Z) = E κ(M₁) E with E = diag(exp(−J_f)) and
  J_f = ∫ C y_f² dt/16π² (gate C checks this against solve_ivp). α is flavor-universal, so it
  rescales all masses and leaves angles alone (gate B). Masses at M_Z are therefore matched on κ
  with α factored out.
- **Couplings.** One-loop g₁ (GUT normalization), g₂, g₃, y_t, y_b, y_τ. SM runs from M_Z up to M₁
  (SM case) or up to M_SUSY = 1 TeV, the paper's choice. MSSM runs above M_SUSY with
  y_τ,b → y/cos β and y_t → y/sin β at M_SUSY. y_e and y_μ are held at a fixed ratio to y_τ.
  The M_Z inputs are α_em⁻¹ = 127.95, sin²θ_W = 0.2312, α_s = 0.1181, and running masses
  m_t, m_b, m_τ = 172.1, 2.89, 1.746 GeV. These were transcribed from Xing–Zhang–Zhou 2008
  (arXiv:0712.1419), not re-fetched; PART 5 gives the sensitivity.
- **Seed and shooting.** At M₁ (1e14 GeV; PART 2 scans 1e10–1e16) the seed is μ–τ permutation-symmetric
  (PDG rephasing: m_μμ = m_ττ, m_eμ = −m_eτ): θ₂₃ = 45°, θ₁₃ = 0, Majorana phases φ₁, φ₂ on an 8×8 grid (0–315°, step 45°).
  fsolve finds (m₁, m₂, m₃, θ₁₂) at M₁ such that at M_Z the masses equal data
  (m_lightest, Δm²₂₁ = 7.49e-5, and Δm²₃₁ = +2.534e-3 for NO or Δm²₃₂ = −2.510e-3 for IO)
  and θ₁₂ = 33.7°. Points with residual > 1e-8 are dropped and counted.
  The mass cases are m_lightest = 0, and Σ = 0.12 / 0.072 / 0.064 eV
  (Planck18+BAO / DESI DR1+CMB / DESI DR2+CMB; brentq). The KATRIN-only regime is a separate
  column: m_lightest = 0.2 eV and m_β = 0.45 eV.
- **Outputs.** θ₂₃(M_Z) − 45°, θ₁₃(M_Z), and the solar-pair shift θ₁₂(M₁) − θ₁₂(M_Z) (R2a).
  Criteria (a)–(c) use Q on E₂₃ = span(ν₂,ν₃) and E₁₂ = span(ν₁,ν₂) in the M_Z mass basis, plus
  the RG-induced rotation inside each pair.
- **Nulls (unmatched, θ₂₃-only, phases (0,0)).** N = 2000 random complex-symmetric μ–τ-permutation-odd matrices A,
  with ‖A‖/‖seed‖ matched to ‖odd(κ_RG(M_Z))‖/‖κ_RG(M_Z)‖. Only the norm is matched: draws are not re-shot to the
  data masses, Δm² or θ₁₂, and only d23 is scored, not θ₁₃. The symmetry is the **μ–τ permutation (PDG rephasing)**,
  the swap combined with τ → −τ (the code's name "mu-tau reflection" is a misnomer). It is not the Harrison–Scott
  μ–τ reflection, which is the swap combined with complex conjugation and is T2's object. The PDG-convention seed
  is invariant under the permutation; the seed's odd part is ≤ 2.1e-16 (capture, column
  odd(M1)). **null-R** puts A in place of the running (seed + A, no RG). **null-A** adds A to the
  running (seed + A, then the same RG).

## Ground truth & validation

All gates pass before any novel number (capture, GATE A–E, "ALL GATES: PASS").

| gate | check | result |
|---|---|---|
| A | one-loop g_i(1e16 GeV) vs closed form 1/g² = 1/g₀² − 2bt/16π² (SM, MSSM) | 3.1e-13, 2.3e-13 (tol 1e-9) |
| B | angles with α vs without α; mass ratio vs exp(αT/16π²) | 1.4e-14°, 9.7e-15 (tol 1e-9) |
| C | solve_ivp κ ODE with running y_τ(t) vs exact E κ₀ E (SM; MSSM tan β = 50) | 2.9e-13, 1.8e-10 (tol 1e-8) |
| D | Eq. (8) dθ₁₂/dt, Eq. (10) dθ₂₃/dt, Eq. (15c) dm₃/dt at θ₁₃ = 0; 40 random points (m₁, θ₁₂, θ₂₃, φ₁, φ₂, δ), C = −3/2 and +1 | max rel. dev. 9.3e-8, 3.1e-9, 5.8e-10 (tol 1e-6) |
| D | Eq. (9) dθ₁₃/dt as θ₁₃ → 0 (step h = 10θ₁₃, since δ̇ ∝ 1/θ₁₃) | 2.35e-2 / 2.40e-3 / 2.82e-4 at θ₁₃ = 1e-4 / 1e-5 / 1e-6 rad: linear (ratio test 1.8e-2, tol 0.05) |
| E | paper Eqs. (19)–(20): 3y_τ²/64π² ≈ 0.5e-6; y_τ²/32π² ≈ 0.3e-6 ×(1+tan²β) | 4.785e-7 (4.3%), 3.190e-7 (6.3%) |

At θ₁₃ = 8.5° (m₁ = 0.05, phases 0) the numerical dθ₂₃/dt is 1.002598 × Eq. (10), the size of
the formula's O(θ₁₃) term. The paper's own qualitative statement is that in the MSSM with a normal
spectrum θ₂₃ decreases with increasing energy. The run reproduces it: θ₂₃(M_Z) > 45° in every MSSM
NO row.

A first draft of gate D used a fixed step h = 1e-3 for Eq. (9). It "failed" at θ₁₃ = 1e-6, but the
cause was the step, not the formula: δ runs as 1/θ₁₃, so the step must be small compared with θ₁₃.
The committed gate uses h = 10θ₁₃ and shows the linear remainder.

## Key results

All from `run-2026-10-23.txt`. d23 := θ₂₃(M_Z) − 45°. Targets from the relayed NuFIT 6.0 values: NO IC19 w/o SK
+3.5° (1σ window [+2.6, +4.2]°), NO IC24 w/ SK −1.7°, IO IC19 +3.6°.
NuFIT 6.0 θ₂₃ **3σ ranges** (arXiv:2410.05380v2 Table 1, as read by the flavor-obstruction-paper crew; relayed,
not fetched here): NO IC19 w/o SK 41.0–50.5°, NO IC24 w/ SK 41.3–49.9°, IO IC19 41.4–50.6°, IO IC24 41.5–49.8°.
The central values (48.5 / 43.3 / 48.6 / 47.9°) are
those in the paper crew's transcription `analysis/data/nufit6_central.csv` (flavor-paper worktree).

**Running strength** J_τ = ∫C y_τ² dt/16π², M₁ = 1e14: SM −2.80e-5; MSSM tan β = 5 / 10 / 30 / 50:
+3.32e-4 / +1.31e-3 / +1.28e-2 / +4.55e-2.

**Sign.** NO: SM gives d23 < 0 and MSSM d23 > 0 at every converged phase point. IO: SM +, MSSM −.
Within one model and ordering the sign never flips over phases, tan β, masses or M₁.

**Size, NO, M₁ = 1e14, range over the 64 phase points** (PART 1/6):

| model | Σ = 0.12 | Σ = 0.072 | Σ = 0.064 | m_light = 0 | KATRIN m_β = 0.45 (converged pts) |
|---|---|---|---|---|---|
| SM | −0.0026 … −0.0002 | −0.0012 … −0.0005 | −0.0011 … −0.0006 | −0.0010 … −0.0006 | −0.263 … −0.000 |
| MSSM tb 5 | +0.003 … +0.031 | +0.006 … +0.015 | +0.007 … +0.013 | +0.008 … +0.012 | +0.000 … +3.12 (62/64) |
| MSSM tb 10 | +0.012 … +0.121 | +0.024 … +0.058 | +0.027 … +0.051 | +0.030 … +0.048 | +0.000 … +12.66 (54/64) |
| MSSM tb 30 | +0.11 … +1.18 | +0.24 … +0.57 | +0.27 … +0.50 | +0.29 … +0.47 | +0.001 … +19.6 (12/64) |
| MSSM tb 50 | **+0.40 … +4.21** | +0.84 … +2.03 | +0.96 … +1.79 | +1.04 … +1.67 | +0.005 … +4.29 (4/64) |

- Points in the NO-IC19 1σ window, ΛCDM-allowed: only MSSM tan β = 50, Σ = 0.12, **23/64**.
  None at Σ = 0.072 or 0.064, at any tan β.
- **θ₁₃(M_Z)**, all cosmology-allowed NO points (all models, phases): **max 1.78°** vs data 8.5°. The
  max inside the window is 1.78°. Points that are in the window and have θ₁₃ ≥ 8.5° under ΛCDM: **0**.
  In the KATRIN-only regime there are 2 such points (MSSM tb 30, m_light 0.2, θ₁₃ up to 9.25°).
  There the running is no longer small: θ₁₃ reaches 84.9–87.2° and shooting fails at most phase points.
- **M₁ scan** (PART 2, phases 0, Σ = 0.12): MSSM tb 50 d23 = +2.64 / +3.43 / +4.21 / +4.99° at
  M₁ = 1e10 / 1e12 / 1e14 / 1e16. SM: −0.0017 … −0.0030°.
- **Solar pair (R2a)**, θ₁₂(M₁) − 33.7°, MSSM tb 50: Σ = 0.12 −18.8 … +0.03°; Σ = 0.072 −3.4 … −0.1°.
  Inside-pair rotation at phases 0, Σ = 0.12 (PART 3): (ν₁,ν₂) **18.77°** vs (ν₂,ν₃) **3.57°**
  (tb 50). For tb 10 the values are 0.86° vs 0.10°, and for SM 0.019° vs 0.002°.
- **Criteria (PART 3).** (a) Q|_E is rank 1: split/max = 0.9950–0.9967 on E₂₃ and 1.000 on E₁₂, so
  not ∝ 𝟙. (b) Q's flavor eigenvector is e_τ, set by the charged-lepton mass ordering. Its sign
  is C, which is set by the model choice.
- **Null (PART 4; unmatched norm-null, θ₂₃ only, phases (0,0))**, NO. null-R (random breaking in place of RG): P(d23 > 0) = 0.494–0.525 in
  every row, against the RG's fixed sign. The fraction of null-R at least as close to +3.5° as the
  RG, Σ = 0.12: tb 50 **0.103**, tb 30 0.000, tb 5/10 0.000, SM 1.000. The SM's RG shift is ≈ 0, so
  every null ties it. null-A (RG + random) keeps the RG's sign: P(d23 > 0) = 1.000 for MSSM Σ = 0.12.
- **Inputs (PART 5)**, MSSM tb 50, Σ = 0.12: m_t ±10% → d23 +4.34 / +4.11; m_b ±10% → +4.49 / +4.01;
  M_SUSY 3 TeV → +4.01 (nominal +4.21). SM: m_t ±10% → −0.0028 / −0.0024.

## Interpretation

**What the numbers show.**

1. *Sign.* Eq. (10)'s bracket is positive definite, so sign(dθ₂₃/dt) = −sign(C)·sign(Δm²_atm).
   This is gate-validated to 3e-9, and the run confirms it at every point. Given the ordering,
   the octant is fixed by C, i.e. by SM vs MSSM. Phases and tan β change only the size. The
   (Wording fixed in #12: this is the sign of dθ₂₃/dt with t = ln μ up. θ₂₃(M_Z) − 45° is reached
   running down, so sign(θ₂₃(M_Z) − 45°) = +sign(C)·sign(Δm²_atm); the validator capture
   run-2026-10-23-validate.txt confirms the octants at every converged point. The captures are unchanged.)
   plan's refutation clause names "phases / tan β" as free choices. The sign survives that
   clause literally. **SM leg:** C = −3/2 and sign(Δm²_atm) are data other than mixing angles, so the sign is
   data-fixed (NO → lower octant) and criterion (b) passes. **MSSM leg:** the sign follows C = +1, which is a
   model input, not mixing-angle data.
   The two NuFIT 6.0 NO fits relayed to us also disagree on the octant: IC19 w/o SK gives 48.5°
   (MSSM side) and IC24 w/ SK gives 43.3° (SM side). The octant is therefore not a settled data
   target either.
2. *Size.* The SM is negligible (|d23| ≤ 0.0026° at Σ ≤ 0.12). That is about three orders of magnitude below the
   3σ ranges' widths, so the SM leg is refuted by size under any width, at one loop below the seesaw scale. The MSSM reaches the IC19 1σ window
   only at tan β = 50, Σ = 0.12 eV, and favourable Majorana phases. Under either DESI bound it falls
   short (max +2.03° / +1.79°). The size scales with the free inputs tan β and M₁: +2.64 → +4.99°
   over M₁ = 1e10 → 1e16 at tb 50. Against the plan's clause ("far below the 3σ width", R1-plan), MSSM rows with
   tan β ≥ 30 (+0.11 … +1.18° at tb 30, Σ = 0.12; up to +4.21° at tb 50) are **not** far below the 41.0–50.5° NO IC19 3σ range. The
   MSSM leg is therefore refuted by the sign clause (C is a model input), not by size. tan β = 50 is the corner
   most constrained by LHC H/A → ττ searches (adversary-2, from memory, not fetched).
3. *θ₁₃ — consistency check, known.* The μ–τ permutation seed has θ₁₃ = 0 by construction. Running generates at most 1.78° under ΛCDM,
   against the measured 8.5°. No ΛCDM-allowed point that matches θ₂₃ reaches the measured θ₁₃. As a
   complete high-scale theory, "exact μ–τ permutation + running" is excluded by θ₁₃, independently of θ₂₃.
   This is prior literature (radiative θ₁₃ from zero, AKLR Eq. (9); Xing–Zhao review arXiv:1512.04207, cited from
   memory by adversary-2). Prior art for radiative breaking of the μ–τ *reflection* (θ₂₃ off 45° and δ off ±90° at
   the EW scale, MSSM numerics): Ye-Ling Zhou, "μ–τ reflection symmetry and radiative corrections", arXiv:1409.8600
   (2014), as relayed by the manager (#24) and not opened here. It is scoped to the permutation seed. It says nothing about the Harrison–Scott
   reflection seed (θ₂₃ = 45°, δ = ±90°, θ₁₃ free), which is T2's object and was not run here.
4. *Criteria.* (a) passes, since Q|_E is rank 1. (b) passes partly: Q's direction e_τ is
   charged-lepton data, but its sign is model choice. On (c), the RG rotates the whole eigenframe,
   and it rotates the solar pair more than the atmospheric pair (18.77° vs 3.57°, tb 50); it does
   not single out the ν₂–ν₃ splitting frame. (d) is not met as R1-plan defines it (same masses, matched
   functional class). The PART 4 null is an unmatched norm-null that scores θ₂₃ only at phases (0,0). Its
   P(d23 > 0) ≈ 0.5 against a fixed RG sign is automatic for any fixed-direction operator, so it carries no
   information on sign. At the one allowed configuration that reaches the window, 10.3% of norm-matched random
   breakings land as close; that is not mass-matched and not joint with θ₁₃. (e) fails: there is a
   number, but it lands in the window only for a tuned subset of free inputs and with θ₁₃ wrong.

**Verdict:** fails as a data-fixed θ₂₃ mechanism, at one loop below the lightest seesaw scale. SM leg: the sign
is data-fixed and the size is about three orders too small. MSSM leg: the sign is a model input, and the size
reaches 1σ only at tan β = 50 with Σ = 0.12. The direction (e_τ) comes from data. The θ₁₃ shortfall of the
permutation seed is a known consistency check, not a D1 result.
Orienting the solar pair more strongly than the atmospheric pair is recorded as a finding, as
R1-plan asks.

**What the numbers do NOT show.**

- Scope: one loop, below the lightest seesaw scale. Threshold effects (running between heavy-singlet thresholds,
  where Y_ν†Y_ν enters κ's RGE; tan β-enhanced SUSY thresholds) act through Y_ν or SUSY spectra whose orientation
  is not data. They therefore fail criterion (b) by construction, and they can change both size and sign
  (AKLR-Schmidt hep-ph/0501272, Chun–Pokorski hep-ph/9912210; both cited from memory by adversary-2, not
  fetched). The 0.0026° is not an SM bound beyond this scope.
- Nothing beyond one loop. There are no SUSY threshold corrections (tan β-enhanced y_b, y_τ
  corrections are ignored) and no running above M₁ or between seesaw thresholds. The
  type-I seesaw-threshold effects, which Antusch et al. treat in later work, can be larger than
  the below-threshold running and are not modeled here.
- No θ₁₃ uncertainty. The 3σ θ₂₃ ranges (Key results) were added after the run as relayed literature values.
  The run's window count uses the relayed 1σ only.
- No δ_CP target. δ at M_Z is generated by running and not reported or scored.
- The KATRIN-only rows with tan β ≥ 30 are not physics conclusions. Running there is O(1)
  (θ₁₃ reaches 84.9–87.2°) and most shooting fails; they show only that the one-loop map is non-perturbative
  in that corner.
- This tests D1 under the manager's operationalization (μ–τ seed, E = ν₂–ν₃, this null). It does
  not test a non-μ–τ high-scale structure plus running.

## Canon disposition

No `content/` change. The result bears on candidate D1 of the R1 battery only. Nothing in
`content/framework/flavor-alignment.md` §4 (v0.20.1 restatement) claims RG running fixes θ₂₃, so no
canon sentence is contradicted. Any mention of D1's outcome in canon goes through the lead and
Chazz's ruling (R1-plan, C1).

## Independent reproduction

Validator, item #10: `validate-rg-running.py` → `run-2026-10-23-validate.txt` (exit 0, every check PASS).

**Different route.** The couplings use my own one-loop β functions and a fixed-step RK4 (not solve_ivp):
up to M₁, then down again together with a full 3×3 κ (complex). κ(M_Z) is the RK4 transport, not the exact
E κ E: transporting a unit matrix gives the transfer factors F_ij, and κ(M_Z) = F ∘ κ(M₁). α is dropped. The
shooting uses least_squares in log-mass variables; at m_light = 0 the lightest seed mass is fixed at 0 and only
3 unknowns are solved. Angles come from κκ†. The null uses my own μ–τ permutation (PDG rephasing) and RNG (seed 7, N = 4000).
Shared by construction: the M_Z inputs as transcribed, C = −3/2 / +1, the seed and phase convention, and the
relayed NuFIT / cosmology numbers.

**Gate checks.**
- Gauge running vs the closed form: 6.7e-16 (SM) and 3.1e-15 (MSSM).
- Eq. (19)/(20) prefactors: 4.7851e-07 and 3.1901e-07, the same as the capture.
- J_τ = −ln F_ττ/2 agrees with the capture to ≤3.6e-5 relative for SM and tan β = 5/10/30/50. The capture is
  printed to 5 s.f.; tolerance 1e-4.
- F_ij = √(F_ii F_jj) to 2.9e-13, which confirms the E κ E structure independently.
- Halving the step changes F by 9.5e-14.
- The seed is μ–τ-permutation-even to 0.0.

**Results (64-point phase grid, M₁ = 1e14).**
- All 64 points converge in every NO case; IO at m_light = 0, tan β ≥ 30 converges at 63/64.
- (3) SM, NO: max |d23| = 0.00259° (capture 0.0026).
- (4) MSSM tan β = 50, Σ = 0.12: d23 = +0.4020 … +4.2125°, with **23/64** points in [+2.6, +4.2]°. DESI DR1 /
  DR2 maxima: +2.0308° / +1.7860°.
- (5) Max θ₁₃(M_Z) over all ΛCDM-allowed NO points: **1.7847°**. For IO the maximum is 0.7989°.
- Every d23 range in the PART 1 table agrees to the printed 4 dp; the tolerance is 1e-3°.

**Null.** The null was actually run: the capture's PART 4 is 2000 draws per row, null-R and null-A. My null-R
at phases 0, Σ = 0.12 gives:

| model | P(d23 > 0) | capture | P(closer to +3.5 than the RG) | capture |
|---|---|---|---|---|
| SM | 0.487 | 0.512 | 1.000 | 1.000 |
| MSSM tan β = 30 | 0.499 | 0.524 | 0.000 | 0.000 |
| MSSM tan β = 50 | 0.504 | 0.510 | 0.111 | 0.103 |

All agree within 4σ binomial. The μ–τ seed's RG shift sits at +4.21°: a norm-matched (otherwise unmatched) random breaking reaches
it about 1 time in 10 and gets its sign right half the time.

**(2) Sign rule: the numbers agree, the formula as written does not.** At every converged point, NO gives SM −
and MSSM +, and IO gives SM + and MSSM −; this matches the capture. But d23 = θ₂₃(M_Z) − 45° is reached by
running *down*. The rule the record derives from Eq. (10) is for dθ₂₃/dt, −sign(C)·sign(Δm²_atm), and it
therefore gives sign(θ₂₃(M_Z) − 45°) = **+**sign(C)·sign(Δm²_atm). The literal statement in the verdict line
("the sign of θ₂₃ − 45° is fixed by −sign(C)·sign(Δm²_atm)") holds at 0 of the 1918 converged points. The
octant statements beside it (NO+MSSM upper, NO+SM lower) are correct. This is a wording slip in the verdict
line, and the Interpretation's dθ₂₃/dt statement is right. The record's verdict is otherwise reproduced. The
verdict line is left for the calculator or lead to correct.

Not independently checked: the M_Z coupling inputs (transcribed, shared), the NuFIT window and cosmology bounds
(relayed), PART 2/3/5 and the KATRIN rows (not re-run). The literature file `files/R1-T1-formulas.md` did not
exist when this ran, so the cross-check against literature-2's transcription is still open.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-rg-running/rg_running.py
python3 calculations/theta23-rg-running/validate-rg-running.py   # validator
```

Runtime about 6 s. The output is deterministic, and a second run reproduced the capture byte for
byte apart from the stamp lines.

**Record fix (#12, validator-3).** (1) The verdict line stated the dθ₂₃/dt sign rule as the sign of θ₂₃ − 45°; it is now
split into the two statements above. Octant statements (NO+MSSM upper, NO+SM lower) were already correct. No capture
was edited. (2) `files/R1-T1-formulas.md` (literature-2, #9) now exists. Cross-check of the record's citations against it:
Eq. (3) RGE, Eq. (4) C = −3/2 SM / +1 MSSM, Eq. (6) U = V·diag(e^{−iφ₁/2}, e^{−iφ₂/2}, 1), Eq. (8), (9), (10) all agree in
form with its transcription, as do the Δm²_atm = m₃² − m₂² convention and Eq. (19)/(20) as gate magnitudes. Two points do
not match or are not covered: the record says the phase convention is in "App. B" whereas the formulas file puts Eq. (6)
conventions in A.1–A.2 (pointer only, not checked against the PDF by me); the formulas file lists Eq. (15–18) generically
and does not transcribe Eq. (15c), so the record's Eq. (15c) dm₃/dt gate is not cross-checked by it. I did not re-read the
arXiv paper. Source of this check: reading the two texts side by side, not a committed run.

**Record edits (#14, validator-2; adversary-2 challenge `files/R1-T1-challenge.md`, all six items adopted by the
manager).**
1. The verdict is split into an SM leg and an MSSM leg.
2. The scope is "one loop, below the lightest seesaw scale"; threshold effects fail (b) by construction.
3. θ₁₃ is relabelled a known consistency check, scoped to the permutation seed.
4. "μ–τ reflection" is renamed μ–τ permutation (PDG rephasing).
5. The null is relabelled unmatched, θ₂₃-only, phases (0,0), and "(d) passes on sign" is struck.
6. The NuFIT 6.0 3σ θ₂₃ ranges are added (the paper crew's reading of Table 1).

No number changed and no capture was edited. "About three orders" is the manager's wording (item #14), comparing 0.0026° with
the several-degree 3σ ranges. The code (`rg_running.py`) still says "mu-tau reflection"; it was left untouched, because
editing the script would orphan its capture.

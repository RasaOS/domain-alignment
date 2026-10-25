---
topic: flavor-sector-modifications
title: "Do the labelled sector-difference modifications of R1-derivation Part 3 give a lepton flavor fit with zero (or one) continuous parameter?"
question: "Score every configuration of files/R1-derivation.md Part 3 (S1 gate, M1, M2, M3, M5, and the 1-param S2/S3/S5 variants) against NuFIT 6.0 3sigma and chi2 (+ lepton mass ratios where predicted): does any zero-parameter configuration survive with its family-wise p, and how do the 1-parameter ones compare with the lepton tier?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-5, item #14, R1)
authors: [CKR (direction), calculator-5 (Claude Opus 5.5)]
status: ongoing (pre-registration; results not yet run)
version-context: "corpus v0.27.1 -> none (lab provenance only)"
scripts: [sector_modifications.py]
runs: []
requires: [python3, numpy, scipy]
ground-truth: [TO FILL after run]
verdict: "TO FILL after run"
canon: [content/framework/spectral-triple.md sec 1 (D_F, flavor points {1,2,5}), :87 general fluctuation, sec 5 (det H), :229-234 J blocks; content/framework/flavor-alignment.md sec 1-3 (H_f, Theorem 1, A = aH_e + bH_nu); files/R1-derivation.md Part 3]
register: "exploratory (every configuration is a MODIFICATION, NOT CANON; gates are rigorous)"
---

# Do the labelled sector-difference modifications give a 0- or 1-parameter lepton fit?

**Every configuration scored here is a modification, not canon.** Canon states no mechanism that
makes two fermion sectors differ (`files/R1-derivation.md` Part 3 §3.2). Each configuration is a
labelled assignment from Part 3 §3.3/§3.4. None of them is a claim about what the theory says.

## Pre-registration (written and committed before any flavor number was computed)

### Inputs and rulings (lead, item #14 note, 2026-10-24)

- D_F(κ)_ij = κ^{|n_i − n_j|}, n = {1, 2, 5}, κ = 0.24 (`spectral-triple.md` §1).
- **C7 Higgs on the general fluctuation only** (`spectral-triple.md:87`; Part 3 §3.1): H_ij = c_ij (D_F)_ij,
  c Hermitian, zero diagonal. The direction u* extremises C = det H on Q = Tr H² = 1 over all 6 reals of c,
  computed numerically (ruling B; adversary obj 10 expects |H_ij| all equal, κ dropping out — reported as found).
  The single commutator `:91` gives det H ≡ 0 (gate only).
- **Ruling A:** M = D_F + r·H(u*). Canon fixes the direction only; the scale r is set by μ², c, λ. So every
  C7-based configuration is **1-parameter in r**. r is scanned on [−100, 100]; the r-curve and min χ² are reported
  with dof reduced by 1, in the 1-parameter section. Only C6-based configurations are 0-parameter.
- **Ruling C (assignment rule, fixed in advance; no assignment freedom):** charged leptons ordered by ascending
  |eigenvalue| → (e, μ, τ). Neutrinos: the pair with the smallest |m²| splitting is (ν1, ν2) with m2 > m1; the
  third is ν3; NO if ν3 is heaviest, else IO; scored against that ordering's NuFIT 6.0 rows. A point-diagonal sector
  has U = 𝟙 with generations in point order (1, 2, 5). Masses = |eigenvalues| of the (Hermitian) mass matrix,
  or √|eig| of a mass-squared matrix H_f = Y_f Y_f†.
- **Ruling D (M3):** κ_e = √(m_μ/m_τ) at M_Z (Huang–Zhou, `flavor-emergence-baseline/data`). κ_ν = √(m2/m3) with
  the **lightest neutrino massless (stated choice)**: NO, m2/m3 = √(Δm²21/Δm²31) at NuFIT 6.0 IC24 NO bfp.
  Sensitivity line (not scored): m1 at the NuFIT Σm_ν bound.
- **Ruling E (M5):** H_ν = m_D m_D† − (1/M) m_D P_n m_D^T (E2 as ruled; units with D_F entries O(1), v = 1),
  P_n the projector on flavor point |n⟩, n ∈ {1, 2, 5}, heavy scale M scanned on a log grid → **1-parameter**.
  m_D = D_F (C6 base) or D_F + rH(u*) (C7 base, then 2 parameters r, M). E1 dropped (invented). This E2 form is
  the ruled modification; it is not derived here from a 6×6 seesaw.
- **Ruling F (scoring):** χ² on θ12, θ13, θ23 with NuFIT 6.0 asymmetric 1σ (the σ on the model's side),
  + Δm²21/|Δm²3l| where the ν spectrum is predicted (σ by quadrature of the mean ± errors), + log10(m_e/m_τ),
  log10(m_μ/m_τ) at M_Z where the e spectrum is predicted (σ from Huang–Zhou errors in quadrature). δ reported
  (real matrices → 0 or π), not scored. Primary dataset IC24 (with SK-atm); IC19 also reported. 3σ box = NuFIT
  6.0 3σ ranges on all scored angles. Family-wise p = 1 − (1 − p_loc)^T with **T = the number of 0-parameter
  configurations actually scored** (recomputed, not 10); a separate family-wise p for the 1-parameter set.

The interpretation for S3 and S5 (not defined by the lead's rulings; my stated choices, labelled):

- **S5 (Theorem 1's angle):** neutrino Hermitian in the exact rank-one limit H_ν = m_D P_n m_D^T (rank 1, so a
  2-dim null eigenspace E; `flavor-alignment.md:35-37`), m_D = D_F; θ rotates the basis of E over [0, π)
  → 1 parameter. Charged leptons point-diagonal (U_e = 𝟙). Two massless ν → Δm²21 = 0; angles scored only.
- **S3 (alignment operator):** same H_ν; A = αH_e + βH_ν restricted to E picks the ν basis of E as the
  eigenvectors of P_E A P_E. With H_ν|_E = 0, β drops out (prediction, checked numerically), so S3 is
  0-parameter given H_e. H_e = diag(m_e², m_μ², m_τ²) on points (1, 2, 5) (measured M_Z masses, inputs).
  Because H_e and P_E then decide the basis, S3 is scored as 0-parameter and counted in T.
- **S2 (invariant phase φ):** H_φ = H(u*) with h12 → h12 e^{iφ} (2 phases removed by rephasing). S2×S1:
  M_e = D_F + rH_φ, M_ν = conj(M_e). S2×M1: M_e = D_F + rH_φ, M_ν = D_F − rH_φ. Both are **2-parameter (r, φ)**;
  dof reduced by 2.
- **M1 sector swap:** which of ±H is the charged-lepton sector is a discrete choice; both scored (2 configs).

### Configuration list and parameter counts (pre-registered)

| id | configuration (MODIFICATION, NOT CANON) | continuous params | scored observables |
|---|---|---|---|
| G-S1 | S1 at the C7 extremum: M_e = D_F + rH(u*), M_ν = conj(M_e) | (gate) | angles = 0 for all r |
| Z1 | M2 (C6): U_e = 𝟙, M_ν = D_F(0.24) | 0 | 3 angles + Δm² ratio |
| Z2 | M3 × C6: M_e = D_F(κ_e), M_ν = D_F(κ_ν) | 0 | 3 angles (masses are inputs) |
| Z3–Z5 | S3 on n = 1, 2, 5 | 0 | 3 angles |
| P1a/P1b | M1 (C7), e = D_F ± rH | 1 (r) | 3 angles + Δm² ratio + 2 e ratios |
| P2 | M3 × C7, common r, both +H | 1 (r) | 3 angles |
| P3a–c | M5 × C6, n = 1, 2, 5 | 1 (M) | 3 angles + Δm² ratio |
| P4a–c | M5 × C7, n = 1, 2, 5 | 2 (r, M) | 3 angles + Δm² ratio + 2 e ratios |
| P5a–c | S5 on n = 1, 2, 5 | 1 (θ) | 3 angles |
| P6 | S2 × S1 | 2 (r, φ) | 3 angles + Δm² ratio + 2 e ratios |
| P7 | S2 × M1 | 2 (r, φ) | 3 angles + Δm² ratio + 2 e ratios |

So T₀ = 5 zero-parameter configurations (Z1–Z5). M4 excluded (no rule, Q11). S7 dead by algebra (Part 3).

### Gates (must pass before any flavor number is read)

1. **KNS/TM2 angle gate:** build TM2 (|U_e2| = |U_μ2| = |U_τ2| = 1/√3, δ = 0) at NuFIT 6.0 θ13 (IC19 NO 3σ lo
   8.18°, bfp 8.52°); the extracted θ23 must equal the closed form tan 2θ23 = (c12² − s12²s13²)/(2c12s12s13) and
   lie in 38.9–39.2° (or the 90° complements), outside all four NuFIT 6.0 θ23 3σ ranges (literature hand,
   `files/R1-literature.md` §5). Tests the angle extraction and the box check.
2. PDG angle round trip (build U(θ12, θ13, θ23), extract, recover to 1e-10).
3. det H on the single commutator `:91` (Hermitian, i·antisymmetric) ≡ 0; on the general fluctuation
   det H = 2Re(c12c23c31)κ⁸ = Tr(H³)/3.
4. C7 extremum: two independent optimisers agree; the κ = 1 case is S₃-symmetric.
5. **S1 gate:** at the C7 extremum (real H), M̄ = M, so all three PMNS angles = 0 for every r.
6. S3: β independence of P_E A P_E's eigenvectors at exact degeneracy.
7. Assignment rule reproduces a hand-built NO and IO spectrum.

### Predictions (written before running)

- C7 general extremum: |H12| = |H13| = |H23| (democratic, κ-independent), invariant phase 0 or π.
- Z1: θ12 near 45°, θ13 and θ23 small (calc-4 C6 pair-first at 0.24 gave 44.98/3.30/0.79 deg, under a
  different column order) → **outside 3σ**.
- Z2: both bases in the same D_F family at nearby κ → small angles → **outside 3σ**.
- Z3–Z5: no prediction (exploratory); the null plane sits on two flavor points so one large angle is possible.
- 1-parameter configurations: no numerical prediction; exploratory.

### Refutation / success clauses (pre-registered)

- **Zero-parameter bar met** iff some Z config lies inside the NuFIT 6.0 3σ box on all three angles for its
  ordering (IC24 primary) **and** its family-wise p (T = 5, dof = number of scored observables) exceeds 0.0027.
  Otherwise the zero-parameter claim is refuted for this configuration set.
- **Lepton tier** (`R1-survey-external.md` §6): a P config is reported against it only if it lies in 3σ on every
  scored observable; with dof = observables − params. No P config predicts the full 12 lepton parameters, so at
  most a partial comparison is possible; stated as such.
- A gate failure stops interpretation of every number downstream of it.

## Question

TO FILL after run.

## Method

TO FILL after run.

## Ground truth & validation

TO FILL after run.

## Key results

TO FILL after run.

## Interpretation

TO FILL after run.

## Canon disposition

None. `content/` untouched.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-sector-modifications/sector_modifications.py
```

---
topic: flavor-sector-modifications
title: "Do the labelled sector-difference modifications of R1-derivation Part 3 give a lepton flavor fit with zero (or one) continuous parameter?"
question: "Score every configuration of files/R1-derivation.md Part 3 (S1 gate, M1, M2, M3, M5, and the 1-param S2/S3/S5 variants) against NuFIT 6.0 3sigma and chi2 (+ lepton mass ratios where predicted): does any zero-parameter configuration survive with its family-wise p, and how do the 1-parameter ones compare with the lepton tier?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-5, item #14, R1; validator-2 #18; calculator-6 fix-forward #21)
authors: [CKR (direction), calculator-5 (Claude Opus 5.5)]
status: complete; fix-forward #21 appended (1-/2-param verdict REOPENED, see 'Fix-forward (#21)')
version-context: "corpus v0.27.1 -> none (lab provenance only)"
scripts: [sector_modifications.py, validate_modifications.py, fixforward_modifications.py, fixforward_check.py, survivor_island.py, e2_survivor_check.py, validate_survivor.py]
runs: [run-2026-10-24.txt, run-2026-10-24-validate.txt, run-2026-10-24-fixforward.txt, run-2026-10-24-fixforward-check.txt, run-2026-10-24-survivor.txt, run-2026-10-24-e2-survivor.txt, run-2026-10-24-validate-survivor.txt, run-2026-10-24-validate-survivor-2.txt]
requires: [python3, numpy, scipy]
ground-truth: [G1 TM2/KNS closed form tan2t23 = (c12^2 - s12^2 s13^2)/(2 c12 s12 s13), 39.1662/38.9192 deg at t13 8.18/8.52, outside all four NuFIT 6.0 t23 3sigma; G2 PDG round trip 1e-13 deg; G3 det H = 0 on the single commutator (6e-18), = 2Re(c12c23c31)k^8 = TrH^3/3 on the general fluctuation (2e-19); G4 two optimisers agree, kappa=1 S3-symmetric; G5 S1 zero mixing (signed permutation, 1.6e-15) for all r; G6 S3 beta-independence 1e-16; G7 assignment rule NO/IO; G8 asymptotic log sf vs scipy 6e-6]
verdict: "No. None of the 5 zero-parameter configurations (M2, M3xC6, S3 on |1>,|2>,|5>) comes near NuFIT 6.0: best chi2 6409.6 at 3 dof (Z4), log10 p_loc -1390, family-wise (T0 = 5) log10 p <= -1389. None of the 14 one/two-parameter configurations is inside 3sigma at its best point; best on pre-registered observables P2 chi2 1466.6 (2 dof), best angles-only P6 chi2 183.4 (1 dof, family-wise T_P = 14 log10 p <= -39.9). The C7 general-fluctuation direction is democratic |H12| = |H23| = |H13| = 1/sqrt6 at every kappa (read aloud: the sizes of the three off-diagonal Higgs entries H one-two, H two-three, H one-three all equal one over the square root of six for every kappa, the flavor-triple coupling; kappa drops out, adversary obj 10 confirmed). Every configuration is a modification, not canon. FIX-FORWARD #21 (supersedes the 1-/2-param part of this verdict; zero-param part stands): under labelling-free scoring (36 labellings x IC24 NO/IO), r in [-5,5], signed 1/M, both M5 e-sectors, 11 two-parameter configurations reach the IC24 3sigma angle box (best P4a-e1-T1 chi2_ang 1.3e-5, 1 dof); with spectrum-consistent labellings and R = dm21/|dm3l| added (post-hoc, Addendum A) the #21 search found one survivor: P4c-e1-T1 (M5xC7, pin |5>, U_e = 1, type-I reading), chi2_4 2.04 at 2 dof, angles 33.94/8.60/42.25 deg, R 0.03004, NO, at (r, 1/M) = (2.7217, sinh 1.9409); CORRECTED by Addendum B (#21 reopened by validator-2 #26): P4c-e1 also survives under E2 at a PSD point, chi2_4 2.42 at (r, t) = (-0.12826, 0.32966), so 'type-I only' is withdrawn; both islands are smaller than the #21 grid cell (search under-covers, other minima are upper bounds); #24 (SURVIVOR.md): T1 survivor Sigma m 0.073-0.074 eV excluded by DESI DR2 LCDM, allowed by Planck; E2 survivor Sigma m 0.158-0.160 eV excluded by DESI LCDM and Planck; e-row labelling unruled; delta and octant flip under the mu-tau labelling; all modifications, not canon, under rulings A-F + the IO definition + the stated M5 readings."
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

Pre-registration commit: `8f61793` (before any flavor number was computed).

## Question

Canon gives one D_F and one H_vev for every sector, which by R1-derivation Part 2 §0 means zero mixing.
Part 3 enumerated the ways sectors *could* differ, every one a modification. This topic scores all of them that
have a rule (M4 has none, S7 is dead by algebra): do any give a lepton fit with zero continuous parameters, and
how do the one- and two-parameter ones do?

## Method

`sector_modifications.py` imports D_F, the angle extraction and the data readers from
`flavor-triple-candidates/triple_candidates.py` (no copy). For each configuration it builds the two sector
matrices, diagonalises them, applies the assignment rule fixed in advance (ruling C), forms U = U_e†U_ν, and
scores θ12, θ13, θ23 (+ Δm²21/|Δm²3l| and log10 m_e/m_τ, m_μ/m_τ at M_Z where predicted) against NuFIT 6.0
IC24 (primary) and IC19, for the ordering the spectrum gives. The C7 direction is the numerical maximiser of
det H / (Tr H²)^{3/2} over all 6 reals of the general fluctuation c (40 random starts, Nelder–Mead and BFGS).
One-parameter configurations: dense grid (r: 20001 points on [−100, 100]; log10 M: 6001 on [−3, 3]; θ: 3601 on
[0, π)) then a bounded refinement. Two-parameter: 401 × 241 (r, log10 M) or 401 × 181 (r, φ) grid, then
Nelder–Mead. Each grid also reports the fraction of points inside 3σ on every scored observable.

**Deviations from the pre-registration (disclosed):**

1. G5 was pre-registered as "all three angles = 0". Ruling C orders e and ν by different rules, so the same
   matrix can come out as a column permutation. The gate checks that U_e†U_ν is a signed permutation
   (zero mixing up to labelling).
2. Added angles-only minima (`-ang` rows) for every configuration that also scores masses. The e-ratio σ is
   about 1e-4 dex, so the full χ² minimiser goes to the mass-best r and ignores the angles. The pre-registered
   full-χ² rows are kept and reported first.
3. M5's charged-lepton sector was not specified. Used e = m_D (the common mass matrix, as in Part 3 S4's
   "e sector = M"): D_F in P3, D_F + rH in P4. M > 0 only.
4. S3's degenerate pair is ordered by ascending eigenvalue of A|_E (α > 0, a stated choice). The other order is
   printed, not scored.
5. Added gate G8 (asymptotic log10 χ² survival, needed because scipy underflows) and printed log10 p.
6. Ruling D's sensitivity line: no Σm_ν bound is committed in the repo, so the m1 scan (0 to 0.1 eV) is printed
   with Σm and no bound is marked.

## Ground truth & validation

All 10 gates pass (capture lines 19–36):

| gate | check | result |
|---|---|---|
| G1 | TM2/KNS: θ23 closed form = numerical root = extracted; inside 38.9–39.2°; outside all four NuFIT θ23 3σ | 39.1662° (θ13 8.18°), 38.9192° (8.52°); KNS approx 39.2159 / 38.9755; outside: True |
| G2 | PDG angle round trip | 9.95e-14° |
| G3a | single commutator i[D_F, A_F]: det H = 0 | 6.2e-18 (of \|H\|³) |
| G3b | general fluctuation: det H = 2Re(c12c23c31)κ⁸ = Tr H³/3 | 1.6e-19 |
| G4a | Nelder–Mead and BFGS extrema agree | C/Q^{3/2} = 0.136082763488 both |
| G4b | κ = 1 extremum S₃-symmetric | \|H_ij\| = 0.40824829 all three |
| G5 | S1 at the C7 extremum: zero mixing for every r ∈ [−100, 100] | signed permutation to 1.6e-15 |
| G6 | S3: P_E(αH_e + βH_ν)P_E eigenvectors independent of β | 1.1e-16 |
| G7 | assignment rule on hand-built NO and IO spectra | NO, IO recovered |
| G8 | asymptotic log10 χ² sf vs scipy (χ² 1000, 1400; dof 1–5) | rel. dev 6.1e-6 |

## Key results

**C7 direction (general fluctuation, κ = 0.24):** |H12| = |H23| = |H13| = 0.40824829 (= 1/√6 to the printed
digits), invariant phase −2.2e-8 rad (i.e. 0). So c_ij = 1.701, 29.53, 123.0 (H_ij/κ^{d_ij}); the κ weights are
absorbed and H ∝ J − 𝟙 (democratic). The same at κ_e and κ_ν (P2 line). Adversary obj 10 confirmed.

**Zero-parameter configurations (IC24; T₀ = 5):**

| id | configuration (modification, not canon) | ordering | θ12 / θ13 / θ23 (deg) | other | χ² (dof) | log10 p_loc |
|---|---|---|---|---|---|---|
| Z1 | M2: U_e = 𝟙, M_ν = D_F(0.24) | NO | 4.65 / 44.88 / 85.93 | R = 0.4387 | 378872 (4) | −82265.7 |
| Z2 | M3×C6: κ_e = 0.242638, κ_ν = 0.415501 (m1 = 0) | NO | 2.33 / 0.08 / 6.61 | — | 10051.4 (3) | −2180.74 |
| Z3 | S3 on \|1⟩ | NO | 0.77 / 76.50 / 89.21 | — | 385827 (3) | −83778.5 |
| Z4 | S3 on \|2⟩ | NO | 0.18 / 13.49 / 89.21 | — | 6409.6 (3) | −1390.02 |
| Z5 | S3 on \|5⟩ | NO | 0.72 / 0.19 / 0.79 | — | 10830.4 (3) | −2349.87 |

Best: Z4. Family-wise log10 p ≤ −1389.32 (IC24), ≤ −1673.12 (IC19). No Z config is inside 3σ.
Z2 sensitivity (m1 = 0 → 0.1 eV, Σm 0.059 → 0.312 eV): θ23 grows 6.6° → 31.0°, θ12 2.3° → 7.7°, θ13 ≤ 0.6°;
never near the data.

**One/two-parameter configurations (IC24; T_P = 14), best point per configuration:**

| id | configuration | params | full χ² (dof) | angles-only best θ12/θ13/θ23 | angles-only χ² (dof) |
|---|---|---|---|---|---|
| P1a/b | M1(C7) ±H swap | r | 2.81e6 (5) | 5.76 / 8.96 / 55.11 | 1743.68 (2) |
| P2 | M3×C7 | r | 1466.64 (2) | 24.50 / 9.08 / 14.77 | (same) |
| P3a/b/c | M5×C6, n = \|1⟩/\|2⟩/\|5⟩ | M | 2871.7 / 3601.7 / 8451.7 (3) | 46.2/13.0/72.0; 44.4/4.3/84.5; 0.04/1.5/86.9 | 2768.3 / 3401.1 / 8291.1 (2) |
| P4a/b/c | M5×C7 | r, M | 2.66e6 (4) each | 29.55/8.56/31.55; 26.82/8.47/30.07; 33.64/8.63/0.35 | 250.7 / 370.3 / 2882.8 (1) |
| P5a/b/c | S5 (θ) | θ | 383616 / 4119.9 / 8613.1 (2) | θ12 fitted to 33.68; θ13/θ23 fixed at 76.50/89.21, 13.49/89.21, 0.19/0.79 | (same) |
| P6 | S2×S1 | r, φ | 2.60e6 (4) | 26.91 / 9.04 / 36.58 (δ 0.63°) | **183.39 (1)** |
| P7 | S2×M1 | r, φ | 2.75e6 (4) | 30.94 / 6.94 / 8.99 | 2109.5 (1) |

- Every grid: 0 points inside 3σ on all scored observables.
- Pre-registered observables: best P2, χ² 1466.64 at 2 dof, log10 p_loc −318.48, family-wise ≤ −317.33.
- Angles only: best P6, χ² 183.39 at 1 dof, log10 p_loc −41.06, family-wise ≤ −39.91 (IC19: 291.57, ≤ −63.50).
- Wherever the e ratios are scored, the mass-best point has log10(m_μ/m_τ) = −1.0335 (C7) or −1.0357 (S2) against
  −1.2301 ± 0.0001; log10(m_e/m_τ) −3.5592 / −3.5480 against −3.5537. That miss alone sets the 2.6–2.8e6 χ².

## Interpretation

**What the numbers show.**

- No configuration in Part 3 with a rule gives a lepton fit, at zero parameters or with one or two. The
  zero-parameter claim is refuted for this configuration set by the pre-registered clause: no Z config is inside
  3σ, and the best family-wise p is ~10^−1389.
- Predictions: Z1 and Z2 outside 3σ held. Z1 gives θ13 ≈ 45° rather than the pre-registered θ12 ≈ 45° because
  ruling C puts the 1 ± κ pair on (ν1, ν3). The pre-registration expected the (ν1, ν2) assignment.
- The C7 direction is democratic. Extremising det H on the general fluctuation gives |H_ij| equal at every κ.
  The κ^{d_ij} weights are absorbed into c_ij, so the cubic term carries no κ information. This is the Lagrange
  result adversary obj 10 derived by hand, and it differs from calc-4's symmetric-Δ reading (1 : 23.18 : 24.18),
  which had the Δ13 = Δ12 + Δ23 constraint.
- With the angles alone, the closest any configuration gets is P6 (S2×S1: complex phase φ plus scale r, J-conjugate
  sectors) at χ² 183 for 1 dof. It reaches θ13 ≈ 9° and θ12 ≈ 27° but not θ23 (36.6°). P4a gets 29.5 / 8.6 / 31.5.
  None of these is near the lepton tier, which needs every measured observable inside 3σ.

**What they do not show.**

- Nothing here tests canon. Every configuration is a labelled modification, and each needs Chazz's ruling to mean
  anything (Q5, Q7′, Q9, Q10).
- The 1- and 2-parameter scans are bounded (r ∈ [−100, 100], M ∈ [10⁻³, 10³], M > 0) and use grids plus a local
  refinement. That gives a best point, not a certified global minimum outside those ranges.
- The E2 seesaw form is the lead's ruling, not a derived 6×6 seesaw. A physical seesaw could behave differently.
- S3/S5 used the exact rank-one limit (two massless ν, Δm²21 = 0), so they fail the solar splitting by
  construction. Only their angles were scored.
- M4 (per-sector flavor points) and S6 (per-context fibers) were not scanned, because canon gives no rule (Q11).
  A rule could open configurations this topic did not see.

## Canon disposition

None. `content/` untouched. For the lead/Chazz:

- If Q7′ is answered "general fluctuation", the det-H direction is democratic (H ∝ J − 𝟙) and κ-independent. Any
  `spectral-triple.md` §5 text implying det H selects a κ-dependent VEV direction would need that qualifier.
- The zero-parameter set of Part 3 is exhausted with no survivor **under rulings A–F** (M5 as E2, not type-I; M4 and S6 unrun, Q11 open). Fix-forward #21 confirms it under all 36 labellings and adds Z2-IO (also dead).
- The one-/two-parameter set is **not** exhausted: see 'Fix-forward (#21)'. P4c-e1-T1 is a 2-parameter, 4-observable fit of a modification under an unruled type-I reading. It needs Chazz's ruling before it means anything.

## Equations, read aloud

(Standing rule from Chazz: every equation in symbol form and read aloud, each symbol named on first use.)

- **(D_F)_ij = κ^{|n_i − n_j|}:** the (i, j) entry of D_F (the finite Dirac operator of the flavor triple) equals
  κ (kappa, the flavor coupling, 0.24) to the power of the absolute difference of n_i and n_j (the flavor points
  1, 2, 5).
- **H_ij = c_ij (D_F)_ij:** each entry of H (the Higgs fluctuation) is c_ij (a complex coefficient, zero on the
  diagonal, c_ji the complex conjugate of c_ij) times the matching D_F entry.
- **det H = 2 Re(c12 c23 c31) κ⁸ = ⅓ Tr H³:** the determinant of H equals twice the real part of c one-two times
  c two-three times c three-one, times kappa to the eighth; this equals one third of the trace of H cubed.
- **Q = Tr H² = 1:** Q (the quadratic invariant), the trace of H squared, is held at one while det H is extremised.
- **M = D_F + r H:** M (a sector's mass matrix) is D_F plus r (a real scale canon does not fix) times H.
  **M̄** (M-bar) is the complex conjugate of M.
- **U = U_e† U_ν:** U (the lepton mixing matrix, PMNS) is the conjugate transpose of U_e (charged-lepton
  eigenvectors) times U_ν (U-nu, neutrino eigenvectors).
- **θ12, θ13, θ23, δ:** theta one-two, theta one-three, theta two-three (the three mixing angles read off U) and
  delta (the CP phase).
- **tan 2θ23 = (c12² − s12² s13²)/(2 c12 s12 s13):** the tangent of twice theta two-three equals c one-two squared
  minus s one-two squared times s one-three squared, over twice c one-two times s one-two times s one-three
  (c = cosine, s = sine of the angle with that index). This is the TM2 relation.
- **sin² θ12 = 1/(3 cos² θ13):** sine squared of theta one-two equals one over three times cosine squared of theta
  one-three (the TM2 condition).
- **κ_e = √(m_μ/m_τ), κ_ν = (Δm²21/Δm²31)^{1/4}:** kappa-e is the square root of m-mu (muon mass) over m-tau
  (tau mass). Kappa-nu is the fourth root of delta-m-squared two-one over delta-m-squared three-one (the neutrino
  mass-squared splittings), with the lightest neutrino massless.
- **H_ν = m_D m_D† − (1/M) m_D P_n m_D^T:** H-nu (the neutrino mass-squared matrix) equals m_D (the Dirac mass
  matrix) times its conjugate transpose, minus one over M (the heavy scale) times m_D times P_n (the projector
  onto flavor point n) times the transpose of m_D.
- **A = αH_e + βH_ν:** A (the alignment operator) is alpha times H_e (the charged-lepton Hermitian) plus beta
  times H-nu.
- **R = Δm²21/|Δm²3l|:** R is delta-m-squared two-one over the absolute value of delta-m-squared three-l (three-one
  for normal ordering NO, three-two for inverted ordering IO).
- **χ² = Σ ((x − b)/σ)²:** chi-squared is the sum over observables of the model value x minus the best fit b,
  divided by sigma (the one-standard-deviation error on the model's side), all squared.
- **p_fw = 1 − (1 − p_loc)^T ≤ T·p_loc:** the family-wise p equals one minus (one minus the local p) to the power
  T (the number of configurations tried), which is at most T times the local p.

## Independent reproduction (validator-2, item #18)

`validate_modifications.py` -> `run-2026-10-24-validate.txt` (validator gates V1-V6 all pass, exit 0). Written from
this record's rulings A-F and disclosed deviations. Neither `sector_modifications.py` nor `triple_candidates.py` is
imported. **Every configuration is a modification, not canon**, as above.

Routes that differ from the calculator's:

- **C7 direction in closed form.** Write a, b, c for the moduli of H12, H23, H13 and psi for the invariant phase.
  Then det H = 2abc cos psi: the determinant of H is twice a times b times c times the cosine of psi. And
  Tr H^2 = 2(a^2 + b^2 + c^2): the trace of H squared is twice the sum of the squared moduli. So the ratio
  det H / (Tr H^2)^{3/2} is largest at a = b = c and psi = 0, giving H* = (J - 1)/sqrt6: J (the all-ones
  3x3 matrix) minus the identity, over root six. The maximum is 2/6^1.5 (two over six to the one and a half),
  0.136082763488, at every kappa. Gate V4 checks this with an own differential-evolution search over the 6
  reals of c at kappa = 0.24, 0.5 and 1. Every C7-based configuration then uses (J - 1)/sqrt6 directly.
- **TM2 gate.** TM2 is built as U_TBM R13 (tri-bimaximal times a 1-3 rotation, which keeps the trimaximal
  middle column), not from the closed form.
- **Scoring** is re-implemented from ruling F, reading the CSVs directly.
- **p-values** are the exact log10 of Q(dof/2, chi2/2), the upper regularised incomplete gamma, via its
  continued fraction. The record uses the leading asymptotic.
- **Minimisers.**
  - 1-parameter: a 2e5-point grid (arcsinh-mapped in r) plus bounded refinement around the 10 best local minima.
  - 2-parameter: differential evolution plus a 401 x 241 grid, then bounded Nelder-Mead from the DE point and
    from the 30 best grid local minima.
  - The record's best points are re-scored with this code as a cross-check (13 lines in the capture).

Tolerance: deterministic numbers (gates, Z1-Z5, scoring at a given point) must agree to the printed digits. Both
sides do double-precision linear algebra on the same CSV inputs. A minimum agrees if neither side finds a lower one.

| Number | Record | Validator | Verdict |
|---|---|---|---|
| G1 TM2 theta_23 (theta two-three) at theta_13 = 8.18 / 8.52 deg | 39.1662 / 38.9192, outside all 3sigma | 39.1662 / 38.9192, outside | agree |
| C7 \|H_ij\|, C/Q^1.5 | 0.40824829, 0.136082763488 | 1/sqrt6 = 0.40824829, 2/6^1.5 = 0.136082763488 (closed form; DE same at 3 kappas) | agree |
| G3 det H (single commutator; general) | 6.2e-18; 1.6e-19 | 6.3e-18; rel 1.0e-12 | agree |
| G5 S1 zero mixing | signed permutation 1.6e-15 | 1.6e-15 (r over [-100, 100] and +-1e4) | agree |
| Z1-Z5 angles, chi2 (IC24 and IC19), log10 p_loc | as tabled | identical to every printed digit | agree |
| T0 = 5 family-wise log10 p (IC24 / IC19) | <= -1389.32 / -1673.12 | -1389.32 / -1673.12 (exact sf) | agree |
| P1a-ang/P1b-ang, P2, P3a-c (+ang), P5a-c, P4b-ang, P6, P6-ang | as captured | same chi2 to printed digits | agree |
| Record best points re-scored by validator code | - | all 13 reproduce the captured chi2 exactly | scoring agrees |
| P1a/P1b full chi2 | 2.80934e6 (r = 2.6112) | **2.75143e6** (r = 2.6066) | validator lower |
| P4a / P4b / P4c full chi2 | 2.65953e6 / 2.65954e6 / 2.66056e6 | **2.60167e6 / 2.60168e6 / 2.60289e6** | validator lower |
| P4a-ang | 250.717 | **234.203** (r = -5.775, log10 M = -0.273; 44.82/8.61/44.30 deg) | validator lower |
| P4c-ang | 2882.75 | **269.649** (r = 2.593, log10 M = -0.517; 28.31/8.82/57.63 deg) | validator lower |
| P7-ang | 2109.51 (IO) | **117.260** (NO; r = -0.2746, phi = 2.7843; 32.76/8.57/54.05 deg, delta 167.9) | validator lower |
| Best angles-only, T_P = 14 | P6-ang 183.39 (1 dof), family-wise log10 <= -39.91 | **P7-ang 117.26 (1 dof), log10 p_loc -26.60, family-wise -25.45**; IC19 64.78, -13.93 | **mismatch** |
| Best on pre-registered observables | P2 1466.64 (2 dof), family-wise -317.33 | same | agree |
| Any configuration inside 3sigma at its best point | none | none (and 0 grid points inside 3sigma) | agree |

**Mismatch, and which side is wrong.** The scoring agrees exactly. Every best point the record reports
re-scores to its captured chi2 in the validator's code. The difference is the minimiser. The record takes the grid
best (r step 0.01 for 1-param; 401 x 181 or 241 for 2-param) and refines locally once from it. That misses deeper
minima in narrow valleys. The validator's points are explicit (above) and can be re-scored by the calculator's code.
My reading: the record's minima for P1, P4a-c, P4a-ang, P4c-ang and P7-ang are upper bounds, not minima. The
record's "best angles-only P6 chi2 183.4, family-wise <= -39.9" is superseded by P7-ang chi2 117.26, family-wise
log10 -25.45 (IC24). Equally, the validator's numbers are best-found, not certified global minima.

**What does not change.**

- No configuration is inside 3sigma. P7-ang misses on theta_23 = 54.05 deg against the IC24 NO range 41.3-49.9.
- The zero-parameter verdict (Z4, family-wise <= -1389) stands.
- The pre-registered-observable best (P2 1466.64) stands.

**What this does not show.**

- The validator uses the same rulings and the same disclosed choices: ruling C ordering, e = m_D in M5, the S3
  pair order, angles-only rows. No other reading is tested.
- A failed first validator run (unbounded Nelder-Mead left the M range: LinAlgError, no numbers used) is kept at
  `files/R1-validator2-18-trial1.txt`.

## Fix-forward (#21, calculator-6): adversary obj 13-19

Pre-registration: `FIXFORWARD.md`, committed bbb21e7 before any flavor number. Addendum A was committed c8e664e
after the main run and before the check ran. Scripts: `fixforward_modifications.py` and `fixforward_check.py`, both
importing this topic's script (no copies). Captures: `run-2026-10-24-fixforward.txt` (10.8 min) and
`run-2026-10-24-fixforward-check.txt` (21.3 min). **Every configuration is a modification, not canon.**

**What changed, by objection:**

- 13: r ∈ [−5, 5], at step 0.001 (1-D) or 0.02 (2-D). φ is stepped by 1°. Then 64 seeded Nelder–Mead starts plus the
  grid best, for each objective.
- 14: every point is scored under all 36 labellings × {IC24 NO, IO} (trial factor 72).
- 15: M5 is run with e = m_D (`eD`) and with U_e = 𝟙 (`e1`).
- 16: Z2-IO and P2-IO, with κ_ν = √(m1/m2) = 0.992375 (gate F7).
- 17: the headline is the box distance D, and p is the exact χ² tail. The χ² statistic is still Gaussian-σ, because
  no NuFIT Δχ² profile is committed.
- 18: signed y = 1/M ∈ [−10³, 10³]. The E2 mass² reading has its indefinite points disqualified (gate F6: PSD ⇔
  y ≤ 1, 0 mismatches). There is also a type-I reading, `T1`: m_ν = N(y), masses |eig|. This is my reading of the
  item and was flagged to the lead; it has not been ruled.
- 19: verdicts are scoped below.

**Gates** (capture :12-18, :208): all pass.

| gate | check | result |
|---|---|---|
| F1 | exact tail vs scipy; k = 2 closed form | rel dev 1.0e-14; 0 |
| F2 | b = cos(lo12)cos(lo13) is the box's max \|U\| | b 0.842769 (NO) / 0.842641 (IO); sampled 0.842749 / 0.842621 |
| F3 | scrambled NuFIT-bfp U recovered by the 36-labelling scan | pass (20 scrambles) |
| F4 | no point with max\|U\| > b is in the box under any labelling | 0 violations in 5,598,571 evals |
| F5 | parent Z1-Z5 angles and P6-ang point reproduced | 4.4e-5°; P6-ang χ² 183.391 |
| F6 | E2 and type-I share angles; PSD ⇔ y ≤ 1 | dev 0; 0 / 12006 mismatches |
| F7 | IO κ_ν | m1 0.0490826 eV, m2 0.0498397 eV, κ_ν 0.992375 |
| A1 | spectrum-consistent scorer on scrambled bfp U + bfp spectrum | pass (NO, IO) |

**Main run: labelling-free, angles only** (capture SUMMARY, :208-250).

- **Zero-parameter.** All six (Z1-Z5 + Z2-IO) stay far out, under every labelling. The best is Z2-IO: D = 33.8,
  χ²_ang 2172.58 at 3 dof, exact log10 p_loc −470.2, family-wise (72 × 6) ≤ −467.6. Z1-Z5 all have max|U| > b, as
  the adversary predicted. **The zero-parameter verdict stands.**
- **One-parameter.** P1, P2-NO/IO, P3 (×12) and P5 (×3) all stay out, with best D = 16.05 (P2-IO).
- **Two-parameter: the reopen clause is met.** 11 configurations reach D = 0:
  - P4a/b/c in both readings with U_e = 𝟙;
  - P4a/b/c-eD in the type-I reading;
  - P4b-eD-E2;
  - P7.
  Best: P4a-e1-T1, χ²_ang 1.27e-5 at 1 dof. Grid in-box counts run from 2 to 322 of 150801 (P4) and 22 of 180360
  (P7). P6 stays out (D 4.39).
- **The labellings carry the 2-parameter fits.** Most of these best points use labellings the predicted neutrino
  spectrum does not allow: R < 0 (m2 < m1), or R ≫ 1. The angle box alone overstates them.

**Addendum A: post-hoc, exploratory** (check capture SUMMARY). Here labellings must be spectrum-consistent:
- m1 < m2;
- m3 above both for NO, or below both for IO;
- e rows forced to ascending mass where the e spectrum is predicted.
R is scored as a 4th observable (3σ box).

- **One survivor found by this search: P4c-e1-T1.** This is M5 × C7, with the heavy state pinned on |5⟩,
  U_e = 𝟙, under the type-I reading. **Correction (Addendum B, below):** the search missed a second one, P4c-e1-E2.
  - Min χ²₄ = 2.04 at dof 2, exact log10 p_loc −0.444, family-wise bound (72 × 14) trivial.
  - At that point:
    - (r, t) = (2.7217475, 1.9408967), with t = asinh(1/M), so 1/M > 1;
    - θ12/θ13/θ23 = 33.94/8.60/42.25°;
    - R = 0.03004 against 0.02980, under NO.
  - The labelling puts e, μ, τ on points |5⟩, |1⟩, |2⟩.
  - Outputs not fit:
    - m1 : m2 : m3 = 0.1004 : 0.1353 : 0.5327 (m_lightest/m_heaviest 0.18849);
    - J = 0, so δ = 0 or π.
- **The other 13 were reported out**, with D₄ from 9.90 (P4c-e1-E2) to 32.3 (P7). **Correction (Addendum B):**
  P4c-e1-E2's 9.90 is a search miss. Its island is smaller than one cell of this grid, and D₄ = 0 there. The other
  12 numbers are this search's minima and are not certified.
- **P4c-e1-T1 is fragile:**
  - 0 grid points are in the D₄ box. It is a narrow island, found by the optimiser, not a basin.
  - It needs y > 1, so this point is indefinite under E2: M_R⁻¹ = 𝟙 − yP₅ has a negative entry. **Correction
    (Addendum B):** P4c-e1 also survives under E2, at a different PSD point. So the "needs the type-I reading"
    clause is withdrawn.
  - It needs an e-row labelling no rule fixes (6 choices, inside the ×72).
- **(a) Re-scoring validator-2's minima (ruling C).**
  - P7-ang (−0.2746, 2.7843): 117.261, which matches validator 117.26.
  - P4a-ang (−5.775, log10 M −0.273): 234.19, which matches 234.20. This point is outside this fix-forward's |r| ≤ 5.
  - P4c-ang (2.593, log10 M −0.517): **347.246, not 269.65**. The validator's point is printed to 4 digits on a steep
    surface. Rounding is my guess and is not checked.

**What the numbers show.**

- The parent's "no 1-/2-parameter configuration comes near" was a product of its choices: ruling C, e = m_D, M > 0
  and the coarse grid. Remove those, and two parameters reach the three-angle box in 11 configurations.
- Requiring the labelling to respect the predicted spectrum, and scoring R, kills all of them except P4c-e1
  (pin |5⟩, U_e = 𝟙). That one survives in both readings, at different points (Addendum B).
- The survivor P4c-e1-T1 fits 4 observables with 2 parameters plus discrete choices: the pin |5⟩, U_e = 𝟙, the
  type-I reading, the e-row labelling and the ordering.

**What they do not show.**

- **No zero-parameter fit.** Nothing here touches the R1 goal of zero parameters.
- **Not a prediction.** P4c-e1-T1 is a fit of a modification, at 2 dof, inside a 72 × 14 look-elsewhere family. Its
  only unfit outputs are the neutrino mass ratios and δ ∈ {0, π}. The absolute mass scale and Σm_ν are not computed
  here.
- **The island's size is not measured.** That is the fine-tuning of (r, 1/M). Neither is its persistence under IC19.
- **No masses for e.** Charged-lepton masses are not predicted, since e is point-diagonal.
- **Unruled readings.** The type-I reading of M5 and the free e-row labelling need the lead's or Chazz's ruling.
  Q5, Q7′, Q9, Q10 and Q11 stay open.
- **No canon tested.**
- **A first invocation crashed.** It hit a TypeError in the summary helper after the gates and Z rows, with
  identical Z numbers. No number from it is used. It is kept at `files/R1-calculator6-21-trial1.txt`.

**Equations, read aloud** (the parent list above covers D_F, H, M, U, χ²):

- **N(y) = m_D (𝟙 − y P_n) m_D^T:** N of y equals m_D (the Dirac mass matrix) times the bracket (the identity minus
  y, one over the heavy scale M, times P_n, the projector on flavor point n), times m_D transpose. Read as H_ν, this is
  the E2 mass-squared form. Read as m_ν, it is the type-I form with M_R⁻¹ = 𝟙 − yP_n: M-R-inverse (the inverse heavy
  Majorana matrix) equals the identity minus y times P_n.
- **κ_ν = √(m1/m2):** kappa-nu (the neutrino-sector coupling) is the square root of m1 over m2 (the two heavy masses
  under inverted ordering, with m3 = 0).
- **b = cos(lo12)·cos(lo13):** b (the largest |U| entry allowed in the box) is the cosine of lo12 (the 3σ lower edge
  of theta one-two) times the cosine of lo13 (that of theta one-three).
- **D = max_k e_k/σ_k:** D (the box distance) is the maximum over observables k of e_k (how far k lies outside its 3σ
  range, zero if inside) over σ_k (sigma k, its 1σ error on that side).
- **χ²₄ = χ²_ang + ((R − b_R)/σ_R)²:** chi-squared-four is chi-squared over the three angles plus the square of R
  (delta-m-squared two-one over the absolute value of delta-m-squared three-l) minus b_R (its NuFIT value), over σ_R
  (sigma-R, its 1σ error).
- **J = Im(U_e1 U_μ2 U*_e2 U*_μ1):** J (the Jarlskog invariant) is the imaginary part of U-e-one times U-mu-two times
  the complex conjugates of U-e-two and U-mu-one. J = 0 means δ (delta, the CP phase) is 0 or π (pi).

### Addendum B results: the E2 survivor (#21 reopened by validator-2 #26)

Pre-registered in `FIXFORWARD.md` Addendum B (commit 289a736). Script `e2_survivor_check.py`, capture
`run-2026-10-24-e2-survivor.txt`. **Modification, not canon.** The first attempt stopped at gate B2 because I
compared against a 7-digit rounded literal, and the closed form sits exactly on the range's lower edge. No number was
produced. It is kept at `files/R1-calculator6-21-e2-trial1.txt`. Gates B1 (T1 survivor re-scores at 2.04288) and B2
(closed form 1.491929021e-3 inside the m_ββ range) pass.

- **validator-2's point is confirmed.** At (r, t) = (−0.12825337, 0.32967258):
  - E2 is physical, with eig N = (0.643754, 0.66716, 1.430302), and D₄ = 0.
  - χ²₄ is 2.42014 under rows (2, 1, 0), which puts e, μ, τ on |5⟩, |2⟩, |1⟩, with θ23 44.85°.
  - It is 3.40988 under the validator's rows (2, 0, 1), with θ23 45.15°. The two labellings are μ↔τ images.
  - Under the type-I reading the same point is out: D₄ 10.88.
- **Refined best point (E2).**
  - χ²₄ = 2.42008 at 2 dof (exact log10 p_loc −0.526), at (r, t) = (−0.1282618571, 0.3296647464), 1/M 0.33566854,
    NO.
  - Angles 33.6656/8.5609/44.8544°, R 0.0297593.
- **Predictions.** The scale is fixed by IC24 NO Δm²31. E2 is mass², so m_ββ is a range, with no Majorana phases.

| quantity | value |
|---|---|
| m1, m2, m3 | 0.045352, 0.046169, 0.0676 eV (quasi-degenerate) |
| Σm_ν | 0.159122 eV |
| m_β | 0.046206 eV |
| m_ββ | 0.015348-0.046091 eV |
| δ | 180° at the χ²-best labelling (inside the IC24 NO 1σ range of Table 1); the μ↔τ partner gives 0 |
| θ23 | 44.85° (lower) at the χ²-best labelling; 45.14-45.15° (upper) under the partner |

- **Island B (D₄ = 0).** Area 2.66625e-5 in (r, t), one component, 1.7539e-7 of the #21 domain.
  - r ∈ [−0.131862, −0.124212], t ∈ [0.325065, 0.334615].
  - Over B, Σm_ν = 0.158391-0.159773 eV.
  - Region A (χ²₄ ≤ min + 4) has area 8.1575e-6.
- **Cosmology** (data, not canon). Every cell of A and of B is **excluded by DESI DR2 ΛCDM (< 0.0642 eV) and by Planck
  2018 + BAO (< 0.12 eV)**. Only DESI w0waCDM (< 0.163 eV) allows it.
- **Why #21 missed it.**
  - The #21 grid (r step 0.02, t step 0.0507) puts 1 × 0 nodes inside the island-map box.
  - The nearest node, (−0.12, 0.3547), has D₄ 18.03.
  - The island is smaller than one grid cell, and none of the 64 Nelder–Mead starts landed in it.

**What this changes.**

- P4c-e1 (pin |5⟩, U_e = 𝟙) survives under **both** M5 readings, at different points:
  - type-I: Σm_ν 0.073-0.074 eV, excluded by DESI ΛCDM, allowed by Planck;
  - E2: Σm_ν 0.158-0.160 eV, excluded by DESI ΛCDM and by Planck.
- The #21 "exactly one survivor" and "type-I only" clauses are withdrawn.
- **The #21 search under-covers islands narrower than its grid.** Its other "out" verdicts (D₄ minima) are upper bounds
  on the true minima, not certified. A global search (validator-2 used differential evolution + bounded NM) across all
  14 two-parameter configurations is the open check.

**What this does not show.**

- **The octant and δ are not predictions.** Both flip under the μ↔τ labelling swap, and no rule fixes the e-row
  labelling.
- **No δ verdict.** The NuFIT Δχ² profile is still not used.
- **No canon tested.** No ruling on the readings or the labelling.

## Independent reproduction of the survivor (validator-2, item #26)

`validate_survivor.py` -> `run-2026-10-24-validate-survivor-2.txt` (gates S1-S4 pass, exit 0). Run 1,
`run-2026-10-24-validate-survivor.txt`, was cut off by a session end during section [3]. It was committed by the
router as WIP 1467a99. It is kept unedited and superseded by run 2; every number it printed is identical in run 2.
**Every configuration is a modification, not canon.**

The script was written from the 'Fix-forward (#21)' text only. No calculator script is imported. Scoring and the
closed-form C7 direction come from `validate_modifications.py`, the validator's own code from item #18.

Reading of the record:

- m_D = D_F + r H*, with H* = (J - 1)/sqrt6.
- N(y) = m_D (1 - y P_5) m_D^T, with y = 1/M = sinh t: y (one over M, the heavy scale) is the hyperbolic sine of t.
- T1 (type-I) takes the masses as |eig N|. E2 takes them as sqrt(eig N), and is admissible only where N is positive
  semi-definite.
- U_e = 1, with a free e-row labelling.
- Columns are spectrum-consistent.
- chi2_4 = chi2_ang + ((R - b_R)/sigma_R)^2.

Routes:

- **[1]** Direct evaluation at the record point.
- **[2]** A 401 x 401 local grid (step 1e-4) to measure the island.
- **[3]** A fresh global search: differential evolution plus 25 bounded Nelder-Mead starts, over r in [-5, 5], every
  e-row labelling and NO/IO, for T1 (t in [-6, 6]) and for E2 on its admissible side y <= 1. Gate S3 checks by
  Sylvester's law that N is PSD if and only if y <= 1.
- **[4]** The best E2 point, evaluated and its island measured.

| Number | Record | Validator | Verdict |
|---|---|---|---|
| chi2_4 at (r, t) = (2.7217475, 1.9408967) | 2.04 (2 dof), log10 p_loc -0.444 | 2.0429, -0.4436 | agree |
| theta12 / theta13 / theta23 | 33.94 / 8.60 / 42.25 | 33.9394 / 8.5977 / 42.2533 | agree |
| R | 0.03004 | 0.03004 | agree |
| m1 : m2 : m3; m_lightest / m_heaviest | 0.1004 : 0.1353 : 0.5327; 0.18849 | 0.1004 : 0.1353 : 0.5327; 0.18849 | agree |
| J | 0 | 0.0 | agree |
| E2 at the same point | indefinite (y > 1) | eig N = (-0.5327, 0.1004, 0.1353), M_R^-1 = diag(1, 1, -2.4107): indefinite | agree |
| T1 global best over all labellings and orderings | P4c-e1-T1 the one survivor | 2.0429 at the record point, rows on (5, 1, 2) NO; the mu-tau partner (rows 5, 2, 1) is also in the box, chi2_4 20.10, theta23 47.75 | agree; the partner is the theta23 -> 90 - theta23 image |
| Island (D4 = 0) | 0 of 150801 #21 grid points; #24 area 9e-6 in (r, t) | 914 of 160801 cells at step 1e-4 = 9.1e-6 in (r, t) | agree with #24 |
| IC19 NO at the record point | not measured in #21 | chi2_4 49.16 | new |
| **P4c-e1-E2 (PSD side)** | **D4 9.90; the survivor "exists only in the type-I reading"** | **chi2_4 3.4099 (2 dof), log10 p_loc -0.7404, D4 0 at (r, t) = (-0.12825, 0.32967), y = 0.3357 <= 1, eig N = (0.6438, 0.6672, 1.4303) PSD; rows (5, 1, 2) NO; angles 33.67 / 8.56 / 45.15; R 0.02976; m1:m2:m3 0.8023 : 0.8168 : 1.1960; island 2669 of 160801 cells; IC19 chi2_4 14.09** | **mismatch** |

Here eig N means the eigenvalues of N. D4 (D-four, the box distance) is the largest number of sigmas by which any
of the four observables lies outside its 3-sigma range, and zero when all are inside. chi2_4 (chi-squared-four) is
the three-angle chi-squared plus the square of (R minus its NuFIT value b_R) over sigma_R.

Tolerance: agreement to the record's printed digits. Both sides do double-precision diagonalisation of the same
3x3 matrix at the same point, so the record point must match to print rounding, and it does.

**Mismatch, and my reading of which side is wrong.** At the E2 point, under the record's own definitions, N is
positive definite and all four observables sit inside the IC24 NO 3-sigma box. I found it by a global search; the
#21 main run used a 0.02-step grid plus 64 Nelder-Mead starts. The point is explicit above, so the calculator's code
can re-score it directly. That is the decisive check. If it reproduces, these lines are wrong:

- the "type-I reading only" clause of the verdict;
- "P4c-e1-E2 D4 9.90";
- "indefinite under E2" as a reason the survivor is fragile.

P4c-e1 would then survive in **both** readings, at different (r, y). The E2 solution has a larger island (2669 vs
914 cells) and a lower IC19 chi2_4 (14.09 vs 49.16). Its masses are nearly degenerate: m1 : m2 : m3 = 0.8023 : 0.8168 : 1.1960
against 0.1004 : 0.1353 : 0.5327 for T1. A different reading of E2 in the calculator's code would also explain the gap; I cannot rule
that out from the record alone. Not my call which reading is canon. Both stay modifications.

**What this does not show.**

- No absolute masses, Sigma m_nu (the sum of neutrino masses) or delta beyond J = 0 for the E2 point. #24's
  cosmology test was run on the T1 point only.
- The E2 point's own fine-tuning is not assessed beyond the island count.
- Same rulings as #21: the pin on |5>, U_e = 1, a free e-row labelling, and scoring against IC24.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-sector-modifications/sector_modifications.py
```
(about 2 minutes; deterministic, seed 20261024.)

Fix-forward #21 (deterministic, seeds 20261045 / 20263125; about 11 and 21 minutes):
```
python3 calculations/flavor-sector-modifications/fixforward_modifications.py
python3 calculations/flavor-sector-modifications/fixforward_check.py
python3 calculations/flavor-sector-modifications/survivor_island.py      # #24, about 15 min; record in SURVIVOR.md
python3 calculations/flavor-sector-modifications/e2_survivor_check.py    # #21 Addendum B, about 3 min
```

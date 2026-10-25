---
topic: flavor-triple-candidates
title: "Do the wave-2 canon sources of non-commuting flavor structure (C1, C6, C7, C8) give fit-free masses or mixing?"
question: "Run the four calculator questions of files/R1-derivation.md Part 2 (C1 sub-cycle projector commutators, C8 Koide Q of eig D_F, C6 eigvecs(D_F) as PMNS, C7 det-H VEV direction and the masses it gives): does any of them yield a fit-free flavor prediction that survives data?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-4, item #12, R1)
authors: [CKR (direction), calculator-4 (Claude Opus 5.5)]
status: ongoing (pre-registration; results not yet run)
version-context: "corpus v0.27.1 -> none (lab provenance only)"
scripts: [triple_candidates.py]
runs: []
requires: [python3, numpy, scipy]
ground-truth: [see Pre-registration]
verdict: "pending"
canon: [content/framework/spectral-triple.md sec 1 (flavor triple, D_F) and sec 5 (Higgs traces, det H), content/framework/selection-rule.md sec V_m = m Z_N, files/R1-derivation.md Part 2]
register: "C1, C6, C8 rigorous once gates pass; C7 conditional on the symmetric reading of H (Q7, not ruled by Chazz)"
---

# Do the wave-2 canon sources (C1, C6, C7, C8) give fit-free masses or mixing?

## Pre-registration (written before any run, 2026-10-24)

Source of the four questions: `files/R1-derivation.md` Part 2 sec 1 (theorist, item #7).
Canon objects: flavor points n = {1, 2, 5}, (D_F)_ij = kappa^{|n_i - n_j|}, kappa = 0.24
(`spectral-triple.md` sec 1); Tr(H^2) = 2[D12^2 k^2 + D13^2 k^8 + D23^2 k^6],
det H = 2 D12 D13 D23 k^8 (sec 5), D_ij = a_i - a_j so D13 = D12 + D23.
Data: charged-lepton running masses Huang-Zhou 2009.04851 (M_Z and 1e12 rows) from
`calculations/flavor-emergence-baseline/data/running_masses_hz2020.csv`; NuFIT 6.0 Table 1 3-sigma
ranges from `calculations/theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv` (all four
variant/ordering rows). Both read in place, not copied.

### C1 - sub-cycle sector projectors across contexts
- Context: each projector names its own cycle Z_N1 / Z_N2, N1, N2 <= 60; both embedded in Z_L,
  L = lcm(N1, N2). P_m(N) = projector onto modes m*Z_N (V_m, sub-cycle law), built in position
  space as the average over translations by N/m (the fixed-point definition), lifted to Z_L as the
  projector onto period-(N/m) functions. No D360 anywhere.
- Question: max over all N1 <= N2 <= 60, m | N1, m' | N2 of ||[P_m(N1), P_m'(N2)] x|| / ||x||
  (3 random x per pair).
- Gates: (g1) P idempotent and rank N/m against the dense matrix for small L; (g2) random-vector
  commutator norm agrees with dense ||[P,Q]||_2 being 0 for L <= 120; (g3) positive control:
  [P_m, X] with X = position-diagonal clock operator is nonzero (the test can see non-commutation).
- Prediction: 0 to <= 1e-12. Refutation: any value > 1e-12.

### C8 - Koide Q from eig(D_F)
- Reading (Q8, interpretation canon does not make): sqrt(m_i) = eig(D_F).
  Q(kappa) = sum lambda^2 / (sum lambda)^2.
- Gates: Q = 1/3 for degenerate, Q = 1 for one nonzero; numerical Q matches closed form
  (3 + 2(k^2 + k^6 + k^8))/9; Q of the measured charged leptons (Huang-Zhou M_Z) printed as the
  data reference.
- Prediction: Q(0.24) = 0.346 (+-0.005); Q = 2/3 at kappa ~ 1.2 (+-0.05). Also report whether
  eig(D_F) are all positive there. Refutation: outside those bands.

### C6 - eigvecs(D_F(kappa)) as PMNS (one sector point-diagonal, the other D_F; Q5 open)
- Canonical assignment (pre-registered): rows e, mu, tau = flavor points 1, 2, 5; columns ordered by
  eigenvalue ascending (and, reported separately, descending). Angles from |U|:
  s13 = |U_e3|, tan th12 = |U_e2|/|U_e1|, tan th23 = |U_mu3|/|U_tau3|.
- Gates: (g1) D_F(0) = identity exactly; (g2) 2x2 [[1,k],[k,1]] gives 45.000 deg for k in a grid;
  (g3) angle extraction recovers known (th12, th13, th23) from a PDG-built U to 1e-10;
  (g4) kappa -> 0+ limit of the canonical 3x3 gives (45, 0, 0).
- Question: angles at kappa = 0.24; scan kappa in (0, 1) (1e5 points) for any kappa with all three
  angles inside the NuFIT 6.0 3-sigma range of at least one variant/ordering row.
- Look-elsewhere: all 36 row x column permutations scanned too; a hit there is reported as a
  36-trial hit, not a prediction.
- Prediction: kappa = 0.24 canonical gives th12 near 45, th23 and th13 small; no kappa in (0, 1)
  hits joint 3-sigma under the canonical assignment. Refutation: a canonical-assignment hit.

### C7 - det H fixes the VEV direction (CONDITIONAL on the symmetric reading, Q7)
- Symmetric reading: H real symmetric, zero diagonal, H_ij = H_ji = D_ij k^{|n_i - n_j|}, signed D.
  Antisymmetric literal reading H_ij = (a_i - a_j) k^d: show det H = 0 over random draws.
- Extremise C(u) = det H on Q(u) = Tr(H^2) = 1 over u = (D12, D23), D13 = D12 + D23 (1-dim),
  two methods: dense angle grid + brentq on the tangential derivative; SLSQP multistart. Report
  every critical point and u* = argmax C (argmin = -u*, absorbed by the sign of r).
- Gates: (g1) det formula 2 D12 D13 D23 k^8 matches numerical det; (g2) at kappa = 1 the critical
  set is S3-invariant under permutations of (a1, a2, a3), and the max is at equal spacing
  D12 = D23 = 1/sqrt(12), C = 4/12^1.5; (g3) both methods agree.
- Then masses: |eig(D_F + r H(u*))| sorted, r over [-100, 100], every critical direction; check
  whether any r puts m_e/m_tau and m_mu/m_tau both within 10% (relative) of Huang-Zhou (M_Z and 1e12).
- Prediction: no r does (yukawa-hierarchy: kappa carries ~6% of the hierarchy). Refutation: some r
  gives both ratios within 10%.
- u* itself is not predicted. Mixing from C7 is not asked (needs Q5).


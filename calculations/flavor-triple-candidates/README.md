---
topic: flavor-triple-candidates
title: "Do the wave-2 canon sources of non-commuting flavor structure (C1, C6, C7, C8) give fit-free masses or mixing?"
question: "Run the four calculator questions of files/R1-derivation.md Part 2 (C1 sub-cycle projector commutators, C8 Koide Q of eig D_F, C6 eigvecs(D_F) as PMNS, C7 det-H VEV direction and the masses it gives): does any of them yield a fit-free flavor prediction that survives data?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-4, item #12, R1)
authors: [CKR (direction), calculator-4 (Claude Opus 5.5)]
status: complete
version-context: "corpus v0.27.1 -> none (lab provenance only)"
scripts: [triple_candidates.py, validate_candidates.py]
runs: [run-2026-10-24.txt, run-2026-10-24-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: [C1 idempotence/rank N/m/Fourier image m Z_N + dense commutator + clock positive control; C8 Q(1,1,1)=1/3, Q(1,0,0)=1, closed form (3+2(k^2+k^6+k^8))/9; C6 D_F(0)=I, 2x2 45 deg, PDG angle round trip, kappa->0+ eigenvector limits; C7 det H = 2 D12 D13 D23 k^8 = Tr(H^3)/3, kappa=1 S3-invariant critical set with max at equal spacing C=4/12^1.5, two optimisers agree]
verdict: "None of C1, C6, C7, C8 gives a fit-free flavor prediction that survives data. C1 commutes (1.3e-15, 34794 projector pairs). C8 Q(0.24) = 0.3462 (confirmed), but Q = 2/3 at kappa = 0.8676, not ~1.2 (pre-registered value refuted; masses there still wrong). C6 0 joint-3sigma hits for any kappa in (0,1) under all 36 assignments; pair-first at 0.24 gives (44.98, 3.30, 0.79) deg. C7 (symmetric reading) fixes the VEV direction D12:D23:D13 = 1 : 23.18 : 24.18 (|a1-a2| small, as canon sec 5 states) but its masses miss both lepton ratios at every r: best minimax relative deviation 5.292 at r = 1.33170 (M_Z; fix-forward item #18, was '5.09 / 5.29' from the r grid; validator run-2026-10-24-validate.txt). C6 look-elsewhere closest approach is 0.370 deg outside the 3-sigma box (kappa 0.9527, permuted assignment, IC19 NO)."
canon: [content/framework/spectral-triple.md sec 1 (flavor triple, D_F) and sec 5 (Higgs traces, det H), content/framework/selection-rule.md sec V_m = m Z_N, files/R1-derivation.md Part 2]
register: "C1, C6, C8 rigorous once gates pass; C7 conditional on the symmetric reading of H (Q7, not ruled by Chazz)"
---

# Do the wave-2 canon sources (C1, C6, C7, C8) give fit-free masses or mixing?

## Question

`files/R1-derivation.md` Part 2 (theorist, item #7) found that mixing needs two non-commuting
operators the setup fixes without a fit, listed eight canon candidates, and posed calculator
questions for four of them: C1 (sub-cycle projectors), C8 (Koide from eig D_F), C6 (eigvecs D_F as
PMNS) and C7 (det H fixing the VEV direction). This topic runs those four as pre-registered below.
Item #12 (R1).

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


## Method

One script, `triple_candidates.py`, four sections. Data are read in place from sibling topics.

- **C1.** P_m(Z_N) is the projector onto period-(N/m) functions: the average over translations by
  N/m, i.e. the fixed-point definition of V_m = m*Z_N. It is lifted to Z_L, L = lcm(N1, N2), as
  the period-(N/m) projector there and applied to vectors by reshape-and-average. The commutator is
  estimated with 3 Gaussian vectors per projector pair. Pairs: N1 <= N2 <= 60, every m | N1,
  m' | N2.
- **C8.** Q = sum lambda^2 / (sum lambda)^2 with lambda = eigvalsh(D_F(kappa)). Q = 2/3 is solved
  with brentq on [0.5, 3].
- **C6.** U = eigh(D_F(kappa)) eigenvectors, rows (e, mu, tau) = points (1, 2, 5). Angles come
  from |U| in the PDG convention. Three column orders are reported: ascending, descending, and
  pair-first (1-k, 1+k, ~1). The kappa scan uses 1e5 points on (1e-5, 1-1e-5). The look-elsewhere
  scan covers all 36 row x column permutations against the 1-D 3-sigma ranges of all four NuFIT
  6.0 rows.
- **C7.** H is real symmetric with zero diagonal and H_ij = D_ij kappa^{|n_i-n_j|}, D13 = D12 + D23.
  This is the symmetric reading (Q7); signed D is used.
  - The ellipse Q = 1 is parametrised as v = M(cos t, sin t). Critical points of C come from a
    2e5-point grid sign scan of dC/dt, refined with brentq.
  - Independent check: SLSQP multistart (200 starts).
  - Masses are |eigvalsh(D_F + r H(u))| sorted, r in [-100, 100] (400001 points), for every
    critical direction, plus the |r| -> inf limit |eig H(u)|.

## Ground truth & validation

All gates pass in `run-2026-10-24.txt` (GATE SUMMARY: ALL PASS, exit 0).

| Gate | Result |
|---|---|
| C1-g1 idempotent, rank N/m, Fourier image m*Z_N (N <= 24) | max\|P^2-P\| 2.8e-17 |
| C1-g2 dense \|\|[P,Q]\|\|_2 vs vector estimator (L <= 120) | 0.0 / 2.5e-16 |
| C1-g3 positive control [P, clock] | 1.000 (detects non-commutation) |
| C8-g1/g2 Q limits; closed form on k in [0.01, 1.5] | exact; 1.6e-14 |
| C6-g1/g2/g3 D_F(0)=I; 2x2 angle 45; PDG round trip | exact; 0.0; 8.5e-14 deg |
| C6-g4a/b kappa = 1e-6 limits: ascending (0, 45, 90); pair-first (45, 0, 0) | to 1e-6 |
| C7-g0 antisymmetric reading det H | max 2.6e-15 (identically 0) |
| C7-g1 det H = 2 D12 D13 D23 k^8 = Tr(H^3)/3, Tr H^2 formula | 7.1e-15 |
| C7-g2 kappa = 1: 6 critical points, S3-invariant; max at D12 = D23 = 1/sqrt12, C = 4/12^1.5 | 0.0962250449 both |
| C7-g3 grid+brentq vs SLSQP global max at kappa = 0.24 | C 6.4087261614e-02 both |

**Disclosed comparator error (trial 1, not committed as a run).** The pre-registration put the
C6-g4 kappa -> 0+ limit at (45, 0, 0) for the *ascending* order. Ascending places the pure |5>
state in column 2, so its limit is (0, 45, 90). The (45, 0, 0) limit belongs to the pair-first
order. Trial 1 failed that gate. I then split it into g4a (ascending) and g4b (pair-first) and
added pair-first as a reported order. No flavor number changed between the trial and the run.
Trial 1 output: `files/R1-calc4-c6g4-trial1.txt` (crew folder).

## Key results

| Candidate | Pre-registered prediction | Result | Status |
|---|---|---|---|
| C1 max commutator, N1, N2 <= 60 | 0 (<= 1e-12) | 1.259e-15 over 1830 context pairs, 34794 projector pairs | holds |
| C8 Q(kappa = 0.24) | 0.346 +- 0.005 | 0.346178; eig D_F = (0.75977, 0.999619, 1.240611) | holds |
| C8 kappa for Q = 2/3 | ~1.2 +- 0.05 | **0.867565** (k^2+k^6+k^8 = 1.5 exactly); eig all positive; implied m1/m3 = 2.675e-3, m2/m3 = 3.941e-2 vs data 2.795e-4, 5.887e-2 | **refuted** |
| C6 kappa = 0.24 (th12, th13, th23) | th12 ~45, others small | ascending (4.65, 44.88, 85.93); descending (4.66, 44.93, 87.49); pair-first (44.98, 3.30, 0.79) | holds (pair-first) |
| C6 joint 3-sigma, kappa in (0,1) | none | 0 hits canonical; 0 hits over all 36 assignments x 4 NuFIT rows | holds |
| C7 u* (global max of det H on Tr H^2 = 1) | not predicted | D12 : D23 : D13 = 1 : 23.1785 : 24.1785; 6 critical points (+-3 pairs) | - |
| C7 masses within 10% of both m_e/m_tau, m_mu/m_tau | none | none, any direction, any r in [-100,100], M_Z and 1e12; best r = +-1.3315 gives 1.7025e-3, 0.37047 vs 2.7946e-4, 5.8873e-2 (relative deviation 5.092, 5.293); **fix-forward (#18):** refined minimax 5.292 / 5.292 at r = +-1.33170 (validator capture), so the defensible figure is 5.29 for both | holds |

Data reference: Koide Q of the Huang-Zhou charged leptons is 0.667824 (M_Z) and 0.667852 (1e12).

## Interpretation

What the numbers show:

- **C1 is closed on the record.** Sub-cycle sector projectors of any two contexts up to N = 60
  commute to round-off, and the same estimator does detect a non-commuting clock. They give zero
  mixing, as the Part 2 algebra said.
- **C8.**
  - Under sqrt(m) = eig(D_F), canon's kappa = 0.24 gives Q = 0.346, not 2/3.
  - Q = 2/3 is reachable at kappa = 0.8676, not ~1.2. The theorist's hand estimate kept only the
    k^2 term; the k^6 and k^8 terms move it.
  - Even at that kappa, the implied mass ratios miss the data: m1/m3 = 2.6754e-3 vs m_e/m_tau =
    2.7946e-4, and m2/m3 = 3.9414e-2 vs m_mu/m_tau = 5.8873e-2. So Koide at kappa = 0.8676 is a single relation, not a mass fit.
- **C6.**
  - Read as a mixing matrix, eigvecs(D_F) gives one near-maximal angle (the 1-2 pair) and two
    small ones (pair-first at 0.24: 44.98 / 3.30 / 0.79 deg). Other orders relabel the same
    matrix.
  - No kappa in (0, 1) and no assignment of rows and columns puts all three angles in NuFIT 6.0
    3-sigma at once. The route is excluded by data, not only by its kappa value.
  - Fix-forward (item #18): the margin is thin on the permuted, kappa-free route. The validator's
    closest approach is 0.370 deg outside the box (kappa 0.9527, rows (2,1,0), columns (1,2,0),
    IC19 NO, theta_13 (theta one-three) 7.81 deg below its range), from `run-2026-10-24-validate.txt`.
- **C7 (conditional on the symmetric reading).**
  - The cubic invariant fixes a VEV direction with zero continuous parameters:
    |a1-a2| : |a2-a3| : |a1-a3| = 1 : 23.18 : 24.18. That is the hierarchy
    |a1-a2| << |a1-a3|, |a2-a3| that `spectral-triple.md` sec 5 states as its VEV analysis, here
    from det H alone.
  - The masses that direction gives miss both lepton ratios at every r. At the best r the
    relative deviations are 5.092 and 5.293 (M_Z) on the r grid. Fix-forward (item #18): refined
    continuously, the minimax of max(rel dev) is 5.292 with both deviations equal, at r = 1.33170.
    Here rel dev = |model ratio / measured ratio - 1|, the absolute value of the model mass ratio over
    the measured one, minus one. The 5.092 was a grid artefact (`run-2026-10-24-validate.txt`).
  - The |r| -> inf limits (H-dominated) are also far off: 0.174/0.826 for u*, and
    3.98e-4/0.9996 for the near-degenerate pair of critical points.

What the numbers do **not** show:

- Nothing here tests C2-C5 (closed in Part 2 by algebra or literature), mixing from C7 (needs Q5:
  how sectors differ), or any other reading of H, sqrt(m) or the flavor points.
- C7 depends on the symmetric reading of H (Q7, not ruled by Chazz). Under the literal
  antisymmetric reading det H = 0 identically and C7 does not exist.
- The C7 mass scan covers r in [-100, 100] plus the r -> inf limit. Ratios are scale-free, so
  this covers the line except for interpolation between grid points (step 5e-4).
- C6 uses the 1-D 3-sigma ranges per angle, not the joint NuFIT chi^2. With zero hits under the
  looser 1-D box, the joint test would also give zero.
- The C7 agreement with canon's |a1-a2| << ... statement is qualitative. Canon gives no ratio to
  compare to.

## Canon disposition

No `content/` edit (calculator scope). For the lead and Chazz:

- `spectral-triple.md` sec 5 could gain "det H (symmetric reading) fixes the VEV direction,
  coupling-independently: D12 : D23 : D13 = 1 : 23.18 : 24.18 at kappa = 0.24", which reproduces
  the stated |a1-a2| << |a1-a3|, |a2-a3|. This waits on Q7, and the direction does not fix the
  masses.
- `files/R1-derivation.md` Part 2 C8 hand value "kappa ~ 1.2" should read 0.8676 (this run).
- No Koide relation is in canon, so C8 changes nothing there.

## Independent reproduction (validator-2, item #17)

`validate_candidates.py` -> `run-2026-10-24-validate.txt` (all validator gates pass, exit 0). Written from
this record only. `triple_candidates.py` is neither imported nor copied. Each candidate uses a different route:

- **C1.** One projector of each pair is an FFT mask (keep modes j with j*q = 0 mod L). The other is a
  position-side average over the residue class i mod q. Gate: the two agree, are idempotent and have
  rank q (L <= 48, 4.4e-16). Here q is the period N/m and L is lcm(N1, N2), the least common multiple
  of the two cycle lengths. Positive control: a clock does not commute (0.28-0.63). The script also
  checks the closed-form reason, P_q P_q' = P_gcd(q,q'): the projector onto period-q functions times
  the projector onto period-q' functions equals the projector onto period gcd(q, q'), their greatest
  common divisor.
- **C8.** Closed form Q = (3 + 2(k^2+k^6+k^8))/9: Q (the Koide ratio) equals three plus twice the sum of
  k (kappa) squared, k to the sixth and k to the eighth, all over nine. Eigenvalues come from the
  characteristic polynomial. kappa* (kappa-star, the kappa where Q = 2/3) is the only positive real root
  of k^8 + k^6 + k^2 - 3/2, read as k to the eighth plus k to the sixth plus k squared minus three halves
  (numpy.roots).
- **C6.** An own trigonometric 3x3 eigensolver (gated against eigvalsh at 1.4e-14) on a different
  kappa grid: 2e5 midpoints, all 36 permutations x 4 NuFIT rows.
- **C7.** C/Q^{3/2} depends only on t = D23/D12. Read aloud: C (det H, the determinant of H) divided by
  Q (Tr H^2, the trace of H squared) to the power three halves depends only on t, which is D-two-three
  (a2 - a3) over D-one-two (a1 - a2). So the critical directions are the roots of a cubic
  in t. That needs no grid and no SLSQP. Gate: at kappa = 1 the roots are {-2, -1/2, 1} and the
  max is 4/12^1.5, four over twelve to the power one and a half. Masses come from the own eigensolver
  over the whole real r line (map r = s/(1-|s|): r, the coupling, equals s over one minus the absolute
  value of s, with s in (-1, 1); 2e6 points), refined by bounded minimisation of max(rel dev).

| Number | Record | Validator | Agreement |
|---|---|---|---|
| C1 max commutator, 1830 / 34794 pairs | 1.259e-15 | 1.848e-15 (same counts) | both round-off, below 1e-12 |
| C8 Q(0.24) | 0.346178 | 0.346178 | 6 digits |
| C8 kappa* | 0.867565 | 0.867565 (unique positive root) | 6 digits |
| C8 eig D_F(kappa*); m1/m3, m2/m3 | (0.124114, 0.476373, 2.399513); 2.6754e-3, 3.9414e-2 | same | as printed |
| C8 data Koide Q (M_Z / 1e12) | 0.667824 / 0.667852 | same | 6 digits |
| C6 angles at 0.24 (asc / desc / pair-first) | 4.6529/44.8829/85.9262; 4.6566/44.9278/87.4946; 44.9775/3.2950/0.7868 | same | 4 decimals |
| C6 joint 3-sigma hits, kappa in (0,1) x 36 perms x 4 rows | 0 | 0 | exact |
| C7 critical directions (6) and C values | as listed | same to 7 digits; t roots -24.62462, -0.499415, 23.17850 | 7 digits |
| C7 u* D12 : D23 : D13 | 1 : 23.1785 : 24.1785 | 1 : 23.17850 : 24.17850 | 6 digits |
| C7 any r with both ratios within 10% | False | False (whole real line) | exact |
| C7 best r, dir 0 (M_Z) | +1.3315, rel dev (5.092, 5.293) | +1.33170, rel dev (5.292, 5.292) | minimax 5.293 vs 5.292; first component differs |

Tolerance: agreement to the digits the record prints. Both sides are double-precision linear algebra
on the same closed-form inputs, so any difference beyond print rounding would mean a defect.

**One reporting difference (not a verdict change).** For C7 the record's "best r" is the grid point
(step 5e-4) that minimises max(rel dev). There the m1/m3 deviation is 5.092 and the m2/m3 deviation
is 5.293. The validator refines r continuously. The minimax lands where the two deviations are equal,
5.292 / 5.292 at r = 1.33170. So the minimax value agrees (5.293 grid vs 5.292 refined). The record's
"5.09" is a grid artefact: m1/m3 changes fast near this r, from 1.7025e-3 at 1.3315 to 1.7584e-3 at
1.3317. The same happens for every direction and both scales. The defensible statement is "best
minimax relative deviation 5.29 (M_Z)". Suggest the record's Key results and verdict quote 5.29 for
both, or say which component is minimised.

**Not in the record, from the validator's scan.** The C6 look-elsewhere scan has zero joint-3-sigma hits.
Its closest approach comes within 0.370 deg of a box: kappa = 0.95274, rows (2,1,0), columns (1,2,0),
IC19 NO, angles (34.49, 7.81, 49.92) deg, with th13 below the range. So "excluded by data" holds, but
by a thin margin on the permuted, kappa-free route. At canon kappa = 0.24 the route is far off.

What this does not show: the validator uses the same readings as the record. These are the symmetric H
(Q7), sqrt(m) = eig D_F (Q8), and one sector point-diagonal (Q5). The C1 lift into Z_lcm is also the
same. No other reading is tested.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-triple-candidates/triple_candidates.py
```

Runtime ~3 min (the C6 permutation scan dominates). Exit code 0 iff all gates pass.

---
topic: triangle-frustration-spectra
title: "Does the triadic functional E_tri, fed mass spectra only, produce any mixing or frustration?"
question: "With spectra-only input (diagonal H_i built from measured masses, one common unit) and real-orthogonal R_i, does min E_tri give any nonzero mixing angle or any frustration (min > sum of the pairwise edge bounds B_ij), for (a) the 3-sector canon cycle E12+E23+E31, (b) the 3-sector script orientation E12+E13+E23, (c) K4 on (u, d, e, nu)?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-2, item #6, R1)
authors: [CKR (direction), calculator-2 (crew flavor-fit-emergence-of-b5a3)]
status: complete
version-context: "v0.27.1 -> none (calculation only; canon implications handed to the lead)"
scripts: [frustration_spectra.py (imports calculations/triadic-simplex/triadic_simplex.py), validate_frustration.py, labellings.py (item #15)]
runs: [run-2026-10-24.txt, run-2026-10-24-validate.txt, run-2026-10-24-labellings.txt (labellings.py @ f03ab1d), run-2026-10-24-labellings2.txt (labellings.py @ 914d490)]
requires: [python3, numpy, scipy]
ground-truth: ["Hoffman-Wielandt: one-rotation E_direct min = sum (lam_up - lam_up)^2 (analytic minimizer 2.1e-15 rel)", "von Neumann trace inequality: two-rotation edge min = B_ij on singular values (descent 5.5e-12 of scale; = HW on PSD pairs, 9.2e-16); E_ij >= B_ij in 10^4 random draws (min margin +4.2e-2 of scale)", "commuting inputs (diagonal, one common order): min E_tri = sum B_ij, canon cycle / i<j / K4 (<= 3.1e-16 of scale)", "shared-eigenbasis isospectral inputs: min = 0 (<= 2.1e-29 absolute)", "triadic-simplex capture line 28, min E_tri = 4.3908, reproduced from its own seed sequence (4.390791)"]
verdict: "Prediction holds in all 12 spectra-only cases. Diagonal H_i from measured masses (u, d, e at M_Z from Huang-Zhou; nu from NuFIT 6.0 NO with m1 = 0), as m^2 or as m, give min E_tri = sum B_ij to <= 8.6e-16 of scale under the canon cycle, the i<j orientation, K4 and the 4-cycle. The minimizer is one diagonal sign matrix per sector, and every readout angle is 0 (largest raw residue 3.7e-9 deg, at an energy cost below resolution). So E_tri with spectra-only input predicts no mixing. Separately, the committed 4.3908 'isospectral frustration' was computed on non-symmetric Q^T H0 Q' inputs. Genuine Hermitian isospectral inputs with independent eigenbases are also frustrated (descent min 5.06 cyclic / 5.85 i<j at d = 4), and with a shared eigenbasis the min is 0."
canon: ["draws on content/framework/operator-system.md sec 3 (E_tri, cyclic frustration sentence :102-106), content/framework/flavor-alignment.md:27-29 (A4), content/EQUATIONS.md:158 (triadic row); reruns calculations/triadic-simplex/ frustration line (its capture untouched); spec crew file files/R1-derivation.md secs 3 and 7; no content/ file edited"]
register: rigorous (numerical validation of the spec's Steps 3-6 and 8, gated against Hoffman-Wielandt / von Neumann); the flavor reading (relative eigenbases = mixing) is the canon's A4, not this topic's
---

# Does the triadic functional E_tri, fed mass spectra only, produce any mixing or frustration?

## Question

Item #6 (R1). The internal survey picked E_tri's cyclic frustration as the one internal object that might forbid
the zero-mixing minimum that every pairwise functional relaxes to (crew files `R1-survey-internal.md`,
`R1-derivation.md`). The theorist's algebra (Steps 3-6) predicts that with spectra-only input the frustration
vanishes and the minimizer reads as zero mixing. This topic tests that prediction numerically, and it reruns the
committed 4.3908 frustration number on Hermitian inputs (Step 8).

## Method

`frustration_spectra.py` imports `calculations/triadic-simplex/triadic_simplex.py`: its rng, helpers, HW anchor and
exact block-Procrustes coordinate descent. That descent already accepts any oriented edge list (i, j) -> E_ij, so
the canon cycle and the i<j orientation are just edge lists. R_i range over all of O(3), with random restarts in both
det components. Gate 4b runs first. It replays `report_pairwise()` silently and then builds the committed inputs, so
the rng sequence matches the 2026-07-20 capture. Restarts and sweeps: 40 x 400 in gates 3-5, 10 x 3000 in gate 1,
40 x 2000 in the flavor cases. The default 200-400 sweeps left some PSD pairs short by 1.2e-5 of scale (block
descent converges linearly), so the sweep count was raised until gate 1 passed. No algorithm changed.

The flavor inputs are diagonal H_f in GeV with ascending entries: u, d, e from Huang-Zhou at mu = M_Z, and nu =
(0, sqrt(dm21), sqrt(dm31)) from NuFIT 6.0 IC24 NO (data reused from `flavor-emergence-baseline/data/` and
`theta23-littlest-seesaw/data/nufit6/`). Each case runs with H = diag(m^2) (primary, A4) and with H = diag(m)
(secondary). The readouts are the PDG angles of R_i^T R_j per edge and of each R_i. Each angle is the distance to the
nearest signed permutation, and its energy cost is (1/2) kappa theta^2, with kappa the exact curvature for rotating
R_j in that plane. A nonzero angle whose cost is below 1e-12 of scale is marked unresolved (declared in advance).

## Ground truth & validation

| Gate | Known answer | Result |
|---|---|---|
| 1 HW | one-rotation min = sum (lam_up - lam_up)^2 | analytic R*: 2.06e-15 rel |
| 1 von Neumann | two-rotation edge min = B_01 (singular values); = HW for PSD | 5.51e-12 / 9.15e-16 of scale; B_01 < HW in 17/20 indefinite pairs |
| 2 edge bound | E_ij >= B_ij always | min margin over 10^4 draws +4.17e-2 of scale |
| 3 commuting | diagonal, common order: min = sum B | canon cycle 2.7e-16, i<j 4.1e-17, K4 3.1e-16 of scale |
| 4a shared basis | Q H0 Q^T, one Q: min = 0 | <= 2.06e-29 absolute (d = 3, 4, both orientations) |
| 4b committed number | triadic-simplex capture: 4.3908 | 4.390791 |
| 5 orientation | E_ij != E_ji, so cyclic != i<j | differ in 5/5 inputs (6.4e-4 to 2.2e-2 of scale) |

Two gate failures on the first trial were mine, not the theory's. Both were fixed before any flavor number was read,
and the dev runs were not kept. (i) I compared the two-rotation descent against HW (signed eigenvalues). The right
value is B on singular values, which is lower for indefinite H. (ii) I gave diagonal inputs independent random
orderings. Those are permuted eigenbases, which by Step 5 are frustrated. That case is now printed as a labelled
observation (excess 1.5e-5 to 2.3e-1 of scale), not as a gate.

## Key results

| Case | sectors | (min - sum B)/scale, m^2 / m | max resolved angle |
|---|---|---|---|
| (a) canon cycle | u, d, e | -7.4e-16 / -5.1e-16 | 0 |
| (a) canon cycle | e, nu, d | -7.7e-16 / -3.2e-16 | 0 |
| (b) script i<j | u, d, e | -7.4e-16 / -6.4e-16 | 0 |
| (b) script i<j | e, nu, d | -2.9e-16 / -1.6e-16 | 0 |
| (c) K4 i<j | u, d, e, nu | -5.9e-16 / -8.6e-16 | 0 |
| (c) K4 4-cycle | u, d, e, nu | -7.4e-16 / -5.1e-16 | 0 |

E_tri(R = I) equals sum B_ij to all 13 printed digits in every case. The descent minimizers are diagonal sign
matrices (det +-1). The largest raw off-permutation angle on any edge is 3.7e-9 deg (K4 4-cycle, m^2), and every
nonzero raw angle sits below the resolution cost.

Corrected frustration (gate 4a; the committed 4.39 was on non-symmetric inputs, with ||H - H^T|| up to 3.00 and
eigenvalues off H0's by up to 1.66, though singular values matched to 1.1e-15):

| d | orientation | independent Q_i: min (rel scale) | shared Q: min |
|---|---|---|---|
| 4 | canon cycle | 5.0624 (7.6e-2) | 2.1e-29 |
| 4 | i<j | 5.8507 (8.8e-2) | 7.3e-30 |
| 3 | canon cycle | 3.8246 (8.0e-2) | 6.9e-31 |
| 3 | i<j | 12.1897 (2.5e-1) | 2.2e-30 |

(The H0 here is a new draw, not the committed one, so these numbers are not a like-for-like replacement of 4.3908.)

## Interpretation

**What the numbers show.**
- Steps 3-6 of the spec hold numerically. With spectra-only input, min E_tri sits on the edge bound sum B_ij, the
  minimizer is a common diagonal sign matrix, and every readout gives zero mixing. This holds for both
  orientations, for K4, for the 4-cycle, and with H as m^2 or m.
- Under A4's identification (mixing = relative eigenbases), E_tri therefore predicts no mixing from mass spectra.
- The frustration that canon names (operator-system.md :102-106) is real for Hermitian isospectral sectors, but only
  when their eigenbases differ (gate 4a). It vanishes for a shared eigenbasis, and it also appears for permuted
  diagonal orderings. Frustration measures eigenbasis disagreement, which under A4 is the mixing itself, so it is an
  input, not an output (spec Step 7).
- The committed 4.3908 is a true number for its construction (min > sum B = 0 for non-symmetric inputs with
  independent left/right bases), but it was not computed on Hermitian isospectral inputs.

**What they do not show.**
- They do not show that the gate-4a minima are global. Descent values are upper bounds, and "min > 0" means 40
  restarts found nothing at 0. The spectra-only minima, by contrast, are certified: they meet the proven lower bound.
- They say nothing about non-diagonal inputs from another source (G1), about the relative-frame form (G6), or about
  unitary R and CP phases (G5). Those are questions for Chazz.
- Below the resolution floor (rotations among m_e^2- and nu-sized directions at m_t^2 scale), the minimizer's angle
  is a statement about conditioning, not about the functional. Zero mixing there follows from the algebra (Step 6),
  not from this run.
- m1 = 0 and the M_Z scale are choices. The prediction does not depend on them, but neither was scanned.

## Independent reproduction

The validator (crew item #10) wrote `validate_frustration.py`, captured in `run-2026-10-24-validate.txt` (29 checks,
0 failures, about 5 min). It never runs the block-Procrustes descent. Instead it uses L-BFGS-B over so(d), with
R_i = R0_i expm(A_i), the exact gradient through `expm_frechet`, Haar starts from `scipy.stats.ortho_group` (both det
components), own seed 1010, and re-centred polish. ΣB_ij is computed in closed form on singular values. Flavor
inputs are rebuilt from the data CSVs.

The calculator's random inputs (4b, 4a) were recovered by replaying `frustration_spectra.py` with
`ts.procrustes_coordinate_descent` replaced by a stub. The stub draws the same rng numbers (restarts × n `rand_orth`
calls, independent of sweeps) and records the matrices. The recovered 4b inputs match the capture's asymmetry, 3.0018.

**Tolerances, and why.**

- Gate numbers: 1e-5, because the capture prints 6 decimals.
- ΣB against the capture: 1e-12 relative, because the capture prints 13 digits.
- Spectra-only min against ΣB: 1e-10 of scale. That is L-BFGS's precision floor (about 1e-11), well inside the
  record's REL_TOL of 1e-9.

**Agreement.**

| Quantity | Record | Validator |
|---|---|---|
| Minimizer gate (ground truth) | — | edge min = B on singular values to 1.5e-15; PSD pairs = HW to 4.8e-15 |
| 4b, committed non-symmetric inputs | 4.390791 | 4.390791 |
| 4a d = 4, cyclic | 5.062419 | 5.062419 (diff 4.5e-7) |
| 4a d = 4, i<j | 5.850716 | 5.850716 (diff −1.1e-7) |
| 4a d = 3, cyclic | 3.824611 | 3.824611 (diff 4.2e-7) |
| 4a d = 3, i<j | 12.189677 | 12.189677 (diff −8.6e-8) |
| 4a shared Q | 0 | ≤ 8e-18 |

The 4a differences are all within the capture's rounding. A different algorithm landing on the same values also makes
it more likely that the 4a descent minima are global, though that is still not a proof. On fresh Hermitian
isospectral draws with independent eigenbases (own seed, 5 per case), every case is frustrated, with min/scale from
8.3e-3 to 2.2e-1.

**Spectra-only flavor cases (all 12).**

- ΣB_ij equals the capture to all 13 printed digits.
- E_tri(R = I) = ΣB, which is the proven lower bound.
- L-BFGS never went below it: (min − ΣB)/scale ranges from −2.6e-15 to +1.0e-11.

So zero mixing is a certified global minimum in every case, which agrees with the record.

**What this route does not reproduce.** The record's "every readout angle 0 (raw residue ≤ 3.7e-9°)" is a property of
its descent's endpoint. It is not something the functional determines in every plane. At L-BFGS's precision floor,
the endpoints carry raw angles of up to about 55°, at energies no lower than zero mixing. The diagnostics show why:

- The ν frame carries almost no energy. A random R_ν with all other frames = I changes E by at most 4.1e-11 of
  scale (m) and at most 1e-16 (m²).
- In the two K4 m² cases, rotations among light-sector directions are also flat at this resolution.
- In one K4 m² case, a "resolved" 13.4° point lies 1.1e-12 of scale *above* zero mixing. It is an unconverged point,
  not a minimum.

This matches the record's own caveat that sub-resolution angles follow from the algebra, not from the run. It is a
difference in tool precision, not a disagreement.

Dev runs of this script, with a per-edge resolution criterion that misattributed the free ν frame, were overwritten
before commit and are not kept.

## Canon disposition

No `content/` file edited. Handed to the lead for Chazz:
1. `operator-system.md` :102-106 and `EQUATIONS.md` :158: "min E_tri > 0 even when all three sectors are
   isospectral" stands only with "and their eigenbases differ". For shared or commuting eigenbases min = sum B
   (= 0 if isospectral). The 4.39 supporting it was computed on non-symmetric inputs (spec sec 5 a-b).
2. The edge orientation is material: E31 vs E13 change the minimum (gate 5). Spec G4.
3. The triadic-simplex record should carry a pointer to this topic for its frustration line. That edit belongs to
   whoever holds that record; this item did not touch it.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/triangle-frustration-spectra/frustration_spectra.py
```

## Labellings (item #15, adversary objection 7)

### Pre-registration (written before the run, 2026-10-24, calculator-4)

- **Question.** E_ij = ||H_i R_j - R_i H_j||_F^2 (`operator-system.md:85`) is not covariant under
  relabelling one sector's basis alone. With spectra-only diagonal inputs, does any assignment of
  generations to diagonal positions (a labelling) give frustration (min E_tri > sum B_ij) or a
  resolved nonzero mixing angle in the generation basis? This includes the inverted neutrino
  ordering (IO, m3 = 0) in generation order. Does any resolved PMNS land inside NuFIT 6.0 3-sigma?
- **Setup.** Same functional, descent, inputs and six cases as `frustration_spectra.py`, plus the
  IO spectrum (NuFIT 6.0 IC24 IO bfp, m3 = 0, generation order (m1, m2, 0)).
  - Sector 0 stays in generation order, because the simultaneous relabel of all sectors is an
    exact symmetry (gate L2). Every other sector runs over all 3! orders: 36 labellings per
    3-sector case, 216 per K4 case.
  - Both NO and IO for every nu case, and H = m^2 and m.
  - Descent: 20 restarts x 1000 sweeps. The 10 most frustrated labellings are rerun at 40 x 2000
    as a convergence spot-check.
- **Readout.** Mixing is read in the generation basis, U[g, h] = (R_i^T R_j)[pos_i(g), pos_j(h)].
  - An angle counts as resolved if rotating R_j by pi/4 in some plane costs >= 1e-12 of scale.
  - PMNS = U(e, nu), with PDG angles. NuFIT 6.0 3-sigma uses the 1-D range per angle and the rows
    of the matching ordering.
  - Trial factor T = the number of PMNS-bearing configurations scanned (labellings x NO/IO x
    power x nu cases).
- **Gates.** (L1) The generation labelling (NO) reproduces this topic's capture in all 12 cases:
  min = sum B within 1e-9 of scale and no resolved angle. (L2) A simultaneous relabel of all
  sectors leaves min E_tri unchanged (5 random diagonal triples, 1e-9 of scale). The size of the
  single-sector relabel change is printed as an observation.
- **Prediction.**
  - (i) Some non-generation labellings are frustrated (objection 7 saw it on random inputs).
  - (ii) The PMNS angles are unresolved, or a frustrated minimizer lands on a signed permutation;
    no resolved PMNS lies inside NuFIT 3-sigma.
- **Refutation.** Any resolved PMNS inside the NuFIT 6.0 3-sigma box. Such a hit is reported with
  trial factor T and is not a prediction until a labelling rule fixes it in advance.

### Results (runs `run-2026-10-24-labellings.txt` and `-labellings2.txt`)

**Gates.** Both pass in both runs.
- L1 (generation labelling, 12 cases): |min - sum B|/scale <= 8.65e-16, largest resolved angle
  4.60e-13 deg (run 2).
- L2 (simultaneous relabel): 1.70e-14 of scale.
- Observation: a single-sector relabel moves min E_tri by up to 6.658e-02 of scale, confirming the
  non-covariance (`operator-system.md:85`).
- Convergence spot-check: the 10 most frustrated labellings rerun at 40 x 2000 lower their excess
  by at most 7.711e-16 of scale.

| | Result (run 2; run 1 identical on these lines) |
|---|---|
| Labellings scanned (NO + IO, m^2 and m) | 2160 |
| Frustrated (min - sum B > 1e-9 of scale) | 1480 |
| Frustrated, u/d/e cycle and i<j, m^2 / m | 24 and 32 / 33 and 35 of 36; max excess 8.664e-05 / 7.561e-03 |
| Frustrated, e/nu/d (NO and IO), any power | 0 of 36 (max excess 2.069e-11) |
| Frustrated, K4 i<j m^2 / m | 192 / 210 of 216 |
| Frustrated, K4 4-cycle m^2 / m | 96 / 180 of 216 |
| PMNS-bearing configurations (trial factor T) | 2016 |
| PMNS with the nu frame resolved (pi/4 rotation of R_nu >= 1e-12 of scale) | 108; max 6.229e-12 |
| NuFIT 6.0 3-sigma hits (ordering-matched rows) | **0 / 2016 (0 resolved)** |

Example frustrated quark minimizer (m^2, canon cycle, labels 012/012/021): excess 8.663e-05 and a
generation-basis u-d angle th23 = 20.325 deg. Resolution of both frames is 7.8e-05.

**Readout defect, disclosed.**
- Run 1 counted an edge angle as resolved if the j-frame alone was pinned. On nu edges that is
  wrong (the nu frame is flat), so run 1 reports 1290 "labellings with a resolved mixing angle".
- Run 2 requires both frames pinned and reports 1171. This still certifies the frame, not the plane
  of the reported angle. Run 2 still reports, for example, a 35.4093 deg d-e angle in an
  unfrustrated e/nuNO/d labelling. That angle has to sit in a flat plane spanned by light masses.
- So **1171 is an upper bound** on labellings with a genuinely fixed nonzero angle.
- A plane-level test (snap the edge to its nearest signed permutation and require the energy rise
  >= 1e-12 of scale) has not been run.
- Frustration counts and the NuFIT result do not depend on this test.

**Interpretation.**
- What it shows:
  - Objection 7 is right on frustration. Labellings that do not put every sector in a common
    order frustrate E_tri on spectra-only inputs (1480 of 2160). Some frustrated quark minimizers
    carry resolved-frame, generation-basis angles far from a permutation (about 20 deg in u-d).
  - Every labelling with e and nu, under NO and IO, either leaves the nu frame flat (1908 of 2016)
    or is pinned at <= 6.229e-12 of scale (108).
  - None lands in NuFIT 6.0 3-sigma, so with T = 2016 there is nothing to correct for.
  - The generation-order IO case is unfrustrated, like NO.
- What it does not show:
  - That any labelling is canon. Canon gives no rule assigning generations to diagonal positions,
    so a nonzero angle here is a labelling choice, not a prediction.
  - That the quark angles match CKM (not scored).
  - The exact count of genuinely fixed angles (upper bound only, above).

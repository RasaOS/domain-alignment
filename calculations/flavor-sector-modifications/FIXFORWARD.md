# Fix-forward #21 (R1): pre-registration

Item #21 reruns the one- and two-parameter verdicts of this topic under the objections in
`files/R1-adversary.md` Part 3 (obj 13-19). The old script, `sector_modifications.py`, and its capture,
`run-2026-10-24.txt`, are untouched. The new script is `fixforward_modifications.py`, which imports the old
module. Its capture is `run-2026-10-24-fixforward.txt`.

**Every configuration here is a modification, not canon**, as in the parent record.

This file was written and committed before the new script produced any flavor number. The results are folded
into the parent `README.md` once its current holder releases it.

## Question

Once the coarse grid, the fixed labelling, the single e-sector choice for M5, the M > 0 restriction, the silent
√|eig| and the missing IO branch of M3 are all removed, does any configuration of the parent record put all three
lepton angles inside the NuFIT 6.0 IC24 3σ box, under some labelling and at a physical point?

## What changes (objection → change)

- **13 (grid).**
  - 1-D r scans: r ∈ [−5, 5], step 0.001 (10001 points). Each of the 20 lowest local grid minima is then refined
    with a bounded scalar minimiser.
  - 2-D scans: r ∈ [−5, 5] at step 0.02 (501 points), crossed with φ ∈ [0, 2π) at 1° (360 points) or with
    t = asinh(y) (301 points, below).
  - Then 64 Nelder–Mead starts (seeded) in the full 2-D space, plus one start from the grid best.
- **14 (labelling).** At every evaluated point, all 36 labellings are scored: 6 row permutations (charged-lepton
  labels) × 6 column permutations (neutrino labels) of |U|. Each is scored against both IC24 rows, NO and IO, so
  each point gets 72 labelled scorings. The minimum over them is reported, with trial factor 72 stated. The
  ruling-C labelling of the parent record is also reported, for comparison.
- **15 (M5 e-sector).** P3 and P4 are each run twice:
  - e = m_D, the parent's choice;
  - e point-diagonal, U_e = 𝟙.
- **16 (M3 IO).** The lead's IO definition is κ_ν = √(m1/m2), with m3 = 0 and the masses from the IC24 IO
  splittings: m2 = √|Δm²3l|, m1 = √(m2² − Δm²21). This gives two new configurations:
  - Z2-IO, 0 parameters;
  - P2-IO, 1 parameter (r).
  The NO branch is rerun alongside.
- **18 (signed M, no silent √|eig|).** The heavy scale enters as y = 1/M, signed, with y ∈ [−10³, 10³]. 1-D scans use
  t = asinh(y) on a uniform grid of 20001 points; 2-D scans use 301 points. Since m_D is real symmetric here,
  N(y) = m_D (𝟙 − y P_n) m_D^T (read aloud below) is exactly the parent's E2 matrix. It is scored under two
  readings:
  - **E2-mass² (the parent's ruling E):** H_ν = N(y). Points where H_ν has a negative eigenvalue (relative
    −1e-12) are **disqualified** and reported separately. They are tachyonic, not neutrino masses.
  - **Type-I (my reading of the item's "H_ν = m_D M⁻¹ m_D^T"):** m_ν = N(y), the Majorana mass matrix of a type-I
    seesaw whose inverse heavy matrix is M_R⁻¹ = 𝟙 − y P_n (unit heavy mass on the two other points). Then
    H_ν = m_ν m_ν†, masses = |eig m_ν|, and no square root is taken.
  The two readings share eigenvectors, so the angles are identical at the same y. Only the PSD mask and the
  splitting ratio R differ. The pinned limit M_R⁻¹ ∝ P_n is S5's rank-one H_ν (adversary obj 19). That is covered
  by P5, which is rerun with all 36 labellings.
  **The heavy matrix is a reading, not a ruling.** I flagged it to the lead by note. If the lead rules a different
  M_R, the type-I rows are superseded.
- **17 (headline).**
  - The headline metric is box membership and the box distance D (below).
  - χ² on the three angles is reported with its **exact** tail probability. The χ² statistic is still built from
    NuFIT's asymmetric 1σ, so it is a Gaussian-σ construction. No NuFIT Δχ² profile is committed in the repo, so
    none is used.
  - Mass observables (R, log10 m_e/m_τ, log10 m_μ/m_τ) are reported as separate pulls at the angle-best point,
    never summed into the angle χ².
- **19 (scope).** The verdict lines are scoped to "under rulings A–F (+ the IO definition and the readings
  above)". M5 is written as "E2, and the type-I reading", never as "the seesaw".

## Definitions (fixed in advance)

- **Box.** IC24 3σ ranges on θ12, θ13, θ23 for the scored row (NO or IO), as committed in
  `theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv`. IC19 is reported at the best point only.
- **Box distance.** D = max_k e_k / σ_k, with e_k = max(lo_k − x_k, x_k − hi_k, 0) and σ_k the 1σ on the side of
  the excess. So D = 0 ⇔ inside the box.
- **Angle χ².** χ²_ang = Σ_k ((x_k − b_k)/σ_k±)², as in the parent record.
- **Exact tail.** log10 Q(k/2, χ²/2) for integer dof k. It is computed by the closed recurrence:
  - Q₁ = erfc(√(χ²/2));
  - Q₂ = e^{−χ²/2};
  - Q_{k+2} = Q_k + (χ²/2)^{k/2} e^{−χ²/2} / Γ(k/2 + 1);
  - all in log space.
- **Labelling-free bound (adversary Part 3 (a)).** b_row = cos(lo12)·cos(lo13), from the row's 3σ lower edges.
  If max_ij |U_ij| > b_row, the point is outside that row's box under every labelling.
- **Dof.** 3 angles minus the number of continuous parameters.
- **Trial factors.**
  - Labellings: ×72 (36 × 2 rows).
  - Configurations: T_F = the number of F configurations actually scored (recomputed at run time).
  - Family-wise: log10 p_fw ≤ log10 p_loc + log10(72 · T_F).

## Configuration list (pre-registered; MODIFICATIONS, NOT CANON)

| id | parent | change | params |
|---|---|---|---|
| F-Z1…Z5 | Z1-Z5 | 36-labelling scan + bound | 0 |
| F-Z2-IO | Z2 | IO κ_ν = √(m1/m2) | 0 |
| F-P1a/b | P1a/b | r ∈ [−5, 5] dense, 36 labellings | 1 |
| F-P2-NO / F-P2-IO | P2 | dense r; NO and IO κ_ν | 1 |
| F-P3{a,b,c}-{eD,e1} | P3 | signed y; e = D_F or U_e = 𝟙; E2-mass² (PSD-masked) and type-I readings | 1 |
| F-P4{a,b,c}-{eD,e1} | P4 | (r, t) 501×301 + 64 starts; e = m_D or U_e = 𝟙; both readings | 2 |
| F-P5{a,b,c} | P5 | 36 labellings | 1 |
| F-P6, F-P7 | P6, P7 | (r, φ) 501×360 + 64 starts | 2 |

## Gates (must pass before any flavor number is read)

- **F1 exact tail.**
  - Matches `scipy.stats.chi2.logsf` to relative 1e-9 wherever scipy is finite (χ² ≤ 600, k = 1-5).
  - At χ² = 10⁴, k = 2, it equals −χ²/(2 ln 10) to 1e-9.
- **F2 bound.**
  - The analytic b_row is checked by sampling 2·10⁵ points uniformly in each IC24 row's 3σ box, with δ uniform on
    [0, 2π).
  - The maximum sampled |U_ij| must be ≤ b_row + 1e-12 and ≥ b_row − 5e-3.
  - Prediction: b ≈ 0.843 (adversary's hand number).
- **F3 labelling scan.**
  - Take U(NuFIT IC24 NO bfp, δ = 0) with rows and columns scrambled by a random permutation pair.
  - Scored with all 36 labellings, it must give D = 0 and χ²_ang ≤ 1e-12, with the minimum at the inverse
    permutation.
- **F4 bound consistency.** Over the whole run, every evaluated point with max|U| > max_row b_row must have D > 0
  for all 72 scorings. Violations are counted, and the gate requires 0.
- **F5 parent reproduction (ruling C).**
  - Z1-Z5 angles reproduce the parent capture (:40-66) to 1e-3°.
  - The parent P6-ang point (r, φ) = (0.98434704, 2.4767236) reproduces θ = 26.91/9.04/36.58° and
    χ² = 183.391 (README; capture :162-164) to 1e-2.
- **F6 readings.**
  - At 50 random y, E2-mass² and type-I eigenvectors give identical angles (to 1e-9°).
  - min eig N(y) ≥ 0 ⇔ y ≤ 1 for invertible m_D. This is checked on the 1-D grid for P3, with the mismatch count
    printed. Prediction: 0, by Sylvester's law of inertia.
- **F7 IO assignment.** The Z2-IO κ_ν is computed from the IC24 IO row, with m3 = 0 and κ_ν < 1 printed.

## Predictions (written before running)

- F2: b ≈ 0.843.
- F-Z1…Z5: D > 0 under all labellings (adversary Part 3 (a), (b)).
- F-P5a-c: D > 0 for every θ and every labelling, because the heavy eigenvector holds an entry ≥ 0.972 > b.
- F-Z2-IO: no prediction. κ_ν ≈ 0.99 puts D_F(κ_ν) near the J regime (adversary obj 16).
- All other F configurations: exploratory, with no numerical prediction.

## Refutation / success clauses (pre-registered)

- **Reopen** the 1-/2-parameter tier iff some F configuration reaches D = 0 on IC24 (NO or IO row, any labelling)
  at a point that counts as physical:
  - E2-mass² rows: H_ν PSD;
  - type-I and all non-M5 rows: any point.
  Such a point is reported with:
  - its labelling;
  - IC19 membership;
  - χ²_ang and the exact tail p, with the ×72·T_F family-wise bound;
  - the mass pulls (R, e ratios), separately.
- **Otherwise**, the parent's one-/two-parameter verdict stands, scoped as "no point inside the IC24 3σ angle box
  under any of 36 labellings × 2 orderings, r ∈ [−5, 5], y = 1/M ∈ [−10³, 10³], under rulings A-F + the IO
  definition + the two M5 readings". The minimum D and its configuration are quoted as the near-miss.
- A gate failure stops interpretation of everything downstream.

## Equations, read aloud

- **N(y) = m_D (𝟙 − y P_n) m_D^T:** N of y equals m_D (the Dirac mass matrix) times the bracket (the identity
  matrix minus y, one over the heavy scale M, times P_n, the projector on flavor point n), times m_D transpose.
- **M_R⁻¹ = 𝟙 − y P_n:** M_R inverse (the inverse heavy Majorana mass matrix) equals the identity minus y times P_n.
- **H_ν = m_ν m_ν†:** H-nu (the neutrino mass-squared matrix) equals m-nu (the light Majorana mass matrix) times its
  conjugate transpose.
- **κ_ν = √(m1/m2):** kappa-nu (the neutrino-sector coupling) equals the square root of m1 over m2 (the two heavier
  neutrino masses under inverted ordering, where m3 is the lightest and set to zero).
- **m2 = √|Δm²3l|, m1 = √(m2² − Δm²21):** m2 is the square root of the absolute value of delta-m-squared three-l (the
  atmospheric splitting); m1 is the square root of m2 squared minus delta-m-squared two-one (the solar splitting).
- **D = max_k e_k/σ_k:** D (the box distance) is the maximum over the angles k of e_k (how far angle k lies outside
  its 3σ range, zero if inside) divided by σ_k (sigma k, its 1σ error on that side).
- **χ²_ang = Σ_k ((x_k − b_k)/σ_k±)²:** chi-squared-angles is the sum over k of x_k (the model's angle) minus b_k
  (the NuFIT best fit), divided by sigma-k-plus-or-minus (the 1σ error on the model's side), squared.
- **Q₁ = erfc(√(χ²/2)), Q₂ = e^{−χ²/2}, Q_{k+2} = Q_k + (χ²/2)^{k/2} e^{−χ²/2}/Γ(k/2 + 1):** Q one (the χ² tail
  probability at one degree of freedom) is erfc (the complementary error function) of the square root of chi-squared
  over two. Q two is e (Euler's number) to the minus chi-squared over two. Q at k plus two equals Q at k plus
  chi-squared-over-two to the power k over two, times e to the minus chi-squared over two, divided by Γ (gamma, the
  gamma function) of k over two plus one.
- **b = cos(lo12)·cos(lo13):** b (the largest |U| entry allowed in the box) equals the cosine of lo12 (the 3σ lower
  edge of theta one-two) times the cosine of lo13 (the 3σ lower edge of theta one-three).
- **log10 p_fw ≤ log10 p_loc + log10(72·T_F):** the base-10 log of the family-wise p is at most the base-10 log of the
  local p plus the base-10 log of 72 times T_F (the number of F configurations).

## Addendum A: post-hoc check (written after run-2026-10-24-fixforward.txt, before fixforward_check.py ran)

**Why.** The main run met the reopen clause. 11 two-parameter configurations reach D = 0 on the angles under
labelling-free scoring. Most of their best points use labellings that the predicted neutrino spectrum does not allow:
R < 0 means m2 < m1, and R > 1 means (ν1, ν2) is not the close pair. The angle box alone therefore overstates them.
This check is **post-hoc**, because the question was chosen after seeing the main run. It is exploratory and labelled
as such.

**Question A.** For the 14 two-parameter configurations (P4 × 12, P6, P7), is there a physical point where all of the
following hold?

- The three angles and R = Δm²21/|Δm²3l| are all inside IC24 3σ.
- The point uses a **spectrum-consistent** labelling.

**Spectrum-consistent labelling (fixed here).**

- **Neutrino columns.** The labelled masses must satisfy m1 < m2, and then:
  - NO row: m3 > m2;
  - IO row: m3 < m1.
  - Masses come from the reading:
    - E2: √eig;
    - type-I: |eig|;
    - Dirac (P6/P7): |eig|.
- **Charged-lepton rows.**
  - Where the e spectrum is predicted (e = m_D, P6, P7), the rows are forced to ascending e mass (1 row
    permutation).
  - Where e is point-diagonal (U_e = 𝟙), all 6 row permutations are allowed, since no e masses are predicted.
- **Trial factor.** (6 or 1 rows) × (consistent column assignments, at most 6) × 2 orderings. The bound used is
  72 × 14.

**Method.**

- Each configuration is rescanned on the main run's grids: (r, t) 501 × 301 and (r, φ) 501 × 360.
- The joint objectives are:
  - D₄ = max over the 3 angles + R of e_k/σ_k, where R is "inside" iff |R − b_R| ≤ 3σ_R, with symmetric σ_R as in
    the parent;
  - χ²₄ = χ²_ang + ((R − b_R)/σ_R)².
- The minimum is taken over spectrum-consistent labellings only, followed by 64 seeded Nelder–Mead starts plus the
  grid best, for each objective.
- Dof = 4 − 2 = 2. The exact tail is reported.
- The grid in-box count for D₄ is reported.

**Also.**

- (a) validator-2's minima are re-scored with this code, under ruling C (angles only):
  - P7-ang at (r, φ) = (−0.2746, 2.7843), validator χ² 117.26;
  - P4a-ang at (r, log10 M) = (−5.775, −0.273), 234.20;
  - P4c-ang at (2.593, −0.517), 269.65.
  log10 M maps to t = asinh(10^−log10 M).
- (b) For any survivor, its outputs not fit are printed:
  - m_lightest/m_heaviest;
  - δ (0 or π for real matrices);
  - the e mass ratios, where they are predicted.

**Clause.**

- **A survivor** is D₄ = 0 under a spectrum-consistent labelling at a physical point. A survivor is reported as a
  2-parameter, 4-observable fit of a modification. It is not a prediction, and it is not canon.
- **No survivor:** the 1-/2-parameter tier is "angle box reachable at 2 parameters only with
  spectrum-inconsistent labellings or a missed R", scoped as in the main clause.

**Equations, read aloud.**

- **D₄ = max_k e_k/σ_k over k ∈ {θ12, θ13, θ23, R}:** D-four (the four-observable box distance) is the maximum,
  over the three angles and R, of e_k (how far that observable lies outside its 3σ range) over σ_k (its 1σ error).
- **χ²₄ = χ²_ang + ((R − b_R)/σ_R)²:** chi-squared-four is chi-squared-angles plus the square of R minus b_R (the
  NuFIT value of R) over σ_R (sigma-R, its 1σ error).

## Addendum B: validator-2's E2 survivor (#21 reopened; written before e2_survivor_check.py ran)

**Why.** validator-2 (#26, `run-2026-10-24-validate-survivor-2.txt`) reports a P4c-e1-E2 point inside the D₄ box
on the PSD side:
- (r, t) = (−0.12825337, 0.32967258), with y = 0.335677;
- eig N = (0.6438, 0.6672, 1.4303);
- χ²₄ 3.41, under a labelling with rows (e, μ, τ) on |5⟩, |1⟩, |2⟩, NO.

The #21 check reported P4c-e1-E2 as min D₄ 9.90. A pre-check before this addendum confirmed that the point scores
D₄ = 0 in `fixforward_check.score4`. Its best labelling there has μ and τ swapped. The same pre-check found 0 of the
3621 cells of a local 71 × 51 map in the box, which points to a thin island. This addendum makes the check formal.

**Question B.** Is the validator's point inside the box in this topic's code? What are its refined best point,
island, and predictions? Which #21/#24 clauses does it falsify?

**Method.** Script `e2_survivor_check.py`, which imports `survivor_island.py`, `fixforward_check.py` and
`fixforward_modifications.py`.

1. Score the point exactly as given, under both readings (E2, type-I), with `score4`.
2. Run a local Nelder–Mead refinement of χ²₄ and of D₄ from the point (E2).
3. Map the island with `survivor_island.island_map`.
   - Start at half-widths (0.01, 0.01), 401 × 401, with doubling as in #24.
   - Report regions A (χ²₄ ≤ min + 4) and B (D₄ = 0): area, components, extents, and fraction of the #21 domain.
4. Compute predictions at the refined point and over B. The scale is fixed by IC24 Δm²31 of the ordering, with masses
   √eig N.
   - Σm_ν and m_β.
   - **m_ββ is not determined.** E2 is a mass-squared matrix, so it carries no Majorana phases. The report gives the
     allowed range [max(0, 2 max_i |U_ei|² m_i − Σ_i |U_ei|² m_i), Σ_i |U_ei|² m_i].
   - δ from J (real matrices, so 0 or π) against the NuFIT 6.0 Table 1 ranges (not the profile).
   - The θ23 octant.
   - Cosmology against `data/cosmology_bounds.csv`.
5. **Search-coverage check.** The fraction of the B cells that fall on the #21 grid nodes is reported, and whether
   the #21 grid's nearest node lies inside B. This is the "why was it missed" number.

**Gate.**
- **B1.** The #24 survivor point (P4c-e1-T1, (2.721747463, 1.940896701)) re-scores at χ²₄ 2.04288 in the same run.
- The #24 gates S2-S4 are reused by import, not rerun. The E2 m_ββ range is checked on the S2 hand case, and it must
  contain the closed-form value 1.491929e-3.

**Clauses.**
- **D₄ = 0 confirmed:**
  - #21's "survivors: ['F-P4c-e1-T1']" becomes "at least two".
  - The record's "exists only in the type-I reading (indefinite under E2)" is withdrawn.
  - "Narrow island (0 of 150801 grid points)" stays as a statement about the #21 grid, and the record says the #21
    search under-covers thin islands.
- **D₄ > 0 in this code:** the scoring difference against validator-2 is reported and left to the lead.
- Either way, this is a modification, not canon.

**Equations, read aloud.**
- **m_ββ ∈ [max(0, 2 max_i a_i − Σ_i a_i), Σ_i a_i], with a_i = |U_ei|² m_i:** m-beta-beta (the double-beta effective
  mass) lies between the larger of zero and twice the largest a_i minus the sum of the a_i, and the sum of the a_i. Here
  a_i is the squared size of U-e-i (the electron row of the mixing matrix) times m_i (the i-th neutrino mass). The
  range comes from the unknown Majorana phases.

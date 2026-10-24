---
topic: theta23-harmonic-frame
title: "If the harmonic basis is not the flavor basis, how far must the harmonic frame sit from flavor to orient ν₂–ν₃, and is that angle special? (R1-T3b, candidate D3b)"
question: "GATE (item #25): does Haar SO(3) sampling reproduce the rotation-angle law (1 − cos t)/π, does the eigenframe angle χ on E of P_E R diag(n) Rᵀ P_E come out uniform on (−45°, 45°] for Haar R, does R = 1 reproduce T3's r* and χ(r) to 1e-12, and does a rotation inside E move θ₁₂, θ₁₃, θ₂₃ as frame labels (T0)? QUESTION (pre-registered below, not run): per label ratio r, the minimal rotation angle of R from the flavor frame that aligns Q_E with the ε-frame on ν₂–ν₃ (and jointly with the solar pair), against the Haar null; is that angle a divisor angle 360°/d?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-4, items #25 gate and #27 T3b question / R1-T3b)
authors: [CKR (direction), calculator-4 (implemented)]
status: complete
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [harmonic_frame_gate.py, frame_lib.py, t3b_question.py, pattern_angle_coincidence.py, validate-t3b-question.py, validate-t3b-window.py, t3b_le_null.py]
runs: [run-2026-10-23.txt, run-2026-10-23-t3b.txt, run-2026-10-23-pattern.txt, run-2026-10-23-t3b-validate.txt, run-2026-10-23-t3b-window.txt, run-2026-10-23-t3b-le.txt]
requires: [python3, numpy, scipy]
ground-truth: [T3b: θ_min(r*) = 0; single-axis and dense-Haar upper bounds; full diagonalisation closed form min over signed permutations t(U P S); θ_joint closed form min_α arccos|U_α2| (exact: M₁₂ = M₂₃ = 0 ⇔ ν₂ a Q-eigenvector); an independent 3000-axis ray-scan global minimum; GATE: Haar measure on SO(3) has rotation-angle density (1 − cos t)/π on [0, π], CDF (t − sin t)/π, mean π/2 + 2/π, E[t²] = π²/3 + 2; uniform unit quaternions and sign-fixed QR of a Gaussian matrix both sample Haar; Haar measure is left-invariant; for an SO(2)-conjugation-invariant 2×2 symmetric ensemble the eigenframe angle mod 90° is uniform; T3's closed-form r* = −U_μ2U_μ3/(U_τ2U_τ3) and its χ(r) (calculations/theta23-harmonic-label/); T0's frame-rotation table (calculations/theta23-premise-check/run-2026-10-23.txt:145-162)]
verdict: "Gate passed. T3b fails as a data-fixed θ₂₃ mechanism. (b) fails by construction: the frame R is a free SO(3) input (question logged for Chazz). F < 0.05 holds for 100% of the grid (every θ_min ≤ 43°), so the pre-registered F yardstick does not discriminate. The within-grid percentile (small r at 0.08–1.00) is a consistency check that re-expresses T3's r*, not a data null: no small-r label is below the 8th grid percentile under counting measure. 360°/d-angle test (any 360/d with d ≤ 60, not divisors of 360; no context fixes the set): on θ_min's own null, 1σ hits are 11 observed vs 9.6 expected (θ_min, 26 tests) and 11 vs 21.9 (all 52 tests, all NO IC19, no cross-variant replication); 3σ 208 of 208 vs 187 expected. No coincidence beats chance (run-2026-10-23-t3b-le.txt). Known: aligning ν₂–ν₃ and the solar pair together means ν₂ is a Q-eigenvector, the residual-symmetry-fixes-one-column theorem (Lam arXiv:0708.3665, PLB 656 (2007) 193; Fonseca–Grimus arXiv:1405.3678; being verified by the paper crew); θ_joint = min_α arccos|U_α2| = 47.2–52.2°, independent of the labels. Real δ ∈ {0, 180} only."
canon: [drew from calculations/theta23-harmonic-label/ (T3: r*, χ(r), functions reused by AST load via frame_lib.py), calculations/theta23-premise-check/ (T0 frame-label table); test design from files/R1-plan.md "T3b = D3b"; no content/ change]
register: rigorous for the gate and for T3b PART 0 (closed forms, ray-scan global check) and the θ_joint closed form; exploratory for the T3b null comparisons (label grid, divisor set d ≤ 60 and F yardstick are choices); the T3b test design (external frame R, minimal angle, Haar null) is the manager's operationalization in R1-plan.md plus this record's pre-registration, not canon
---

# T3b (D3b harmonic frame ≠ flavor frame): gate

## Question

T3 put the harmonic labels on the flavor states and found that the label operator
is then a function of H_e (`theta23-harmonic-label/`). T3b drops that assumption.
The harmonic basis is an external frame R ∈ SO(3), Q = R diag(n) Rᵀ, in the real case
(δ ∈ {0°, 180°}). This record holds the gate (no flavor number) and the
pre-registered question. The question is not run until the lead opens it.

## Method

`harmonic_frame_gate.py`, numpy + scipy.

- **G1.** Two independent Haar samplers: unit quaternions from a 4D Gaussian
  (200000), and QR of a 3×3 Gaussian with the sign fix and det = +1 (50000). The
  rotation angle is t = arccos((tr R − 1)/2). It is tested against the CDF
  (t − sin t)/π by KS, with the mean, E[t²] and median compared to their analytic
  values (computed by quadrature and root find, and checked against the closed
  forms). Left invariance: angle(R) vs angle(R₀R), two-sample KS.
- **G2.** Haar R, Q = R diag(n) Rᵀ, M = Bᵀ Q B with B = (ν₂, ν₃) of the NuFIT NO-IC19
  data U at δ = 0. χ = ½ atan2(2M₁₂, M₁₁ − M₂₂) folded into (−45°, 45°], KS vs
  uniform, for n = (0, 1, r*), (0, 1, 2), (0, 7, 3), (1, −0.3, 0.5).
- **G3.** T3's functions `pdg, angles, fold, chi_of, implied, rstar` and its NUFIT
  table are loaded from `theta23-harmonic-label/t3_question.py` by parsing it (AST)
  and executing only those definitions. They are reused, not copied, and T3's
  script is not run. A general-R code path (`chi_general`, independent of T3's
  vectorised one) at R = 1 is compared with T3's χ(r) on r ∈ [−3, 3] (601 points),
  its root with T3's r*, and T3's r* with the 10-dp values printed in T3's capture.
  Four variants × δ 0/180.
- **G4.** T0's convention (`premise_check.py:40-46`, R[i,j] = −sin), U₀ = PMNS(33.7,
  8.5, 48.5). U₀·R₂₃(φ) and U₀·R₁₂(φ) at φ = 0, 10, 30, 60, 90° are compared with T0's
  table to its 2 dp. Plus |U_α3| invariance under R₁₂, and the φ-derivatives of the
  three angles under R₂₃ at φ = 0.

## Ground truth & validation

Run `run-2026-10-23.txt`, exit 0, every check PASS. A draft run (not captured)
failed one check, and that was a test-construction error: it compared the
quadrature mean to the spec's "126.47°" with a 0.005° tolerance, while the mean is
126.4756°, so the spec value is truncated. The check now compares against the
closed form π/2 + 2/π.

**Spec correction for the lead:** R1-plan.md and item #25 quote the Haar
rotation-angle median as 120°. It is **132.3465°** (root of (t − sin t)/π = ½). The
CDF at 120° is 0.3910. Both samplers agree with 132.35° (132.46°, 132.37°). The mean
126.47° in the spec is right (to truncation).

## Key results

| Gate | Result |
|---|---|
| G1 analytic | norm 1 (0.0e+00); mean 126.4756° = π/2 + 2/π; E[t²] 5.289868 = π²/3 + 2; median 132.3465° |
| G1 quaternion (n = 200000) | orthogonality 2.2e-15; KS D = 0.00300, p = 0.054; mean 126.5792° (se 0.0828°); E[t²] 5.29515; median 132.4578° |
| G1 QR (n = 50000) | orthogonality 1.6e-15; KS D = 0.00291, p = 0.791; mean 126.5071° (se 0.1655°); E[t²] 5.29084; median 132.3727° |
| G1 left invariance | two-sample KS D = 0.00223, p = 0.699 |
| G2 χ uniform, 4 label vectors | KS p = 0.646, 0.223, 0.759, 0.940; P(\|χ\| < 1°) = 0.02244, 0.02236, 0.02251, 0.02188 vs 1/45 = 0.02222 |
| G3 R = 1 vs T3 | r* root vs T3 rstar 2.2e-16; T3 rstar vs T3 capture (10 dp) 4.8e-11; χ(r) 2.8e-14° |
| G4 T0 table | R₂₃ and R₁₂ rows identical to 2 dp (max diff 0.0); R₁₂ leaves \|U_α3\| unchanged (0.0) |
| G4 R₂₃ derivatives at φ = 0 | dθ₁₂/dφ = 0.1243, dθ₁₃/dφ = −0.5548, dθ₂₃/dφ = 0.8412 (deg/deg) |

The quaternion KS p = 0.054 is one seed above the 0.01 threshold. The QR sampler and
the left-invariance test give p = 0.79 and 0.70, and the moments sit within 1.3 se.

## Interpretation

**What the gate shows.** The Haar null is sampled correctly by two routes. Its
projection onto E makes the eigenframe angle χ uniform, so P(|χ| < 1°) under the
null is 1/45 ≈ 0.0222 for any label vector. A random external frame aligns the
atmospheric pair to 1° at that rate, whatever the labels. At R = 1 the general-frame
code reproduces T3 exactly. A rotation inside ν₂–ν₃ moves all three PDG angles
(T0's frame-label fact, rates 0.12 / −0.55 / 0.84 deg/deg at the data frame), and a
rotation inside ν₁–ν₂ moves θ₁₂ only.

**What it does not show.** No minimal angle, no alignment rate for a structured R,
and no statement about whether any frame is special. The question is not run.

## T3b question — pre-registered (item #25, 2026-10-23; not run)

**Stated up front.** (b) fails by construction unless canon fixes R: an external
frame is a free SO(3) input (3 parameters) unless the theory supplies it. Logged for
Chazz: **"Does the theory fix a harmonic frame relative to flavor (a rotation R
between the basis the harmonics are diagonal in and the charged-lepton basis)?"**
Everything below is conditional on that answer.

**Objects.** As T3: NuFIT 6.0 central values (four variants), real U with δ ∈ {0°,
180°}, E = span(ν₂, ν₃) of the data U, ε-frame = (ν₂, ν₃). Labels n = (0, 1, r)
(linear form; n_e = 0 is no loss by affine invariance). Q = R diag(n) Rᵀ, χ(R; r) as
in G2/G3. r grid = T3's 2172 distinct linear r values (N ≤ 60, canonical residues)
plus r*.

**Question.** For each r: θ_min(r) = the smallest rotation angle t(R) over R ∈ SO(3)
with χ₂₃(R; r) = 0. Jointly: θ_min,joint(r) with χ₂₃ = 0 and χ₁₂ = 0 (solar pair
aligned too). Reported with each: the implied frame-label angles (θ₁₂′, θ₁₃′, θ₂₃′
are the data, by construction, when χ₂₃ = 0 on the data E). The statement to test is
which tilt from flavor the frame needs.

**Method (to be validated first).** Constrained minimisation of t(R) over a
quaternion parametrisation subject to χ = 0. Many starts. The stabiliser of
diag(n) (sign flips; label permutations are not allowed) is quotiented by taking
the minimum. Validation before any novel number: θ_min(r*) = 0; θ_min ≤ the
single-axis bound from rotations in the μ–τ plane (1D root find); θ_min ≤ the best
of a dense Haar search satisfying |χ| < 0.01°. Full diagonalisation (all three
pairs aligned) has a closed form, min over sign-matrices S with det(US) = +1 of
t(US), and is an upper bound on θ_min,joint.

**Null (d).** Haar R: P(|χ₂₃| < 1°) = 1/45 (gated). The question's null for θ_min is
the Haar angle law itself: the chance that a random frame lies within θ_min of the
flavor frame is F(θ_min) = (θ_min − sin θ_min)/π. Report F(θ_min) per r and the
distribution of θ_min over the r grid.

**(e) the number.** For the small-denominator labels in the grid (r with max(|p|,
q) ≤ 3: r = 0, ∞, 2, 1/2, 3, 1/3, 3/2, 2/3) and for the joint alignment, θ_min is
the scorable number. Divisor-angle test: is θ_min within its NuFIT-propagated
tolerance (from the 3σ θ₂₃ window, and the NO-IC19 1σ) of some 360°/d, d ≤ 60? The
look-elsewhere rate is the fraction of [0°, 180°] covered by those tolerance
intervals.

**Refutation.** D3b fails as a data-fixed θ₂₃ mechanism if (b) fails (holds
unless Chazz's answer fixes R). It is also not special if either holds: no
small-denominator r gives θ_min with F(θ_min) < 0.05 in all four variants at fixed
δ, or any divisor-angle coincidence has look-elsewhere rate ≥ 5%. D3b is "alive,
pending canon" only if a small-denominator r has F(θ_min) < 0.05 in all four
variants and its θ_min matches a 360°/d at look-elsewhere < 5%. That still needs
canon to fix R for (b).

### Amendment — 2026-10-23, before the run (manager, R1-plan.md "T3b amendment", item #27)

Approved with these changes to the pre-registration above. Everything not named
here stands.
- **r grid** = symmetric residues, both signs. Labels n_μ, n_τ ∈ (−N/2, N/2], N =
  2..60, n_μ ≠ n_τ, n_e = 0. The grid is their distinct r = n_τ/n_μ, including 0
  and ∞, plus r*. This replaces T3's canonical residues 0..N−1.
- **Small-denominator set** = ±2, ±1/2, ±3, ±1/3, ±3/2, ±2/3, and r = −1 (the
  traceless label (0, 1, −1)). This replaces the set {0, ∞, 2, 1/2, 3, 1/3, 3/2,
  2/3} above. The refutation clause reads with this set.
- The Haar median is 132.35°, not 120° (gate). F(θ) = (θ − sin θ)/π is unchanged.
- Implementation detail fixed now: the minimal angle is found by a dense
  axis-angle grid over the rotation ball, then SLSQP refinement from the best grid
  candidates. The constraint for (ν₂, ν₃) is linear in r, f = A(R) + r·B(R). The
  divisor tolerance is θ_min's spread when data θ₂₃ moves across the 3σ window (7
  points), and across the 1σ window for NO IC19.

## T3b: method (item #27)

`t3b_question.py` (helpers in `frame_lib.py`), capture `run-2026-10-23-t3b.txt`,
exit 0, run time 2530 s (about 42 min). Labels n = (0, 1, r), and n = (0, 0, 1) for r = ∞.
- The constraint for ν₂–ν₃ is M₂₃ = u₂ᵀ R diag(n) Rᵀ u₃ = 0, i.e. χ₂₃ = 0. The solar
  pair adds M₁₂ = 0.
- θ_min is minimised over axis-angle w. A 7.5°-step grid over the rotation ball
  (57774 rotations) supplies candidates, refined by SLSQP. Extra starts: the 18
  minimal rotations taking each label axis to ±ν_k.
- Grid of r: the 1111 distinct r values (incl. ∞) from symmetric residues, N ≤ 60
  (amendment).
- Divisor tolerance: θ_min recomputed at 7 values of data θ₂₃ across each window.

**Dry-run history** (uncaptured, before the capture):
- The first dry run failed the full-diagonalisation check: SLSQP found a local
  minimum at 61.05° against the closed form's 51.64°. The candidate set was
  widened.
- The second dry run passed that check, but θ_joint came out the same for every r,
  and at 56.70° in some NO IC24 cells against 50.89° in others. That pointed to the
  exact result below (ν₂ a Q-eigenvector) and to more optimizer misses. Fixes: the
  18 structural starts; the θ_joint closed form as a PART 0 check against SLSQP in
  every cell; and an independent ray-scan global check of θ_min.
- The third dry run passed everything. The capture is line-identical to it (diff
  checked) except the added small-r percentile lines.
- **Capture integrity (validator-2, #29).** The router's WIP commit 9b5285f snapshotted
  `run-2026-10-23-t3b.txt` mid-write. That version (23979 bytes) is an exact byte prefix of
  the finished e34fc31 version (26352 bytes), and the working-tree file is byte-identical to
  e34fc31's (`git show` both, compared in `run-2026-10-23-t3b-validate.txt`, PART V0). Per the
  lead's ruling, this is the same run completing, not an edit of a past capture.

## T3b: validation (PART 0, all PASS)

| Check | Result |
|---|---|
| θ_min(r*) = 0, 8 cells | 0.0e+00° |
| θ_min ≤ single-axis bound (13 small r) | 0 violations |
| θ_min ≤ dense-Haar bound (200000 R, \|χ\| < 0.01°) | 0 violations; Haar minus θ_min ≥ 1.607° |
| full diagonalisation, SLSQP (3 constraints) vs closed form min t(UPS) | 51.63502253° = 51.63502253° |
| θ_min ≤ θ_joint ≤ full-diagonal closed form | 0 violations |
| θ_joint (SLSQP, 2 constraints) = min_α arccos\|U_α2\|, 13 r × 8 cells | 1.3e-13° |
| θ_min vs independent ray scan (3000 axes × 1801 angles) | ray − SLSQP ∈ [−0.0875, +0.0120]°, inside the ray grid's [−0.11, +0.5]° |

## T3b: key results

**θ_min for the small-denominator set** (range over the 8 cells, degrees):

| r | θ_min | r | θ_min |
|---|---|---|---|
| 2 | 15.05–29.96 | −2 | 36.34–42.45 |
| 1/2 | 14.49–29.54 | −1/2 | 34.59–41.42 |
| 3 | 21.78–35.67 | −3 | 35.07–41.75 |
| 1/3 | 20.85–34.88 | −1/3 | 33.36–41.02 |
| 3/2 | 7.39–23.12 | −3/2 | 37.28–42.93 |
| 2/3 | 7.11–22.99 | −2/3 | 35.50–41.86 |
| −1 (traceless) | 36.73–42.37 | | |

The lower end of each positive-r range is one δ and the upper end the other. For
example, 2/3 gives 7.18° at δ 0 and 22.31° at δ 180 for NO IC19, while 3/2 gives
23.06° / 7.83°. F(θ_min) = 0.0001–0.0217, below 0.05 for every r in every cell.

**θ_joint** (ν₂–ν₃ and solar pair) = min_α arccos|U_α2|, the same for all r:
47.24–52.24° over the cells (F 0.029–0.039). Full diagonalisation (all three pairs)
51.56–56.00°.

**The r grid** (1111 r, per cell): θ_min quantiles 0/10/50/90/100% ≈ 0.00–0.08 /
10.0–10.3 / 33.8–36.6 / 39.6–42.3 / 41.3–42.9°. The share with F < 0.05 is
**1.0000 in every cell**, and the share below 1° is 0.009–0.010. The small-r
percentiles within the grid run 0.08–1.00. The lowest are 2/3 (δ 0) and 3/2
(δ 180), both at 0.083. *Consistency check: this re-expresses T3's r\*, not a data null* (#49, adversary-4 item 3).
θ_min ranks with the projective distance |w − w\*| of the label direction (w = atan r) from T3's r\*. Spearman ρ is
0.79–0.99 over all 1111 r and 0.97–0.998 over r > 0, in all 8 cells (`run-2026-10-23-t3b-le.txt`). So a low percentile
means "near r\*", which is the unitarity identity of T3 (`theta23-harmonic-label/`, #28). The percentile also uses
counting measure over the symmetric-residue grid. The reading is "no small-r label is below the 8th grid percentile
under counting measure", not "no label is special" against data. A real data null (fixed r, Haar data frame) was not
run.

**360°/d angles (e), d = 2..60.** Here "divisor angle" means any 360°/d with d ≤ 60, not divisors of 360. No
context fixes this set (projector-context rule; the hits include 360/46, /49, /50, /23, /13, /17, /25, /7, none of
which divides 360). The LE values in this list use the record's original measure (uniform on [0°, 180°]). They are
superseded by the support/null values below.
- 3σ: every small r has a 360°/d inside its θ_min spread in every cell (spreads
  0.67–8.72°). Look-elsewhere is 0.133–0.518, so no coincidence beats chance.
- θ_joint 3σ: hits 360°/7 with LE 0.43–0.46.
- NO IC19 1σ (the only 1σ relayed): θ_min hits 6/13 at δ 0 and 5/13 at δ 180, LE
  0.016–0.217 (sum 1.52 over the 11 hits). The one hit below 5% is r = 3/2 at
  δ 180: θ_min ∈ [7.795, 7.844]° contains 360°/46 = 7.826°, LE 0.016. The same r
  at 3σ in the other variants has LE 0.133–0.142.
- θ_joint 1σ: 0 hits.

**Look-elsewhere recomputed (#49, adversary-4 items 1–2; `t3b_le_null.py`, `run-2026-10-23-t3b-le.txt`).** θ_min never
leaves [0°, 43°], and 360°/d is dense there, so uniform on [0°, 180°] understates the chance rate. LE is now computed
for **every** test, hit or not, under three measures:
- U180: the original measure, uniform on [0°, 180°];
- SUPP: uniform on the support, [0, the cell's grid max of θ_min] for θ_min and [0, arccos(1/√3)] for θ_joint;
- NULL: θ_min's empirical distribution over the cell's 1111-r grid, and for θ_joint a Haar data frame
  (min_α arccos|U_α2|, 10⁶ draws).

The expected count is the sum of LE over all tests:

| tests | observed hits | expected U180 | SUPP | NULL |
|---|---|---|---|---|
| 1σ θ_min (26, NO IC19 only) | 11 | 3.94 | 13.18 | 9.59 |
| 1σ θ_joint (26) | 0 | 4.67 | 12.97 | 12.33 |
| 1σ all (52) | 11 | 8.61 | 26.15 | 21.92 |
| 3σ θ_min (104) | 104 | 36.67 | 87.15 | 84.18 |
| 3σ θ_joint (104) | 104 | 45.70 | 97.48 | 103.10 |

The earlier "about 1.5 expected" summed LE over the 11 hits only. Over all tests, the observed counts sit at or
below chance under the support and null measures.

**The r = 3/2, δ 180, 1σ test** ([7.795, 7.844]°, contains 360°/46):
- LE is 0.016 (U180), 0.060 (SUPP) and 0.029 (NULL). It is the only one of the 52 1σ tests with LE_NULL < 0.05,
  where the 52 tests have 21.9 expected hits.
- The same r at 3σ ([7.102, 7.846]°) contains 360/46, /47, /48, /49 and /50 together.
- Every 1σ test is NO IC19, the only 1σ window relayed, so no cross-variant replication is possible.
- "LE 0.016" is withdrawn from the verdict.

## T3b: interpretation

**Against the pre-registered refutation (with the amendment):**
1. **(b) fails by construction.** R is a free 3-parameter input. Question for
   Chazz, carried forward: *does the theory fix a harmonic frame relative to
   flavor?*
2. **The F criterion is met by everything, so it does not discriminate.** Every r
   in the grid needs at most about 43° of tilt, and F(43°) < 0.05. That is a flaw
   in my pre-registration. A minimum over a 2D constraint surface in a 3D group is
   generically close to any point, so F against a fixed point overstates
   specialness. The informative comparison is the within-grid percentile. No small
   r is below 0.083.
3. **No 360°/d-angle coincidence beats chance.** On θ_min's own null, the 1σ hits are 11 observed against 9.6
   expected for θ_min (26 tests) and 21.9 for all 52 tests. The single test with LE_NULL < 0.05 (r = 3/2, δ 180,
   360°/46, LE_NULL 0.029, SUPP 0.060) is one of 52, all NO IC19, with no cross-variant replication possible. At
   3σ the same r contains five consecutive 360/d. (The earlier "LE 0.016" and "expected about 1.5" used uniform
   [0, 180] and summed over hits only: superseded, `run-2026-10-23-t3b-le.txt`.)

Verdict: **fails as a data-fixed θ₂₃ mechanism** on (b). The "alive" condition
(F < 0.05 in all four variants and a divisor match at LE < 5%) is not met on the
divisor leg, and its F leg is vacuous.

**What the numbers show (rigorous):**
- **Joint alignment carries no label information.** M₁₂ = M₂₃ = 0 exactly when ν₂
  is an eigenvector of Q. The minimal frame then rotates a label axis onto ν₂, with
  angle min_α arccos|U_α2|. That fixes ν₂ as an eigenvector and leaves the ν₁–ν₃
  frame free. Its size (47–52°) is set by the data's |U_α2|. *Known result:* a Hermitian Q with ν₂ as an
  eigenvector generates a residual Z₂ that fixes one column of the mixing matrix. This is the
  residual-symmetry-fixes-one-column theorem of direct flavor models (Lam arXiv:0708.3665, PLB 656 (2007) 193;
  Fonseca–Grimus arXiv:1405.3678; being verified by the paper crew). θ_joint = arccos(1/√3) = 54.74° for every α exactly when |U_α2| = 1/√3 for all α,
  i.e. TM2 (trimaximal ν₂). That pattern is scored in R2 D7 (`calculations/theta23-sum-rules/`, AR Eqs 10/14).
- **Positive r needs less tilt than negative r** (7–36° vs 33–43°). At R = 1 the
  data needs r* ≈ 0.82 (δ 0) or 1.22 (δ 180), so r = 2/3 and 3/2 sit nearest.

**What they do not show:**
- Any frame the canon might fix. A canon R is scored once, not minimised.
- Complex δ is not scored. The IO rows (data δ 285°/274°) and NO IC24 (212°) are scored at δ ∈ {0°, 180°} only,
  32–95° from their data δ, as in T3. Generalized CP / μ–τ reflection (δ = ±90°, θ₂₃ = 45°) is unreachable in
  this real case; it is covered by T2 (`theta23-majorana-phase/`). The NuFIT values are relayed. The 360°/d set
  with d ≤ 60 is a choice, not tied to any context's cycle (projector-context rule: angles only, not D₃₆₀).
- The PART 3 grid minima rest on SLSQP with structural and grid starts. The global
  ray-scan check covered the 13 small r in one cell (NO IC19, δ 0), not all 1111 r
  in all cells.

**Context: residual-symmetry pattern angles (interpretive; item #27, calculator-5).**
In direct flavor-model building a residual symmetry fixes pattern angles
(tri-bimaximal, bimaximal, golden-ratio). `pattern_angle_coincidence.py`
(`run-2026-10-23-pattern.txt`, parses the PART 2 intervals of the t3b capture) asks
which 3σ/1σ θ_min and θ_joint intervals contain TBM arcsin(1/√3) = 35.2644°, GR
arctan(1/φ) = 31.7175°, 45°, arccos(1/√3) = 54.7356° or arcsin(1/3) = 19.4712°:
31 of 208 intervals (0.149). **That rate is at or below chance** (#49, item 5; `run-2026-10-23-t3b-le.txt`). Centring
each 3σ interval, at its own width, on the NULL distribution gives 94.75 expected hits over the 208: 34.33 for
θ_min against the 31 observed, and 60.42 for θ_joint against 0 observed. Every hit is TBM or GR, in θ_min at negative r
(−1/2, −1/3, −2/3, −1, −2, −3, −3/2) and at r = 3, 1/3 depending on cell. This is a
coincidence between a required rotation angle and a mixing-angle value; this record
does not claim they are related. King-Luhn (arXiv:1301.1340) is being verified by the
paper crew and is not cited here as established.

**Independent reproduction (validator-2, item #29).** `validate-t3b-question.py`
(`run-2026-10-23-t3b-validate.txt`, exit 0, 1513 s, all checks PASS) shares no code with the calculator.

*Own route.* Along any rotation axis, M₂₃(t) is a degree-2 trig polynomial (Rodrigues), so z²M₂₃ is a
quartic in z = e^{it}. θ_min is the minimum over axes of the first unit-circle root:
- candidates come from a Fibonacci sphere of axes (sign-change scan of the same polynomial);
- each candidate is refined by Nelder–Mead on the axis using the exact quartic roots, with a Newton polish.

The calculator uses SLSQP in axis-angle space instead.

*Ground truth for this route:*
- θ_min(r*) = 0 in all 8 cells.
- The closed forms θ_min(∞) = min arcsin|U_τ2,3| and θ_min(0) = min arcsin|U_μ2,3| hold to 5.1e-14°.
- An own Haar sampler (ZYZ Euler) passes KS tests on its uniform entries and on the angle law.
- The dense-Haar bound has no violations, with a gap of ≥ 0.251°.

*Agreement with the capture:*
- θ_min, 13 r × 8 cells: to 5.0e-5°, never lower than the capture (no calculator miss).
- θ_joint, by a scan of each coset {R e_a = ±u₂}, equals arccos|U_a2| to 7.6e-14° and the capture to 1.6e-5°.
- Full diagonalisation: to 4.3e-5°. F: to 5e-6.
- Haar null P(|χ| < 1°) = 0.0218–0.0223 against 1/45 = 0.0222.
- Divisor test: hit sets identical in every cell, window, kind and r; interval endpoints to 5e-4°.
  The look-elsewhere rate, computed exactly as the measure of an interval union, agrees with the
  capture's sampled value to 5.5e-4.
- The 1σ hits reproduce: 11, LE sum 1.52, only r = 3/2 at δ 180 below 0.05 (360°/46, LE 0.016).
- Pattern angles: 31 of 208 3σ intervals.
- Grid (1111 r): quantiles and shares identical, small-r percentiles to 5e-4, lowest 0.082–0.083.

*Window sampling (`validate-t3b-window.py`, `run-2026-10-23-t3b-window.txt`).* θ_min(θ₂₃) is not
monotone across the window in 46 of 104 (r, cell) at 3σ. Sampling 25 θ₂₃ points instead of 7 widens
3σ spreads by up to 0.68° but changes no hit count (13/13 everywhere), and LE stays 0.133–0.518. At
1σ (NO IC19) only r = −2 and −3/2 at δ 180 move (non-hits, LE +0.01). Hits, LE sum 1.52 and the 3/2
LE 0.016 are the same at 7, 25 and 101 points. The verdict stands as recorded.

## Canon disposition

None. No `content/` change. Open question for Chazz (unchanged): does the theory
fix a harmonic frame relative to flavor?

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-harmonic-frame/harmonic_frame_gate.py
python3 calculations/theta23-harmonic-frame/t3b_question.py   # ~45 min; exit 0 iff validation passes
python3 calculations/theta23-harmonic-frame/pattern_angle_coincidence.py  # parses run-2026-10-23-t3b.txt
```

**Record edits (#49, validator-2; adversary-4 challenge `files/R1-T3b-challenge.md`, all six items lead-adopted;
verdict direction unchanged).**
1. LE is recomputed on θ_min's support and own null, and LE 0.016 is removed from the verdict.
2. LE is computed for every test, with the expected count summed over all 52 (and 208) tests. The 1σ tests are
   noted as NO IC19 only.
3. The within-grid percentile is labelled a consistency check re-expressing T3's r\* (Spearman 0.79–0.998).
4. The joint result is cited as the known residual-symmetry one-column theorem (Lam 0708.3665; Fonseca–Grimus
   1405.3678, per the manager's precision; being verified), with
   the TM2 diagnostic cross-linked to R2 D7.
5. The pattern-angle rate is given a null (31 observed vs 94.75 expected). Generalized CP is pointed to T2, and the
   IO / NO IC24 rows are flagged δ ∈ {0, 180} only.
6. "Divisor angle" is renamed to 360°/d with d ≤ 60, not divisors of 360, with no context fixing the set.

New script and capture: `t3b_le_null.py`, `run-2026-10-23-t3b-le.txt` (exit 0). No earlier capture was edited.

*Manager precisions (#49 note).* The one-column citation is Lam / Fonseca–Grimus (above), not King–Luhn. "LE 0.016"
is dropped from the verdict. The manager preferred dropping it to recomputing unless the rerun was one line; the
support/null rerun had already been made, so it is kept as supporting detail. The term "divisor angle" is now
"360°/d angle (d ≤ 60)".

---
topic: flavor-emergence-baseline
title: "How well does the Yukawa-Emergence pipeline fit the data under real uncertainties, once its discrete choices are counted?"
question: "Scored against measured values with their published 1-sigma uncertainties (Huang-Zhou running masses from PDG 2020 inputs, PDG 2024 CKM, NuFIT 6.0 PMNS) instead of the code's sigma_log = 0.3 / sigma = 0.2 rad, what chi^2 does main_emergance_2.py reach, and how many of its discrete choices are selected against data (look-elsewhere factor)?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator, item #4, R1)
authors: [CKR (direction), calculator (crew flavor-fit-emergence-of-b5a3)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [emergence_baseline.py, vendored/main_emergance_2.py, validate_baseline.py, fixforward.py]
runs: [run-2026-10-24.txt, run-2026-10-24-validate.txt, run-2026-10-24-fixforward.txt]
requires: [python3, numpy, scipy]
ground-truth: ["the pipeline's own two captures: paper version (alpha = 3) chi^2 11.90 and current file (emergent alpha) chi^2 4654.37, with the printed triad eigenvalues, six mass ratios, CKM theta23 = theta13 = 0 and PMNS |U| to 8 digits (reproduced only after fixing eigh's arbitrary sign and degenerate-eigenspace choice, G8)", "V_ckm = rot12(2 pi / 28) as an algebraic identity of the code (G7, 3e-16)", "the angle extractor on PDG-parametrized NuFIT matrices (1e-16)", "the new scorer equals em.chi2 when given the code's targets and sigma (1e-9)", "asymptotic chi^2 log-tail against scipy at chi^2 300/600/1200 (<= 0.015 in log10)", "fix-forward (item #9): mass ratios shift-invariant (5.6e-16); vectorized angle extractor = em.mixing_angles_from_U (1.3e-15); vectorized scan reproduces baseline L3 (3834.32 / 0.5587 / (18,8) 1883.89); code-score parts re-add to the captured 11.8969"]
verdict: "Fails structurally, independent of the error model. CKM is rot12(2pi/28) identically (G7): theta23_q = theta13_q = 0 exactly and Cabibbo is the input denominator. PMNS: minimized jointly over everything the code leaves open (the 5-dim degenerate eigenspace, 4 sign classes, 36 region permutations, (N_SOLAR, N_REACTOR) in [2..60]^2), the best honest PMNS chi^2 found is 1872 at 3 dof (14.9 / 77.2 / 8.7 deg against 33.7 / 43.3 / 8.6; pulls -27, +34, +1.1). With the code's own permutation rule at its (36,45), theta13_l stays >= 16.4 deg (16.7 in the 4-sign-class rerun); with a free permutation it is not bounded (0.56 deg at (36,45), 0 elsewhere). Under the author's own em.chi2 the paper-version charges are each the unique best of 217 shift classes and cab_denom = 28 is the best of 59, so they are fitted; (36,45) is not tuned (71% of cells do at least as well). Fair tally: 6 charge differences + cab_denom + 1 permutation pair = 8 data-selected choices against 12 observables, so the record's own clause trips: 'more inputs than observables' is withdrawn (ledger maximum 10). Only 6.6e-7 of the 2.1e12-point discrete space reaches the code's chi^2 <= 11.90, and with N fixed only the code's own configuration does. The summed honest chi^2 (4.32e5 paper / 4.08e9 current, 87% from mmu/mtau at 1e-4 dex) is a footnote. The PMNS output is build-dependent (lambda = 2 is 5-fold degenerate). Nothing here tests the spectral triple or alignment operator; this lead is closed."
canon: ["none touched; draws on files/R1-survey-internal.md section (c) (crew file) and calculations/theta23-littlest-seesaw/data/nufit6/ (NuFIT 6.0 transcription, reused)"]
register: rigorous (numerical validation of the code's own outputs; scoring of an external code, not a claim of the theory)
---

# How well does the Yukawa-Emergence pipeline fit the data under real uncertainties?

## Question

`main_emergance_2.py` (Yukawa-Emergence repo, `git@github.com:ChazzCoin/Yukawa-Emergence.git`, last commit
`25a59d3`) says it uses "no continuous Yukawa parameters ... only discrete integer exponents". It scores 12
observables (6 mass ratios, 3 CKM angles, 3 PMNS angles) with σ_log10 = 0.3 per mass ratio and σ = 0.2 rad per angle
(`main_emergance_2.py:514, 522`). The internal survey (crew file `files/R1-survey-internal.md` §(c)) found that the
capture's χ² ≈ 11.90 hides CKM θ₂₃ = θ₁₃ = 0 and lepton angles far from data. This topic rescores the pipeline with
measured uncertainties and counts its discrete choices.

The following was written and committed before the run (commit `6aecaee`, standard 3):

- **Ground truth.** G1/G2: reproduce the trailer capture (χ² 4654.37, current file) and the paper capture (χ² 11.90,
  α = 3, `research-development/v5/Paper-emergent-4-x11.txt:573`). G3: CKM θ₂₃_q = θ₁₃_q = 0, lepton angles
  0.2427 / 1.204 / 0.5481 rad. G4: a reconstruction built from the module's own functions matches its stdout. G5: the
  new scorer matches `em.chi2` when given the code's own σ. G6: the angle extractor recovers the input angles.
- **Refutation of the survey's reading.** If the honest χ² per observable stays O(1) (p > 0.05 at 12 dof), the
  survey's "doesn't reproduce CKM θ₂₃/θ₁₃ or any PMNS angle" is wrong. If the data-selected discrete choices number
  fewer than the 12 scored observables, "more inputs than observables" is wrong.

## Method

- **Pipeline under test.** Vendored byte-identical as `vendored/main_emergance_2.py`, with its sha256 checked at run
  time. It is imported and never edited. Its unused `from matplotlib import pyplot` is satisfied by a stub module, so
  the deps stay `calculations/requirements.txt`. The two configurations scored are *paper* (α = 3, the only code
  difference from the paper version) and *current* (α = 1/Var(log λ)).
- **Data (transcribed, labelled, with provenance in `data/`):**
  - Mass ratios: running masses from Huang & Zhou, arXiv:2009.04851, Tables 2–3, "MZ Full SM" row. These are
    *derived from PDG 2020 inputs*; they are not a PDG table. A 10¹² GeV row is included as a scale check. The
    observable is the ratio's log10, and σ adds the two masses' relative errors in quadrature. The paper's
    correlation matrix (its Table 8) is not used.
  - CKM: PDG 2024 ch. 12 Eq. (12.28) sines, converted to angles with asymmetric σ.
  - PMNS: NuFIT 6.0 Table 1, all four variants (IC19/IC24 × NO/IO), read from
    `../theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv`. That file is reused, not copied.
- **Pulls.** Each angle's pull uses the 1σ on the model's side. χ² is the sum of squared pulls. Zero continuous
  parameters are fitted, so dof = 12. Above roughly 1400 the χ² log-tail uses the leading asymptotic of the upper
  incomplete gamma, validated against scipy at 300/600/1200.
- **Stages.** G: ground truth (with diagnosis G8). B: spread of PMNS over the degenerate eigenspace. S: honest score.
  P: the 36 region permutations under the honest score. D: inert inputs. L: ledger of discrete choices, plus
  look-elsewhere scans over the charges (L1), the Cabibbo denominator (L2) and (N_SOLAR, N_REACTOR) (L3), and the
  trial factor (L4).

## Ground truth & validation

All 20 checks pass in `run-2026-10-24.txt`. One pre-registered check failed at first and needed a diagnosis before it
passed:

| Check | Result |
|---|---|
| G0 vendored sha256 = source file | pass |
| G1 triad eigenvalues 0.98095129 / 1.81564639 / 2.0 and six mass ratios match the capture (4 sig. fig.), both configs | pass |
| G3 CKM θ₂₃_q, θ₁₃_q zero | 9.3e-17, 2.6e-16 |
| G4 module-function reconstruction = `em.main()` stdout | pass (χ², perms) |
| G5 new scorer = `em.chi2` under the code's σ | pass |
| G6 angle extractor on PDG matrices | 1.1e-16 |
| G7 V_ckm = rot12(2π/28) identically | 3.3e-16 |
| **G1/G2 total χ² as captured, run as-is** | **failed at first:** this machine gives 11.48 (paper) and 4653.95 (current), with lepton angles 12.18 / 69.84 / 27.39° |
| G8a the third triad eigenvalue λ = 2 is degenerate | multiplicity **5** |
| G8b captured \|U_PMNS\| reached by a choice of eigh sign and eigenspace vector | 4.65e-9 (printed digits: 8). Needs a relative sign flip of triad vectors 1 and 2; the same-sign class gets no closer than 0.363 |
| G8c with that basis, the code's own selection reproduces χ² 11.90 / 4654.37 and angles 0.2427 / 1.204 / 0.5481 rad | 11.8969 / 4654.3711; pass |

So the captures are reproduced exactly once one eigenvector sign and one vector in the 5-dim λ = 2 eigenspace are
fixed. `np.linalg.eigh` leaves both of these unspecified. Stages S, P, D and L use that captured basis.

## Key results

Honest scores. μ = M_Z masses, NuFIT 6.0 IC24 NO (the other variants differ in the 4th significant figure):

| Observable | Model | Pull |
|---|---|---|
| mu/mt | 1.665e-5 | +4.8 |
| mc/mt | 6.017e-3 | +17.7 |
| md/mb | 9.09e-4 | −0.47 |
| ms/mb | 1.636e-2 | −1.55 |
| me/mτ | 2.996e-4 | +73.4 |
| mμ/mτ | 4.964e-2 | −613 |
| θ₁₂_q | 0.2244 rad (= 2π/28) | −3.66 |
| θ₂₃_q | 1.3e-16 | −60.6 |
| θ₁₃_q | 9.2e-17 | −43.9 |
| θ₁₂_l | 13.90° | −28.3 |
| θ₂₃_l | 68.99° | +25.7 |
| θ₁₃_l | 31.40° | +207.7 |

These are paper-version (α = 3) values. The angles are the same in the current file, but its mass ratios are about
1e-12 and their pulls run from −91 to −6e4.

| Config | Honest χ² (12 dof) | log10 p | Code's own χ² |
|---|---|---|---|
| paper α = 3, μ = M_Z | 432124 | −93810 | 11.90 |
| paper α = 3, μ = 10¹² GeV | 52836 | — | 11.90 |
| current, μ = M_Z | 4.08e9 | −8.86e8 | 4654.37 |
| CKM block alone (3 dof) | 5612 | −1217 | — |
| PMNS block alone (3 dof) | 44577 | −9678 | — |

Further results:

- **B (basis ambiguity).** Across 400 random eigenspace vectors per sign class, with the code's selection each time,
  θ₁₂_l ranges 8.0–14.2°, θ₂₃_l 68.8–71.4° and θ₁₃_l 16.4–32.1°. The code's χ² stays between 11.34 and 11.99.
- **P (permutations).** The 36 permutations give 7 distinct PMNS triples. The code's pick ranks 17/36 (paper) and
  19/36 (current) under the honest score. The honest best is (4.11, 72.12, 4.72)°, with PMNS χ² 3834.
- **D (inert inputs).** The neutrino charges q_ν enter no scored observable: 20 random triples leave all 12 outputs
  bit-identical. φ-order has no effect on CKM.
- **L1 (charges over {0..8}³ per sector, honest mass χ², paper α = 3).**
  - Charged leptons: the chosen (4,0,3) is the grid best, 1 of 729.
  - Down: the chosen (5,5,0) ties the grid best (4/729 at least as good).
  - Up: the chosen (4,8,0) is in the top 23/729, and the grid best is 209.5 against 334.8 chosen.
  - Under the current α, the chosen charges are not near-optimal (fractions 0.76 / 0.18 / 0.16).
- **L2.** n = 28 is the best Cabibbo denominator in 2..60 under the honest θ₁₂_q score, with pull −3.66. The next is
  n = 27 at +8.25.
- **L3.** Under the honest PMNS score, (N_SOLAR, N_REACTOR) = (36,45) sits mid-grid: 56% of the 3481 cells do at
  least as well, and the best is (18,8) at 1884. No cell reaches χ² ≤ 11.34 (p = 0.01 at 3 dof).
- **L4 (corrected by the fix-forward below: the fair tally is 8, not 13; trial factors 10^9.6–10^13.9).** As
  first logged: thirteen choices selected against data, 9 charges + 3 denominators + 1 permutation pair, against 12
  scored observables. The trial factor is N = 10^15.457 (q ∈ 0..8, denominators 2..60) to 10^16.916 (q ∈ 0..10,
  denominators 2..100). Bonferroni cannot rescue p: log10(N·p) = −93794 at best.

## Interpretation

**What the numbers show.**

- Under measured uncertainties, the pipeline fails all three blocks (masses, CKM and PMNS), each on its own, at both
  scales and in all four NuFIT variants. The first pre-registered refutation condition is met in the direction that confirms the survey: no block
  has O(1) pulls. **The second is not (corrected in the fix-forward below):** counted as charge differences, the
  data-selected choices are 8, fewer than the 12 observables, so "more inputs than observables" is withdrawn.
- The code's χ² of 11.90 comes from its σ. An angle σ of 0.2 rad lets a zero CKM θ₂₃ score 0.04, while the
  measured σ is 0.0008 rad.
- The code's own TARGETS are also off the data. For example, mc/mt = 7.5e-3 is +25.6σ from the M_Z value 3.68e-3, and
  me/mτ is +39σ.
- The CKM matrix is rot12(2π/28) identically. θ₂₃_q = θ₁₃_q = 0 is a structural property, since up and down share one
  geometric basis. Cabibbo is an input.
- For α = 3, the lepton and down charges are the best or tied-best in their grids under the honest score, so they
  behave as fitted parameters. N_SOLAR/N_REACTOR are not tuned under the honest score; they are counted as
  data-selected because of their names (`main_emergance_2.py:408-424`). The code does not document how 36/45 were
  picked.
- The PMNS angles depend on an arbitrary eigenvector choice: λ = 2 has multiplicity 5. The captured values are one
  member of a family whose θ₁₃ spans 16–32°. As written, the pipeline's lepton output is a property of the LAPACK
  build that ran it, not of the graph.

**What they do not show.**

- Pulls of 60–600σ are linear Gaussian extrapolations of 1σ errors. The χ² *magnitudes* and log10 p values are only
  orderings, not literal probabilities. The verdict does not depend on them; any one block fails at any reasonable
  error model.
- The model's mass ratios carry no stated renormalization scale. Two scales were scored (M_Z, 10¹² GeV) and both fail.
- The L4 ranges are declared assumptions, not the authors' actual search. The ledger classification of N_SOLAR,
  N_REACTOR and cab_denom is inferred from naming and from the output equalling the input.
- Nothing here tests the Alignment framework's spectral triple or alignment operator. This is one external toy
  pipeline, scored honestly.

## Independent reproduction

The validator (crew item #5) wrote `validate_baseline.py` from this record only, without reading
`emergence_baseline.py`. The capture is `run-2026-10-24-validate.txt`, with 25 checks and 0 failures. It used
different routes to the same numbers:

- **Model outputs in closed form.** Mass ratios come from F_g = exp(−αλ_g² − q_g), with λ from scipy `eigvalsh`.
  CKM uses V = C₁₂ exactly, because U_u = U_d, giving angles (2π/28, 0, 0) instead of floating-point zeros. PMNS
  angles are read with atan2 from the \|U\| printed in the code's own trailer capture: 13.905 / 68.991 / 31.402°.
- **Data parsed independently.** Angle σ comes from the sines through exact asin(s ± δs) − asin(s), not by
  linearization.
- **Degeneracy by exact integer arithmetic.** L_int is an integer matrix. Rational elimination gives
  nullity(L_int − 2I) = **5** and nullity(L_int) = 1.
- **The captured \|U\| re-reached by a different fit.** scipy `least_squares` over the 5-dim eigenspace, 30
  starts per sign class (seed 20261024): the flipped-sign class reaches 1.1e-8, the same-sign class bottoms out at
  0.363. On the fitted basis, the code's own selection returns χ² 11.8969 (paper) and 4654.3711 (current), with
  the captured permutations.
- **Tally counted from the code.** 12 literal charges, of which q_ν is inert (20 random triples leave all 12
  outputs bit-identical), so 9 count. Add `cab_denom`, `N_SOLAR` and `N_REACTOR` literals in `main()`, plus 1
  permutation pair, for **13**.

**Tolerances, and why.**

- Totals and block χ²: 0.5% relative. The record prints 4–6 significant figures.
- Pulls: the record's printed digits, or 1%.
- Mass ratios: 4 significant figures, as captured.
- \|U\|: 1e-7, set by the capture's 8 printed digits.

**Agreement.**

| Quantity | Record | Validator | Relative difference |
|---|---|---|---|
| χ², paper α = 3, M_Z | 432124 | 432124 | 3.9e-7 |
| χ², paper α = 3, 10¹² GeV | 52836 | 52836.2 | 4.6e-6 |
| χ², current file | 4.08e9 | 4.0813e9 | 3.2e-4 |
| CKM block | 5612 | 5612.09 | 1.6e-5 |
| PMNS block | 44577 | 44577.3 | 7.3e-6 |

- All 12 pulls agree to the record's printed digits. log10 p agrees (−93809.9, −8.862e8, −1216.9, −9677.6).
- The other three NuFIT variants move the paper-M_Z total by less than 0.1%.
- The stage B spread over 300 random eigenspace vectors is θ₁₂ 8.1–14.2°, θ₂₃ 68.8–71.4°, θ₁₃ 16.6–32.1°, with
  code χ² 11.32–11.99. That is consistent with the record's 400-per-class sample.
- L2 (n = 28 best, pulls −3.660 / +8.249) and the L4 trial factors (10^15.457 / 10^16.916) agree.
- L1 down (4/729) and up (23/729, 209.5 against 334.8) agree.

**One wording discrepancy, no change to the result.** For charged leptons the record says the chosen (4,0,3) is the
grid best, "1 of 729". The validator finds **5/729** tied at the minimum. All 5 are uniform shifts q + (k,k,k), which
leave every mass ratio exactly unchanged. The down sector's "4/729" counts its shifts the same way, so the two counts
in the record are on different footings. The charges are still the grid optimum, and the verdict stands.

What this does not check: the record's own seeds and samples (stage B, G8 fit) are not re-run here. It also does not
check whether 36/45 were tuned, which is a ledger classification inferred from names.

## Fix-forward (item #9): adversary objections 1–5

The adversary (crew item #8, `files/R1-adversary.md`) accepted "fails every block" but challenged the tally, the
trial factor, the headline χ², and the scope of the PMNS claim. The script `fixforward.py` imports
`emergence_baseline.py` (its stages and checks re-run unchanged) and adds the stages below. The capture is
`run-2026-10-24-fixforward.txt`. Past captures are not edited.

**Pre-registration** (written and committed before the run, standard 3):

- **Ground truth.** V1: the imported baseline's checks all pass again. V2: mass ratios are invariant under
  q → q + (k,k,k) (to float rounding). V3: a vectorized angle extractor equals `em.mixing_angles_from_U` on random
  unitaries and on the pipeline's own U. V4: the vectorized (N_SOLAR, N_REACTOR) × perm scan reproduces the baseline
  L3 line (chosen 3834.32, fraction 0.5587, best (18,8) 1883.89). V5: the code-score decomposition
  (masses + CKM + PMNS terms) re-adds to the captured χ² 11.8969 at the code's choices.
- **T (tally, objection 1).** Count shift classes in {0..8}³ per sector and distinct ratio pairs. The fair tally
  counts charge *differences* (2 per sector).
- **C (tuning under the author's objective, objection 2).** Re-run L1 (charges, by shift class), L2 (cab_denom) and
  L3 ((N_SOLAR, N_REACTOR), perm-minimized) under `em.chi2` with the code's TARGETS and σ. Declared rule: a choice
  counts as data-selected if it ranks in the best 5% of its grid under that score; the fractions are printed so any
  other threshold can be applied.
- **Refutation clause (objection 1).** The record's own clause: if the data-selected choices number fewer than the
  12 scored observables, "more inputs than observables" is wrong. Declared beforehand: with charges counted as
  differences, the most the ledger can reach is 6 + 1 + 2 + 1 = 10 < 12, so the clause trips whatever C shows.
  C decides only where in 4–10 the count lands.
- **F (look-elsewhere, objection 3).** Corrected trial factors from the record's ranges (217 classes, 59
  denominators, with/without the N's, 36 or 7 perm outcomes). Plus the fraction of the discrete space
  (217³ charge classes × 59 denominators × 59² N cells, perm chosen by the code's argmin, paper α = 3, captured basis)
  whose code χ² is ≤ the captured 11.8969.
- **J (joint scan, objection 5).** Minimize the honest PMNS χ² (NuFIT 6.0 IC24 NO) jointly over the degenerate
  eigenspace vector (5-dim), the 4 sign classes of triad vectors 1–2, the 36 perms and (N_SOLAR, N_REACTOR) in
  [2..60]²: 300 random vectors per sign class, then local refinement of the best candidates. Refutation of
  "PMNS fails": a joint minimum ≤ 11.34 (p = 0.01, 3 dof). Also report the smallest θ₁₃_l reached anywhere in the
  joint family (the stage-B 16.4° bound was at fixed N and code-selected perm).
- **Objection 4** needs no run: the verdict is reordered to lead with the error-model-free failures (G7, stage B
  bound), and the summed χ² is demoted.

**Ground truth.** All checks pass in `run-2026-10-24-fixforward.txt`: V1 (the baseline's 20 checks, 0 fail), V2
(shift invariance, max relative deviation 5.6e-16), V3 (extractor 1.3e-15 on random unitaries, 0 on the captured U),
V4 (3834.32 / 0.5587 / (18,8) 1883.89 reproduced), V5 (11.896897 = u 0.2642 + d 0.2603 + e 0.0647 + CKM 0.0425 +
PMNS 11.2652), V6 (fast builder = `eb.build`, 0).

**Results.**

- **T (tally).** 217 shift classes per sector, and the 729 triples give exactly 217 distinct ratio pairs (both α).
  So each sector carries 2 independent charges, 6 in all. Honest L1 on a common footing: e 5/729 triples = 1/217
  classes, d 4/729 = 1/217, u 23/729 = 5/217. This resolves the validator's 1/729 vs 5/729 wording point: the record's
  "1/729" for e was a float-tie artifact; the class count is 1/217 for both e and d.
- **C (author's objective, `em.chi2`).**
  - Paper α = 3: the chosen u, d and e charges are each rank **1/217** (code χ² 0.264 / 0.260 / 0.065 against class
    medians 51 / 59 / 55). Selected.
  - Current α: ranks 110, 61, 67 of 217. Not selected, which fits the charges having been picked for α = 3.
  - cab_denom: n = 28 is rank 1/59 (code CKM χ² 0.0425; n = 27 gives 0.0432). Selected.
  - (N_SOLAR, N_REACTOR): (36,45) is rank 2479/3481, with 71% of cells at least as good; the best is (13,13) at 9.69
    against 11.27 chosen, median 10.80. **Not selected.**
- **Tally and the refutation clause.** Paper α = 3: 6 charge differences + cab_denom + 1 permutation pair =
  **8 data-selected choices against 12 observables. The record's own clause trips: "more inputs than observables"
  is withdrawn.** It would have tripped at any outcome of C (ledger maximum 10). The current-α count (2) is not a fair
  reading, since its charges were not chosen for it.
- **F (look-elsewhere).** Corrected trial factors: 10^10.337 (217³ × 59 × 36, N not counted), 10^9.625 (7 distinct
  perm outcomes), 10^13.878 (N counted), against the record's 10^15.457. The more useful number: of the
  2.0986e12 configurations (217³ × 59 × 3481, perm by the code's argmin, paper α, captured basis), 1388011 (6.6e-7)
  reach code χ² ≤ 11.8969. With N fixed at (36,45), exactly **1 of 6.03e8** does: the code's own configuration.
  The 11.90 is a selected value, not a prediction.
- **J (joint scan).**
  - 1200 random eigenspace vectors (300 per sign class) × 36 perms × 3481 N cells, then least_squares refinement of
    the 20 best: the joint minimum honest PMNS χ² is **1872.33 at 3 dof**, at 14.90 / 77.23 / 8.68° (pulls −26.8,
    +33.9, +1.1). NuFIT IC24 NO is 33.68 / 43.30 / 8.56°. Every sign class reaches the same 1872.33, and refinement
    did not lower it. Against the other NuFIT variants, the same point scores 2394–2476. No point reaches 11.34.
  - θ₁₃_l is **not** bounded over the joint family. It reaches 0 (at N = (4,4), honest χ² 8738 there). At (36,45)
    with a free perm it reaches 0.56°. With the code's own perm rule at (36,45), the minimum over 1200 vectors is
    16.73°, consistent with stage B's 16.4° (800 vectors, 2 sign classes).

**What these show.**

- The structural failures stand without any σ choice: CKM θ₂₃ = θ₁₃ = 0 identically (G7), and in PMNS no
  configuration of the discrete family gets θ₁₂ and θ₂₃ near data together (best pulls −27 and +34 at 3 dof).
- The adversary's objection 1 is right. The fair count is 8, fewer than 12 observables, so the record's "13 > 12"
  is withdrawn. The charges and cab_denom are fitted under the author's own objective; the N's are not.
- The stage-B bound θ₁₃_l ≥ 16.4° holds only under the code's own perm selection at (36,45). It is not a property
  of the family, so it is not a lead line.

**What they do not show.**

- The joint minimum 1872 is a descent result over 1200 samples plus local refinement. It is an upper bound on the
  family's true minimum, not a proof. The minimum is flat across sign classes and refinement, which suggests it is
  set by θ₁₂/θ₂₃ structure, but that is not proven here.
- θ₂₃ pulls are Gaussian. NuFIT's θ₂₃ Δχ² is non-Gaussian with two octants; a +34σ pull at 77° is not a NuFIT Δχ².
  77° is far from both octants, so the sign of the verdict does not depend on this.
- The 5% rule is a declared threshold. The ranks (1/217, 1/59, 2479/3481) do not sit near it.
- Nothing here tests the spectral triple or the alignment operator (adversary objection 6). The lead says this
  topic closes the "honest likelihood" lead; no further items on this pipeline.

## Canon disposition

None. No `content/` file is touched. The result bears on the crew's R1 baseline (any "zero-parameter emergence" claim
for this code is refuted as stated) and is for the lead to carry. No version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-emergence-baseline/emergence_baseline.py
python3 calculations/flavor-emergence-baseline/fixforward.py   # item #9; about 5 min
```

The baseline run takes about 7 s. `fixforward.py` re-runs it on import, then stage J is seeded `default_rng(2026)`
(V2/V3 use `default_rng(11)`). The G8 fit is seeded (`default_rng(1)`, 20 starts per sign class), and stage B uses
`default_rng(7)`.

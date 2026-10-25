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
scripts: [emergence_baseline.py, vendored/main_emergance_2.py]
runs: [run-2026-10-24.txt]
requires: [python3, numpy, scipy]
ground-truth: ["the pipeline's own two captures: paper version (alpha = 3) chi^2 11.90 and current file (emergent alpha) chi^2 4654.37, with the printed triad eigenvalues, six mass ratios, CKM theta23 = theta13 = 0 and PMNS |U| to 8 digits (reproduced only after fixing eigh's arbitrary sign and degenerate-eigenspace choice, G8)", "V_ckm = rot12(2 pi / 28) as an algebraic identity of the code (G7, 3e-16)", "the angle extractor on PDG-parametrized NuFIT matrices (1e-16)", "the new scorer equals em.chi2 when given the code's targets and sigma (1e-9)", "asymptotic chi^2 log-tail against scipy at chi^2 300/600/1200 (<= 0.015 in log10)"]
verdict: "The pipeline fails every block under measured uncertainties: honest chi^2 = 4.32e5 for the paper version (alpha = 3) and 4.08e9 for the current file, at 12 dof (log10 p = -93810 and -8.9e8). The angles alone fail too: CKM chi^2 5612 (theta23 = theta13 = 0 by construction, theta12 = 2pi/28 is an input) and PMNS chi^2 44577 (13.9 / 69.0 / 31.4 deg). Counting the choices tuned against data gives 13 (9 charges, 3 rotation denominators, 1 permutation pair) for 12 scored observables, from about 10^15.5 to 10^16.9 trial configurations. The PMNS output is also not well-defined, because the third triad eigenvalue is 5-fold degenerate and the code takes whatever eigenvector eigh returns."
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
- **L4.** Thirteen choices are selected against data: 9 charges + 3 denominators + 1 permutation pair, against 12
  scored observables. The trial factor is N = 10^15.457 (q ∈ 0..8, denominators 2..60) to 10^16.916 (q ∈ 0..10,
  denominators 2..100). Bonferroni cannot rescue p: log10(N·p) = −93794 at best.

## Interpretation

**What the numbers show.**

- Under measured uncertainties, the pipeline fails all three blocks (masses, CKM and PMNS), each on its own, at both
  scales and in all four NuFIT variants. Both pre-registered refutation conditions are met, in the direction that
  *confirms* the survey: no block has O(1) pulls, and the data-selected choices (13) outnumber the scored observables
  (12).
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

## Canon disposition

None. No `content/` file is touched. The result bears on the crew's R1 baseline (any "zero-parameter emergence" claim
for this code is refuted as stated) and is for the lead to carry. No version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-emergence-baseline/emergence_baseline.py
```

The run takes about 7 s. The G8 fit is seeded (`default_rng(1)`, 20 starts per sign class), and stage B uses
`default_rng(7)`.

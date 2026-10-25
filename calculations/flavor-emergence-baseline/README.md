---
topic: flavor-emergence-baseline
title: "How well does the Yukawa-Emergence pipeline fit the data under real uncertainties, once its discrete choices are counted?"
question: "Scored against measured values with their published 1-sigma uncertainties (Huang-Zhou running masses from PDG 2020 inputs, PDG 2024 CKM, NuFIT 6.0 PMNS) instead of the code's sigma_log = 0.3 / sigma = 0.2 rad, what chi^2 does main_emergance_2.py reach, and how many of its discrete choices are selected against data (look-elsewhere factor)?"
date: PENDING
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator, item #4, R1)
authors: [CKR (direction), calculator (crew flavor-fit-emergence-of-b5a3)]
status: ongoing
version-context: "v0.27.1 -> none (no canon change)"
scripts: [emergence_baseline.py, vendored/main_emergance_2.py]
runs: [PENDING]
requires: [python3, numpy, scipy]
ground-truth: [PENDING]
verdict: "PENDING"
canon: [PENDING]
register: PENDING
---

# How well does the Yukawa-Emergence pipeline fit the data under real uncertainties?

## Question

`~/rAI/Flavor/main_emergance_2.py` (Yukawa-Emergence repo) claims "no continuous Yukawa parameters ... only discrete
integer exponents". It scores 12 observables (6 mass ratios, 3 CKM angles, 3 PMNS angles) with σ_log10 = 0.3 per
mass ratio and σ = 0.2 rad per angle (`main_emergance_2.py:514, 522`). The internal survey (crew file
`files/R1-survey-internal.md` §(c)) found the capture's χ² ≈ 11.90 hides CKM θ₂₃ = θ₁₃ = 0 and lepton angles far
from data. This topic rescores it with measured uncertainties and counts the discrete choices.

Written before the run (standard 3):

- **Ground truth (must pass before any rescored number is quoted).**
  G1. The vendored script, run as-is (current file, emergent α = 1/Var(log λ)), reproduces its own trailer capture:
  total χ² ≈ 4654.37 (`main_emergance_2.py:762-873` trailer).
  G2. The same script with α fixed to 3 (the only code difference from the paper version,
  `research-development/v5/Paper-emergent-4-x11.txt:573`) reproduces the paper capture: χ² ≈ 11.90.
  G3. Both: CKM θ₂₃_q, θ₁₃_q ~ 1e-17 (zero), lepton angles 0.2427 / 1.204 / 0.5481 rad (13.9° / 69.0° / 31.4°).
  G4. A reconstruction of the pipeline from the module's own functions gives the same observables and χ² as its stdout.
  G5. The new scorer, given the code's targets and σ, returns the code's χ² exactly.
  G6. The angle extractor returns the input angles of a PDG-parametrized matrix.
- **Refutation of the survey's reading.** If the honest χ² per observable stays O(1) (p > 0.05 at 12 dof),
  the survey's "doesn't reproduce CKM θ₂₃/θ₁₃ or any PMNS angle" is wrong. If the data-selected discrete choices are
  fewer than the 12 scored observables, "more inputs than observables" is wrong.

## Method

PENDING (written with the run).

## Ground truth & validation

PENDING

## Key results

PENDING

## Interpretation

PENDING

## Canon disposition

PENDING

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/flavor-emergence-baseline/emergence_baseline.py
```

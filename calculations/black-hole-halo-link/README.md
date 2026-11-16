---
topic: black-hole-halo-link
title: "Does M_BH track a halo/dynamical proxy more tightly than stellar mass?"
question: "In public black-hole catalogues, is the scatter of log M_BH about a straight-line fit smaller against a halo proxy (σ as v_c proxy, σ²R_e, measured M_halo) than against stellar mass (L_K, M_*)?"
date: 2026-11-16
logged: 2026-11-16
session: crew/test-whether-scale-is-3305 (crew member calc-c, item #14, request R1 / DM-10)
authors: [CKR (direction), calc-c (implementation)]
status: complete
version-context: "v0.27.1 → none (calculation only; no version bump)"
scripts: [bh_halo_link.py, validate-bh-halo-link.py]
runs: [run-2026-11-16.txt, run-2026-11-16-validate.txt]
requires: [python3, numpy, scipy, curl (data fetch)]
ground-truth: ["M–σ slope ≈ 4 (Tremaine+2002: 4.02±0.32; Kormendy & Ho 2013: 4.38±0.29)"]
verdict: "Weak and partly undecided: measured M_halo beats M_* by 0.17 dex (95% CI [-0.29,-0.05], N=55, edge of significance; M_halo and M_* are not independent), the gap vanishes in the globular-cluster-halo half, and halo vs sigma is indistinguishable; sigma beating L_K (0.21 dex, N=222) is the known M-sigma result, not new, and says nothing about halos."
canon: [none read or changed; CKR's 'scale is dimensionality' idea is interpretive, not canon]
register: rigorous (numerical validation of a ground-truth slope; the astrophysical comparison itself is empirical)
---

# Does M_BH track a halo/dynamical proxy more tightly than stellar mass?

## Question

DM-10 of the scale-and-dark-matter battery: CKR's interpretive idea
(not canon) is that dark matter is a larger-scale gravity and galactic
black holes connect to a different "side" of scale. A narrow empirical
slice of that: does the central black-hole mass correlate more tightly
with a halo-scale quantity than with the stellar mass? Pre-registered
reading: **supported** if the paired-bootstrap 95% CI of
rms(halo proxy) − rms(stellar proxy) lies below 0; **refuted** if above 0;
otherwise **indistinguishable**.

## Method

Two public data sets, downloaded at run time (not committed; URL and
SHA-256 printed in the capture):

- van den Bosch 2016 (VizieR J/ApJ/831/134/table2, CfA mirror): log M_BH,
  its error, log σ_e, log L_K, log R_e. Cuts: unflagged rows, log M_BH > 0
  (drops the upper limits stored as 0), E_logM_BH < 1. N = 222. Proxies:
  σ (circular-velocity proxy), σ²R_e (dynamical-mass proxy, within R_e),
  L_K (stellar-mass proxy).
- Marasco et al. 2021 (arXiv:2105.10508) Table 1, parsed from the arXiv
  source: 55 galaxies with log M_BH, **measured** log M_halo (globular
  clusters / H I rotation curves), log f_* (M_* = M_halo·f_*; its error taken as
  √(σ_f² − σ_h²), an assumption of independent errors).

Each predictor is fit as log M_BH = a + b·(x − x̄) by maximum likelihood with
intrinsic scatter ε (M_BH errors, optionally x errors). Scatter reported
is the rms residual in dex (the item's measure) and ε. Differences use
a paired bootstrap (2000 resamples, same rows for both predictors, seed fixed).
Stage 4 repeats the comparison on the 43 galaxies common to both catalogues.

## Ground truth & validation

Gate (stated before the run): the M–σ fit on the catalogue must give slope
in [3.5, 5.5] and ε in [0.2, 0.7] dex. Result: slope 3.975 (95% bootstrap
[3.52, 4.43]), ε = 0.531 dex — consistent with Tremaine 4.02 and
Kormendy & Ho 4.38. **PASS.** Reference slopes are quoted from the
literature (not re-derived here). An earlier unlogged trial with the
upper limits (log M_BH = 0) left in gave rms ≈ 1.05 dex and was why the
upper-limit cut was added; the committed run uses the cut.

## Key results

From `run-2026-11-16.txt`:

| Sample | Predictor | slope | rms (dex) | ε (dex) |
|---|---|---|---|---|
| vdB, N=222 | σ | 3.975 | 0.556 | 0.531 |
| vdB, N=222 | L_K | 1.391 | 0.767 | 0.736 |
| vdB, N=222 | σ²R_e | 1.223 | 0.681 | 0.656 |
| Marasco, N=55 | M_halo | 1.249 | 0.547 | 0.536 |
| Marasco, N=55 | M_* | 1.779 | 0.724 | 0.698 |
| common, N=43 | M_halo | 1.259 | 0.525 | 0.512 |
| common, N=43 | σ | 5.038 | 0.625 | 0.617 |
| common, N=43 | M_* | 1.731 | 0.700 | 0.666 |
| common, N=43 | L_K | 1.678 | 0.758 | 0.717 |

Paired rms differences (95% CI): σ − L_K = −0.212 [−0.292, −0.131];
σ − σ²R_e = −0.126 [−0.195, −0.060]; M_halo − M_* = −0.171 [−0.289, −0.042]
(N=55; −0.168 [−0.290, −0.047] on the common 43); M_halo − σ (common 43) =
−0.096 [−0.228, +0.025]; M_halo − L_K (common 43) = −0.227 [−0.365, −0.095].

## Independent reproduction

Validator (item #15), `validate-bh-halo-link.py`, capture `run-2026-11-16-validate.txt`. Different route: own parsers (csv module for the VizieR TSV, split-on-& for the Marasco table), a profile-likelihood fit (closed-form weighted least squares at fixed intrinsic scatter, eps by bounded 1-D minimisation) instead of three-parameter Nelder-Mead, plain OLS as a second scatter measure, and a bootstrap with another seed (4000 paired resamples, percentile CI). Same two public data sets and cuts, so the data are not independently sourced. Agreement: N = 222 (245 numeric rows before the cuts); M-sigma slope 3.975, eps 0.531, rms 0.556 (OLS 3.970 / 0.556), bootstrap slope CI [3.55, 4.46] (record [3.52, 4.43] and [3.56, 4.46]); L_K slope 1.391, eps 0.736, rms 0.767; sigma^2 R_e slope 1.223, eps 0.656, rms 0.681; Marasco 55 rows: M_halo slope 1.249, eps 0.536, rms 0.547, M_* slope 1.779, eps 0.698, rms 0.724 (all identical to the digits shown); paired differences sigma - L_K -0.211 [-0.296, -0.126] (record -0.212 [-0.292, -0.131]), sigma - sigma^2 R_e -0.126 [-0.195, -0.059] (record -0.126 [-0.195, -0.060]), M_halo - M_* -0.171 [-0.297, -0.053] (record -0.171 [-0.289, -0.042]). Tolerance: point values to the three digits printed (deterministic given the data); CI ends within about 0.01 dex, which is the Monte-Carlo error of a bootstrap with 2000 to 4000 resamples (different seed). The same sign, size and CI-excludes-zero conclusions hold. Observation: the VizieR response has the same length (36498 bytes) but a different SHA-256 from the record's (10048f... against eda975...); the parsed table is identical (245 / 222 rows, identical fits), so the difference is presumably a response header or timestamp, but the committed hash cannot be used to verify the download. Not reproduced: the 43-galaxy common-subset comparisons (stage 4; the validator only confirmed that 43 galaxies match by normalised name), the x-error-included fit, and the Spearman values.

## Interpretation

What the numbers show: against stellar mass (L_K or M_*), halo-scale
proxies give smaller scatter, with CIs excluding zero (σ in the large
sample; measured M_halo in the Marasco sample). The pre-registered
reading is met for halo/dynamical vs stellar. The tightest single proxy is
measured M_halo (0.525 dex on the common rows), but its edge over σ is not
resolved (CI includes 0).

What they do not show: (1) σ is not a halo mass; calling it a v_c proxy is
an assumption, and σ²R_e is a mass inside R_e, not a halo mass.
(2) Marasco M_halo values for ~half the sample are the sample's own
calibrations from v_flat or GC kinematics, and M_* is inferred through f_*;
errors in M_* are derived under an independence assumption. (3) Selection
differs (Marasco: nearby galaxies with halo measurements; vdB: all
dynamical M_BH), the vdB error is taken as symmetric, and x-errors are not
in the rms. (4) Correlation of M_BH with halo does not itself say whether
the link is causal, or whether it bears on CKR's scale-as-dimension idea;
the Kormendy & Ho 2013 counter-view (halo correlation too weak to imply
coevolution) is not tested here. (5) The vdB response header carries a
request timestamp, so its SHA-256 changes between downloads (the trial and
committed run differ); the tab data is the same.

## Response to challenge (2026-11-16, item #16 → #21)

Run capture `run-2026-11-16-r2.txt` (`python3 bh_halo_link.py r2`) adds Stage 5;
Stages 0–4 repeat run 1 (same numbers; VizieR SHA differs, see 6).

1. **Edge of significance; M_halo and M_* not independent.** Agreed; the
   headline is reworded above. On the 43 common rows the gap is −0.165 dex
   [−0.290, −0.045] with x-errors in ε (5a), −0.172 [−0.293, −0.052] with M_BH
   from vdB (5b). Spearman(M_halo, M_*) = 0.844 on those rows. Split by
   halo method: dynamical halos (RC/Schw/X-ray, N=23) −0.241 [−0.431, −0.036];
   **globular-cluster halos (N=20) −0.031 [−0.143, +0.071] — no difference**.
   The M_halo advantage is carried by the dynamically measured halos. N=55
   rms differences ignoring x-errors are the primary measure; ε with x-errors
   is given in the capture. The shared-information concern is not removed,
   only measured.
2. **Halo vs σ indistinguishable; σ > L_K is the old M–σ result.** Accepted.
   Common rows: −0.092 [−0.223, +0.032] (5a), −0.093 [−0.228, +0.035] (5b),
   −0.087 [−0.243, +0.065] (dynamical halos), −0.018 [−0.130, +0.089] (GC halos).
   The σ-beats-L_K comparison reproduces known results (Kormendy & Ho 2013;
   van den Bosch 2016) and is the ground-truth family, not a finding.
3. **σ is not a halo mass.** Agreed; the N=222 result answers only
   "σ (a proxy that may track v_c) vs L_K". The halo-vs-stellar question rests
   on the Marasco rows alone (N=55; 43 with σ matched).
4. **Selection / matched σ.** Stage 5 is restricted to the 43 matched rows,
   σ matched to the same galaxies. vdB errors still symmetrised (upper error
   only); the two samples' different selection is not removable by matching.
5. **Reproducibility.** See 6; the CfA mirror is a third-party copy of the CDS table.
6. **SHA drift.** The vdB response is a VizieR text with a request-timestamp
   header, so its SHA-256 differs per download (three seen:
   …8681d trial, …c2958b run 1, …d658c4e run 2); byte count (36498) is constant
   and the parsed rows give the same results. Rerun reproducibility is therefore
   by numbers, not byte hash.
7. **No link to scale-as-dimension.** Correct: nothing here tests, supports or
   refutes CKR's scale-as-dimension idea or the Kormendy & Ho 2013 coevolution
   counter-view; it is an M_BH-scatter comparison only.

## Canon disposition

None. No `content/` file read or changed; no version bump. If the lead
wishes to cite this in the interpretive layer, it is DM-10's numerical
evidence only. The index row in `calculations/README.md` is left to the lead
(item instruction: do not edit it).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/black-hole-halo-link/bh_halo_link.py
```
(needs network and `curl`; downloads both data sets, ~2–3 min)

---
topic: radial-acceleration-relation
title: "DM-3 radial acceleration relation: do SPARC baryons plus a single-mass wave dark component (soliton + NFW) reproduce the RAR?"
question: "With one free halo mass per galaxy, does any global wave mass m (soliton core + NFW halo, Schive core-halo relation as input) improve the fit to SPARC rotation curves over the same halo without a soliton?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-b, item #12)
authors: [CKR (direction), calc-b (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [rar_wave.py, validate_rar.py, rar_controls.py, validate_wave_fit.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt, run-2026-11-15-b.txt, run-2026-11-15-validate-wave.txt]
requires: [python3, numpy, scipy, curl (data download)]
ground-truth: ["McGaugh+2016 arXiv:1609.05917 baryonic RAR: g_dagger = 1.20 +-0.02 e-10, rms 0.13 dex, 153 galaxies / 2693 points (reproduced to 1.16e-10, 0.1327 dex, 149 / 2700 - partial)", "exact S-P soliton profile from topic wave-dark-matter-core"]
verdict: "No global m improves on NFW alone in any of four concentrations (c = 5, 10, 15, 20; m = 1e-22 eV is always worst); the RAR-like spread of the fitted model comes from the per-galaxy halo-mass freedom (fixed global M_h gives 0.188 dex, shuffled M_h 0.257 dex, per-galaxy fit 0.114 dex about the RAR). This is a per-galaxy-freedom fit, not a prediction of the RAR."
canon: [none - dark-sector model is interpretive, not canon]
register: "exploratory (baryonic-RAR ground truth reproduced only partially; model assumptions fixed as listed; model-class result, not a test of CKR's model)"
---

# DM-3 radial acceleration relation with a single-mass wave dark component

## Question

Can SPARC baryons plus a dark component made of one S-P wave of global mass m (soliton core + outer halo) reproduce the RAR? Written before the run. Refutation: if no global m gives a better fit than the same halo without a soliton, or the fitted model needs its per-galaxy freedom to track the baryons, the single-mass wave adds nothing to the RAR fit. Model assumption (interpretive, not canon): one scalar wave with gravity coupled to density (Law 5); no Alignment projector or ring Z_N enters.

## Method

Data are downloaded at run time from https://astroweb.case.edu/SPARC/ (Rotmod_LTG.zip, SPARC_Lelli2016c.mrt); URL, bytes and SHA-256 are in the capture and the data are not committed. The script uses curl because Python's ssl store rejected the server certificate chain in this environment.

Ground truth: g_bar = (V_gas|V_gas| + 0.5 V_disk|V_disk| + 0.7 V_bul|V_bul|)/R (Upsilon_disk 0.5, Upsilon_bulge 0.7 at 3.6 micron, read from arXiv:1609.05917); g_obs = V_obs^2/R; cuts Q <= 2, i >= 30 deg, velocity error <= 10%; fit g_obs = g_bar/(1 - exp(-sqrt(g_bar/g_dagger))) by least squares in log.

Wave model per galaxy: NFW halo (c = 10 fixed, M200 about rho_crit with H0 = 70 assumed), M_h free (grid 10^7 to 10^14 Msun, step 0.05 dex, chi2 minimized on V_obs with its errors); soliton core radius r_c = 1.6 m22^-1 (M_h/1e9 Msun)^-1/3 kpc from Schive+2014 (arXiv:1407.7762, Eq. 7, z = 0, read from the paper); soliton shape and density from the exact S-P solver of `wave-dark-matter-core`; soliton inside the last radius where rho_sol >= rho_NFW, NFW outside. Free parameters: one per galaxy (M_h); global: m. Upsilon fixed. Fixed assumptions: c = 10, H0 = 70, transition rule.

## Ground truth & validation

Section 1 of the capture. The baryonic-RAR reproduction is partial:
- galaxies 149 vs the paper's 153, points 2700 vs 2693: the cut set differs somewhat (the paper's rejected 12 asymmetric galaxies are not identified in the data files; I used Q <= 2).
- g_dagger = 1.1603e-10 vs 1.20 +-0.02 (random) +-0.24 (systematic) e-10: inside the systematic band. Against the paper's random error it is about 2 sigma, but the validator's galaxy bootstrap gives +-0.074e-10 (1.1568 +- 0.0744), which puts the paper's 1.20 at about 0.6 bootstrap sigma. Cause not isolated (see validator section).
- rms scatter 0.1327 dex (paper 0.13); robust width 0.1159 (paper Gaussian 0.11).

The S-P soliton solver is validated in its own topic. The fit-grid minimization is not validated against a known answer; the NFW-only row is the control.

## Key results

| model | chi2/N | rms log(g_obs/g_model) | rms log(g_model/RAR) |
|---|---|---|---|
| NFW only | 14.565 | 0.0851 | 0.1142 |
| m = 1e-23 eV | 14.917 | 0.0876 | 0.1200 |
| m = 1e-22 eV | 18.520 | 0.1032 | 0.1333 |
| m = 3e-22 eV | 17.446 | 0.1010 | 0.1302 |
| m = 1e-21 eV | 15.631 | 0.0914 | 0.1211 |
| m = 1e-20 eV | 14.678 | 0.0857 | 0.1147 |

At the chi2-best wave m (the edge of the grid, 1e-20 eV), fitted log M_h correlates with log M_bar(R_max) at 0.806, slope 0.631, residual scatter 0.441 dex. The full table is in the capture.

## Interpretation

Shown: within this model class a soliton core of mass 1e-22 to 3e-22 eV makes the fit worse than NFW alone, and the chi2 improves only as the soliton shrinks away (m up). This direction agrees with Bar, Blas, Blum and Sibiryakov (arXiv:1805.00122, abstract read this session): tension for ULDM in m ~ 1e-22 to 1e-21 eV from the soliton-host halo relation. The spread of the model about the RAR curve (0.114 to 0.133 dex) is comparable to the observed 0.13 dex, but it is built in by letting M_h track the baryons galaxy by galaxy.

Not shown: that the wave model predicts the RAR. With M_h free per galaxy, the RAR-like scatter is not a prediction; the M_h versus baryon mass correlation (0.81, 0.44 dex scatter) is the tuning the RAR makes unnecessary in MOND-like descriptions, and I did not test whether it is natural. All chi2/N are about 15 (c = 10 is a poor fit to cored galaxies), so the differences between rows are small against that baseline and depend on c, H0 and the transition rule, which I did not vary. Upsilon is fixed, not marginalized. This is not the Bar et al. analysis and does not reproduce their number. The chi2 minimum on the grid edge means no preferred m was found, not that 1e-20 eV is favoured.

## Independent reproduction

Validator, 2026-11-15. `validate_rar.py` re-does the baryonic-RAR ground truth with its own loader (MRT tokens taken from the row ends; the file's rows do not sit on the documented byte columns), own cut/g_bar code, and three fits: `least_squares` on log g_dagger, a brute-force grid scan, and a fit to 20 binned medians, plus a 400-draw galaxy bootstrap. Run: `run-2026-11-15-validate.txt`. The downloaded files hash identically to the calculator's. Result with the record's cuts: 149 galaxies, 2700 points, g_dagger = 1.1603e-10 (least-squares and grid scan, equal to the calculator's to 5 digits), rms 0.1326 dex (0.1327), MAD-sigma 0.1159 (0.1159). Binned-median fit 1.1573e-10; bootstrap 1.157e-10 ± 0.074e-10. Tolerance 1e-3 relative for the same-data fit: met.

Localising the gap to the paper's 1.20e-10 (exploratory, one-at-a-time variants, same fit): g_dagger moves by +1% without the inclination cut (1.173), by +7% for Q<=1 (1.245), +4% for eV/V<=5% (1.205), and by -14%/+13% for Upsilon_disk/bulge ±10% (1.036/1.311). The 1.16 vs 1.20 gap is 0.5 bootstrap sigma and 0.04 of the Upsilon sensitivity, so it is well inside the sample- and Upsilon-choice spread; the calculator's "about 2 random sigma" compares against the paper's quoted fit error, not the sample variance. No cut set tested lands on 153 galaxies / 2693 points together with 1.20 (dropping the velocity-error cut gives 153 galaxies but 3166 points and g_dagger 0.999e-10), so the cause of the paper's exact numbers stays unidentified.

Not reproduced here: the wave-model section (soliton + NFW, per-galaxy M_h grid, chi2/N table) - no independent check of it was made, so those numbers remain single-route. The M_h grid minimisation still has no known-answer validation.

## Independent reproduction of the wave-model table (challenge objection 1)

Validator, 2026-11-15. `validate_wave_fit.py`, run `run-2026-11-15-validate-wave.txt` (same SPARC files, hashes asserted equal; 149 galaxies, 2700 points). Written from the stated method and independent of `rar_wave.py` / `rar_controls.py` in: the soliton profile (self-consistent-field eigensolve from `wave-dark-matter-core/validate_sp_scf.py` instead of shooting; x_h = 1.299272 vs 1.299271, M(<x_h) x_h = 7.95801 vs 7.957985), the model and cut code, hand-typed CODATA constants, and the optimizer (vectorized chi2 on the record's 0.05-dex grid, plus a bounded Brent refinement). Results:
- Grid-only chi2/N equals the record for every row compared, to ≤ 3e-5 relative, and the two rms columns match to the printed 4 digits: c = 10: NFW 14.565, m = 1e-22 18.520, 3e-22 17.446, 1e-21 15.631, 1e-20 14.678; c = 5: 20.906 / 32.293 / 20.956 (NFW / 1e-22 / 1e-20); c = 15: 19.035 / 21.332 / 19.157. The ranking (1e-20 best, 1e-22 worst, no wave m beating NFW-only) reproduces at all three concentrations. Tolerance 1e-3 relative on chi2/N; observed 3e-5.
- Refining M_h off the grid lowers every chi2/N by 0.1-0.9% (e.g. NFW c = 10: 14.565 → 14.476; m = 1e-22: 18.520 → 18.365) and does not reorder the rows or change which m beat NFW-only (none). The 0.05-dex grid is therefore not what drives the table.
- Reference rows: baryons only 721.24 / 0.5145 / 0.5049 and empirical RAR 58.98 / 0.1328 / 0 reproduce exactly.
- Controls (c = 10): one global M_h gives 275.78 (NFW, log M_h = 11.4) and 331.72 (m = 1e-22, log M_h = 11.2), identical to the record with rms 0.2314 / 0.2580 and 0.1881 / 0.2212. Shuffled M_h (20 permutations, my seed 99; the calculator used seed 7): chi2/N 501.8 ± 120.2 (NFW) and 591.6 ± 150.8 (m = 1e-22), rms gmod/RAR 0.2658 ± 0.0166 and 0.3003 ± 0.0172, against the record's 441.72 ± 93.15, 0.2566 and 503.47 ± 97.07, 0.2890: consistent within about 0.6 σ; shuffle values depend on the seed and are not expected to coincide.

What this does and does not establish: the model implementation, the Schive Eq.7 scaling as written in the record, the transition rule and the fitting are now two-route. Both routes share the model's inputs (c, H0 = 70, Schive Eq.7, Upsilon fixed, the transition rule, and the 1e-8 profile cut), which are assumptions of the record, not checked here; the H0 and transition-rule variations the challenge also asked for were not run.

## Revision, run b (2026-11-15, calc-b): controls and concentration scan

New capture run-2026-11-15-b.txt (rar_controls.py, reuses rar_wave.py). Same 149 galaxies, 2700 points.

| row | chi2/N | rms log(gobs/gmodel) | rms log(gmodel/RAR) |
|---|---|---|---|
| baryons only | 721.24 | 0.5145 | 0.5049 |
| empirical RAR, g_dagger 1.20e-10 | 58.98 | 0.1328 | 0 (by definition) |
| NFW, c=10, per-galaxy M_h | 14.565 | 0.0851 | 0.1142 |
| NFW c=5 / 15 / 20, per-galaxy M_h | 20.906 / 19.035 / 27.015 | 0.0893 / 0.0982 / 0.1146 | 0.1090 / 0.1315 / 0.1488 |
| wave m=1e-22, c=5 / 10 / 15 / 20 | 32.293 / 18.520 / 21.332 / 28.411 | 0.1283 / 0.1032 / 0.1049 / 0.1175 | 0.1503 / 0.1333 / 0.1398 / 0.1513 |
| NFW c=10, one global M_h (log 11.4) | 275.78 | 0.2314 | 0.1881 |
| NFW c=10, shuffled per-galaxy M_h (20) | 441.72 +- 93.15 | 0.2882 | 0.2566 +- 0.0110 |
| wave m=1e-22, one global M_h (log 11.2) | 331.72 | 0.2580 | 0.2212 |
| wave m=1e-22, shuffled M_h (20) | 503.47 +- 97.07 | 0.3175 | 0.2890 +- 0.0110 |

Read: the m-ranking (1e-20 best, 1e-22 worst, no wave m beating NFW-only) is the same at every concentration; concentration moves chi2/N by more than the spread across m at c = 15 and 20 (NFW 19.0, 27.0), as the challenge said, but does not reorder m. The RAR-like spread is not a property of the wave component: removing the per-galaxy fit raises it from 0.114 to 0.188 dex (global M_h) or 0.257 dex (shuffled), against 0.13 observed. The fitted M_h tracks the baryons, which is where the tightness comes from. Per-galaxy-freedom fits do not predict the RAR; the empirical RAR formula with one parameter has chi2/N 59 against 14.6 with one parameter per galaxy.

## Response to challenge (2026-11-15; files/R1-challenge-radial-acceleration-relation.md)

1. Wave-model code unchecked: stands. The single-route caveat remains; the validator reproduced only the baryonic ground truth. Not changed in this revision.
2. c, H0, transition rule never varied: c now varied (5, 10, 15, 20) in run b; ranking of m survives. H0 and the transition rule are still fixed and untested.
3. No control for the scatter claim: fixed global M_h and shuffled M_h added (table above); the 0.114 dex is not a wave-model property.
4. Question not what ran: restated as the frontmatter question (does any global m improve on the same halo with per-galaxy freedom). Baryons-only and empirical-RAR rows added. The model does not predict the RAR and the record no longer implies it.
5. Prior work: Bar, Blas, Blum and Sibiryakov (arXiv:1805.00122; only the abstract was read) analyse the soliton-host-halo relation against rotation curves and find tension for m ~ 1e-22 to 1e-21 eV. This topic is a weaker re-run on SPARC with an NFW c = const halo: it differs in the sample, the per-galaxy halo fit, and no peak-velocity relation test. It adds no new evidence beyond agreeing in direction.
6. Schive core-halo relation is an input: stated. The m-ranking tests that relation (Eq.7, z=0) together with the NFW parameters, not the soliton alone. This topic scans m at fixed halo mass per galaxy; wave-dark-matter-core (fixed core mass, and the fixed-halo scan in its run b) uses different axes.
7. g_dagger sigma text: corrected above (about 0.6 bootstrap sigma); the capture is untouched.

## Canon disposition

None. No content/ change, no version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/radial-acceleration-relation/rar_wave.py     # needs network + curl
python3 calculations/radial-acceleration-relation/rar_controls.py # run b, same requirement
```

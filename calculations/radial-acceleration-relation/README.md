---
topic: radial-acceleration-relation
title: "DM-3 radial acceleration relation: do SPARC baryons plus a single-mass wave dark component (soliton + NFW) reproduce the RAR?"
question: "Can SPARC baryons plus a single-mass wave dark component (soliton core + outer halo) reproduce the radial acceleration relation (g_dagger ~ 1.20e-10 m/s^2, scatter 0.13 dex), with one global m?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-b, item #12)
authors: [CKR (direction), calc-b (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [rar_wave.py, validate_rar.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt]
requires: [python3, numpy, scipy, curl (data download)]
ground-truth: ["McGaugh+2016 arXiv:1609.05917 baryonic RAR: g_dagger = 1.20 +-0.02 e-10, rms 0.13 dex, 153 galaxies / 2693 points (reproduced to 1.16e-10, 0.1327 dex, 149 / 2700 - partial)", "exact S-P soliton profile from topic wave-dark-matter-core"]
verdict: "No preference for a finite m: with one free halo mass per galaxy every global m fits at or worse than NFW alone (chi2/N 14.6 NFW; 18.5 at m=1e-22 eV, the worst; falling back to NFW as m rises to 1e-20), and the RAR-like scatter of the fitted model (0.114-0.133 dex) comes from the per-galaxy freedom, not from m."
canon: [none - dark-sector model is interpretive, not canon]
register: exploratory (ground truth reproduced only partially; model has fixed assumptions listed below)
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
- g_dagger = 1.1603e-10 vs 1.20 +-0.02 (random) +-0.24 (systematic) e-10: inside the systematic band, but about 2 random sigma off. I did not find the cause.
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

## Canon disposition

None. No content/ change, no version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/radial-acceleration-relation/rar_wave.py     # needs network + curl
```

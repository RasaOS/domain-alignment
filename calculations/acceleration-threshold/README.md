---
topic: acceleration-threshold
title: "DM-9 acceleration threshold: is the SPARC mass discrepancy set by acceleration rather than radius or mass, how sharp, and how does a0 compare with cH0/2pi?"
question: "In SPARC, is g_obs/g_bar ordered more tightly by g_bar than by radius or baryonic mass; is one g_dagger consistent across galaxies (pooled and per-galaxy fits); how sharp is the transition; and where does g_dagger sit relative to cH0/2pi at H0 = 67, 70, 73?"
date: 2026-11-16
logged: 2026-11-16
session: crew/test-whether-scale-is-3305 (calc-a, item #2, request R1)
authors: [CKR (direction), calc-a (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [acceleration_threshold.py, validate-acceleration-threshold.py]
runs: [run-2026-11-16.txt, run-2026-11-16-validate.txt]
requires: [python3, numpy, scipy, curl (data download)]
ground-truth: ["McGaugh+2016 arXiv:1609.05917 baryonic RAR: g_dagger = 1.20 +-0.02 +-0.24 e-10, rms 0.13 dex, 153 galaxies / 2693 points (reproduced as 1.1603e-10, 0.1327 dex, 149 / 2700 - partial; equals the prior battery's value in topic radial-acceleration-relation on branch crew/test-the-dark-sector-d0d1)", "null mocks with one common g_dagger (part 4b) as the control for the per-galaxy scatter"]
verdict: "Undecided between g_bar and a disc-scale-normalised radius as the controlling variable: g_bar = GM/R^2 contains R and M_bar, so its beating R or M_bar alone is partly built in and the RAR is known; point by point g_bar orders the discrepancy (R^2 0.77 in 10 bins against 0.09 for R and 0.25 for M_bar(<R)) and R or M_bar add nothing at fixed g_bar, but the per-galaxy crossing test gives R/R_disk (sd 0.33 dex) as tight as g_bar (0.37 to 0.40) at ratios 1.5 and 2; per-galaxy a0 undecided (0.29 dex observed against 0.11 in common-a0 mocks, but mocks with a chosen 0.15 dex galaxy offset reach 0.25); g_dagger / (cH0/2pi) = 1.03 to 1.12 is inside the Upsilon band and was read off three H0 values, so it is a proximity, not a test."
canon: [none - 'scale is dimensionality' is CKR's interpretive idea, not canon; no content/ file touched]
register: "rigorous for the SPARC statistics as defined (same-data reproduction of the baryonic RAR); interpretive for any reading as 'scale' or 'dimension'. Ground truth reproduced only partially (see below)."
---

# DM-9 acceleration threshold

## Question

CKR's interpretive idea (not canon): dark matter is a larger-scale gravity, and scale is a dimension. DM-9 asks the empirical front end: in SPARC rotation curves is the mass discrepancy set by the acceleration g_bar, or by radius or baryonic mass; how sharp is the change; is one a0 common to all galaxies; and how does g_dagger compare with cH0/2pi.

Written before the run. Refutation: (i) if binning by R or M_bar orders y = log10(g_obs/g_bar) as tightly as binning by g_bar, or if the RAR residual has a significant trend with R or M_bar, then acceleration is not the controlling variable; (ii) if per-galaxy g_dagger values are consistent with one value within their errors, one a0 stands; if they scatter beyond null mocks, it does not; (iii) if g_dagger / (cH0/2pi) is far from 1 beyond the Upsilon band at all three H0, the coincidence fails. The survey (files/R1-literature.md section 6) leaves two readings open (pooled McGaugh-style vs per-galaxy Rodrigues-style; H0 67 vs 73 vs 70); both are run.

## Method

Data are downloaded at run time from https://astroweb.case.edu/SPARC/ (Rotmod_LTG.zip, SPARC_Lelli2016c.mrt); URL, bytes and SHA-256 are in the capture, data not committed. curl is used because Python's ssl store rejects the server chain here. The table rows are parsed from the row ends. Same cuts as the prior battery: Q <= 2, i >= 30 deg, eV/V <= 10%, g_bar > 0; Upsilon_disk 0.5, Upsilon_bulge 0.7 (fixed); g_bar = (V_gas|V_gas| + 0.5 V_disk|V_disk| + 0.7 V_bul|V_bul|)/R, g_obs = V_obs^2/R; M_bar(<R) = g_bar R^2/G. The script was written fresh in this topic (nothing imported from the other branch).

- Part 1 ground truth: pooled least-squares fit of g_obs = g_bar/(1 - exp(-sqrt(g_bar/g_dagger))) in log.
- Part 2 ordering, y = log10(g_obs/g_bar): (2a) equal-count bins (10, 20, 40) in each variable, variance of y explained (R^2 and adjusted R^2), galaxy bootstrap (300); (2b) RAR residual vs log R, M_bar(<R), R/R_disk, galaxy M_bar (M_bar at the last radius), Spearman and OLS slope with galaxy bootstrap; (2c) 10 g_bar bins x tertiles of a second variable, gain in adjusted R^2 against a permutation null within g_bar bins; (2d) per galaxy, the interpolated point where g_obs/g_bar first reaches 1.5, 2, 3, and the sd across galaxies of log g_bar, log R, log M_bar(<R), log R/R_disk at that point.
- Part 3 sharpness: free-exponent RAR, a zero-width broken power law, and 20 binned medians.
- Part 4 per-galaxy g_dagger: profile chi2 on a grid of log g_dagger (-12 to -8, step 0.005), errors from the V errors (2 eV/(V ln10)), at least 5 points, 1-sigma from delta chi2 = 1; weighted mean, chi2 about a common value, ML common mean + intrinsic scatter; repeated with a 0.05 dex per-point error floor; correlation with galaxy M_bar, R_max, min g_bar; (4b) null mocks, with the pooled g_dagger in every galaxy, real g_bar kept, g_obs regenerated with Gaussian noise (and, in two cases, a per-galaxy offset of log g_bar standing in for Upsilon, distance, inclination), same fit and ML, 20 mocks each.
- Part 5: c H0/(2 pi) with CODATA c at H0 = 67, 70, 73 km/s/Mpc; g_dagger bootstrap sd; Upsilon -10% / +10% sensitivity.

## Ground truth & validation

Part 1 of the capture. Pooled g_dagger = 1.1603e-10 m/s^2, rms 0.1327 dex, 149 galaxies, 2700 points. Paper: 1.20 +-0.02 (random) +-0.24 (systematic) e-10, 0.13 dex, 153 / 2693. The value is inside the paper's systematic band and equals the prior battery's reproduction (same files, same hashes) to the digits shown; the galaxy/point counts differ from the paper (cause unidentified there too). The reproduction is partial; all later numbers use this cut set. No cut or Upsilon variants beyond the +-10% pair were run here.

## Key results

All from run-2026-11-16.txt.

| quantity | value |
|---|---|
| pooled g_dagger; bootstrap sd | 1.1603e-10 m/s^2; 0.82e-11 (0.031 dex) |
| rms about RAR | 0.1327 dex (total sd of y 0.2808) |
| y explained by g_bar bins (10 / 20 / 40) | R^2 0.765 / 0.776 / 0.781 |
| by R | 0.092 / 0.096 / 0.102 |
| by M_bar(<R) | 0.257 / 0.273 / 0.280 |
| by R/R_disk | 0.358 / 0.368 / 0.377 |
| by galaxy M_bar | 0.371 / 0.392 / 0.441 |
| RAR residual vs log R, M_bar(<R) | slope +0.0002 +-0.017, +0.005 +-0.013 dex/dex; Spearman -0.04, +0.04 |
| RAR residual vs log R/R_disk, galaxy M_bar | slope +0.008 +-0.017, +0.012 +-0.014 |
| gain in adj R^2 adding R / M_bar(<R) / galaxy M_bar to 10 g_bar bins | +0.0057 / +0.0056 / +0.0066 (permutation null 0.0000 +-0.0006) |
| crossing ratio 2 (63 galaxies): sd log10 of g_bar / R / M_bar(<R) / R/R_disk | 0.366 / 0.459 / 1.012 / 0.329 (+- 0.03 to 0.08) |
| crossing ratio 1.5 (44) and 3 (68), g_bar vs R vs R/R_disk | 0.397 / 0.351 / 0.331 and 0.275 / 0.526 / 0.314 |
| free-exponent RAR | g_dagger 1.272e-10, beta 0.479 +-0.021 (0.5 = McGaugh), rms 0.1324 |
| zero-width broken power law | a = 1.82e-10, rms 0.1498 dex (RAR 0.1327; Newtonian 0.5145; deep-MOND-only 0.1893) |
| per-galaxy g_dagger (132 galaxies, stat errors) | ML mean 1.08e-10, intrinsic scatter 0.291 dex, median error 0.020 dex; chi2 about common value 1.2e5 / 131 dof |
| same with 0.05 dex per-point floor | intrinsic scatter 0.291 dex, chi2 9424 / 131 |
| per-galaxy log g_dagger vs galaxy M_bar / R_max / min g_bar | Spearman -0.017 / +0.008 / -0.079 (p 0.84 / 0.93 / 0.37) |
| null mocks, common g_dagger | recovered intrinsic scatter 0.113 +-0.008 (point noise 0.13 dex); 0.184 +-0.012 (0.10 dex + 0.10 dex galaxy offset); 0.246 +-0.015 (0.05 dex + 0.15 dex offset) |
| c H0/2pi at H0 = 67 / 70 / 73 | 1.0360 / 1.0824 / 1.1288 e-10 m/s^2 |
| g_dagger / (c H0/2pi) | 1.120 / 1.072 / 1.028 (+1.5 / +0.95 / +0.4 bootstrap sd) |
| g_dagger for Upsilon -10% / +10% | 1.3195e-10 / 1.0304e-10 (covers all three cH0/2pi values) |

## Independent reproduction

Validator (item #3), `validate-acceleration-threshold.py`, capture `run-2026-11-16-validate.txt`. Written from the stated method: own parser, SI constants built from first principles, RAR fit by Nelder-Mead (not least_squares), fixed-width 0.25 dex bins (not equal-count), per-galaxy g_dagger by bounded Brent with a curvature error (not a grid), cH0/2pi in closed form. Same SPARC files (same SHA-256) and same cuts, so the data and cut choices are not independently checked. Agreement: g_dagger 1.1603e-10 and rms 0.1327 dex, 149 galaxies / 2700 points (identical to the digits shown); free-exponent fit 1.2717e-10, beta 0.4789, rms 0.1324 (record 1.272e-10, 0.479, 0.1324); per-galaxy ML mean 1.081e-10, scatter 0.291 dex, 132 galaxies (record 1.08e-10, 0.291, 132); median error 0.021 vs 0.020 dex; cH0/2pi ratios 1.120 / 1.072 / 1.028 (identical). Ordering with different binning: R^2 g_bar 0.769, R 0.094, M_bar(<R) 0.260, R/R_disk 0.361 against 0.765 / 0.092 / 0.257 / 0.358, within 0.004; residual slopes vs log R and log M_bar +0.0002 and +0.0054 (record +0.0002, +0.005). Tolerance: 3 significant figures for fit values (same data, deterministic), 0.005 in R^2 for the binning change. The galaxy-bootstrap parts, the crossing test (2d), the null mocks and the permutation null were not reproduced. The validator's point-level residual-slope errors (0.006, 0.003) are smaller than the record's galaxy-bootstrap errors because they ignore within-galaxy correlation; the record's are the ones to use.

## Interpretation

Shown (rigorous, for these cuts and fixed Upsilon):
- Ordering. Binned by g_bar, y falls into a tight monotone curve (R^2 0.77, within-bin rms 0.13 dex); binned by R alone it explains 0.09, by M_bar(<R) 0.26. R/R_disk and galaxy M_bar explain 0.36 to 0.44, but that is largely through their correlation with g_bar: once g_bar is fixed (2b, 2c) neither R, M_bar(<R), R/R_disk nor galaxy M_bar leaves a significant trend (all slopes within about 1 sigma of zero; adj R^2 gain 0.006 against a null 0.000 +-0.0006, noting the gain is formally above the null but small and points rather than galaxies are permuted, so the null is too tight).
- The per-galaxy crossing test (2d) is weaker evidence. At ratios 1.5 and 2 the sd of log R/R_disk at the crossing (0.33) is as small as or smaller than the sd of log g_bar (0.37 to 0.40); only at ratio 3 is g_bar tighter (0.275 against 0.314, about 1 sigma). The crossing radius of galaxies thus tracks the disc scale length about as well as it tracks a fixed acceleration. R and M_bar(<R) are clearly worse than g_bar. This does not discriminate acceleration from disc-scale-normalised radius.
- Sharpness. The transition is smooth: the free exponent comes out 0.479 +-0.021 (the standard 0.5 is 1 sigma away), and a zero-width broken power law fits worse (0.150 against 0.133 dex). The local slope of log g_obs against log g_bar in the binned medians runs about 0.5 to 0.8 across about 3 dex of g_bar with no step.
- Per galaxy a0. With Upsilon fixed and statistical errors only, per-galaxy g_dagger varies with intrinsic scatter 0.29 dex, many times its median error (0.02 dex), and a single value is rejected (chi2 1.2e5 for 131 dof; 9424 with a 0.05 dex floor). Common-g_dagger mocks with 0.13 dex point noise give only 0.11 dex, so the data are not mock-like if the only nuisance is point noise. But mocks that add a galaxy-level log g_bar offset of sd 0.15 dex (a stand-in for Upsilon, distance and inclination) already give 0.25 dex. So a common a0 is rejected under fixed-Upsilon stat-only errors; whether it survives a proper treatment of Upsilon, distance and inclination (Rodrigues et al. 2018 found rejection, McGaugh et al. disputed it) is not decided here. The fitted per-galaxy values do not correlate with galaxy M_bar, R_max or min g_bar (all |Spearman| < 0.08, p > 0.3), which is the pattern an a0 that depends on scale would not give but a nuisance offset would.
- cH0/2pi. g_dagger is 12%, 7%, 3% above cH0/2pi at H0 = 67, 70, 73 (0.049, 0.030, 0.012 dex), at or under 1.5 bootstrap sd, and well inside the Upsilon +-10% band (1.03 to 1.32e-10), so the comparison cannot separate the three H0 values or reject agreement.

Not shown:
- That g_bar is a cause. The statements are about which variable orders y, not about mechanism; a MOND-like law, a halo tuned to the baryons and a scale-dependent gravity all give the RAR as an outcome. Nothing here distinguishes 'larger-scale gravity' or any dimension reading from them, and no variable called scale (other than R, M_bar and R/R_disk) was tested.
- That a0 is or is not common: the per-galaxy fit omits Upsilon, distance and inclination uncertainty; the null mocks use Gaussian offsets with sd I chose (0.10 and 0.15 dex), not measured values.
- That cH0/2pi is more than a numerical proximity: the interpolating functions of g_dagger and Milgrom's a_0 differ, and the Milgrom primary source was not read (survey section 6). Upsilon -10% / +10% moves g_dagger by +14% / -11% (1.3195 / 1.0304e-10), the same size as the gaps to cH0/2pi.
- Any statement about galaxies outside SPARC (clusters, ellipticals, dwarf spheroidals) or about radius-dependent a0 at fixed M_bar beyond the correlations listed.

## Response to challenge (2026-11-16; files/R1-challenge-acceleration-threshold.md)

1. g_bar = GM/R^2 is a combination of its parts, so beating R or M alone is partly built in, and the RAR is known (McGaugh+2016): accepted. The verdict now says so. What the record does show beyond that is conditional: with g_bar fixed, R, M_bar(<R), R/R_disk and galaxy M_bar leave no significant residual trend (section 2b, 2c). It does not show that acceleration, as opposed to some other function of R and M, is the physical variable.
2. g_bar sits in both y and the axis, so errors in Upsilon, distance and inclination correlate them: accepted; Upsilon was fixed (only the +-10% g_dagger shift was run) and no error propagation into the binned R^2 was done, so the g_bar R^2 of 0.77 is an upper-end figure for the error-correlated pair. The crossing test (2d) is given equal weight: at ratios 1.5 and 2, sd log R/R_disk at the crossing (0.33) is as small as sd log g_bar (0.37 to 0.40), and only at ratio 3 is g_bar tighter (0.275 against 0.314, about 1 sigma). The verdict now leads with the undecided outcome, not with g_bar.
3. Per-galaxy a0: agreed that it is undecidable here. The mock offsets (0.10, 0.15 dex) are my choices, not measured errors; the verdict says undecided and the interpretation already states it. No new run.
4. cH0/2pi: the 1.03 to 1.12 ratios are inside the Upsilon +14%/-11% band and the three H0 values were an offered range, not a pre-registered choice; the coefficient 1/2pi is also one member of a family (cH0/6, cH0/2pi, c sqrt(Lambda/3)) that was not tested, so a look-elsewhere factor applies and no significance is claimed. The verdict now calls it a proximity.
5. Independent reproduction: not done. The ground truth equals the prior battery's value (same files, same cuts, which is not an independent route), the 149/2700 against 153/2693 mismatch is unexplained, and the bootstrap, crossing test and null mocks were not reproduced by a second script; they are single-route. Left as an open item for a validator.

## Canon disposition

None. No content/ change, no version change. The result touches the interpretive thread (scale as dimension) only as an empirical front end; any use in canon is Chazz's to rule.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/acceleration-threshold/acceleration_threshold.py     # needs network + curl; seeded (20261116), ~1 min
```

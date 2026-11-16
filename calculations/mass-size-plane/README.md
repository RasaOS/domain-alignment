---
topic: mass-size-plane
title: "DM-13 mass-size plane: where the black-hole, quantum and acceleration lines cross, where real systems sit, and whether the a0 line separates dark-matter-dominated from baryon-dominated systems"
question: "In the mass-size plane, where do r_s = 2GM/c^2, hbar/(Mc) and r = sqrt(GM/a0) cross, where do real systems from the electron to M87* sit, and does the a0 line separate dark-matter-dominated from baryon-dominated systems?"
date: 2026-11-16
logged: 2026-11-16
session: crew/test-whether-scale-is-3305 (calc-a, item #5, request R1)
authors: [CKR (direction), calc-a (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [mass_size_plane.py, validate-mass-size-plane.py]
runs: [run-2026-11-16.txt, run-2026-11-16-validate.txt]
requires: [python3, numpy, scipy, curl (data download)]
ground-truth: ["refresh-rate-ladder (run-2026-07-25.txt): at m_P, hbar/(m_P c) = l_P and r_s = 2 l_P; hbar/(Mc) = r_s at m_P/sqrt2 = 1.5390e-08 kg - reproduced to 1e-12 (ratios) and exactly (crossing mass, by root-finding)", "closed forms for the other two crossings, matched to 1e-14", "SPARC baryonic-RAR counts as in topic acceleration-threshold (2700 points)"]
verdict: "A map, not a law: the three pair crossings are closed-form algebra of three power-law lines (a0 x quantum 6.06e-29 kg, 5.8e-15 m; quantum x BH 1.539e-8 kg, which is the refresh-rate-ladder m_P/sqrt2 result; a0 x BH 2.52e+53 kg, r_s = c^2/2a0 = 3.7448e+26 m, i.e. 2.83 c/H0 at H0 = 70, which restates a0 near cH0/2pi), and no scale-free law linking the regimes was tested; the SPARC separation (AUC 0.957 for g_bar) is a circular consistency check on DM-9 because the label is built from g_obs/g_bar; the system table is decisive only for rows far from a0 (planets, stars, compact objects above; far-out SPARC points below)."
canon: [none - 'scale is dimensionality' is CKR's interpretive idea; refresh-rate-ladder drawn from, not changed]
register: "rigorous for the line crossings (closed form + root-finding) and the SPARC point classification; exploratory for the system table (typed literature inputs, order-of-magnitude); interpretive for any 'other side' reading"
---

# DM-13 the mass-size plane

## Question

CKR's interpretive idea (not canon): galactic black holes may connect to quantum black holes on the other side, and scale is dimensionality. DM-13 asks the numerical front end: three scale-free lines in the (M, r) plane (the Schwarzschild radius, the reduced Compton wavelength, and the radius at which the Newtonian acceleration GM/r^2 equals a0), where do they cross, and where do real objects sit.

Written before the run. Refutation: (i) the ground-truth crossings must reproduce the refresh-rate-ladder values; (ii) if the a0 line separates DM-dominated from baryon-dominated SPARC points no better than radius or mass does (AUC), the line is not special; (iii) if typed system inputs placed systems on the wrong side of a0 within a factor 3, the system table cannot support a separation claim. Two readings of the 'other side' (a Planck-mass remnant versus the continuity r_s proportional to M continued by lambda proportional to 1/M; survey section 6 point 5) are both present as lines in the plane: the quantum line is the continuation, and its crossing with the BH line is the m_P/sqrt2 point; no remnant physics is modelled.

## Method

Constants from scipy.constants (CODATA, G = 6.67430e-11). Lines: r_BH = 2GM/c^2, r_Q = hbar/(Mc), r_a = sqrt(GM/a0) with a0 = 1.20e-10 m/s^2 (McGaugh+2016; the topic acceleration-threshold fit 1.1603e-10 is also run). Crossings: closed form and brentq on log M (4001-point sign scan, so multiple roots would show). Systems: g = GM/R^2, R/r_s, R/lambda_C, R/r_a. Inputs are FETCHED where possible (NASA Sun fact sheet for Sun and Earth; SPARC for three galaxies chosen by rule, smallest, median and largest M_bar(<R_last) among the accepted sample, with Upsilon 0.5/0.7) and otherwise TYPED from the cited paper and not re-fetched in this run (proton, 208Pb, Sirius B, PSR J0030+0451, 47 Tuc, Milky Way, Coma, Sgr A*, M87*); typed values are order-of-magnitude trust only and the capture flags them. A robustness bracket (factor 3 in M and in R, so g moves by up to 27) shows which side-of-a0 assignments are unsafe. For BH rows R is set to r_s (on the BH line by construction). The electron's size is its lambda_C (on the quantum line by construction). Separator test: all 2700 accepted SPARC points, label 'DM-dominated' if V_obs^2 > 2 V_bar^2; AUC (rank statistic, sign chosen so AUC >= 0.5) and best single-threshold accuracy for g_bar, R, M_bar(<R), galaxy M_bar; the fixed a0 line without fitting; labels at 1.5 and 3 as variants.

## Ground truth & validation

Section 1 of the capture. m_P = 2.1764e-08 kg and l_P = 1.616255e-35 m equal the ladder's printed values; hbar/(m_P c)/l_P = 1.000000000000 and r_s(m_P)/l_P = 2.000000000000; the root-found hbar/(Mc) = r_s crossing is 1.538971e-08 kg, equal to m_P/sqrt2 with relative difference 0.0 (ladder 1.5390e-08); one crossing found. Asserted in the script (1e-12 and 1e-9) and passed. The a0 crossings match closed forms c^4/(4 G a0) and (hbar^2 a0/(c^2 G))^(1/3) to 1e-14. The SPARC data hashes equal those of the other DM-9 topics.

## Key results

From run-2026-11-16.txt.

| quantity | value |
|---|---|
| quantum x BH crossing | M = 1.5390e-08 kg (7.74e-39 Msun), r = 2.2857e-35 m |
| a0 x BH crossing (a0 = 1.20e-10) | M = 2.5214e+53 kg (1.268e+23 Msun), r = c^2/2a0 = 3.7448e+26 m = 1.2136e+04 Mpc |
| a0 x BH, a0 = 1.1603e-10 | M = 2.6076e+53 kg, r = 3.8729e+26 m |
| a0 x quantum crossing (a0 = 1.20e-10) | M = 6.0594e-29 kg, r = 5.8053e-15 m (5.9918e-29 kg, 5.8708e-15 m at 1.1603e-10) |
| ordering in M | a0 x quantum < quantum x BH < a0 x BH; no triple point |
| a0 x BH r_s against c/H0 (a0 = 1.20e-10, H0 = 70) | 2.834 c/H0 (pi exactly if a0 = cH0/2pi; the capture also lists H0 = 67, 73) |
| g/a0: Earth, Sun, Sirius B, PSR J0030 | 8.2e10, 2.3e12, 3.3e16, 9.4e21 (fetched or typed; no flip under x3) |
| g/a0: 47 Tuc (typed), Milky Way at the Sun (typed) | 26, 1.04 (side can flip under x3 in M and R) |
| g/a0: Coma baryons (typed), SPARC smallest / median / largest at last point | 0.044, 0.175 / 0.038 / 0.077 (all below a0; the bracket can reach a0 for each) |
| proton R / lambda_C; 208Pb R / lambda_C | 4.001; 5401 |
| SPARC points: DM-dominated / baryon-dominated | 1736 / 964 (label V_obs^2 > 2 V_bar^2) |
| AUC separating them: g_bar / R / M_bar(<R) / galaxy M_bar | 0.957 / 0.708 / 0.644 / 0.741 |
| best single-threshold accuracy: g_bar / R / M_bar(<R) / galaxy M_bar | 0.896 (at 5.2e-11) / 0.676 / 0.643 / 0.706 |
| fixed a0 line (1.20e-10), no fit, label 2 / 1.5 / 3 | accuracy 0.849 / 0.899 / 0.674; 1700 of 1736 DM-dominated points below it, 591 of 964 baryon-dominated above it |

## Independent reproduction

Validator (item #6), `validate-mass-size-plane.py`, capture `run-2026-11-16-validate.txt`. Different route: CODATA-2018 constants typed as literals (not scipy.constants), crossings by brentq on log-differences with closed forms checked beside them, AUC by rank-sum (Mann-Whitney U) and the best threshold by a sort and cumulative scan (the record's method is a direct threshold search). Same SPARC files (same SHA-256), same cuts and label. Agreement: m_P, l_P and the two ladder ratios exact (1.000000000000, 2.000000000000); quantum x BH crossing 1.538971e-08 kg equals m_P/sqrt2 to 1.6e-15; a0 x BH and a0 x quantum masses and radii at a0 = 1.20e-10 and 1.1603e-10 equal the record to the 5 digits printed; r_s/(c/H0) = 2.712 / 2.834 / 2.955, and pi at a0 = cH0/2pi; Earth and Sun g/a0 8.184e10 and 2.285e12 (record 8.18e10, 2.28e12); proton R/lambda_C 4.001. SPARC: 2700 / 1736 / 964 points; AUC 0.957 / 0.708 / 0.644 / 0.741 and best-threshold accuracy 0.896 / 0.676 / 0.643 / 0.708 (record 0.706 for galaxy M_bar: the only difference, 0.002, most likely from thresholds placed between tied values, because galaxy M_bar is constant within a galaxy; not chased); fixed a0 line accuracy 0.849 / 0.899 / 0.674 and counts 1700 of 1736, 591 of 964 identical. Tolerance: exact to the digits printed for closed-form and counting quantities, 0.003 for the threshold accuracy. Not reproduced: the typed system rows (47 Tuc, Milky Way, Coma, compact objects, SPARC last-point rows) and the x3 robustness table; those inputs were typed in the record and remain order-of-magnitude, so only Earth, Sun and proton were spot-checked here, with the same inputs the record fetched or typed.

## Interpretation

Shown (rigorous):
- The reproduction of the ladder's crossings is exact, and the other two pair crossings follow from the same lines in closed form. The a0 x BH crossing is a mass of 2.5e+53 kg whose Schwarzschild radius is c^2/(2 a0) = 3.7e+26 m, about 2.83 Hubble radii at H0 = 70 (a0 = 1.20e-10); if a0 were exactly cH0/2pi it would be pi Hubble radii. So the a0 line meets the BH line at the cosmological scale, which is the same arithmetic coincidence as DM-9's g_dagger / (cH0/2pi) near 1 and no more.
- The a0 x quantum crossing sits at a mass of 6.06e-29 kg and a radius of 5.8e-15 m, close to nuclear sizes (208Pb R = 5.5e-15 m, proton 8.4e-16 m); this is a numerical proximity of the three-way geometry, not a statement about nuclei, and the two have different masses.
- On SPARC points g_bar, not R or mass, separates DM-dominated from baryon-dominated points: AUC 0.96 against 0.71 (R), 0.64 (M_bar(<R)), 0.74 (galaxy M_bar). The fixed a0 line (no fitting) gets 0.85 at label factor 2 and 0.90 at 1.5, 0.67 at 3: the separation is graded, not a clean edge, and the best threshold for factor 2 is 5.2e-11, below a0. This repeats the DM-9 ordering in the language of a separator.
- The system table puts compact objects 10 to 22 orders above a0 and Coma and the SPARC outer points below it; the Milky Way at the Sun (typed inputs) sits at g/a0 = 1.04, on the line itself.

Not shown:
- That the a0 line separates single systems into DM- and baryon-dominated classes: only the typed or rule-picked systems far from a0 (planets, stars, compact objects above; the cluster and the three SPARC outer points below) are on safe sides; 47 Tuc, the Milky Way at the Sun, Coma and the SPARC rows can change side within a factor 3 in M and R. The 'expected' labels for the typed systems are typed literature classifications; for the SPARC rows the label comes from the same data as the test, so the system table is a consistency check and the real test is section 4.
- Anything about a scale-dependent gravity, dimensional change, or a link between galactic and quantum black holes. The lines are Newtonian/GR/quantum scalings only; the plane has no physics at the a0 line apart from the empirical MOND-like scale, and the a0 x BH point is where the Newtonian acceleration at the horizon equals a0 for an object of cosmological size, not a measured object. Primordial or remnant states on the quantum side are not modelled.
- Typed values were not fetched this run (proton and nuclear radii, Sirius B, PSR J0030, 47 Tuc, Milky Way, Coma, Sgr A*, M87*); order-of-magnitude trust only. The Coma baryon mass (1.5e14 Msun within 2 Mpc) and the Milky Way mass/radius are typed approximations and should be re-sourced before any use beyond this table.

## Response to challenge (2026-11-16; files/R1-challenge-mass-size-plane.md)

1. Crossings are algebra: accepted. They are closed-form consequences of the three lines (verified numerically to 1e-14). Quantum x BH is the refresh-rate-ladder m_P/sqrt2 point (credited; it is the ground truth, not a result). a0 x BH gives r_s = pi c/H0 by definition if a0 = cH0/2pi, so '2.83 c/H0' restates the DM-9 proximity and adds no independent evidence. The a0 x quantum crossing (6.06e-29 kg, 5.8e-15 m) has no stated physical meaning here; its nearness to nuclear radii is a numerical proximity, nothing predicted. Verdict reworded accordingly.
2. A line in the plane is not a law: accepted. Any three power laws of different slopes cross pairwise. No scale-free or self-similar relation was fitted across regimes, so the DM-13 question of such a law is not tested here; this record is a map of the plane. 'Other side' is not modelled (stated in Question).
3. System table: demoted. Only rows far from a0 support a side-of-a0 statement (Earth, Sun, Sirius B, PSR J0030 above; Coma and the SPARC outer points below, with the Coma input typed and flagged). 47 Tuc, the Milky Way at the Sun (g/a0 = 1.04) and any row whose x3 bracket reaches a0 carry no separation claim, and the table is not evidence for separating classes. The SPARC row labels come from the same data as the test.
4. SPARC AUC circular: accepted. The label (V_obs^2 > 2 V_bar^2) is a function of g_obs/g_bar, and g_bar is the classifier, so the 0.957 is a consistency check on DM-9, not an independent test; R and M_bar comparisons repeat DM-9's tautology (g_bar = GM/R^2). The fixed a0 line accuracy is a fixed threshold on a variable that carries the label. An independent label (halo-fit mass fraction) was not computed; no new run.
5. a0 choice: the verdict and headline now quote one a0 (1.20e-10) and H0 = 70 (2.83 c/H0). The 10% spread across a0 and H0 values is in the capture and is not a range of discoveries.

## Canon disposition

None. No content/ change, no version change. The ladder's m_P/sqrt2 crossing is unchanged (standard physics, per that record).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/mass-size-plane/mass_size_plane.py     # needs network + curl; deterministic
```

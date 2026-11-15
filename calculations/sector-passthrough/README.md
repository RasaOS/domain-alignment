---
topic: sector-passthrough
title: "Do sectors exchange only when matched, while an intensity coupling still lenses with zero exchange?"
question: "Reading (a), one field on the ring Z_N with sectors V_m = m Z_N: is exchange between sectors zero without index matching and sinc^2-shaped with it? Reading (b), two fields coupled by intensity only: is exchange zero to round-off while a psi2 lump still deflects a psi1 packet, independent of either field's frequency?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-a, item #10, request R1)
authors: [CKR (direction), calc-a (implementation)]
status: complete
version-context: "v0.27.1 → none (no canon change)"
scripts: [sector_passthrough.py]
runs: [run-2026-11-15.txt]
requires: [python3, numpy, scipy]
ground-truth: ["two-mode Rabi P=(4c^2/Om^2) sin^2(Om t/2) vs ODE (6e-13) and vs the split-step exchange term", "XPM/SPM = 2 at equal power for g12=2 g11, measured not inserted", "sinc^2(Delta T/2) four-wave efficiency on Z_360 vs the full nonlinear ring evolution", "separate N1,N2 conservation at round-off; energy error ~dt^2 (ratio 4.00)", "point-mass impulse dp_y = m1 (GM/(v b)) [x/sqrt(x^2+b^2)] (alpha = 2GM/(b v^2) for full passage)"]
verdict: "Not refuted: with no mixing vertex both norms stay conserved to ~1e-13 while a lump deflects the probe to within 1-2% of the point-mass impulse at b=8 (0.84-1.06 across b=12..6, a finite-width effect), independent of probe and lump frequency to 0.3%; on Z_N the sector closure is exact but one-way (out,out,out -> in is index-allowed), so a toy 'no exchange' needs the absent mixing vertex as an input."
canon: ["none changed; draws on content/framework/selection-rule.md §3 (V_m closure), alignment-laws.md Law 5 (intensity-sourced gravity); proposals only in the Canon disposition"]
register: exploratory
---

# Sector passthrough: no exchange without matching, intensity coupling still lenses

## Question

DM-7. Two readings from `files/R1-theory-DM7-DM1.md`: (a) one field on the ring Z_N, in-sector V_m = m Z_N against its complement; (b) two separate fields coupled only through their intensities |psi|^2 (no psi1* psi2 term). Refutation, fixed before running: (b) exchanges norm above round-off, or does not deflect; sinc^2 fails at its first zero; the deflection depends on the probe or lump frequency.

## Method

All code is `sector_passthrough.py`, numpy/scipy only.
- **Ground truth:** Rabi ODE (scipy) against the closed form; 1D two-field split-step (Strang) with an optional exchange term c; plane waves with distinct carriers for XPM against SPM; conservation and dt-scaling on a non-uniform 1D state.
- **(a)** Cubic vertices n = n1+n2-n3 mod N enumerated on Z_12 (m=2,3,4,6) and Z_360 (m=4,9). Dynamics: ring HNLS on Z_360 with dispersion omega_n = kappa n^2/2, g=1, in-sector V_4. Pumps n=1,3 (out of V_4) and n=4 (in V_4) feed target n=0 (in V_4); the first-order prediction is |a_0|^2 = (g C |a1 a2 a3| T)^2 sinc^2(Delta T/2), with C=2 counted by the script and Delta = omega1+omega2-omega3-omega0.
- **(b)** 2D thin-disk gravity: Phi_k = -2 pi G rho_k/|k|, so a point lump gives 1/r and alpha = 2GM/(b v^2). Mutual coupling only: psi1 feels m2|psi2|^2, psi2 feels m1|psi1|^2, no self-gravity. N=512, L=40, dt=0.02, KDK split-step, m1=6, m2=50, GM=1, v=2, b=8, probe width 1.2, lump width 0.5. Frequency tests vary m1 (probe frequency m c^2/hbar), m2 (lump frequency) at fixed GM, and v.

**Model assumption (interpretive, not canon):** the dark sector is the part with no mixing vertex. The two-field model, the g12=2 g11 input and the thin-disk lensing kernel are inputs from the setup note, not from `content/`. All sectors name Z_N with N stated; D360 is not used as a selector.

## Ground truth & validation

| Check | Result (run-2026-11-15.txt) |
|---|---|
| Rabi ODE vs formula | max difference 6.09e-13 |
| Split-step exchange c=0.3 vs Rabi | 0.0323233490 vs 0.0323236772 (3.3e-7, Trotter); c=0 gives exactly 0 |
| SPM phase | -0.75000000 vs -0.75000000 expected |
| XPM/SPM at equal power (g12=2 g11 set) | 2.00000000 measured; at |A2|=0.25: 0.50000000 vs 0.5 expected |
| N1,N2 conservation, 1D | 1e-14 to 7e-14 relative |
| Energy error vs dt | 2.82e-4, 7.04e-5, 1.76e-5: ratios 4.00, 4.00 |
| sinc^2 on Z_360 vs full ring evolution | max difference / peak 4.0e-3 (kappa=0), 5.9e-3 (kappa=1), 4.8e-3 (kappa=2) |

The ground truth passes. Two script bugs were fixed before the final run: a phase-wrap error in the XPM measurement, and first-order (Lie) splitting that gave an energy ratio of 2 instead of 4 (now Strang). An earlier lensing version let the lump self-gravitate and fall apart, and left out the factor m1 in the predicted momentum kick; neither was kept in the capture.

## Key results

**(a) ring Z_N.**
- In,in,in -> out count is 0 on every Z_12 and Z_360 case tested, so the closure holds. Counts are in the capture. The leak channels are nonzero: on Z_12 with m=4, out,out,out -> in = 162 and one in+two out -> in = 243 (against 27 in,in,in -> in).
- Dynamics with all pumps in V_4 of Z_360 (strong nonlinearity): max N_out = 1.5e-29 and max |dN_in| = 6.9e-14. With pumps 4, 8, 12 at kappa=1: max N_out = 1.8e-31.
- With out pumps (1, 3) and an in pump (4), the target n=0 in V_4 is generated and follows sinc^2 to under 1%. At kappa=0 (Delta=0) the peak |a_0|^2 is 1.0199e-07 against 1.0240e-07 predicted. At kappa=1, Delta=-3, the first zero near T=2.0944 gives |a_0|^2 = 1.7e-17, 1.5e-8 of the unsuppressed scale; at kappa=2 the ratio is 4.8e-6.

**(b) two fields, intensity only.**

| Case | dp_y measured | predicted | ratio |
|---|---|---|---|
| base (m1=6, m2=50, v=2, b=8) | -0.61996 | -0.62528 | 0.9915 |
| m1=12 | -1.23821 | -1.25054 | 0.9901 |
| m2=25, same GM | -0.62196 | -0.62527 | 0.9947 |
| m2=100, same GM | -0.61915 | -0.62528 | 0.9902 |
| v=3 | -0.40803 | -0.41641 | 0.9799 |
| b=6 | -0.95018 | -0.89613 | 1.0603 |
| b=12 | -0.29747 | -0.35408 | 0.8401 |
| GM=2 | -1.26156 | -1.25267 | 1.0071 |

- Alpha ratio relative to base: 0.99862 (m1=12), 1.00321 (m2=25), 0.99869 (m2=100); GM=2 doubles dp_y (2.0349); v=3 gives (dp_y v) ratio 0.9872.
- Exchange: dN1/N1 ~ 3e-13 and dN2/N2 ~ 2e-13 in every case, dPx and dPy ~ 1e-12 to 1e-13; energy drift 1e-9 (dt=0.02) falling 4x per halving of dt, and dp_y fixed to 1e-6 across dt. With GM=1e-12, dp_y = -6.3e-13.

## Interpretation

**Shown.**
- In the toy model where no psi1* psi2 term exists, both norms are conserved to round-off while intensity coupling deflects the probe as a point mass does (to 1-2% at b=8). The deflection at fixed GM is the same for probe and lump frequencies differing by 2x to 0.3%. This is the passthrough-plus-lensing behaviour; refutation conditions were not met.
- With a mixing term the same code recovers Rabi and sinc^2, so zero exchange is a property of the missing vertex, not of the integrator.
- On Z_N the sector closure is one-way: in-sector inputs never generate out-of-sector modes, but out-of-sector inputs can generate in-sector ones (e.g. Z_360 m=4: pumps 1, 3, 4 populate n=0). Index matching alone does not keep sectors apart.

**Not shown.**
- The b-scaling (b=6 1.06, b=12 0.84) departs from the point-mass impulse because the packet has finite width and travels a finite segment; this was not removed. The base-case 1% is the best case.
- Frequency-blindness here is built in: Phi depends on psi2 only through |psi2|^2, so deflection is independent of its phase content by construction. The tests with m1, m2 and v confirm the integrator keeps this and show the equivalence-principle scaling.
- Nothing tests whether CKR's sectors are separate fields (reading b) or complementary modes of one field (reading a), the open gap G1 of the setup note; nor G2 (what forbids out,out,out -> in), G3, G4. The 2D thin-disk kernel, g12=2 g11, and the absence of self-gravity are chosen inputs.
- Only a single probe velocity range, lumps without self-gravity, no cosmological setting.

## Canon disposition

No `content/` change. Proposals for the lead and Chazz only: if reading (a) is intended, `EQUATIONS.md` sector projector P_m row could carry the qualification that closure is one-way; if reading (b), a new interpretive row 'intensity-only coupling' would have this topic as its home. Both need Chazz's ruling; the calculation does not change the version.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/sector-passthrough/sector_passthrough.py
```
Runtime several minutes (nine 512^2 two-field evolutions plus three dt checks).

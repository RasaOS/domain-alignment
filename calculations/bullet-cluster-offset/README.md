---
topic: bullet-cluster-offset
title: "DM-4 bullet-cluster offset: do wave halos pass through while sticky gas stalls in a 2D Schrodinger-Poisson collision?"
question: "In a 2D Schrodinger-Poisson collision of two self-gravitating wave halos plus a sticky gas component, does the total-mass peak separate from the gas as in Clowe 2006 while the wave halos pass through each other?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-b, item #9)
authors: [CKR (direction), calc-b (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [bullet_offset.py, validate_bullet_offset.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: ["free 2D Gaussian packet sigma(t)=sigma0 sqrt(1+(t/(2 sigma0^2))^2), rel.err 6e-15", "isolated 2D S-P ground-state soliton stationary: max |drho|/rho_max 1.1e-5 over t=10", "norm conservation (~1e-13)"]
verdict: "Yes, in this toy: with a sticky gas the wave halos pass through (velocity loss 2%) while 99% of the gas stalls at the centre, an offset of ~15 length units (halo at x=18.1, gas at 2.8 at t=10); the collisionless-gas control shows zero offset."
canon: [none - dark-sector model is interpretive, not canon; Law 5 (gravity couples to intensity) is the only premise drawn on]
register: exploratory (qualitative toy model; ground truth validates the solver, not the astrophysics)
---

# DM-4 bullet-cluster offset: wave halos vs sticky gas

## Question

Does a dark component made of a Schrodinger-Poisson wave, coupled to the gas only through gravity, reproduce the Clowe 2006 pattern: total-mass peaks passing through while the gas stalls and lags? Written before the run. Refutation: with the sticky-gas run, if the wave halos stalled with the gas (offset near zero), or the collisionless control showed an offset of the same size, the pattern would not come from the wave/gas distinction.

Model assumption (stated, interpretive): the dark component is a single scalar wave obeying S-P, interacting with gas only gravitationally (zero dark-baryon cross-section, as in DM-7). CKR's dark-sector model is not canon. No sector projector or ring Z_N enters; nothing here is D360-based.

## Method

2D periodic box L = 64, 256^2 cells, units hbar = m = 1. Wave: split-step Fourier (kick-drift-kick), i psi_t = -1/2 lap psi + Phi psi. Gravity: lap Phi = G(rho_w + rho_g - mean), G = 2, FFT Poisson. Gas: 6000 CIC particles per cluster, mass 0.2 per cluster (gas fraction 0.2/1.2), leapfrog, plus a cell-wise drag toward the local gas mean velocity with rate kappa times cell gas density (kappa = 3000 for the sticky run, 0 for the control). Two clusters, each a Gaussian wave packet (mass 1, sigma 3) with a gas cloud (sigma 3, thermal spread 0.3) at x = -+12, velocities +-3. dt = 0.02, run to t = 12. kappa and G were set once, not tuned. Offsets are measured per half-plane (x>0, x<0): mass-weighted wave centroid minus gas-particle centroid.

## Ground truth & validation

In run-2026-11-15.txt section 1:
- (a) Free Gaussian (G = 0): sigma_x at t = 5 and 10 equals the exact formula to 4e-15 and 6e-15. Norm drift 7.6e-14.
- (b) 2D soliton from imaginary-time relaxation (G = 2): after t = 10 real time max |d rho|/rho_max = 1.06e-5, sigma_x 1.794705 -> 1.794711. Control: an unrelaxed Gaussian under the same G changes sigma_x 3.0 -> 2.226, so the check discriminates.
- Norm drift in the collision runs: 1.0e-13.

The gas drag was not validated against an analytic result; only the end behaviour is observed.

## Key results (t = 10, before the periodic-box image effects of t = 12)

| | wave halo x | gas x (same half) | offset | wave v | gas v |
|---|---|---|---|---|---|
| collisionless gas, x>0 | 18.262 | 18.276 | -0.014 | 2.988 | 2.987 |
| sticky gas, x>0 | 18.111 | 2.765 | 15.346 | 2.938 | 0.399 |
| sticky gas, x<0 | -18.104 | -0.590 | -17.514 | -2.936 | -0.108 |

Initial speed 3.000. Wave velocity loss with sticky gas: 2.1% (3.000 -> 2.938), gas 87-96%. Gas mass within |x| < 4 at t = 10: 0.989; wave mass there: 0.000. At t = 6 (just after crossing) the wave halos are at +-6.3 while the gas is at 0.2-0.4.

## Interpretation

Shown: in this toy, gravity-only coupling plus a sticky gas gives the qualitative Bullet pattern, wave halos through, gas left at the centre, offset growing with time. The control (collisionless gas) gives no offset, so the offset comes from the gas drag, as expected. The 2% wave velocity loss is gravitational pull-back from the stalled gas, not a contact interaction.

Not shown: any quantitative match to Clowe 2006. The kappa, G, mass ratio and speed are not mapped to physical units, so the offset in kpc and the 4700 km/s speed are not reproduced. The sigma/m limits (Randall 2008, arXiv:0704.0261 abstract read this session: sigma/m < 1.25 cm^2/g at 68% confidence, and < 0.7 cm^2/g as the most stringent constraint from the subcluster mass-to-light consistency) are not testable here: the wave component has no contact cross-section, and the velocity loss is purely gravitational. The test passes trivially for any collisionless dark component, so it does not discriminate the wave model from CDM; it only shows the wave nature does not spoil pass-through at this speed. Results at t = 12 are affected by the periodic box (halos at +-24 with the box edge at 32) and are not interpreted. One seed, one kappa, one speed. Equal-mass head-on only.

## Independent reproduction

Validator, 2026-11-15. `validate_bullet_offset.py` is a separate implementation of the same model (parameters from this record): wave integrated with kick-drift(half)-drift(half)-kick where the potential is recomputed after the drift (the calculator reuses the start-of-step potential), gas CIC via `bincount`, five runs at different grids, time steps and gas seeds (N = 256/128/192/256, dt = 0.02/0.02/0.04/0.01), plus a kappa = 0 control. Run: `run-2026-11-15-validate.txt`. At t = 10, x > 0 half-plane:
- Wave halo position 18.12-18.13 (calculator 18.111) and velocity 2.941-2.942 (2.938): agree within 0.1%, identical across all four grids/steps. Wave norm drift ≤ 3.4e-13.
- Gas stalls: 98.7-99.1% of gas within |x| < 4 (calculator 0.989); wave mass there 0.000. Control (kappa = 0) offset -0.047 (calculator -0.014), no offset; wave and gas both at 18.3, v 2.99.
- Offset (wave minus gas centroid, x>0 half): 17.2, 17.8, 17.7, 17.7 (calculator 15.3). Wave side converged; the gas centroid of that half is 0.36-0.90 here against 2.77 there, i.e. it depends on the few gas particles that cross the x = 0 split, and the calculator's own t = 12 value (9.3) shows the same sensitivity. The calculator's 15.3 is ~13-15% below my 17.2-17.8; I attribute this to seed/half-plane-centroid sensitivity and the potential-timing difference, not to a mismatch in the pass-through result. Tolerance used: wave quantities 1%; the offset is reproduced only as "~15-18 units, against 0 in the control", not to better than ~15%.
- Not tested: the drag model (identical in both scripts, so it is not independently validated); one speed, one kappa; periodic-box effects at t = 12. A first draft of my script had a double-applied kinetic phase (wave moved at the wrong speed, caught by the control's wave position 16.09 vs the expected 18.0); fixed before the committed run.

## Canon disposition

None. No content/ change, no version change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/bullet-cluster-offset/bullet_offset.py
```
(about a minute or two)

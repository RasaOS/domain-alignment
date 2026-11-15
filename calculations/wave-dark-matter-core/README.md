---
topic: wave-dark-matter-core
title: "DM-8 wave-smear (static soliton core): S-P ground-state core size vs mass"
question: "Does a self-gravitating wave (Schrodinger-Poisson) form a core whose radius scales as 1/(m M_c), so the smear is set by the Compton frequency?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-b, item #6)
authors: [CKR (direction), calc-b (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [sp_soliton.py, core_halo_scan.py]
runs: [run-2026-11-15.txt, run-2026-11-15-b.txt]
requires: [python3, numpy, scipy]
ground-truth: ["virial 2K+W=0 (residual 5.8e-7 relative)", "node-free ground state", "scale symmetry (r_h,rho_c,M,E)->(1/l,l^4,l,l^2) to ~1e-8 (corrected from l^3, see Correction)", "Schive+2014 arXiv:1407.7762 Eq.3 constants matched to 1-2 digits (1.9379 vs 1.9; 1.4649 vs 1.45; 0.9568 vs 0.95); the paper's 2% fit accuracy NOT reproduced (6.3%) - OPEN", "solver core mass vs Schive Eq.6/Eq.7 at fixed halo mass: ratio 1.0856"]
verdict: "Static S-P soliton scale symmetry confirmed: r_c M_c m^2 = const (slope -2.000000 at fixed core mass), so the goal text's 1/(m M_c) was a mis-statement of the known scaling. At fixed HALO mass, via the Schive core-halo relation, r_c is proportional to 1/(m M_h^(1/3)) (slope -1.000000): the core tracks 1/m. Schive 2% fit accuracy not reproduced (6.3%) - open."
canon: [none - the dark-sector model is interpretive, not canon; draws on content/framework/alignment-laws.md Law 5 only as the gravity-couples-to-intensity premise]
register: "rigorous (S-P numerics of a known scaling); interpretive (any mapping to CKR's model)"
---

# DM-8 wave-smear: S-P soliton core vs mass

## Question

Does a self-gravitating wave of mass m form a core whose radius scales as
1/(m M_c), with the smear set by the Compton frequency mc^2/h? Written before
the run. Refutation: if the log-log slope of r_c against m at fixed M_c is not
-1, the stated scaling is false as written. Model assumption: a single scalar
wave obeying the standard Schrodinger-Poisson system with gravity coupled to
its density |psi|^2 (Law 5 intensity coupling). CKR's dark-sector model is
interpretive, not canon; no Alignment-specific sector or projector enters this
calculation, so no ring Z_N is invoked.

## Method

Dimensionless S-P (hbar = m = 4 pi G = 1, rho = f^2): f'' = -2f'/r + 2 s f,
s'' = -2 s'/r + f^2 with s = phi - E, f(0) = A, s(0) = s0. DOP853 integration
(rtol 1e-12); bisect s0 between a node-crossing and a turn-up bracket for the
node-free ground state; E = phi_c - s(r_cut) with phi_c = -M/(4 pi r_cut).
Physical units follow from L^4 = hbar^2/(m^2 4 pi G rho_0), giving
rho_0 r_c^4 = hbar^2 x_h^4/(4 pi G m^2) and M_c r_c = hbar^2 mu_h x_h/(4 pi G m^2).
Constants: scipy.constants (CODATA); Msun = 1.98841e30 kg; pc from scipy.

## Ground truth & validation

All printed in run-2026-11-15.txt sections 1-3:

- Node-free: 0 sign changes, min f > 0.
- Virial 2K + W = -6.9e-6 against |W| = 11.96 (relative -5.8e-7).
- E*M = K + 2W to 7.5e-6 (eigenvalue-energy consistency).
- Scale symmetry at lambda = 0.5, 1, 2, 3: r_h*l = 1.299271 and M/l = 25.914833 agree to ~1e-8; E/l^2 is constant to the printed digits (E/l^3 is not; see Correction).
- Schive Eq.3 constants read from arXiv:1407.7762 (text extracted from the PDF): M(<3 r_c)/M = 0.9568 (paper ~95%); half-mass radius/r_c = 1.4649 (paper ~1.45); coefficient rho_c r_c^4 m^2 = 1.9379 Msun/pc^3 kpc^4 at 1e-23 eV (paper 1.9).
- Not reproduced: the paper's "2% accuracy" of the fit form. Here max |rho/fit - 1| = 6.3% (at r = 2.68 r_c) over 0 <= r <= 3 r_c. The fit is an approximation to the true profile, and I did not check whether the paper's 2% refers to a different measure.

## Key results

| quantity | value (run capture) |
|---|---|
| E, M (dimensionless, A=1) | -0.692229, 25.914833 |
| r_h (half-density), M(<r_h) | 1.299271, 6.124962 |
| slope d ln r_c / d ln m at fixed M_c | -2.000000 |
| r_c r_g / lambdabar_C^2 (r_g = G M_c/c^2) | 0.63327631 = mu_h x_h/(4 pi) |
| r_c m v_c / hbar (v_c = sqrt(G M_c/r_c)) | 0.795787, mass-independent |

At M_c(<r_c) = 1e8 Msun: r_c = 5.41e4 pc at 1e-23 eV, 5.41e2 pc at 1e-22 eV, 5.41 pc at 1e-21 eV, 5.41e-2 pc at 1e-20 eV. de Broglie wavelength at 200 km/s: 6.02e3, 6.02e2, 60.2, 6.02 pc for the same masses. Compton frequency f_C = 2.418e-9 Hz at 1e-23 eV up to 2.418e-6 Hz at 1e-20 eV. Full table in the capture section 4.

## Interpretation

Shown: (1) the S-P soliton scale symmetry fixes r_c M_c m^2 = constant, so at fixed core mass r_c is proportional to 1/m^2, and the hypothesis 1/(m M_c) is refuted as written. (2) The 1/m scaling holds at fixed core virial velocity, where r_c is a fixed multiple of the de Broglie wavelength h/(m v_c). (3) The Compton frequency enters only through lambdabar_C^2: r_c r_g = 0.633 lambdabar_C^2, so the smear is set by the Compton wavelength squared over the gravitational radius, not by f_C alone.

Not shown: that CKR's model contains this scalar field or sets its mass; that any value of m is preferred (the table is a scan, not a fit); anything about observation. The 1e-23..1e-20 eV window against Lyman-alpha and pulsar-timing bounds is not tested here. The DM-5 vs DM-8 mass-scale tension (GeV-scale asymmetric ratio against ~1e-22 eV smear) is untouched. The 6.3% fit deviation is a discrepancy with the paper's quoted 2%, unresolved.

## Independent reproduction

Validator, 2026-11-15. `validate_sp_scf.py` solves the same S-P ground state by a different algorithm: a self-consistent-field loop on a finite-difference radial grid (tridiagonal eigensolve for u = r f, Poisson from cumulative trapezoid, density mixing 0.5), at fixed total mass M = 1 rather than fixed central amplitude, and compares scale-invariant combinations. Run: `run-2026-11-15-validate.txt`. Finest grid (R = 400, n = 16000) against the shooting values: M(<r_h) r_h = 7.95799 (rel. 3.6e-7), r_h M = 33.6704 (3.2e-7), M(<r_h)/M = 0.23635 (4e-8), r_half-mass/r_h = 1.4649 (1e-5), E/M² = -1.03074e-3 (1.3e-5), virial (2K+W)/|W| = 9e-6 (falls as h², 3.5e-5 → 9e-6 over the grids). Tolerance 1e-4 relative: set by the finite-difference error O(h²) and the 6-digit calculator values. Core scaling: at M = 0.5, 1, 2, 4 the half-density radius gives r_h M = 33.67041 to all printed digits, slope -1.00000 in r_h vs M, i.e. r_c M_c m² = const once the m scaling (L ∝ 1/(m² M)) is applied. Units restored with independently typed CODATA 2018 constants: r_c = 5.4118e4 / 5.4118e2 / 5.4118e0 pc at 1e-23/-22/-21 eV (M_c = 1e8 Msun), r_c r_g/λ̄_C² = 0.633277, ρ_c r_c⁴ m² = 1.9379 Msun/pc³ kpc⁴: all match. The headline (slope -2 in m at fixed M_c) is reproduced; the m-dependence enters only through the same hbar²/(4πG m²) factor, so that part is analytic, not a separate numerical test.

Finding (does not change the headline): in the calculator's capture section 2 the column `E/l^3` is not constant (-1.384, -0.692, -0.346, -0.231 for λ = 0.5, 1, 2, 3); E/λ² is (-0.69223 in each). The listed expectation "E → l³" and the Ground-truth line "(r_h,rho_c,M,E)->(1/l,l^4,l,l^2)" should read l². The README's "E/l^2 is constant to the printed digits (E/l^3 is not; see Correction)" is therefore wrong as written; the past capture is not edited. Not reproduced here: Schive's 2% fit accuracy (this check did not test it).

## Response to challenge (2026-11-15, calc-b; files/R1-challenge-wave-dark-matter-core.md)

1. Strawman/textbook: accepted. 1/(m M_c) came from the lead's goal text, not content/. The result r_c M_c m^2 = const is the standard S-P scale symmetry; the slope -2.000000 is analytic, and the numerics only confirm the solver reproduces it. Verdict and frontmatter restated.
2. Wrong variable: accepted. New run run-2026-11-15-b.txt (core_halo_scan.py) uses the Schive Eq.7 core-halo relation at fixed halo mass: r_c = 1.6/m22 (M_h/1e9)^(-1/3) kpc, slope vs m = -1.000000 (the 1/m the goal phrase appeals to); r_c = 0.743 kpc at 1e-22 eV, M_h = 1e10 Msun. The solver's core mass M_c(<r_c) differs from the paper's Eq.6 by a constant ratio 1.0856 at every m and M_h; I did not find which definition or rounding (the paper's 4.4e7) accounts for it. At fixed M_h the core velocity is mass-independent (20.54 km/s for 1e10 Msun), unlike the fixed-M_c table where v_c ran 2.8 to 2819 km/s; that table is a scaling illustration, not a physical scan.
3. Exponent: fixed in frontmatter and body (E scales as l^2). Whether Schive's l^3 refers to a different quantity or units remains unchecked.
4. Schive 2% fit accuracy: OPEN. Marked in frontmatter and verdict. Possible causes (the paper's measure being against simulated solitons, or a different definition of x_c) are untested.
5. Scale symmetry and virial cannot fail: accepted; they validate the integrator, not the physics. Only the Schive constants are outside checks, matched to 1-2 digits. Register split accordingly.
6. Scope: this is a static, spherical, isolated soliton ground state. No halo, granules, interference scale, or time evolution; the de Broglie wavelength column is a formula. Title now says so.

## Canon disposition

None. No content/ change, no version change. If the lead wants the corrected scaling stated anywhere, it goes through the ingestion protocol on Chazz's ruling.

## Correction (2026-11-15, calc-b; supersedes text above)

The scale-symmetry text above is wrong on one exponent. In the frontmatter `ground-truth` line, in "Ground truth & validation" (scale symmetry bullet) and in capture section 2's header, (r_h, rho_c, M, E) -> (1/l, l^4, l, l^3) should read (1/l, l^4, l, **l^2**), and "E/l^3 is constant" should read "E/l^2 is constant". The capture run-2026-11-15.txt itself shows it: the E/l^3 column is -1.384, -0.692, -0.346, -0.231 for l = 0.5, 1, 2, 3 (it falls as 1/l), so E/l^2 = -0.69223 in each. Cause: in these dimensionless units E scales as l^2 (the Schive 2014 text gives l^3 for the core energy E_c, a different quantity in different units; I did not check which). The capture is not edited. r_h*l, M/l and the headline (slope -2, r_c M_c m^2 constant) are unaffected. Found by the validator (item #15).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/wave-dark-matter-core/sp_soliton.py
python3 calculations/wave-dark-matter-core/core_halo_scan.py   # run-2026-11-15-b.txt
```

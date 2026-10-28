# saved verbatim by lead from board notes

R1-survey-C (item 3) - the hook refuses Write for my read-only role, so the full report is here; please have a writer save it as files/R1-survey-C.md.

1 TL;DR. NOT answered in the repo. Zero hits for Olevskii, Kurasov, Sarnak, Lee-Yang, crystalline measure, Fourier quasicrystal, Poisson summation, Guinand, Radchenko, Viazovska, Vinzant in content/ and calculations/. The repo has cut-and-project / model-set diffraction: 7 validated topics on main, plus 2 relevant topics only on the UNPUSHED branch crew/scale-and-universality-bridge-d25f. This is adjacent to FQs, not the same: the captures themselves show model-set spectra are DENSE (peaks in (0,6) count 1/2/6 at I>0.1/0.01/0.001, divisor-window-diffraction/run-2026-07-30.txt:25-27), while an FQ needs a locally finite spectrum. No code exists for measure FTs, stable polynomials, exponential-polynomial zeros or a discrete-spectrum test.

2 IN REPO. Verdict: PARTLY. Adjacent machinery yes, FQ proper no. All runs are env python 3.13.7, numpy 2.4.4, deterministic, no network. Context stamp: every one of these topics predates v0.27.0, so their divide-the-cycle comparisons use the OLD D_N mask, not V_m = m.Z_N. Do not quote their D360 verdicts as current canon; the model-set maths stands.

A divisor-window-diffraction (index README.md:117). Fibonacci model set from Z2 through a strip, any slope; analytic peaks vs direct FT; slope sweep; square-free BMP set. VALIDATED: L/S = 1.618033989, Sturmian [2,3,4,5,6] (run:15-18); density 0.6079266 vs 6/pi2; A(1/2) = -0.2026398 vs -2/pi2; consecutive square-free 0.3226274 vs 0.3226341 (run:67-70). Code: fib_cut_project.py cut_project:24, gaps:43, analytic_module:48, direct_S:66 (finite-sample estimator), complexity:89; bmp_squarefree_diffraction.py squarefree_mask:30, bragg_amplitude:40.

B window-amplitude-law (:116). I(k) = |W-hat(k_perp)|^2; units 43.7x brighter than non-units (run:43-44); |k_perp| shrinks x0.618 per unit-orbit step (run:53-59). VALIDATED corr 1.00000 (run:33), but over the top 8 peaks only (window_amplitude_law.py:83,103). Code: cut_project with width_frac :32, module:48 (returns kpar, kperp, I, Z[phi] norm, h, h-prime).

C fourier-module-selection (:128). Brightest = smallest k_perp = Z[phi] units; GL(2,Z) self-similarity; exact DFT of periodic Fibonacci approximants N=13..144 and 60, 120, 240, 360; 6-D ball window. VALIDATED, asserts at :215. Code: fib_word:115, crux(N):123 (exact approximant structure factor), ball_FT:197, icosahedral A/Ap:195-196. Cites Hof 1995 / Schlottmann (README:14,47; not opened by me).

D six-d-embedding-icosahedral (:127). Z6 to E-par plus E-perp via the Galois conjugate; integer inflation in GL(6,Z), det -1, eigenvalues phi^3 = 4.2361 and sigma(phi^3) = -0.2361 (run:43). VALIDATED. Code: A/Ap:29-34, rot:99, inflation search:71-85, euler_phi/factor/numdiv:206-215.

E quasicrystal-recovery-and-contact (:129): Z[phi] does not nest but the model set does; phonon vs phason Bragg-phase response, code :88-126.
F mackay-nested-shells (:132): 6-D box projection and point count N(<R) :71-75; growth exponent about 3.
G group-theory topics (:125, 126, 130, 140, 144): A5 tables, l=6, phason invariants. Useful only as symmetry checks for a higher-dimensional FQ.
Marginal: dirac-selection (:187), spectral-dimension (:148).

UNPUSHED (git branch -r --contains returns nothing):
- sector-ramanujan-layers: V_m = sum of Ramanujan subspaces S_q over q | N/m, dim S_q = phi(q), N = 12, 30, 60, 360, 64. Von Sterneck gate 2.1e-12; reproduced independently. Code: sector_ramanujan_layers.py, validate_ramanujan_exact.py.
- dimension-scale-flow: crossover 1/(4pi) from Jacobi theta self-duality = Poisson summation (README:222-225, 268-269). This is the only checked Poisson-summation identity in the repo (delta_Z self-dual), so it is a ready gate for any FQ Fourier code. Code: crossover_constant.py, validate_flow_images.py.

CANON. alignment-laws.md:23-38: the only canon statement of the quasicrystal context, golden phi-orbit / Z[phi] units (:32). selection-rule.md: V_m at :96-135 (:112-113), contextual and [P,H]=0 at :313-430, NO phi/quasicrystal section. living-substrate.md:192-206: golden chamber protocol, interpretive. EQUATIONS.md:148: Fibonacci/Divisor law, interpretive. SOURCES.md:552-571: quasicrystal-golden-2026-07-06, a protocol with no FQ maths.

3 OUTSIDE. Left to Survey A and B. The repo relies on Hof 1995 / Schlottmann, Baake-Moody-Pleasants and Vaidyanathan 2014 (the last already flagged unverified). I opened none of them.

4 COUNTERPARTS. vocabulary.md maps :94 Alignment Formula to Fourier decomposition, :242, and :302-303 to quasicrystalline / aperiodic order. It is MISSING: Fourier quasicrystal, crystalline measure, Poisson summation, model set / cut-and-project, Meyer set, Delone set, diffraction measure, Z[phi] unit / star map, phason, Ramanujan subspace. Proposed entries (not added):
- golden phi-orbit / Z[phi] units -> units of Z[phi], the Bragg peaks with smallest star-map component
- window -> model-set window; intensity = |window FT|^2 at k_perp
- dense module -> Fourier module of a model set (pure-point, dense)
- sector V_m -> Ramanujan exact-period subspaces
- (new) Fourier quasicrystal / crystalline measure -> wording from Survey A

5 GROUND TRUTH ALREADY REPRODUCED (reusable as gates):
- L/S = phi and p(w) = w+1
- density 6/pi^2; A(1/2) = -2/pi^2; product over p of (1 - 2/p^2) = 0.3226341
- I(k) = dens^2 |W-hat(k_perp)|^2
- inflation eigenvalues phi^3 and its conjugate
- theta(y) = sqrt(pi/y) theta(pi^2/y)
- von Sterneck c_q(n) = mu(q/g) phi(q)/phi(q/g)
The full file draft carries the symbol-by-symbol read-aloud form of each. MISSING: any gate for a discrete but non-periodic spectrum; it must come from Surveys A and B (Kurasov-Sarnak examples and others).

6 FOR CHAZZ:
(1) Does FQ work stand under the existing quasicrystal context (model-set Z[phi], whose spectrum is dense), or as a new context?
(2) Push sector-ramanujan-layers and dimension-scale-flow to main before relying on them?
(3) Re-stamp the July QC topics against the V_m form, or leave them historical?
(4) Which vocabulary entries to add.
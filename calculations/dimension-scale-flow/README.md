---
topic: dimension-scale-flow
title: "Does the dimension read off a canon structure flow with scale, and does it track ω(N) or the prime exponents?"
question: "On the canon structures (ℤ_N cycle graphs, divisor-lattice Hasse graphs of N, products ℤ_a × ℤ_b) how does the spectral dimension d_s(σ) flow with diffusion scale σ — where are its plateaus and crossovers, and do the small- and large-scale values follow ω(N) (the number of distinct primes) or the prime exponents?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator-2, item #4, request R1)
authors: [CKR (direction), Claude (implementation)]
status: pre-registered (record filled after the run)
version-context: "v0.27.1 (run) → no canon change"
scripts: [dimension_scale_flow.py]
runs: []
requires: [python3, numpy]
ground-truth: [TBD after run]
verdict: "TBD after run"
canon: ["calculations/spectral-dimension/ (estimator reused, not copied)", "content/framework/selection-rule.md (sub-cycle sectors; ℤ_N context)", "content/PHILOSOPHY.md (scale is forever relative)"]
register: TBD after run
---

# Does the dimension read off a canon structure flow with scale?

## Question

`spectral-dimension/` showed that the divisor lattice of N is the grid
∏ P_{aᵢ+1} (a product of paths), so its *embedding* dimension is ω(N),
and it read d_s from one fixed middle window. That hides the flow. This
topic asks how the dimension changes with the scale you probe at, on the
canon structures, and whether the plateaus follow ω(N) or the exponents
aᵢ.

## Pre-registration (written before the script ran)

**The observable.** For a graph with Laplacian eigenvalues λ_k and V
vertices, the return probability is

    P(σ) = (1/V) Σ_k e^{−λ_k σ}

"P of sigma (the return probability at diffusion time sigma) equals one
over V (the number of vertices) times the sum over k of e to the minus
lambda-sub-k times sigma." The spectral dimension flow is

    d_s(σ) = −2 · d ln P(σ) / d ln σ = 2σ ⟨λ⟩_σ

"d sub s of sigma (the spectral dimension at scale sigma) equals minus
two times the derivative of the natural log of P with respect to the
natural log of sigma, which equals two times sigma times the average of
lambda weighted by e to the minus lambda sigma." The second form is
exact (differentiate the sum), so no finite differences are used. The
zero mode is kept, so on a finite graph d_s → 0 at both ends (at small
σ the walker has not left its vertex; at large σ it has filled the
graph). `spectral-dimension/` drops the zero mode; its estimator is
imported and re-run unchanged as the reuse check.

**Ground truth (gates; no novel number is read until all pass).**
- G1: the imported `spectral_dim` reproduces `spectral-dimension/`'s
  capture: ring 360 → 1.08, 4-torus 5×5×5×4 → 4.02.
- G2: ring N = 4000 against the closed form for the infinite chain,
  P(σ) = e^{−2σ} I₀(2σ) ("e to the minus two sigma times I-zero of two
  sigma, I-zero being the modified Bessel function of order zero"), for
  σ ≤ N²/400: relative error < 1e-6.
- G3: product theorem, P_{G×H}(σ) = P_G(σ) · P_H(σ) ("the return
  probability on the product graph equals the product of the two return
  probabilities"), so d_s adds: torus 20 × 18 by direct eigensolve vs the
  product of two rings, error < 1e-10.
- G4: large lattices reach their integer plateau: ring → 1, 2-torus → 2,
  3-torus → 3, each within 0.05 at its plateau.
- G5: hypercube Q_n (the divisor lattice of a product of n distinct
  primes) has the closed form P(σ) = ((1 + e^{−2σ})/2)ⁿ; numeric vs
  closed form for 30030 = 2·3·5·7·11·13 (n = 6), error < 1e-10.
- G6: Sierpinski gasket, level 7: mean d_s over its scaling window
  within 0.05 of 2 ln 3 / ln 5 ("two times the natural log of three over
  the natural log of five", the known gasket value).
- G7: the divisor-lattice Hasse graph built directly from divisors
  (edges d → d·p) has the same spectrum as the grid ∏ P_{aᵢ+1}, for
  N ∈ {64, 360, 2520, 30030}, so large exponents may use the analytic
  path spectra.

**Predictions (made from the product theorem, before running).**
- P1 (ℤ_N cycles): the curve depends on N only through N²; peak d_s → 1
  for large N; no dependence on the factorization of N (360 and 361
  give the same curve after rescaling σ by N²). Refuted if 360 and 361
  differ beyond that rescaling.
- P2 (divisor lattices): the peak d_s tracks the number of exponent
  axes that are *long* (aᵢ + 1 ≫ 1), not ω(N). With all extents small
  (360: 4, 3, 2; 30030: 2⁶) there is no integer plateau and the peak is
  below ω(N). At fixed ω = 2, peak d_s rises toward 2 only as both
  exponents grow (2·3 → 2¹⁰·3¹⁰ → 2⁴⁰·3⁴⁰), and 2⁴⁰·3 behaves like 1.
  Refuted if the peak is fixed by ω(N) regardless of exponents.
- P3 (ℤ_a × ℤ_b, a ≫ b): plateau 2 for 1 ≪ σ ≪ b², plateau 1 for
  b² ≪ σ ≪ a², then 0. The crossover scale σ_× (where d_s falls through
  1.5) scales as b²: fitted slope of ln σ_× vs ln b within 0.1 of 2.
  Refuted if the slope is outside [1.9, 2.1].

**What would count as a canon-relevant surprise:** any structure whose
d_s plateau depends on the arithmetic of N (ω, the exponents as numbers
rather than lengths, divisibility) beyond what the graph's shape gives.

## Gate amendment after run a (written before run b)

Run a (`run-2026-10-25-a.txt`, script at commit 4da715f) passed G1, G2,
G3, G5, G7 and failed two gates. It stopped before any novel number.

- **G4 failed because the pre-registration was wrong, not the solver.**
  On the infinite chain the flow is exactly
  d_s(σ) = 4σ (1 − I₁(2σ)/I₀(2σ)) ("d sub s of sigma equals four sigma
  times one minus the ratio of I-one of two sigma to I-zero of two
  sigma", I₁ being the modified Bessel function of order one). That
  curve rises above 1 near σ ≈ 1 and settles onto 1 from above. G2
  already matched P to the closed form to 4e-13, so the run-a peak of
  1.2178 belongs to the exact curve. Because d_s adds over product
  factors, the 2- and 3-torus peaks (2.4356, 3.6533) are 2× and 3× that
  bump. So the **peak is a lattice UV bump, not the plateau.**
  Amended metric (used for G4 and P1–P3): a **plateau** is a local
  minimum of |d d_s / d ln σ| ("the size of the derivative of d_s with
  respect to ln sigma") after the peak, with d_s > 0.2 and
  |d d_s / d ln σ| < 0.05. Its value is d_s at that point. Amended G4:
  the plateau value is within 0.01 of 1, 2, 3 for the ring 20000, the
  2-torus 2000² and the 3-torus 2000³. P2's "peak tracks…" becomes
  "plateau(s) track…". Peaks are still printed, labelled as the UV bump.
- **G6 failed on finite size.** The level-7 slope drifts with the window
  start (σ₀ = 2, 5, 10 → 1.329, 1.289, 1.245), the signature of the
  kept zero mode 1/V flattening P inside the window. Amended G6, fixed
  before seeing any new number: subtract the zero mode
  (P̃ = P − 1/V, "P-tilde equals P minus one over V", the
  `spectral-dimension/` convention), keep the 4-period slope from
  σ₀ = 5, and run level 7 and level 8. The gate is on level 8, within
  0.05 of 2 ln 3 / ln 5. If it still fails, the gasket control is
  reported as unusable at this size and nothing rests on it.

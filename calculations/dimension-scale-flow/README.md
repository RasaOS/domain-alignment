---
topic: dimension-scale-flow
title: "Does the dimension read off a canon structure flow with scale, and does it track ω(N) or the prime exponents?"
question: "On the canon structures (ℤ_N cycle graphs, divisor-lattice Hasse graphs of N, products ℤ_a × ℤ_b) how does the spectral dimension d_s(σ) flow with diffusion scale σ — where are its plateaus and crossovers, and do the small- and large-scale values follow ω(N) (the number of distinct primes) or the prime exponents?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator-2, item #4, request R1)
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.27.1 (run) → no canon change"
scripts: [dimension_scale_flow.py, validate_flow_images.py, crossover_constant.py]
runs: [run-2026-10-25-a.txt, run-2026-10-25-b.txt, run-2026-10-25-c.txt, run-2026-10-25-validate.txt, run-2026-10-25-d.txt]
requires: [python3, numpy, scipy (run d only)]
ground-truth: ["G1 reused spectral-dimension estimator: ring360 1.0772, 4-torus 4.0155 (capture 1.08, 4.02)", "G2 ring4000 vs closed form e^(-2σ)I0(2σ): max rel err 4.27e-13", "G3 product theorem P_GxH = P_G P_H on torus 20x18: 1.2e-14", "G4 (amended) plateaus ring/2-torus/3-torus = 1.0000/2.0000/3.0000", "G5 Hasse(30030) = Q6 closed form: 1.8e-15", "G6 (amended) Sierpinski level 8: 1.4049 vs 2ln3/ln5 = 1.3652 (pass, marginal; level 7 1.4932)", "G7 divisor Hasse graph spectrum = grid ∏P_(a_i+1) for N=64,360,2520,30030: <=1.2e-14", "run d: exact ring crossings reproduce run c 0.0814/0.0797/0.0796 (N=12/60/360); Jacobi theta duality d_s(y)+d_s(π²/y)=1 to 3.3e-16"]
verdict: "No arithmetic dependence found: the flow follows the graph's shape, which is generic to product graphs (product theorem), not the arithmetic of N. ℤ_N cycles: one plateau d_s = 1 for every N, with no dependence on the factorization (360 is no outlier against 359 and 361); the d_s = 1/2 crossing sits at σ/N² → 1/(4π) exactly in the large-N limit, a criterion constant fixed by the 1/2 threshold via theta self-duality (run d), not a physical constant. No actual canon modulus (360, 2520, 30030) shows any divisor-lattice plateau, only a UV bump below ω, and d_s ≈ 0 by σ = 10; plateaus appear only at 2^200-scale exponents, where they count the long exponent axes as the product theorem predicts (P2, confirmed under the metric amended after run a). ℤ_a × ℤ_b: plateau 2 then plateau 1, crossover σ_x ∝ b² (fitted slope 1.9960)."
canon: ["calculations/spectral-dimension/ (estimator reused, not copied)", "content/framework/selection-rule.md (sub-cycle sectors; ℤ_N context)", "content/PHILOSOPHY.md (scale is forever relative)"]
register: rigorous (all seven gates pass in runs b/c; G4 and G6 amended after run a, with reasons recorded before run b; run d gate passes) · results are standard graph/heat-kernel mathematics, no canon content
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

## Method

The script `dimension_scale_flow.py` loads the builders and the window
estimator from `spectral-dimension/spectral_dimension.py`, taking only
their def/import statements via `ast` (reuse, not a copy). It computes
d_s(σ) = 2σ⟨λ⟩_σ exactly from Laplacian spectra on a grid of 3000 σ
values from 10⁻³ to 10¹⁰. Large graphs use analytic spectra. A ring has
λ_k = 2 − 2cos(2πk/n) ("lambda sub k equals two minus two cosine of two
pi k over n"). A path has λ_k = 2 − 2cos(πk/n). Products use
d_s(G × H) = d_s(G) + d_s(H), validated by G3. Divisor lattices use the
grid ∏ P_{aᵢ+1} ("the product over i of the path with aᵢ + 1 vertices"),
validated against a Hasse graph built directly from the divisors (G7).
The crossover σ_× is where d_s falls through 1.5, log-interpolated. A
plateau uses the amended metric above.

## Ground truth & validation

Run b and run c: all seven gates pass (numbers in the frontmatter and
the capture). Run a failed G4 and G6. G4 was a pre-registration error,
since the infinite lattice's exact curve overshoots to 1.2178 per
dimension near σ ≈ 1. G6 failed on finite size. Both amendments were
committed (67e507c) before run b. G6 passes on level 8 by 0.040 out of
the 0.05 allowed, approaching the target from above (level 7: 1.4932,
level 8: 1.4049). That is a marginal pass, and no result rests on the
gasket. Run c fixes one printed line from run b: the hand-derived Q_n
peak formula used 2x where it should be 4x. The fixed closed form gives
6 × 0.5569 = 3.3416, which equals the measured 30030 bump. Nothing else
changed (diff b → c is those two lines). Quote run c.

Run d (`crossover_constant.py`, item #9) is gated on run c: the exact
discrete-ring crossing σ(d_s = 0.5)/N² computed by root-finding (not
read off the grid) reproduces run c's 0.0814, 0.0797, 0.0796 at
N = 12, 60, 360 to all four printed digits. One uncaptured trial run
preceded it; it found the continuum root equal to π (pi) to 10 digits,
and the duality check below was added to the script before the capture
to test why. No threshold or gate was changed.

## Key results (run-2026-10-25-c.txt)

**P1: ℤ_N cycles.** For N = 12, 60, 359, 360, 361, 2520, 30030:

| N | σ(d_s = 0.5)/N² | plateau |
|---|---|---|
| 12 | 0.0814 | none (too small) |
| 60 | 0.0797 | 1.0022 |
| 359 / 360 / 361 | 0.0796 | 1.0001 |
| 2520 | 0.0796 | 1.0000 |
| 30030 | 0.0796 | 1.0000 |

The UV bump is 1.2178 for every N. Arithmetic test:
max|d₃₆₀ − (d₃₅₉ + d₃₆₁)/2| = 2.56e-5 against max|d₃₅₉ − d₃₆₁| = 1.05e-2
("the largest gap between the 360 curve and the average of the 359 and
361 curves, against the largest gap between the 359 and 361 curves").
360 is not an outlier. **P1 holds.**

**P2: divisor lattices.**

| N | ω | extents aᵢ+1 | UV bump | plateau |
|---|---|---|---|---|
| 64 | 1 | 7 | 0.9746 | none |
| 360 | 3 | 4,3,2 | 2.1374 | none |
| 2520 | 4 | 4,3,2,2 | 2.6904 | none |
| 30030 | 6 | 2⁶ | 3.3416 | none |
| 2·3 | 2 | 2,2 | 1.1139 | none |
| 2³·3² | 2 | 4,3 | 1.5892 | none |
| 2²⁰⁰·3²⁰⁰ | 2 | 201,201 | 2.4152 | 1.9432 |
| 2²⁰⁰·3 | 2 | 201,2 | 1.7494 | 0.9716 |
| 2²⁰⁰·3²⁰⁰·5² | 3 | 201,201,3 | 3.1633 | 1.9427 |
| 2²⁰⁰·3²⁰⁰·5²⁰⁰ | 3 | 201,201,201 | 3.6228 | none (d_s 2.958 at σ = 10, still falling) |

360 has d_s = 0.034 at σ = 10, and 30030 has 0.000. **P2 holds, under the metric amended after run a** (the plateau
rule replaced the pre-registered peak after run a had failed G4; the
amendment was committed before run b, but the confirmation rests on a
metric chosen after that failure was seen). At
fixed ω = 3, 2²⁰⁰·3²⁰⁰·5² gives the same ≈ 1.94 plateau as the ω = 2
case 2²⁰⁰·3²⁰⁰, and 2²⁰⁰·3 (ω = 2) gives ≈ 0.97.

**P3: ℤ₂₀₀₀₀ × ℤ_b, b = 20…320.** There are two plateaus, 2.03 → 2.0002
(sharpening as b grows) and then 1.0000. σ_×/b² goes 0.0806 → 0.0796.
The fitted slope d ln σ_× / d ln b ("the derivative of the log of sigma-cross with respect to the log of b") is **1.9960** (window [1.9, 2.1]). So σ_× ∝ b² ("sigma-cross is proportional to b squared").
The 1 → 0 fall sits at σ/a² = 0.0796. **P3 holds.** Named instance
ℤ₃₆₀ × ℤ₁₂: σ_× = 11.86, then a 1D plateau 1.0001, then 0 at
σ = 1.031e4.

**Run d: where 0.0796 comes from (run-2026-10-25-d.txt).** On a ring
of N sites at large N, write y = 4π²σ/N² ("y equals four pi squared
sigma over N squared"). Then

    d_s(y) = 2y Σ_k k² e^{−k²y} / Σ_k e^{−k²y}

"d sub s of y equals two y times the sum over k of k squared e to the
minus k squared y, over the sum over k of e to the minus k squared y"
(k over all integers). The theta function θ(y) = Σ_k e^{−k²y} ("theta
of y equals the sum over k of e to the minus k squared y") obeys the
Jacobi identity θ(y) = √(π/y) · θ(π²/y) ("theta of y equals the square
root of pi over y times theta of pi squared over y"), which is Poisson
summation. Taking −2y times the log-derivative of both sides gives

    d_s(y) + d_s(π²/y) = 1

"d sub s of y plus d sub s of pi squared over y equals one." Run d
checks it to 3.3e-16 over y from 0.05 to 200. At the self-dual point
y = π the two terms are equal, so d_s = 1/2 there. The root-finder
gives y* − π = 0 ("y-star minus pi") to double precision. Hence

    σ(d_s = 1/2) / N² → π / (4π²) = 1/(4π) = 0.07957747

"sigma at d sub s equals one half, over N squared, tends to pi over
four pi squared, which is one over four pi." The finite-N excess is
+1.9e-3 (N = 12), +7.3e-5 (N = 60), +2.0e-6 (N = 360). The two-mode
approximation (only k = ±1, as in `files/R1-adversary.md` obj 6) gives
x* = 3.1410672749, with x* − π = −5.3e-4. So the gap between x* and π
comes from dropping the k = ±2 modes. It is not an accident, and the
large-N constant equals 1/(4π) exactly, not just to four digits. The
2 → 1 crossover of ℤ₂₀₀₀₀ × ℤ_b at d_s = 1.5 reduces to the ring-b
crossing at 0.5 (b = 320: 0.079581 against 0.079580). It is the same
constant.

The constant is still a **criterion constant**. It is set by the
threshold the record chose. The threshold scan gives σ/N² = 0.135723,
0.105630, 0.079577, 0.059950, 0.046658 for θ = 0.10, 0.25, 0.50, 0.75,
0.90 (θ here is the threshold value, not the theta function). The
threshold ½ happens to be the duality-symmetric one: halfway between
the plateau 1 and the far value 0. That is why it lands on 1/(4π).

## Interpretation

**What the numbers show.** A spectral dimension read from these
structures depends on the scale you probe at. It is a property of the
graph's *shape* (how many directions are long, and how long), read
through the diffusion length √σ ("root sigma"). The only arithmetic
input that survives is the per-axis lengths. For ℤ_N that is N itself,
entering only as N². For a divisor lattice it is the exponents aᵢ + 1.
The number ω(N) is only a ceiling: it equals the count of axes, long or
short. Every crossover sits at σ ≈ 0.0796 × (axis length)², the same
constant for rings of all sizes and for the short side of a product.
That is diffusion: you see one dimension fewer once √σ exceeds the
short side. Run d shows that "the same constant" is
1/(4π), the theta-function self-dual point that the ½ threshold
selects. The constant is a property of the criterion and of Poisson
summation on a circle. It is not a property of the structure. On the actual canon moduli (360, 2520, 30030) the divisor
lattice never shows a plateau. The "long exponent axes" plateaus are
the product theorem applied to grids with 2²⁰⁰-scale exponents. They
were predicted before the run, and they describe moduli the theory
never uses. They are graph theory, not a fact about the canon. Since
v0.27.0 the divisors index sectors, and no canon process diffuses
between them. The usable output is the null: d_s does not see the
arithmetic of N, and 360 is no outlier. "Its dimension is ω(N)" holds only as
the embedding count of `spectral-dimension/`, not as a measured
spectral dimension at any scale.

**What they do not show.** They do not show any canon-specific scale
structure. The behaviour is generic to lattices and product graphs.
This is the textbook dimensional-reduction-by-compactification picture
(a Kaluza-Klein-like small axis). It is not evidence for or against the
scale-relativity tenet, which has no equation to test. They do not test
the sub-cycle sectors V_m or any selection rule, since no projector was
applied. The constant 1/(4π) does not reach physics: it may not be
quoted outside this topic as a scale constant of the substrate, since
any other threshold moves it (θ = 0.25 gives 0.1056). The plateau
*location* σ printed by the local-minimum rule is not robust. The
validator's image route, with ~1e-6 roundoff jitter, fires the rule
first at a different σ on long plateaus (ℤ₃₀₀₃₀: 1.53e5 against
7.72e6). Only plateau *values* are quotable. The crossover values are
root crossings, so this does not touch them. The gasket gate is
marginal, and nothing here uses it.

## Independent reproduction

Validator (crew item #6), `validate_flow_images.py`, capture
`run-2026-10-25-validate.txt`. Different route: no Laplacian eigenvalues in
the results. P(σ) is built from the infinite-chain heat kernel
K(z, σ) = e^{−2σ} I_z(2σ) ("K of z and sigma equals e to the minus two sigma
times I-sub-z of two sigma") by the method of images: ring
P = Σ_j K(jn) ("the sum over j of K at j times n"); path
P = Σ_j K(2nj) + (1 − e^{−4σ})/(2n) ("plus one minus e to the minus four
sigma, over two n", the reflected images summed in closed form); d_s from
the analytic derivative of K, products by additivity. Gates against dense
eigensolves of adjacency-built graphs (rings 12–2000, paths 2–201, Hasse
graphs of 360, 2520, 30030 built from their divisors) and the Q₆ closed
form all pass. Two things were found and fixed before the captured
execution, both recorded in the script header: (1) the image route's
derivative loses digits by cancellation, residue ≈ 1.1e-12·σ, so the gate
tolerance is 1e-4 (the record quotes d_s to 4 decimals) and the capture
prints the roundoff bound at each read point (worst 7.5e-5, ring 30030 at
σ(0.5)); (2) scipy's `ive` returns nan at very large argument (seen near 2σ ≈ 1e9 in a diagnostic, not captured), so the grid
stops at σ = 5e8. That is above every number read here.

Tolerance: agreement to every printed digit of the run-c capture.
**Match** for all compared values: P1 UV bump 1.2178, σ(0.5)/N² 0.0814 /
0.0797 / 0.0796, plateaus 1.0022 / 1.0001 / 1.0000, arithmetic test
2.56e-05 against 1.05e-2; P2 bumps 2.1374, 2.6904, 3.3416, 2.4152,
1.7494, 3.1633, 3.6228, plateaus 1.9432, 0.9716, 1.9427 and "none" for
360, 2520, 30030 and 2²⁰⁰·3²⁰⁰·5²⁰⁰, d_s at σ = 10 of 0.034 (360) and
0.000 (30030); P3 σ_× = 32.23 … 8149.1, slope 1.9960, ℤ₃₆₀ × ℤ₁₂
11.86 / 1.031e4 / 1.0001. One difference, in the metric and not in the
physics: on the long d_s = 1 plateaus (rings 30030 and 20000), the
roundoff jitter of the image route (~1e-6) makes the local-minimum rule
fire many times. Every hit reads 1.0000, but the first hit's σ differs
from run c (e.g. 1.53e5 against 7.72e6 for ℤ₃₀₀₃₀). The plateau
*location* printed by that rule is therefore not robust at the 1e-6 level.
The plateau *value* is. Not reproduced: the P2 rows 64, 6, 72, 2¹⁰·3¹⁰,
2⁴⁰·3⁴⁰, 2⁴⁰·3, 2²⁰·3²⁰·5²⁰, 2⁶·3⁶·5⁶·7⁶ and the gasket gate. The
calculator's own script was not re-run. The 0.0796 constant is matched,
not derived there (run d derives it, see Key results).

## Canon disposition

None. No `content/` change, no version bump. One point for the lead
(not applied): `spectral-dimension/` gives "divisor lattice 360 →
d_s 2.95" from its middle window with the zero mode dropped. This
topic's flow, with the zero mode kept, shows no plateau for 360. The
two agree on the embedding theorem and differ on what "spectral
dimension" means at that size. The record is not superseded, but any
canon text quoting d_s ≈ 3 for 360 as a measured dimension should cite
both.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/dimension-scale-flow/dimension_scale_flow.py
python3 calculations/dimension-scale-flow/crossover_constant.py   # run d, seconds
```
(about 3 minutes; the level-8 gasket eigensolve dominates)

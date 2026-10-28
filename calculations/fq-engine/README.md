---
topic: fq-engine
title: "Can we generate Kurasov-Sarnak 1-D and AKKV d = 2 Fourier quasicrystals, certified against their known answers, and measure their ball-counting error E(r)?"
question: "Does a numerical engine reproduce the known answers for KS 1-D Fourier quasicrystals (zero set, density, summation formula) and AKKV d = 2 Fourier quasicrystals (trigonometric equations, density 1+√2+√3, Edwin-Lin Fig 3 slope, the AKKV summation formula), so that its first E(r) curves can be trusted?"
date: 2026-10-26
logged: 2026-10-27
session: crew/fourier-quasicrystals-survey-ope-8b1e (crew fourier-quasicrystals-survey-ope-8b1e, item #10, R1 Phase 1)
authors: [CKR (direction), Claude calculator (implementation)]
status: complete
version-context: "v0.27.1 (pure mathematics; feeds no canon)"
scripts: [fq_engine.py, run_gates.py, run_curves.py, far_centre_completeness.py, validate_fq_engine.py]
runs: [run-2026-10-26.txt, run-2026-10-27-far-centres.txt, run-2026-10-27-validate.txt]
requires: [python3, numpy, scipy]
ground-truth:
  - "Poisson summation on Z, Z^2 (Gaussian)"
  - "KS lasso: zero set eq 43, density (xi1+2xi2)/2pi, coefficients eq 42, summation formula eq 44 (KS arXiv:2004.05678)"
  - "rational b = (2,4): periodic zero set, period 2pi/ln2"
  - "Z^2 exact ball counts; Z^2 RMS error slope 1/2; Poisson-process RMS error = sqrt(7pi/12) R; Sturmian bounded discrepancy"
  - "AKKV Ex 1.3 / Edwin-Lin Ex 2 trigonometric equations; density 1+sqrt2+sqrt3 (AKKV Thm 2.6(1)); Lemma 7.2 support; Thm 2.6(3) + Sec 7 eq 9 coefficients in the summation formula; Edwin-Lin Fig 3 fit s = 1.52889, C = 0.73382"
verdict: "YES for the engine: 26 of 27 pre-registered gates pass (KS eq 44 and the AKKV 2-D summation formula both hold to ~4e-16; Ex 1.3 density 4.14628 vs 4.14626; EL Fig 3 slope 1.507 vs 1.529); the one failure is the Poisson-process estimator control G9 (overlapping centres in one realisation), fixed post hoc as G9b. First E(r) curves for three AKKV sets: RMS local slope 0.50 on every block pair (bootstrap sd <= 0.003 at large R); the max-over-centres slope has no plateau (0.29 to 0.79). No theta claimed."
canon: ["none touched; inputs are crew files R1-derivation.md (theorist spec) and R1-extraction.md (KS / AKKV / Edwin-Lin / Wei statements)"]
register: "rigorous (numerical validation) for the gates; exploratory for the E(r) curves (no theta claim)"
---

# FQ engine: KS 1-D and AKKV d = 2 Fourier quasicrystals

## Question

Phase 1 of R1. Build the generator for two families of Fourier
quasicrystals (FQ) and check it against every known answer we have before
any novel number is read. Then draw the first ball-counting error curves
E(r) for three AKKV d = 2 sets. No exponent θ (theta) is claimed here.

This is pure mathematics. "Quasicrystal" here is the Fourier-quasicrystal
sense (a measure whose own Fourier transform is atomic), not the corpus's
model-set sense (`content/vocabulary.md`). No projector or allowed-mode set
is applied, so the projector-context rule has nothing to bind.

## Pre-registration (written and committed before any run, 51d32de)

Conventions. Engine Fourier transform: f̂(ξ) = ∫ f(x) e^{−2πi x·ξ} dx.
Read aloud: f-hat of xi (the Fourier transform of f at xi) equals the
integral of f of x times e to the minus two pi i, x dot xi, d x.
KS use ĥ(γ) = ∫ h(t) e^{iγt} dt. Read aloud: h-hat of gamma equals the
integral of h of t times e to the i gamma t, d t (no two pi).

### 1-D: the Kurasov-Sarnak lasso

P(z₁, z₂) = 1 − z₁/3 + z₂²/3 − z₁z₂², b = (2, 3), ξ = (ln 2, ln 3).
Read aloud: P of z-one, z-two equals one minus z-one over three, plus
z-two squared over three, minus z-one times z-two squared; b (the bases)
is two and three; xi (the log-frequencies) is log two and log three.

Zero set (KS eq 43): 3 sin(a x) + sin(c x) = 0 with a = ξ₁/2 + ξ₂,
c = ξ₁/2 − ξ₂. Read aloud: three sine of a x plus sine of c x equals zero;
a is xi-one over two plus xi-two, c is xi-one over two minus xi-two.

Phase form (engine, derived here): 3 sin u + sin v = |3 + e^{iw}| sin Θ(x),
with w = −2ξ₂x and Θ(x) = a x + arg(3 + e^{iw}). Read aloud: capital theta
of x (the phase) equals a x plus the argument of three plus e to the i w;
w is minus two xi-two x. Zeros are Θ(x) = kπ, k ∈ ℤ (k an integer).

| gate | known answer | pass if |
|---|---|---|
| G1 Poisson on ℤ and ℤ² | Σ_n e^{−πtn²} = t^{−1/2} Σ_n e^{−πn²/t} | relative error ≤ 1e−13 for t ∈ {0.5, 1, 2} |
| G2a lasso roots, two methods | phase solve Θ = kπ equals sign-change bracketing + Brent | root lists identical on [−2000, 2000], max difference ≤ 1e−9 |
| G2b residual | 3 sin(ax) + sin(cx) = 0 | max residual ≤ 1e−10 |
| G2c symmetry | the set is symmetric about 0, 0 is a root | max \|x₋ₖ + xₖ\| ≤ 1e−9 |
| G2d KS brackets | each I_k = [(π/2 + (k−1)π)/a, (π/2 + kπ)/a] holds ≥ 1 zero | all k in window |
| G2e simplicity | \|g′\| > 0 at every root | min \|g′\| logged, > 1e−3 |
| G2f real-rootedness | argument-principle zero count in [α, β] × [−4, 4] equals real count | 20 windows incl. \|x\| ≈ 1e6, all equal |
| G3 density | ρ = (ξ₁ + 2ξ₂)/(2π) | \|N([−X, X])/(2X) − ρ\| ≤ 1e−5 at X = 1e5 |
| G4 bounded error | \|E(x₀, r)\| < 1 + 2 arcsin(1/3)/π, flat in r | 1000 centres, r ≤ 1e4, exact sup |
| G5a KS coefficients | eq 42 c(n₁, 2n₂) equals the Taylor coefficients of log P | vs FFT of log\|P\| on the radius-1/2 torus, ≤ 1e−10, n₁, n₂ ≤ 6 |
| G5b KS summation (eq 44) | Σ_j ĥ(γ_j) = (ξ₁ + 2ξ₂)h(0) − Σ c(n₁,2n₂)(n₁ξ₁ + 2n₂ξ₂)[h(s) + h(−s)] | Gaussians σ ∈ {0.7, 1, 2} and a shifted Gaussian; relative error ≤ 1e−9 |
| G6 rational case | b = (2, 4): zero set periodic, 5 zeros per period 2π/ln 2 | max \|x_{k+5} − x_k − 2π/ln 2\| ≤ 1e−9 |

Eq 44 read aloud: the sum over zeros gamma-j of h-hat at gamma-j equals
(xi-one plus two xi-two) times h of zero, minus the sum over n-one, n-two
of c of n-one, two n-two, times s, times h of s plus h of minus s, where s
is n-one xi-one plus two n-two xi-two.

G4 bound read aloud: the absolute counting error is less than one plus two
arcsine of one third over pi. Derivation: N = (Θ(x₀+r) − Θ(x₀−r))/π + δ with
δ ∈ (−1, 1], and Θ − a x varies by at most 2 arcsin(1/3).

### Estimator gates (the E(r) machinery)

E(x₀, r) = N(x₀, r) − ρ ω_d r^d. Read aloud: E of x-nought and r (the
counting error) equals N (the number of points within r of x-nought) minus
rho (the density) times omega-d (the volume of the unit d-ball) times r to
the d. Per dyadic block [R/2, R]: M(R) = max over centres of the exact sup
over r of |E|, from sorted distances; V(R) = mean of E² over centres and r.
Local slopes: Δ log M / Δ log R and ½ Δ log V / Δ log R.

| gate | known answer | pass if |
|---|---|---|
| G7 ℤ² ball count | exact integer count; recalled N(10) = 317, N(100) = 31417, N(1000) = 3141549 | the script's exact count is the truth; recall is checked against it |
| G8 ℤ² RMS slope, random centres | (d − 1)/2 = 1/2 | local RMS slope over R = 64…512 within 0.5 ± 0.1 |
| G9 Poisson process, d = 2 | RMS slope d/2 = 1 | within 1.0 ± 0.1 |
| G10 Sturmian (Fibonacci-type) 1-D set | bounded discrepancy, θ = 0 | max \|E\| < 3 in every block |

### AKKV d = 2: Ex 1.3 and two more L

X ⊂ (P¹)³ from AKKV Ex 1.3, torus curve
z(t) = ((t−1+i)/(t−1−i), (t−i)/(t+i), (t+1+i)/(t+1−i)), t ∈ ℝ ∪ {∞}.
With z_j = e^{2πi y_j}: y_j(t) = arg(t + c_j)/π, c = (−1+i, −i, 1+i).
Read aloud: y-j of t equals the argument of t plus c-j, over pi.

Λ(X, L) = {x ∈ ℝ² : Lx ≡ y(t) mod ℤ³ for some t}. Read aloud: capital
Lambda of X and L is the set of x in the plane with L x equal to y of t
modulo the integer lattice in three dimensions. With rows l₁, l₂, l₃ of L,
A = (l₁; l₂) and l₃ = α l₁ + β l₂, the set is
x = A⁻¹((y₁, y₂) + m), m ∈ ℤ², with g_m(t) = α(y₁ + m₁) + β(y₂ + m₂) − y₃ ∈ ℤ.
Read aloud: x equals A-inverse times (y-one, y-two) plus m; g-sub-m of t
equals alpha (y-one plus m-one) plus beta (y-two plus m-two) minus y-three,
and it must be an integer. α = −M₂₃/M₁₂, β = M₁₃/M₁₂ (M_ij, the 2×2 minor on
rows i, j); with all minors positive g_m is strictly increasing, so each
integer in its range gives exactly one point.

Examples: (i) Ex 1.3, L rows (1,0), (0,1), (−√2, √3), minors 1, √2, √3;
(ii) Edwin-Lin Ex 1, L rows (−π/34, −√11π/56), (3√7/65, −3/10), (√5/9, √3/25)
(minors checked positive in the run); (iii) generic L rows (1,0), (0,1),
(−p, q) with p, q drawn uniform in (0.5, 2), seed 20261026.

| gate | known answer | pass if |
|---|---|---|
| A1 trig equations | EL f = 0, g = 0 at every Ex 1.3 point | max \|f\|, \|g\| ≤ 1e−10 on \|x\| ≤ 50 |
| A2 completeness | independent 2-D Newton from a dense seed grid finds the same set | identical sets in [−5, 5]², matched ≤ 1e−8 |
| A3 density (AKKV Ex 1.3) | 1 + √2 + √3 | relative error ≤ 1e−3 at R = 400 |
| A4 Edwin-Lin Fig 3 | fit of ∫₀^R \|Err\| dr = C R^s over ln R ∈ [4.6, 6.0], centre 0 | s = 1.52889 ± 0.03, C = 0.73382 ± 15% |
| A5 Lemma 7.2 support | m̂_j(k) = 0 when var(k) ≥ 2 | \|m̂_j(k)\| ≤ 1e−10 |
| A6 AKKV summation | Σ_λ f̂(λ) = Σ_k c_{L,k} f(Lᵗk), c_{L,k} = M₁₂m̂₃(k) + M₁₃m̂₂(k) + M₂₃m̂₁(k) | Gaussian f, s ∈ {1, 1.5}: relative error ≤ 1e−6 |
| Q4 density formula | c₀ = Σ_I L_I d_I = M₁₂ + M₁₃ + M₂₃ (multidegree (1,1,1)) | count density within 1e−3 relative, all three L |

A4 fit read aloud: the integral from zero to R of the absolute counting
error, d r, equals C times R to the s. A6 read aloud: the sum over lambda in
capital Lambda of f-hat at lambda equals the sum over integer vectors k of
c-sub-L-k times f at L-transpose k; c-sub-L-k is M-one-two times m-hat-three
of k plus M-one-three times m-hat-two of k plus M-two-three times m-hat-one
of k. m̂_j(k) = ∫ e^{−2πi k·y(t)} |y_j′(t)| dt (m-hat-j of k is the integral
of e to the minus two pi i, k dot y of t, times the absolute derivative of
y-j, d t). var(k) is the number of sign changes in k.

Q3 (theorist's H-T: P ≠ 0 on the closed torus): logged as min |P| on a
torus grid, with the phase-monotonicity Θ′ > 0 that the counting argument
actually uses.

### Refutation (what would fail the engine)

Any gate missing its tolerance is a hard failure, reported, and blocks the
E(r) curves for the family it belongs to. A4 failing alone (fit window
unknown in detail) is reported as "not reproduced", with the measured s, C.

### E(r) curves (exploratory, after all gates)

Three AKKV sets, M = 200 centres uniform in the disk of radius 300,
dyadic blocks R = 8 … 512, M(R), √V(R), and local slopes. Logged as curves;
no θ is read off.

## Method

`fq_engine.py` holds the generators and the estimator; `run_gates.py`
runs every gate above; `run_curves.py` draws the curves.

- **KS lasso.** Zeros come from solving Θ(x) = kπ by bisection inside the
  bracket [(kπ − δ)/a, (kπ + δ)/a], δ = arcsin(1/3) (delta, arcsine of one
  third). That bracket is valid because Θ − a x is the argument of 3 + e^{iw},
  whose modulus is at most δ. A second, independent method (sign changes of
  3 sin(ax) + sin(cx) on a fine grid, then Brent) must give the same list.
- **AKKV d = 2.** The engine runs one monotone 1-D solve of g_m(t) = k for
  each m ∈ ℤ² (m in the integer plane) and each integer k in the range of
  g_m. It uses the variable φ = arctan t (phi, the arctangent of t): either
  64 bisections, or 30 bisections plus 3 Newton steps. The fast path is
  checked against the default in the run: max displacement 3.6e−11. The
  t = ∞ point x = 0 is added once.
- **Completeness (A2).** An independent damped 2-D Newton solve of the
  Edwin-Lin equations starts from 1,256,641 seeds.
- **Summation gate (A6).** m̂_j(k) uses trapezoid quadrature in φ, where the
  integrand is smooth and periodic, with 8192 nodes. Only k with var(k) < 2
  are summed, in a box with |k_i| ≤ 40 (each component at most 40 in size).
  The box is checked against |k_i| ≤ 30: the difference is 0.
- **Estimator.** E(r) jumps only at the point distances, so the exact sup of
  |E(r)| over a block [R/2, R] is taken at those jumps (just before and just
  after each one) and at the block ends. The mean of E² is sampled on 2048
  values of r per block.
- **Curves.** 100 centres are uniform in the disk of radius 10⁵, and points
  are generated around each centre separately. The radius is 512 (2048 for
  EL-ex1, whose density is 0.17). Bootstrap uses 1000 resamples over centres.

## Ground truth & validation

Run: `run-2026-10-26.txt`. 26 of 27 pre-registered gates pass.

| gate | result |
|---|---|
| G1 Poisson ℤ, ℤ² | max rel err 4.4e−16 |
| Θ monotone (lasso) | Θ′ ∈ [0.895880, 2.543798] |
| G2a–e lasso roots | 1839 = 1839 roots on [−2000, 2000], max diff 9.1e−13; residual 2.7e−12; symmetric to 9.1e−13, root at 0; exactly 1 zero in each of 1837 KS brackets; min \|g′\| = 3.58 |
| G2f real-rootedness | 20 windows out to \|x\| = 10⁶: argument-principle count = real count (15) in every one |
| G3 density | N([−10⁵, 10⁵]) = 92003; N/2X = 0.4600150 vs ρ = 0.4600170 (diff −2.0e−6) |
| G4 bounded error | max \|E\| = 1.212268 < 1 + 2 arcsin(1/3)/π = 1.216347, flat from R = 16 to 16384 |
| G5a eq 42 vs FFT of log\|P\| | max diff 4.6e−13 |
| G5b KS eq 44 | rel err ≤ 1.8e−16 (σ = 0.7, 1, 2; shifted t₀ = 0.3) |
| G6 rational b = (2, 4) | x_{k+5} − x_k = 2π/ln 2 to 1.9e−13 |
| G7 ℤ² counts | 317, 31417, 3141549 (the recalled values agree) |
| G8 ℤ² RMS slope | 0.4994, 0.4991, 0.5011 (R = 64…512) |
| **G9 Poisson, as registered** | **FAIL**: slopes 1.301, 1.232, 1.022 |
| G9b Poisson, post hoc | slopes 1.036, 1.058, 1.050; max \|rms/pred − 1\| = 0.090 (tol 0.1, close to the edge) |
| G10 Sturmian | max \|E\| = 1.4301 < 3, flat |
| A1 EL equations | 32554 points with \|x\| ≤ 50; max \|f\| 5.4e−14, \|g\| 3.2e−13 |
| A2 completeness | engine 415 = Newton 415 in [−5, 5]²; matched within 7.0e−9 (the size of the 1e−8 rounding used to deduplicate the Newton roots) |
| A3 density Ex 1.3 | 4.14628070 vs 1 + √2 + √3 = 4.14626437 (rel 3.9e−6) |
| Q4 density = M₁₂ + M₁₃ + M₂₃ | EL-ex1 0.17326131 vs 0.17326191 (3.5e−6); generic 4.12479081 vs 4.12473418 (1.4e−5) |
| A4 Edwin-Lin Fig 3 | s = 1.50692 vs 1.52889; C = 0.69427 vs 0.73382 (inside tolerance) |
| A5 Lemma 7.2 | m̂_j(0) = 1 for each j; max \|m̂_j(k)\| = 4.0e−16 over the 432 k with var(k) ≥ 2 |
| A6 AKKV summation | rel err ≤ 4.3e−16, all three L, s ∈ {1, 1.5} |

Reading the A3/Q4 row: the density equals M-one-two plus M-one-three plus
M-two-three, the sum of the 2×2 minors of L (multidegree (1, 1, 1)).

G9 failure, diagnosed. The registered G9 put 200 centres within 300 of
each other in one Poisson realisation, but the balls reach r = 512. The
centres therefore share one large-scale fluctuation, and the average over
them is not an ensemble average. G9b uses an independent realisation per
centre and matches the known value. Known value:
⟨E²⟩ = π·mean(r²) = (7π/12)R², read aloud: the mean square counting error
equals pi times the mean of r squared over the block, which is seven pi over
twelve times R squared. G9b was added after G9 failed and is labelled post
hoc in the script and the capture. **Consequence for any estimator:**
overlapping centres taken from one realisation under-sample. That is why
the curve centres are spread over a disk of radius 10⁵ (≫ R).

## Key results (exploratory: E(r) curves, no θ claim)

Here M(R) is the maximum over the 100 centres of sup |E| on [R/2, R], and
"rms" is √V(R) (the square root of the mean of E²).

| set | density c₀ | R range | rms local slopes | max-over-centres local slopes | mean-sup local slopes |
|---|---|---|---|---|---|
| Ex 1.3 (minors 1, √3, √2) | 4.1462644 | 8–512 | 0.516, 0.484, 0.506, 0.497, 0.501, 0.501 (sd ≤ 0.013, ≤ 0.003 from R = 64) | 0.649, 0.615, 0.653, 0.383, 0.435, 0.721 (sd 0.03–0.07) | 0.635, 0.543, 0.598, 0.572, 0.526, 0.567 |
| generic (p = 1.6804, q = 1.4443) | 4.1247342 | 8–512 | 0.504, 0.497, 0.506, 0.498, 0.500, 0.501 | 0.460, 0.607, 0.475, 0.560, 0.621, 0.566 | 0.617, 0.598, 0.569, 0.563, 0.568, 0.556 |
| EL-ex1 | 0.1732619 | 32–2048 | 0.510, 0.492, 0.505, 0.499, 0.500, 0.500 | 0.446, 0.530, 0.786, 0.285, 0.715, 0.486 (sd 0.06–0.09) | 0.602, 0.601, 0.597, 0.553, 0.579, 0.572 |

At R = 512, Ex 1.3 has M = 136.6, mean sup = 93.3 and rms = 22.7, against
an expected count c₀πR² = 3.4e6. The full tables are in the capture.

## Interpretation

**What the numbers show.**

- The engine is validated. Both summation formulas, KS eq 44 in 1-D and
  AKKV Thm 2.6(3) with the Sec 7 coefficients in 2-D, hold to machine
  precision on the generated sets. That is the defining property of a
  Fourier quasicrystal, checked directly, and it also confirms the
  extraction's transcription of eq 42 and of the d = 2 coefficient formula.
- Lemma 7.2's support statement holds numerically.
- The density formula c₀ = Σ L_I d_I holds for three L, including a
  non-identity A. (Read aloud: c-nought, the density, equals the sum over
  index pairs I of L-sub-I, the minor, times d-sub-I, the multidegree.)
  This confirms the theorist's B.2 for this X.
- Q3: H-T as stated ("P ≠ 0 on the closed torus") cannot hold. min |P| = 0
  on the torus, because the FQ support is exactly where the line meets
  {P = 0}. The condition the bounded-error argument actually uses is that
  Θ is monotone (Θ′ > 0). It holds for the lasso, and the bound it gives
  (1.2163) is met: the observed maximum is 1.2123, flat to r = 16384.
- In all three d = 2 sets the RMS counting error grows with local slope
  0.50 ± 0.003 over two to three decades of R. This is consistent with
  θ_rms = (d − 1)/2 = 1/2 (theta-rms, the root-mean-square exponent, equals
  d minus one over two), the theorist's D.2.
- The worst case over 100 centres moves with a local slope between 0.29
  and 0.79, with no plateau. The mean over centres of the sup sits at
  0.53–0.64 and drifts slowly downward.

**What they do not show.**

- No θ_max. 100 centres is a small sample of the hull, the max statistic
  is dominated by single centres (bootstrap sd up to 0.09), and nothing
  here separates C1, C2 or C3.
- The mean-sup slope above 0.5 could be a log factor or a pre-asymptotic
  effect. It is not evidence for θ > 1/2.
- A4 reproduces Edwin-Lin Fig 3 only to the pre-registered tolerance: s is
  1.507 against their 1.529. Their exact R grid is not known.
- The RMS slope matching 1/2 is not a proof of D.2's convergence condition.
- The gates certify the generated sets inside the tested windows. They are
  not a proof of completeness everywhere: A2 covered [−5, 5]², and density
  and summation were checked globally only in an averaged sense.

## Canon disposition

None. Pure mathematics. No `content/` file is touched and there is no
version bump. One flag for the lead and theorist: the theorist's
H-T premise (R1-derivation A.2/A.3/G4) should be restated as monotonicity
of Θ (see Q3 above).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/fq-engine/run_gates.py    # ~4 min
python3 calculations/fq-engine/run_curves.py   # ~1 h (100 centres x 3 sets)
```

## Addendum 2026-10-27: far-centre completeness (pre-registered before the run)

Requested by the lead after R1-adversary objection 6: A2 checked completeness only in [−5, 5]², but the curve
centres sit out to |x| ~ 10⁵. A missed-root fraction f adds f·c₀πR² to E; staying below r^{1/2} at R = 2048 needs
f < 8·10⁻⁷ (adversary's arithmetic). Read aloud: f times c-nought times pi times R squared.

**Question.** At the actual far centres, does an independent solver find exactly the engine's points?

**Method (script `far_centre_completeness.py`).** Independent of the engine's t-parametrisation: Gauss-Newton on
the defining polynomials of AKKV Ex 1.3's X, p₁(z₁, z₂) = (1 − 2i) − z₁ − z₂ + (1 + 2i)z₁z₂ = 0 and
p₂(z₁, z₃) = 1 − (1 + i)z₁ − (1 − i)z₃ + z₁z₃ = 0, with z = e^{2πi Lx}. Read aloud: p-one equals one minus two i,
minus z-one, minus z-two, plus one plus two i times z-one z-two; p-two equals one minus one plus i times z-one, minus
one minus i times z-three, plus z-one z-three; z is e to the two pi i L x, entrywise. Four real residuals (real and
imaginary parts of p₁, p₂), two unknowns, from a dense seed grid. Works for any L.
Centres: the first 5 centres of `run_curves.py` (seed 5, disk 10⁵). Windows: 10 × 10 for ex1.3 and generic (seed
spacing 0.01); 40 × 40 for EL-ex1 (density 0.17; spacing 0.04). Engine points come from the curve fast path
(30 bisections + 3 Newton), the path the curves used.

**Gates.** (F0) p₁ = p₂ = 0 on the engine's parametrised curve to ≤ 1e−13 (the two descriptions of X agree).
(F1) in every window: engine count = Newton count, every point matched within 1e−8 both ways.

**What it can and cannot show, stated now.** Zero misses among N checked points bounds f < 3/N at 95% (rule of
three). With N ≈ 5 × (415 + 413 + 277) ≈ 5500, that is f < ~5·10⁻⁴. It **cannot** reach the 8·10⁻⁷ needed at
R = 2048 (that would take ~4·10⁶ checked points). The bound that does reach it is structural, not sampled: per m, g_m
is strictly increasing, so the engine finds every root by construction; the only open failure modes are the m-range
and the disk filter, which this check exercises at the far centres.

**Result (run-2026-10-27-far-centres.txt).**

| gate | result |
|---|---|
| F0 the two descriptions of X agree | max \|p₁\|, \|p₂\| on the parametrised curve = 1.4e−15 |
| F1 far-centre windows | PASS: all 15 windows identical (5 centres at \|x₀\| = 23223 to 89886 × 3 L). Engine = Newton counts: ex1.3 415, 413, 412, 416, 414; generic 413, 414, 412, 413, 412; EL-ex1 277, 279, 278, 278, 276. Max match distance 7.0e−9 both ways |
| sampled bound on missed roots | 5522 points, zero misses: f < 3/5522 = 5.4e−4 at 95% |

Two caveats:
- The 7e−9 match distance is the 1e−8 rounding used to deduplicate the Newton roots, not an engine error.
- The EL-ex1 Newton residuals reach 1.0e−11, which is the acceptance threshold. Counts still match, so no root was
  lost to it, but the margin is small.

**What this shows and does not.** The engine is complete in every far window checked, and the window and disk
bookkeeping holds at |x| ~ 10⁵. As stated before the run, the sampled bound (5e−4) does **not** reach the 8e−7 the
R = 2048 runs need. That rests on the structural argument: g_m is strictly increasing, so each m yields exactly the
integers in its range. The curves give a consistent indirect check, since the RMS slopes stay at 0.50 with no upward
drift to R = 512 / 2048; a missed fraction f would add f·c₀πR² and push the slope toward 2.

## Independent reproduction (validator, item #14, 2026-10-27)

Script `validate_fq_engine.py`, capture `run-2026-10-27-validate.txt` (python 3.11.10 / numpy 1.26.4 /
scipy 1.10.1, a different environment from the calculator's). 9 of 9 checks pass. Each check takes a route
different from the engine's. The engine is imported only to compare point and root lists.

| check | different route | result | tolerance and why |
|---|---|---|---|
| V1 AKKV Ex 1.3 points | X as Moebius maps z₂ = F₂(z₁), z₃ = F₃(z₁); scan in u₁ = l₁·x (not t); every integer crossing of G_n(u₁) found by sign change, with no monotonicity assumed; grid halved as a check | 415 points in [−5, 5]² (both grids) = engine 415 = record A2. Same points to 3.6e−15. Edwin-Lin residual 4.8e−14. In [−100, 100]²: N = 165849, density 4.146225 against 1 + √2 + √3 = 4.146264 (rel −9.5e−6) | count exact; match 1e−8 (record's A2); density 1e−3 (record's A3) |
| V2 KS lasso eq 44 | zeros by Brent inside each KS bracket I_k; c(n₁, 2n₂) from the series recurrence P ∂_{z₁} log P = ∂_{z₁}P in exact rationals; test functions sech(t), sech(t − 0.4) and a Gaussian with σ = 1.3 | recurrence = eq 42 exactly for n₁, n₂ ≤ 8. Zeros = engine to 4.5e−13. Eq 44 holds to rel 3.6e−16 | 1e−12 relative: double-precision sums of about 10³ terms. The zero gate is \|P\|/(1 + \|x\|) ≤ 1e−14 because rounding in e^{iξx} grows with \|x\|. My first draft gate (absolute 1e−12) failed on that rounding alone at \|x\| ≈ 1300 in a dry run, and was rescaled before this capture |
| V3 AKKV 2-D summation | points from V1's generator; m̂_j(k) by adaptive Gauss-Kronrod on t ∈ ℝ (`quad_vec`), not the φ-trapezoid; shifted Gaussian centred at x₁ = (0.3, −0.7) to test the sign convention; k box 35 vs 50 | Lemma 7.2: var ≥ 2 terms ≤ 1.9e−16, m̂_j(0) = 1. Summation holds for all three L to rel 1.1e−15. The unshifted s = 1.5 LHS values equal the record's A6 to all 12 printed digits (4.148530805927, 0.463368734653, 4.126993476078) | 1e−10: quadrature error estimate ≤ 2.6e−11 |
| V4 Poisson control (G9b) | own seed, 400 independent realisations; block mean of E² integrated exactly between jumps (not sampled on 2048 radii); bootstrap error bars | rms/(√(7π/12) R) = 0.946 to 1.021, at most 2.0 bootstrap sd from 1; local slopes for R ≥ 64: 1.036, 1.047, 0.974 | ≤ 0.1 (record's) and ≤ 3 sd |

V4's known value: ⟨E²⟩ = (7π/12)R². Read aloud: the mean square counting error over the block [R/2, R]
equals seven pi over twelve times R squared. Eq 44 and the AKKV formula are as stated in the
pre-registration above.

**What this does not show.** V1 checks completeness in [−5, 5]² and density in a box of side 200 near the
origin only. It does not cover the far centres, which the addendum above covers. The E(r) curves and the
Edwin-Lin Fig 3 fit (A4) were not reproduced. The engine's G9b at 200 realisations had max deviation 0.090,
close to its 0.1 tolerance. V4's 0.054 at 400 realisations is consistent with that being statistical scatter.


---
topic: fq-engine
title: "Can we generate Kurasov-Sarnak 1-D and AKKV d = 2 Fourier quasicrystals, certified against their known answers, and measure their ball-counting error E(r)?"
question: "Does a numerical engine reproduce the known answers for KS 1-D Fourier quasicrystals (zero set, density, summation formula) and AKKV d = 2 Fourier quasicrystals (trigonometric equations, density 1+√2+√3, Edwin-Lin Fig 3 slope, the AKKV summation formula), so that its first E(r) curves can be trusted?"
date: 2026-10-26
logged: 2026-10-26
session: crew/fourier-quasicrystals-survey-ope-8b1e (crew fourier-quasicrystals-survey-ope-8b1e, item #10, R1 Phase 1)
authors: [CKR (direction), Claude calculator (implementation)]
status: ongoing (pre-registered; no run yet)
version-context: "v0.27.1 (pure mathematics; feeds no canon)"
scripts: [fq_engine.py, run_gates.py, run_curves.py]
runs: []
requires: [python3, numpy, scipy]
ground-truth: [see Pre-registration below]
verdict: "pending"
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

## Pre-registration (written before any run)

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

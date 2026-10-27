---
topic: tau-law-quadrature
title: "Do the quadrature facts of R3 sec 3.5 (resultants, sign of c0, sign changes) reproduce the tau law for even N <= 400?"
question: "For the P9 E Zf A6 Dv reading of axiom A4, recast as a signed tau(N)-atom quadrature at Chebyshev nodes x_j = cos(2 pi/j), j | N, do the per-N facts (tau in {6,7,8}: no common root in (0,1) of the left-kernel polynomials; tau = 9: sign of c0 and roots of Q; tau >= 10: sign changes / rank) reproduce the computed tau law exactly for even N <= 400, and does any of them show a uniform pattern?"
date: 2026-10-27
logged: 2026-10-27
session: crew/fourier-quasicrystals-survey-ope-8b1e (calculator-2, item #20, request R3)
authors: [CKR (direction), calculator-2 (implementation), theorist-2 (recast and proof route, files/R3-derivation.md sec 3.5)]
status: complete
version-context: "v0.27.1 -> none (lab provenance only)"
scripts: [quadrature.py]
runs: [run-2026-10-27.txt]
requires: [python3, numpy, mpmath]
ground-truth: [Chebyshev identity T_d(cos t) = cos(d t) to 1e-120 (G1), Poisson-kernel cosine moments = kappa^d by mp quadrature to 1e-43 (G1), the hand-proved tau <= 5 positivity certificate integrates > 0 (G3), recast == run-6 family at N = 24, 36, 48 (G2), every decision identical at 60 and 120 digits]
verdict: "Yes. The sec 3.5 recast reproduces the tau law exactly on every even N in 18..400 (feasible <=> tau(N) >= 9; equal to the run-6 family). tau in {6,7,8} (79 N): no common root in (0,1); the smallest residual of the other kernel polynomials at a root of Q1 is 2.2e-4. tau = 9 (N = 36, 100, 196, 256): c0 < 0 at all four, with exactly one root of Q in (0,1), creeping toward 1. tau >= 10 (67 N): rank 10 at every N, so feasible for every kappa; the >= 9 sign-change sufficient condition holds at only 19 of 67. No uniform pattern certifies a proof for all N; rank 10 at tau >= 10 is the uniform empirical fact."
canon: [none; feeds files/R3-derivation.md sec 3.5; draws on calculations/axiom-a4-emergent-n (run 6 families)]
register: rigorous (numerical validation) for the per-N facts at N <= 400; any all-N statement is conjecture
---

# Do the quadrature facts of R3 §3.5 reproduce the τ law for even N ≤ 400?

## Pre-registration (written 2026-10-27, before any run)

**Question.** Theorist-2's recast (files/R3-derivation.md §3.5) applies to the P9 E Zf A6 Dv-sub reading, for
even N ≥ 18. Here k̃(d) = κ^d for d = 0..8 and k̃(N/2) = 0, with spectrum on the divisors of N. Under that
reading the constraints become:
- Σ_{j|N} b_j T_d(x_j) = κ^d for d = 0..8, with x_j = cos(2π/j). Reads: the sum over the divisors j of N of
  b sub j times the Chebyshev polynomial T sub d at x sub j equals kappa to the d.
- Σ_j b_j s_j = 0, with s_j = (−1)^{N/j}. Reads: the sum of b sub j times s sub j is zero, where s sub j is
  minus one to the power N over j.

Writing M for the 10 × τ(N) matrix, the system is solvable at κ iff every left-kernel polynomial
Q_y(κ) = Σ_{d=0}^{8} y_d κ^d vanishes (y^T M = 0).

**Per-N facts computed (every even N in 18..400).**
1. τ(N) ∈ {6, 7, 8}: the left kernel has dimension ≥ 2. Compute its polynomials and decide whether they have a
   common root in (0, 1): the roots of one, the residual of the others there, and the Sylvester resultant of the
   first two. Each is evaluated at 60 and 120 digits and must agree in sign/class.
2. τ(N) = 9: c = M₉⁻¹ s (p = Σ c_d T_d interpolates the signs). Report the sign of c₀ and the roots of
   Q(κ) = Σ c_d κ^d in (0, 1).
3. τ(N) ≥ 10: count the sign changes of s_j ordered by x_j, and the rank of M (10 means solvable for every κ).
4. In every feasible case, the nonvanishing conditions k̃(d) ≠ 0 (d ≠ 0, N/2) are tested at the feasible κ:
   forced-zero rows are tested in mp.

**Ground truth / gates.**
- G1: Chebyshev T_d(cos θ) = cos(dθ) to 1e-100, and the Poisson-kernel moments ∫cos(dθ) P_κ dθ = κ^d checked
  by mp quadrature.
- G2: the recast reproduces run 6 (`calculations/axiom-a4-emergent-n/families-2026-10-27e.json`,
  P9iso|E|Zf|A6|Dv_sub) at N = 24 (τ = 8, infeasible), 36 (τ = 9, feasible) and 48 (τ = 10, feasible). Then
  it is compared on every even N in 18..400.
- G3: τ ≤ 5 gives no common root, matching the hand proof. The positive certificate q = (1 − x²) Π (x − x_j)²
  is integrated against P_κ and must be > 0.

**Predictions.**
- The per-N verdicts reproduce the run-6 τ law exactly: feasible ⇔ τ(N) ≥ 9.
- τ ∈ {6, 7, 8}: no common root at every N.
- τ = 9: c₀ < 0 at every N. This is the theorist's sufficient condition and is untested; it may fail even where
  feasible.
- τ ≥ 10: the sign-change count is not predicted. Rank 10 is predicted at every N.

**Refutation.** Any per-N verdict that differs from run 6. Any decision whose class changes between 60 and 120
digits (that one is reported as undecided, not refuted).

**Not claimed in advance.** A uniform pattern is reported only if seen. A proof for all N is a theorist's
step, not a calculation.

## Method

For each even N in 18..400, `quadrature.py` builds M, the 10 × τ(N) matrix:
- rows d = 0..8: T_d(x_j) = cos(2πd/j);
- row 9: s_j = (−1)^{N/j}.

It then does the following, at 60 and at 120 digits:
- **Left kernel.** An mp SVD gives the left kernel. Its polynomials are Q_y(κ) = Σ_{d≤8} y_d κ^d.
  - Reads: Q sub y of kappa is the sum over d up to 8 of y sub d times kappa to the d.
- **Feasible κ.** With no left kernel, every κ is feasible. Otherwise the feasible κ are the roots in (0,1)
  of the largest Q at which every other Q vanishes, with a relative zero tolerance of 10^(−dps/2).
- **τ = 9.** Solve Σ_d c_d T_d(x_j) = s_j. Report c₀ and the roots in (0,1) of Q(κ) = Σ_d c_d κ^d.
  - Reads: the sum over d of c sub d times T sub d of x sub j equals s sub j.
- **Sign changes.** Count the sign changes of s_j with the nodes ordered by x_j (j = 2, 3, …, N, then j = 1).
- **Nonvanishing.** Every k̃(d) (d = 1..N−1, d ≠ N/2) whose row lies in the rowspace of M is forced; its
  value polynomial is tested at the feasible κ. Rows outside the rowspace are generically nonzero.

A decision counts only if both precisions agree. The resultant Res(Q₁, Q₂) of normalised polynomials is printed
as a diagnostic only. Its size has no fixed scale, so it is not used to decide.

## Ground truth & validation

| gate | result |
|---|---|
| G1 Chebyshev T_d(cos t) = cos(dt), d ≤ 8 | max err 1.45e-120 |
| G1 Poisson moments ∫cos(dt) P_κ(t) dt = κ^d, κ = 0.3, 0.8 | max err 1.79e-43 |
| G3 τ ≤ 5 certificate ∫ q P_κ > 0, q(x) = (1 − x²) Π_{j≥3} (x − x_j)², even N in 18..78 | min 0.033375 > 0 |
| G2 recast vs run-6 family (P9iso E Zf A6 Dv_sub) at N = 24, 36, 48 | False/False, True/True, True/True |
| 60 vs 120 digits | 0 decisions differ |

P_κ(t) = (1/2π)(1 − κ²)/(1 − 2κ cos t + κ²). Reads: P sub kappa of t is one over two pi, times one minus kappa
squared, over one minus two kappa cosine t plus kappa squared. This is the Poisson kernel; its cosine moments are
κ^d.

## Key results (`run-2026-10-27.txt`)

**The recast reproduces the τ law exactly.** Feasible (with nonvanishing tested) ⇔ τ(N) ≥ 9 on every even N
in 18..400, with 0 exceptions either way. It equals the run-6 family
(`calculations/axiom-a4-emergent-n/families-2026-10-27e.json`) on the same range.

| τ(N) | N count | fact | verdict |
|---|---|---|---|
| ≤ 5 | 42 | (hand proof; certificate positive in G3) | infeasible at all |
| 6 | 29 | rank 6; no common root of the kernel polynomials in (0,1) | infeasible at all |
| 7 | 1 | rank 7; no common root | infeasible |
| 8 | 49 | rank 8; no common root | infeasible at all |
| 9 | 4 (36, 100, 196, 256) | c₀ = −9.43e3, −3.06e8, −1.68e11, −1.96e12, all < 0; exactly one root of Q in (0,1): 0.99980, 0.999999994, 0.99999999999, 0.999999999999 | feasible at all |
| ≥ 10 | 67 | rank 10 at every N, so solvable for every κ; ≥ 9 sign changes at only 19 of 67 (others have 4, 6, 7 or 8) | feasible at all |

- **τ ∈ {6, 7, 8} separation.** The other kernel polynomials, evaluated at a root of Q₁ in (0,1), are never
  small: the smallest worst-case residual over all 47 such roots is **2.2e-4 relative** (N = 76, root
  0.99973), next 6.0e-4 (N = 68) and 4.2e-3. The tolerance is ~1e-60. The near-misses all sit at roots
  close to κ = 1.

## Interpretation

**What the numbers show.**
- The theorist's quadrature recast is right: it is equivalent to the Dv solver on this reading for every
  even N ≤ 400.
- **τ ≥ 10.** The deciding fact is rank 10, i.e. the sign vector is not interpolable by a degree-≤ 8
  polynomial at the nodes. It holds at all 67 N.
  - The sufficient condition proposed in R3 §3.5 (≥ 9 sign changes) covers only 19 of the 67, so it is far
    from the reason.
  - A proof route for τ ≥ 10 needs non-interpolability by another argument. Rank 10 is the uniform
    empirical fact.
- **τ = 9.** c₀ < 0 at all four N, with |c₀| growing fast. So the IVT route of §3.5 closes these four N.
  Each Q has exactly one root in (0,1), and it moves toward 1 as N grows.
- **τ ∈ {6, 7, 8}.** No common root at any of 79 N. The closest approach (residual 2.2e-4 at N = 76) is near
  κ → 1.

**What they do not show.**
- No uniform pattern here proves the law for all N.
  - Rank 10 at τ ≥ 10 and c₀ < 0 at τ = 9 are uniform in the data, but they are not proved.
  - The τ ∈ {6, 7, 8} separation shrinks near κ = 1, so it is not uniform-looking.
- The resultant column is diagnostic only; its normalised size (down to 1e-39) is not a certificate.
- Only the P9 E Zf A6 reading is covered, for even N ≥ 18. (N < 18 has τ ≤ 6 and lies outside the recast,
  since the path distances 0..8 need N/2 > 8.)

## Canon disposition

No canon change. This feeds files/R3-derivation.md §3.5: the τ = 9 c₀ condition holds at all four N ≤ 400, and
the τ ≥ 10 sufficient condition is weaker than the observed rank-10 fact.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/tau-law-quadrature/quadrature.py 400 --families calculations/axiom-a4-emergent-n/families-2026-10-27e.json   # ~10 min
```


## Pre-registration #22 (written 2026-10-27, before the run; new files only)

Follow-up to adversary #21 (files/R3-adversary-21.md), for every even N in 18..400 with τ(N) ≥ 10. Write
N = 2^a·o with o odd. The plus nodes are P = {x_j : 2^a ∤ j} and the minus nodes are M = {x_j : 2^a | j}
(R3-derivation.md §3.6).

1. **Classify each N.**
   - **Closed by (1a)** if max(|P|, |M|) ≥ 9.
   - Otherwise **closed by (1c)**, implemented exactly as stated in §3.6. Order all nodes by x ascending. Count
     the consecutive minus-node pairs with an odd number of plus nodes strictly between them; the direction
     closes if that count exceeds 8 − |P|. The mirror direction swaps the roles of P and M.
   - Otherwise **open**.
   - The script reproduces (or corrects) the adversary's after-(1a) list: a = 1: 90..390 (15 N);
     a = 2: 4 × {15..95} (17 N); a = 4: 16 × {3..23} (8 N).
2. **Rank margin.** For every N with τ ≥ 10, and listed per N for the open ones, log the smallest and largest
   singular values of M (10 × τ) at 60 and at 120 digits. They must agree. The prediction is σ_min ≫ the
   10^(−dps/2) rank tolerance.
3. **G-NV9.** At τ = 9 (N = 36, 100, 196, 256), log κ* (the root of Q in (0,1)) to 30 digits and
   min_{d ≠ 0, N/2} |k̃(d)(κ*)| at 60 and 120 digits, with the solution's residual. The prediction is nonzero
   and stable between precisions.
   - k̃(d)(κ*) reads: k-tilde of d at kappa-star.

Refutation of a prediction: an N whose (1c) class differs between implementations (not applicable here, one
implementation), σ_min below the rank tolerance, or min |k̃(d)| at noise level.

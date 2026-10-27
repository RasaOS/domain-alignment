---
topic: tau-law-quadrature
title: "Do the quadrature facts of R3 sec 3.5 (resultants, sign of c0, sign changes) reproduce the tau law for even N <= 400?"
question: "For the P9 E Zf A6 Dv reading of axiom A4, recast as a signed tau(N)-atom quadrature at Chebyshev nodes x_j = cos(2 pi/j), j | N, do the per-N facts (tau in {6,7,8}: no common root in (0,1) of the left-kernel polynomials; tau = 9: sign of c0 and roots of Q; tau >= 10: sign changes / rank) reproduce the computed tau law exactly for even N <= 400, and does any of them show a uniform pattern?"
date: 2026-10-27
logged: 2026-10-27
session: crew/fourier-quasicrystals-survey-ope-8b1e (calculator-2, item #20, request R3)
authors: [CKR (direction), calculator-2 (implementation), theorist-2 (recast and proof route, files/R3-derivation.md sec 3.5)]
status: ongoing (pre-registered; not yet run)
version-context: "v0.27.1 -> none (lab provenance only)"
scripts: [quadrature.py]
runs: []
requires: [python3, numpy, mpmath]
ground-truth: [pending - see Pre-registration]
verdict: "pending"
canon: [none; feeds files/R3-derivation.md sec 3.5; draws on calculations/axiom-a4-emergent-n (run 6 families)]
register: exploratory until the gates pass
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

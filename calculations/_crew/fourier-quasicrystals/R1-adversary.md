Verdict: proceed with changes

Scope: item #13, the Phase-2 θ protocol in files/R1-derivation.md §3.D, §3.E and §8.3-8.5, checked against the run
data that already exists: files/fq-engine-dryrun.txt and wt/calculations/fq-engine/run-2026-10-26.txt (run_curves,
ex1.3, M = 100 centres, R ≤ 512). Tags: [data] is read off a capture, [recall] is from memory and must be verified
before anyone cites it, [derived] is my own arithmetic.

## 1. θ_max is not resolvable by this protocol: the "stable plateau over ≥ 3 blocks" never forms, even at R ≤ 512

Evidence [data]:
- ex1.3 local max-slopes (run:171-176): 0.649, 0.615, 0.653, **0.383, 0.435, 0.721**. The swing is 0.34 between
  adjacent blocks.
- ℤ², whose conjectured exponent is 1/2, gives local max-sup slopes 0.65, 0.54, 0.74, 0.58, 0.50, 0.61
  (dryrun:81).
- In both, the RMS slopes sit at 0.50 ± 0.01 (run:171-176, dryrun:80).

So θ_rms is resolved. θ_max is not, and the sup statistic swings by about ±0.15 per octave. Rule 8.5 ("a stable
plateau across ≥ 3 blocks is required before quoting a θ") will therefore never let θ_max be quoted, and every C1
decision (8.5 lines 467-468) becomes "no plateau". "Stable" also has no numeric tolerance anywhere in §8.5.

Separating 1/2 from 3/4 is possible only with an OLS fit over many blocks, not with local slopes [derived]:
- Per-block noise of ln max is about 0.064. I backed this out of the local-slope spread, since a local slope is
  (L₂ − L₁)/ln 2.
- OLS over the last 4 blocks then has sd ≈ 0.064/(ln 2·√5) ≈ 0.04.
- So 0.50 vs 0.75 separates in OLS, but the 0.60 boundary between "C1 holds" and "C1 refuted" does not (see 2).

Safer path:
- Make OLS over ≥ 5 blocks the pre-registered θ_max estimator.
- Give "stable" a number, for example every local slope within ±0.1 of the OLS value.
- Apply the decision rule to the ℤ² control first. If ℤ² would not "hold C1" under the rule, the rule has no power,
  and that should be said before the run, not after.

## 2. The sup statistic is biased upward by extreme-value growth, which pushes a true 1/2 toward the 0.60 refutation line

Evidence:
- [data] Mean-over-centres sup slopes for ex1.3 run 0.53-0.63 (run:171-176), while the RMS sits at 0.50.
- [derived] With n_eff ≈ M·R/2 roughly independent (centre, r) samples per block and Gaussian-like E/r^{1/2}, the
  maximum grows like √(2 ln n_eff). That adds a local-slope bias of 1/(2 ln n_eff):
  - +0.049 at R = 512, M = 100;
  - +0.036 at R = 2048, M = 1000.
  Read aloud: one over two times the natural log of n-eff.
- [recall: Heath-Brown 1992; Hardy; Soundararajan 2003] For ℤ², E(r)/r^{1/2} has a limiting distribution whose tails
  are non-Gaussian, and the extremes carry (log r)^{1/4} factors. Heavier tails mean more bias.

Under these numbers a true θ_max = 1/2 reads as about 0.54-0.55 before noise. With the ±0.04 OLS sd, a "plateau
≥ 0.60" (8.5 line 468, refutes C1) is about a 1-1.5σ event for a set whose true exponent is 1/2. That is a false
refutation waiting to happen.

The bootstrap bars make this worse [recall: Bickel-Freedman 1981]. A bootstrap of a sample maximum is inconsistent:
resamples can never exceed the observed max. The data shows it: the bars are ±0.03-0.07 (run:171-176), yet adjacent
slopes move by 0.34. The bars are understated about 5×.

Safer path:
- Pre-register the extreme-value correction, or compare against ℤ² run through the identical (M, R) pipeline.
  "θ_max(S) − θ_max(ℤ²) at matched M, R" cancels the bias.
- Replace the bootstrap for max statistics with block-wise independent replicates: split the centres into 10
  disjoint groups and take the spread of the 10 group-max slopes.

## 3. S4 is not a Diophantine probe. Within R ≤ 2048 it is a rational-p probe, and p itself is badly approximable

Evidence [derived]:
- S4 sets p = 1 + 10⁻⁴(√2 − 1) = 1.0000414.
  Read aloud: p equals one plus ten to the minus four times the square root of two minus one.
- p lies in ℚ(√2) (the rationals with √2 adjoined), so it is a quadratic irrational. Its continued fraction is
  eventually periodic, with bounded partial quotients, so p is **badly approximable** [recall: Lagrange]. Its
  expansion is [1; 24142, …]: one huge partial quotient, then bounded ones.
- Spectrum points L^t k = (k₁ − p k₃, k₂ + q k₃) for k₁ = k₃ = m sit 4.1·10⁻⁵·m from the p = 1 positions. These
  near-coincidences only resolve at r ≳ 1/(4.1·10⁻⁵) ≈ 2.4·10⁴, which is past R_max = 2048.

So across the whole accessible range, S4 is indistinguishable from exact p = 1, and it never changes Diophantine type
inside the window. It cannot speak to "Diophantine type of L" (C2, §3.E line 243).

Cheaper path:
- Run exact p = 1 (minors 1, q, 1, all positive, so AKKV Thm 2.3 applies) as the rational probe.
- If C2 is kept at all, add a p whose convergent denominators fall inside 8-2048, for example a truncated
  Liouville-type series, so that the crossover is visible in the window.

## 4. By the derivation's own reasoning, C2 vs C3 in d = 2 is a predicted null

Evidence:
- §3.E line 248: "in d = 2 and d = 3, (d−1)/2 and the lattice value coincide (1/2; 1), so the lattice contrast first
  shows in d = 4."
- Even fully arithmetic ℤ² has θ = 1/2 conjecturally (dryrun:80-82 measures it).
- Under 8.5 line 469-470, the only outcome the protocol already expects is "no detectable L-dependence up to
  R = 2048".

The one falsifiable question in Phase 2 is therefore expected to return nothing in d = 2.

Cheaper and sharper path: in d = 2, arithmetic enters the **constant**, not the exponent.
- EL Thm 1.4 (extraction:84) gives the radial mean square at centre 0 as ≥ (1/2π²) Σ_γ |l(γ)|²/γ³.
  Read aloud: one over two pi squared, times the sum over radii gamma of the squared modulus of l of gamma, over gamma
  cubed.
- Here l(γ) = Σ_{|s|=γ} c_s, which sums the coefficients over equal-modulus spectrum points. Coincidences in |s| (the
  rational or lattice effect) change that constant directly.
- The engine already computes c_s (A6, run:119-125).
- Test: compare the measured radial ⟨|Nerr|²⟩ at centre 0 with that series, for S1 vs exact p = 1. Measured shape
  statistics such as the kurtosis of E/r^{1/2} are also arithmetic-sensitive [recall: Heath-Brown's ℤ² distribution].

This is a computable, falsifiable, L-dependent prediction, and it costs a single centre.

## 5. The "new result" is not scoped against EL; most of Phase 2 reproduces EL

Evidence:
- S1 is exactly EL's own numerics example: Ex 2 = AKKV Ex 1.3 (extraction:93-96).
- EL already state the belief that 1/2 is the best exponent for N = 3, 4 (extraction:90).
- EL Thm 1.4 already proves Ω(r^{1/2}) for every FQ in ℝ² (extraction:84). Every translate of an FQ is an FQ with the
  same |c_s|, so this holds at every centre.
- θ_avg-r ≈ 0.53 is EL Fig 3 (8.5 line 456).
- **EL Appendix A ("more numerics") has not been read** (extraction:96). S3 is EL's other example (extraction:97), so
  their appendix may already contain S1/S3 sup or centre statistics.
- Numerical exponents consistent with 1/2 are not new mathematics. The Gauss circle problem has had that kind of
  evidence for a century [recall]. The person wants new results, not audits (crew brief / memory fq-crew).

Expected Phase-2 deliverable as designed: "θ_rms = 0.50, θ_avg-r ≈ 0.53 (reproduces EL), θ_max not quotable (obj. 1),
no L-dependence (obj. 4), K(R) inconclusive (obj. 7)." That is a reproduction plus nulls.

Safer path:
- Read EL Appendix A before running.
- Pre-register in one line what would count as new. Candidates: the first centre-sup measurement for AKKV sets; the
  Thm 1.4 constant check from objection 4 (a sharpness test of EL's lower-bound constant, which I have not seen done:
  verify); or a d = 3/4 run.
- Label everything else "reproduction".

## 6. The kill rules do not test completeness where the Phase-2 centres sit

Evidence [data]:
- A1 checks residuals of points that were *found* (run:105). A residual check cannot detect missed roots.
- A2 (independent Newton, 415/415) is at [−5, 5]² only (run:107).
- The 8.5 kill rule counts [−50, 50]² only (line 478).
- The "fast-path check at centre 0" compares the engine with itself (run:159).
- Phase-2 centres sit out to |x| ~ 10⁴-10⁵ (run:161: "uniform in disk 100000").

[derived] A missed-root fraction f adds f·c₀πR² to E. To stay below r^{1/2} at R = 2048 needs f < 45/(4.146·π·2048²)
≈ 8·10⁻⁷.
Read aloud: f less than forty-five over (four point one four six times pi times two thousand forty-eight squared).
The [−50, 50]² rule ("3× max|E|") only detects f ≳ 10⁻³.

Note: the A3 density difference of 3.9·10⁻⁶ (run:108) is not a miscount. It is E ≈ +8 at R = 400, which is normal
size. So the engine may be complete; the point is that no gate shows it at the far centres.

Cheaper path:
- Repeat the A2 independent-Newton cross-check in a 10×10 window at 3-5 of the actual far centres.
- Add a kill rule: the RMS local slope must not drift upward over the last 3 blocks, since that is the f·R²
  signature.

## 7. Budget: the stated size is off by about 100-250×, and the projected wall time is days per set

Evidence:
- §3.D item 6 budgets ~10⁷ points.
- 8.5 asks for points in [−B − R_max, B + R_max]² with B = 10⁴, which is about 4.146·(2.4·10⁴)² ≈ 2.4·10⁹ points
  [derived]. The fallback B = 4R_max still gives about 1.7·10⁹.
- Measured cost [data]: 100 centres at R = 512 (3.4·10⁶ points per ball) took 1634 s (run:161).

[derived] Assuming linear scaling in points per ball:
- R = 2048 at M = 1000 is 16 × 10 × 1634 s ≈ 2.6·10⁵ s ≈ 73 h per set.
- S1-S4 plus controls comes to about 2 weeks.
- The 4096 stretch is 4× more.

Cheaper path:
- M = 100 is enough for θ_rms (the bootstrap sd is already 0.002-0.003 at M = 100, run:174-176).
- M = 1000 buys only a √(ln) change in the max, and that is a bias, not information (obj. 2).
- Run M = 100 to 2048 and drop M = 1000 unless obj. 1/2 are fixed.

## 8. The EL open-question statistic K(R) has no resolving power at R ≤ 2048, which is predictable now

Evidence:
- [recall: Hardy; Soundararajan 2003] For ℤ², the growth that makes limsup |Err|/r^{1/2} infinite is about
  (log r)^{1/4} (up to log log factors).
- [derived] From R = 8 to 2048, (log R)^{1/4} goes from 1.20 to 1.66, a factor of 1.38. It is attained only on sparse
  r, and it sits inside the ±15% per-octave sup noise of obj. 1.

8.5 line 473 already says that if the shifted-ℤ² control shows b ≈ 0, the result is "inconclusive". That outcome
should be expected, not discovered.

Cheaper path: pre-declare K(R) as a diagnostic only, or drop it from Phase 2.

## Blast radius

- Compute: about 2 weeks of wall time on the calculator's machine if run as written (obj. 7). This blocks the
  calculator from other items (R2/R3 calc work).
- Canon: none. EQUATIONS.md is unchanged by design (§8.6 line 493). No framework file is touched.
- Credibility: a "C1 refuted" or "C2 supported" reading produced by biases 1-3 would go to Chazz as a finding. Those
  are the readers who notice.

## Assumptions the protocol takes for granted

- That sup over centres and r converges to an exponent at R ≤ 2048. The data says not yet (obj. 1).
- That the bootstrap is valid for maxima. It is not (obj. 2).
- That S4 varies Diophantine type within the window. It does not (obj. 3).
- That d = 2 can show L-dependence in the exponent. The derivation's own line 248 says no (obj. 4).
- That EL Cor 1.1's hypotheses hold for Ex 1.3. Its 3/4 upper bound is flagged as conditional in 8.3 line 404 itself.
  Every "engine fault outside [0.45, 0.80]" rule leans on that unread hypothesis.
- That G9b (added post hoc after G9 failed its pre-registered tolerance, run:96, 143-144) is the right control. It
  is labelled honestly, but its tolerance was set after the failure.

## What would change the verdict

- To **proceed** as written: the ℤ² control run through the exact Phase-2 statistic and decision rule produces a
  stable θ_max plateau with honest bars at R ≤ 2048. That would refute obj. 1-2 with data.
- To **stop**: EL Appendix A already contains centre-sup / multi-L numerics for Ex 1.3 / Ex 1. Phase 2 in d = 2 would
  then be pure reproduction, and the effort should move to the obj. 4 constant test or to d ≥ 3.

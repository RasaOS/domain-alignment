---
topic: fq-variance-constant
title: "Is Edwin-Lin's Thm 1.4 lower bound on the mean-square counting error of a Fourier quasicrystal in ℝ² an equality, and does the spectrum predict the error block by block?"
question: "For ℤ², shifted ℤ² and five AKKV d = 2 sets (R0, R1, S1, S2, S6), does the measured mean square of Nerr = r^{-1/2}E at centre 0 (and over the hull) equal the spectral prediction C₀ = (1/2π²) Σ_γ l(γ)²/γ³ (resp. C_H = (1/2π²) Σ_s |c_s|²/|s|³), block by block (P1)? Secondary: is C₀/C_H a generic-vs-arithmetic invariant (P2); exponents as reproduction."
date: pending
logged: 2026-10-27
session: crew/fourier-quasicrystals-survey-ope-8b1e (crew fourier-quasicrystals-survey-ope-8b1e, item #12, R1 Phase 2, protocol files/R1-derivation.md §8.7)
authors: [CKR (direction), Claude calculator (implementation)]
status: ongoing (pre-registered; no counting run yet)
version-context: "v0.27.1 (pure mathematics; feeds no canon)"
scripts: [spectrum.py, predict.py, measure.py]
runs: [run-2026-10-27-predict.txt]
requires: [python3, numpy, scipy]
ground-truth: [see Pre-registration]
verdict: "pending"
canon: ["none; protocol files/R1-derivation.md §8.7 (theorist), objections files/R1-adversary.md, EL statements files/R1-EL-extraction.md; engine calculations/fq-engine"]
register: "exploratory (P1 and P2 are conjectures; this run gives numerical evidence only). The ℤ² gate is anchored to Cramér's mean-square theorem [recall]."
---

# Mean-square constant of FQ counting errors (P1 / P2)

## Question

Edwin-Lin Thm 1.4 (files/R1-EL-extraction.md) proves, for every FQ in ℝ²:

liminf_{R→∞} (1/R) ∫₁^R |Nerr(r)|² dr ≥ (1/(2π²)) Σ_{γ∈S_rad} |l(γ)|²/γ³.

Read aloud: the lim-inf, as R goes to infinity, of one over R times the integral from one to R of the squared modulus
of Nerr (the normalised counting error, E over the square root of r) d r, is at least one over two pi squared times
the sum over spectral radii gamma of the squared modulus of l of gamma (the coefficients summed over the circle of
radius gamma) over gamma cubed.

EL prove only this inequality (Bessel); they do not claim equality. The theorist's §8.7 conjectures equality (P1,
the FQ analogue of Cramér's mean-square theorem for the circle problem) and a ratio invariant (P2). This topic tests
both numerically. Nothing here is a proof.

Pure mathematics: no projector or allowed set is applied, so the projector-context rule has nothing to bind.

## Pre-registration (committed before any counting)

### Definitions

- E(x₀, r) = N(x₀, r) − c₀πr², Nerr = r^{−1/2}E. Read aloud: E is the number of points within r of x-nought minus
  c-nought (the exact density) times pi r squared; Nerr is E divided by the square root of r.
- c₀ = Σ_I L_I d_I = 1 + q + p for L rows (1,0), (0,1), (−p, q) (validated, fq-engine A3/Q4). Never fitted.
- Spectrum: s = Lᵗk = (k₁ − pk₃, k₂ + qk₃), var(k) < 2; c_s = Σ_{Lᵗk=s} c_{L,k} (fq-engine A6 formula). Computed by
  FFT along u = y₁ (spectrum.py), cross-checked against the fq-engine quadrature.
- l(γ) = Σ_{|s|=γ} c_s (radii merged within relative 1e−10). Read aloud: l of gamma is the sum of c-s over the
  spectrum points of modulus gamma.
- C₀ = (1/2π²) Σ_γ l(γ)²/γ³ ; C_H = (1/2π²) Σ_{s≠0} |c_s|²/|s|³. Read aloud: C-zero is one over two pi squared times
  the sum over radii of l squared over gamma cubed; C-H is the same with the squared modulus of each c-s over the
  modulus of s cubed.
- Blocks B = [R/2, R], R dyadic. Meas₀(B) = (1/|B|) ∫_B Nerr(0, r)² dr, exact piecewise (E is piecewise
  n − c₀πr², so ∫E²/r dr has a closed form). Meas_H(B) = the same averaged over hull centres.
- Pred₀(B) = ⟨Nerr_pred(0, r)²⟩_B with Nerr_pred = (1/π) Σ_γ l(γ) γ^{−3/2} cos(2πγr − 3π/4): radii γ ≤ G_p = 50
  summed coherently on an r grid (all cross terms), radii in (G_p, Γ] diagonally with the exact ⟨cos²⟩_B, plus the
  extrapolated tail C₀(∞) − C₀(Γ). Read aloud: Nerr-pred is one over pi times the sum over radii of l of gamma times
  gamma to the minus three halves times cosine of (two pi gamma r minus three pi over four).
- Pred_H(B) = (1/π²) Σ_s |c_s|² |s|^{−3} ⟨cos²(2π|s|r − 3π/4)⟩_B + tail C_H(∞) − C_H(Γ).

### Sets (§8.7.3)

| id | set | p, q | c₀ |
|---|---|---|---|
| Z | ℤ², centre at a lattice point | — | 1 |
| Zs | ℤ² + (√2, √3)/10 | — | 1 |
| R0 | AKKV, X of Ex 1.3 | 1, 1 | 3 |
| R1 | AKKV | 1, √3 | 2 + √3 |
| S1 | AKKV Ex 1.3 = EL Ex 2 | √2, √3 | 1 + √2 + √3 |
| S2 | AKKV generic (seed 20261026) | 1.680395425858, 1.444338754065 | 4.124734… |
| S6 | AKKV Diophantine crossover | 1 + (√2 − 1)/100, √3 | 2 + √3 + (√2 − 1)/100 |

Over budget, drop in order: Zs, R1, the hull part of R0.

### Prediction-side gates (predict.py, its capture committed before measure.py runs)

| gate | pass if |
|---|---|
| P-a FFT coefficients vs fq-engine quadrature (32768 nodes), 200 random k per AKKV set | max \|diff\| ≤ 1e−12 |
| P-b FFT size: N = 16384 vs 32768 on the full Γ = 50 table | max \|diff\| ≤ 1e−12 |
| P-c summation identity on the c_s table, Gaussian width s ∈ {1, 1.5}, centre 0 (fq-engine A6 form) | rel err ≤ 1e−10 (points from fq-engine) |
| P-d κ(L) = min\|s\| stable between Γ = 50 and Γ = 100 | equal |
| P-e Γ-extrapolation (linear in 1/Γ over Γ = 50, 100, 200) | gap \|C(∞) − C(200)\|/C(∞) ≤ 2% for C₀ and C_H |
| P-f max \|Im l(γ)\| | ≤ 1e−12 (l is real for a real measure) |
| P-g Step 3 asymptotics: Pred₀ coherent part for the R = 128 block, exact J₁ vs cos form | reported (no tolerance set by §8.7) |

For ℤ² / Zs: l and c are exact (c_s = 1 or e^{−2πi s·v}); Γ up to 2000.
The predicted numbers committed: κ, max\|Im c_s\|, C₀(Γ), C_H(Γ), C₀(∞), C_H(∞), C₀/C_H, Pred₀(B) for B = 32 … 2048,
Pred_H(B) for B = 32 … 1024.

### Measurements (measure.py)

- **Centre 0:** all points with |x| ≤ 2048 (tiles of side 512 through the fq-engine generator, fast path), one sort,
  Meas₀(B) for B = 32 … 2048.
- **Hull:** M = 100 centres uniform in the disk of radius 10⁵ (seed 12), R_max = 1024, Meas_H(B) for B = 32 … 1024;
  spread = sd over 10 disjoint groups of 10 centres (no bootstrap of maxima).
- **Lemma 6.1 gate (EL p29):** at centre 0, R = 2048, ρ(u) = exp(4 − 1/(u(1 − u))) on (0, 1):
  (1/R) ∫₀^R ρ(r/R) Nerr(r) e^{−2πiγr} dr vs ρ̂(0) e^{−3πi/4} l(γ)/(2πγ^{3/2}), for the 3 smallest radii with
  \|l(γ)\| ≥ 0.1. Read aloud: the rho-weighted mean of Nerr times e to the minus two pi i gamma r, compared with
  rho-hat of zero times e to the minus three pi i over four, times l of gamma over two pi gamma to the three halves.
  Pass: modulus ratio within 1 ± 0.10 and phase within ± 0.10 rad.
- **Secondary (reproduction):** θ_rms and θ_max(M = 100) by OLS over blocks 64 … 1024; group slopes (10 groups);
  Δθ_max = θ_max(S) − θ_max(Z) with sd = √(sd_S² + sd_Z²) from the group slopes. K(R) diagnostic only.

### Gates and kill rules (§8.7.5)

1. **Engine gate Z (first; if it fails nothing else is interpreted):** Meas₀(B)/Pred₀(B) ∈ [0.95, 1.05] for every
   block with R ≥ 128, and C₀(ℤ²) agrees with Meas₀ of the R = 1024 block within 5%.
2. **Completeness.**
   - As §8.7.5 asks: independent Newton (fq-engine `far_centre_completeness.newton_window`) in 10 × 10 windows at
     the first 5 hull centres; any mismatch kills the set.
   - Added (calculator, pre-registered here, see the lead note): the summation identity with a wide Gaussian at
     every hull centre and at 9 centres of the centre-0 disk (0 and 8 on the circle of radius 700):
     S(x₀) = Σ_λ W^{−2} exp(−π|λ − x₀|²/W²) must equal c₀ (the s ≠ 0 terms are below exp(−πW²κ²), zero in float
     for W = 300, κ ≥ 1). Read aloud: S of x-nought, the sum over lambda of W to the minus two times e to the minus
     pi times the squared distance over W squared, equals c-nought. Tolerance \|S − c₀\| ≤ 1e−9·c₀; a single
     missing point within 1.72W changes S by more than that. The number of points checked n is the count within
     1.72W summed over centres; zero failures bound f < 3/n.
   - Blocks with R above r_f, the largest r with f·c₀πr² ≤ r^{1/2}/10, are reported, not used.
3. **Drift kill:** if the RMS local slope rises by more than 0.05 in total over the last 3 blocks, those blocks are
   dropped for that set.
4. **Exponent pre-check:** apply "stable" (every local slope of θ_max(100) within ± 0.10 of its OLS value) to Z
   first; if Z fails, record "θ_max not resolvable at this R" and draw no exponent comparison.

### Decisions (pre-declared, §8.7.5–8.7.6)

- **P1 (AKKV sets):** holds on a set if Meas₀(B)/Pred₀(B) ∈ [0.90, 1.10] for every used block with R ≥ 128 **and**
  Meas_H(B)/Pred_H(B) ∈ [0.85, 1.15] for every used hull block with R ≥ 128.
  - Meas > Pred consistently (all used blocks above the band) while Z passes: **finding**, EL's bound not sharp.
  - Meas < Pred below the band: engine or derivation fault (contradicts a theorem); the item reopens.
- **P2:** C₀/C_H ≤ 2 on S1, S2, S6 and > 2 on R0 or R1. **Flag before the run:** for this L family the k₃ = 0
  sublattice puts all of ℤ² into the spectrum for every p, q, so radius coincidences exist even for "generic" L and
  Step 8's premise (only ±s share a radius) does not hold. P2 is judged as registered; the coincidence structure
  is reported with it.
- **Exponents:** reproduction only. \|Δθ_max\| < 2 sd → "no difference from ℤ² at R ≤ 1024".

### What would be new (§8.7.6)

P1 holding on S1, S2, R0, R1, S6: numerical evidence that EL Thm 1.4's constant is sharp (mean-square equality) for
AKKV sets (EL Appendix A has only L¹ fits at the origin, no constant: files/R1-EL-extraction.md). Block-by-block
agreement on S6 through r* ≈ 241: the arithmetic of L visible in the error at the scale the spectrum predicts.
Everything about exponents is reproduction.

## Amendment A (2026-10-27, after Z / Zs / R0 measured, before any R1 / S1 / S2 / S6 / S2g number)

Sources: the lead's rulings on #12 (completeness items (d)-(e); corrected P2 in files/R1-derivation.md §8.8); the
detached chain died at ~04:33 during R1 (hull centre 60/100). Nothing below changes a decision rule already applied.

**A1. The two constants, stated (lead question on Zs).**
C₀ = (1/2π²) Σ_γ l(γ)²/γ³ is the EL Thm 1.4 Bessel side at centre 0 (Meas₀ ≥ C₀ is the theorem).
C_H = (1/2π²) Σ_s |c_s|²/|s|³ is the centre average of C₀(x₀) (a translate has coefficients c_s e^{2πis·x₀}); its
Bessel statement is Meas_H ≥ C_H. Read aloud: C-H is one over two pi squared times the sum over s of the squared
modulus of c-s over the modulus of s cubed. The ratio C₀/C_H has no lower bound: in-shell phase cancellation (Zs,
c_s = e^{−2πis·v}) gives C₀/C_H < 1 without contradicting anything.

**A2. Completeness, re-specified (lead ruling (d)-(e)).** A block is used only if it lies entirely inside the region
covered by passing Gaussian checks. To cover every block: W = 30, check centres on a square grid of spacing
1.72W·√2 over each hull ball (radius 1024) and over the centre-0 disk (radius 2048), so every generated point is
within 1.72W of a check centre; points generated out to R + 6W. At each check centre y:
S(y) = Σ_λ W^{−2} e^{−π|λ − y|²/W²} must equal c₀ within 1e−9·c₀ (s ≠ 0 terms below e^{−πW²κ²}, zero for W = 30,
κ ≥ 0.5; a missing point within 1.72W moves S by ≥ 1.0e−7). Coverage map reported per set (fraction of points
within 1.72W of a passing centre; blocks fully covered). n = all checked points, f < 3/n. The Newton windows are run
and reported but are not used for the cut. Rationale: Newton checks ~2000 points and bounds f only to ~1e−3; the
Gaussian identity checks every point.
Consequence: R0 (measured with W = 300 at the hull centre only, coverage radius 516) is rerun under A2 into a new
file; its first capture stays as a record. Z and Zs are lattices (complete by construction); not rerun.

**A3. Dead R1.** run-2026-10-27-measure-R1.txt stops at hull centre 60/100 (process died, no error). Kept as a
failed record; R1 is rerun into run-2026-10-27b-measure-R1.txt.

**A4. Corrected P2 (§8.8), replacing the P2 decision above.**
- Pre-count gate: coincidence scan per set at Γ = 100 (exact integer keys of |s|² on the (1, √2, √3) basis for R0,
  R1, S1, S6; ε-scan with ||s|² − |s′|²| < 1e−9 for S2, S2g), radius groups classified ±, ℤ²-shell (all members
  k₃ = 0, plus S1-type axis points (0, 0, k₃)), other. S2 must show only ± and ℤ² shells; S2g only ±; otherwise
  the set is reclassified as arithmetic before counting.
- P2a (S2): C₀^off/C_H^off ≤ 2, and C₀^Z ≤ (1/2π²) Σ_n n^{−3/2} r₂(n) Σ_shell |c|² (Cauchy-Schwarz) — consistency
  checks of the coefficient code. Read aloud: C-zero-off over C-H-off is at most two; C-zero-Z is at most one over
  two pi squared times the sum over n of n to the minus three halves times r-two of n times the shell sum of the
  squared moduli.
- P2b (S2g): C₀/C_H ≤ 2, equality iff every c_s is real.
- S1, S6, R0, R1: ratio computed, no bound.
- **S2g** = Λ(LA) = A^{−1}Λ(L_S2), A = [[1, α], [0, β]], α ~ U(−1, 1), β ~ U(0.5, 2) from seed 20261027. No new
  root finding: S2 points mapped by A^{−1}. Spectrum s′ = Aᵗs with c′ = det A · c_s; c₀(S2g) = c₀(S2)·det A.
  Read aloud: s-prime is A-transpose s, c-prime is the determinant of A times c-s. The spectrum table is complete
  for |s′| ≤ σ_min(Aᵗ)·Γ. Gate P-c on the mapped points (summation identity) checks the det A scaling. S2g's
  Gaussian check runs in S2g coordinates with c₀(S2g) and κ′ ≥ σ_min·κ. P1 tolerances as for the other AKKV sets.
- Scripts: predict_p2.py (run and committed before counting), measure.py updated for A2 and S2g.

## Amendment B (2026-10-27, operational only; no rule or tolerance changed)

The first Amendment-A launch (R0, R1, S1, S2, S6 in parallel) was killed by a galt node restart at hull centre
40-90/100. The partial captures are kept as failed records: run-2026-10-27b-measure-{R0,R1,S1,S2,S6}-dead.txt
(their centre-0 numbers are valid but are superseded by the complete reruns). measure.py now checkpoints the centre-0
phase and every hull centre under `_ckpt/<set>/` (not committed); a relaunch resumes, and the final capture says how
many parts were loaded from checkpoints. Resume was tested on Z: a full run and a fully resumed run print identical
numbers. Runs are launched in three detached lanes (S1 → S2g, S2 → R1, S6 → R0) to stay out of swap.

## Amendment C (2026-10-27, the lead's completeness conditions (a)-(d); committed before any S-set number is read)

(Called "Amendment B" in the lead's notes; that letter was already used above for the operational change.)
Script `completeness_controls.py`, capture run-2026-10-27-controls.txt. The running measurement processes are not
changed; these controls qualify their Gaussian check.

- **(a) Planted-error positive control (ℤ², c₀ = 1, W = 30).** At a check centre y, remove one lattice point at
  distance ≈ 0, W, 2W from y; separately, duplicate one point and remove its nearest neighbour (net count unchanged).
  Report |S − c₀|/c₀ for each against the 1e−9 tolerance. Predicted: detected at 0 and W (shift W^{−2}e^{−πd²/W²}
  ≥ 4.8e−5 relative); at 2W the shift is W^{−2}e^{−4π} ≈ 3.9e−9, detected for c₀ = 1 but below tolerance for
  c₀ ≳ 4, which is why the coverage radius is 1.72W, not 2W. The duplicate-plus-missing-neighbour pair shifts S by
  W^{−2}(e^{−πd₁²/W²} − e^{−πd₂²/W²}) ≈ 2π W^{−4} d ∂d, detectable only if it exceeds the tolerance: reported, with
  the separate check (c) covering that blind spot.
- **(b) Float floor.** For one check centre per set, S computed with np.sum and with math.fsum (correctly rounded);
  report |np.sum − fsum| and |fsum − c₀|. The tolerance (1e−9·c₀) must exceed the floor by ≥ 10³.
- **(c) Duplicates and minimum separation, every set.** In 3 windows of radius 200 (centre 0 and two hull centres),
  report the number of pairs closer than 1e−6 (must be 0) and the minimum separation (must be ≥ 0.1 for the AKKV
  sets: the fq-engine Delone checks gave 0.24-1.54).
- **(d) Tail bound per set.** T = Σ_{s≠0} |c_s| e^{−πW²|s|²} at W = 30, reported as log₁₀ T (it underflows in float),
  versus the tolerance 1e−9·c₀. Read aloud: T is the sum over nonzero s of the modulus of c-s times e to the minus pi
  W squared times the squared modulus of s.

## Amendment D (2026-10-27, R1-derivation §8.9; committed before any S2g / R1 hull number is read)

The theorist's §8.9 predicts the hull shortfall is the realisation of the 100 shared centres, not a bias.
Script `hull_delta.py` computes, from committed spectra and centres only, the centre-conditional prediction
Pred_H^{(x)}(B) = (1/M) Σ_j Pred(x_j, B), where Pred(x, B) is Pred₀(B) with l(γ) replaced by
l_x(γ) = Σ_{|s|=γ} c_s e^{2πi s·x} (real). Read aloud: l sub x of gamma is the sum over spectrum points of radius
gamma of c-s times e to the two pi i s dot x. Then δ(B) = Pred_H^{(x)}(B)/Pred_H(B) − 1 (delta of B).
Method: spectrum to Γ = 100, radii ≤ G_p = 20 coherent on an r grid (4·G_p samples per unit r), the rest diagonal in γ
(l_x², exact ⟨cos²⟩_B), plus the committed C_H tail. Convergence check against the committed G_p = 50 Pred₀ at
centre 0: G_p = 20 differs by ≤ 4e−4 (S2, ℤ², R = 128, 1024). Blocks R = 128 … 1024.
- **H-hull-1:** |Meas_H(B)/Pred_H^{(x)}(B) − 1| ≤ 2·10⁻³ for every set and block, R ≥ 128.
- **H-hull-2:** observed ratio Meas_H/Pred_H = 1 + δ(B) within the same tolerance.
- Prediction for S2g and R1 (hull not yet read). **Retrodiction** (labelled) for Z, Zs, S1, S2, S6 and R0: R0's
  hull (first capture, ratio 0.989) was read before this; the rerun uses the same centres and points.
- Findings per §8.9.4: H-hull-1 failing consistently while centre 0 passes; ℤ² failing (code fault); δ ≈ 0 with the
  shortfall persisting.

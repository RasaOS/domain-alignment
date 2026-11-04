# R1-derivation — FQ engine spec + Phase-2 target (item #8, theorist, 2026-10-26)

Inputs: files/R1-survey-A.md, files/R1-survey-B.md, files/R1-audit.md, files/R2-mine-fq.md.
The AKKV/Edwin-Lin (EL) extraction had **not been posted** when this was written.
Every step that needs it is marked **[PENDING-EXTRACTION]**.
Tags on each step: **[given]** = stated by a source (named); **[algebra]** = my derivation, checkable by hand;
**[recall]** = my memory of a standard result, not opened this session, so verify before citing;
**[conjecture]** = a hypothesis, labelled as one.

> **Fix-forward notice (2026-10-26, second pass).** Section 8 (Addendum) **supersedes** A.2, A.3's hypothesis H-T,
> Q3 and the [PENDING-EXTRACTION] marks in B.2, D.1 and D.2. Sections 1-7 are kept as first written.
> Read section 8 before using A.2/A.3.
>
> **Fix-forward notice (2026-10-27, item #15).** §8.7 (Phase-2 protocol, revision 2) **supersedes §8.5**, per
> files/R1-adversary.md. §8.5 is kept as written.
>
> **Fix-forward notice (2026-10-27, P2 correction).** §8.8 **corrects §8.7.2 Step 8 / P2.** The sets S1, S2 and S6
> violate Step 8's premise. §8.8 was lodged before any S1/S2/S6 numbers.
>
> **Fix-forward notice (2026-10-27, hull shortfall).** §8.9 explains the hull ratio Meas_H/Pred_H < 1. It is lodged
> before the S2g/R1/R0 hull numbers; I did not read those captures.

Convention (fixed for the engine; KS use a different one, see A.0):
f̂(ξ) = ∫ f(x) e^{−2πi x·ξ} dx.
Read aloud: f-hat of xi (the Fourier transform of f at frequency xi) equals the integral of f of x times e to the minus two pi i, x dot xi, d x.

---

## 1. The statement

This item is pure mathematics with no Alignment content yet. It derives nothing about the substrate.
Whether FQ work belongs to a corpus context is gap Q1 (§6).
The disambiguation applies throughout. The corpus word "quasicrystal" (vocabulary.md:302-303: golden chamber,
post-Icosahedron harmonics) means a model set / aperiodic order with pure-point **diffraction** (γ̂, gamma-hat, the
Fourier transform of the autocorrelation, is atomic). A **Fourier quasicrystal** (FQ) is a measure μ (mu) whose own
Fourier transform μ̂ (mu-hat) is atomic on a locally finite set. A Fibonacci model-set comb is **not** an FQ.

What the item asks the engine to do:
(1) generate Kurasov-Sarnak (KS) 1-D FQ supports and AKKV d = 2 FQ supports, with certified completeness and
    real-rootedness;
(2) pass gates with known answers;
(3) measure the ball-counting error E(r) and its growth exponent θ (theta) robustly;
(4) aim the measurement at a result that would be new.

## 2. Assumptions

| # | assumption | where stated |
|---|---|---|
| A1 | The FQ definition: μ = Σ a_λ δ_λ, μ̂ = Σ b_s δ_s, with Λ, S locally finite and \|μ\|, \|μ̂\| tempered | R1-survey-A §3.0 (KS p.1, OU 2020); not in `content/` |
| A2 | KS Thm 1: a stable pair P, Q gives a positive FQ from the zeros of F(s) = P(e^{−ξ₁s},…,e^{−ξ_n s}) | R1-survey-A §3.3 (KS opened pp 1-13) |
| A3 | ACV Cor 1.4: ℕ-valued FQ on ℝ ⇔ μ_{p,ℓ} with p Lee-Yang | R1-survey-A §3.5 |
| A4 | AKKV Thm 2.3: X a strict Lee-Yang variety of codim d in (P¹)ⁿ, L ∈ ℝ^{n×d} with all d×d minors positive ⇒ Λ = {x : exp(2πiLx) ∈ X} is a Delone unit-mass FQ | R1-survey-A §3.6, R1-survey-B §3 (definition of "strict" and of var(k) NOT read) **[PENDING-EXTRACTION]** |
| A5 | AKKV Thm 2.9: these sets are stealthy hyperuniform, with γ̂ = Σ \|c_ξ\|² δ_ξ | R1-survey-B §3 |
| A6 | EL 2412.05485: lattice-point error O(r^θ) with (d−1)/2 < θ < d−1 | R1-survey-B §3, **abstract only**; exact statement unknown **[PENDING-EXTRACTION]** |
| A7 | Projector-context rule: any allowed-set or mask must name its context; a quasicrystal's context is the golden φ-orbit / ℤ[φ] units | `calculations/README.md:49-71`; CLAUDE.md |
| A8 | "Quasicrystal" in the corpus means aperiodic order (model set), not FQ | `content/vocabulary.md:302-303` |

No `content/` file states A1-A6. They are third-party mathematics. `content/EQUATIONS.md` has no FQ row
(its only "Poisson" hit, :317, is gravity).

---

## 3. The derivation, step by step

### A. KS 1-D sets: exact algorithm

**A.0 Convention bridge [given + algebra].** KS write F(s) = P(e^{−ξ₁s},…,e^{−ξ_n s}), with ξ_j = ln b_j and zeros at
s = iγ. On the real line, set f(x) = P(e^{iξ₁x},…,e^{iξ_nx}). Then f(−γ) = F(iγ), so the zero set is mirrored, and
the KS lasso set is symmetric (R1-survey-A §5.2). Use one sign throughout.

**A.1 Make the function real [algebra].** Suppose P has real coefficients and Q = η z^ℓ P^ι with Q = P (the lasso:
η = −1, ℓ = (1,2)). On the torus, P^ι(e^{iθ}) = conj P(e^{iθ}), so
P(e^{iθ}) = η e^{i ℓ·θ} conj P(e^{iθ}).
Read aloud: P at e to the i theta equals eta times e to the i, ell dot theta, times the complex conjugate of P at e to
the i theta.
Hence g(x) = η^{−1/2} e^{−i(ξ·ℓ)x/2} f(x) is real for real x. Here ξ·ℓ means Σ_j ξ_j ℓ_j.
Read aloud: g of x equals eta to the minus one half, times e to the minus i, xi dot ell, x over two, times f of x;
xi dot ell is sigma over j of xi-j times ell-j.
Check on the lasso [algebra]. Put u = (ξ₁/2 + ξ₂)x and v = (ξ₁/2 − ξ₂)x. Then
e^{−iu} f(x) = −2i [ sin u + (1/3) sin v ].
So the zero set is 3 sin u + sin v = 0, which reproduces KS eq 43 (R1-survey-A §3.3). This also confirms the
survey's transcription of P(z₁,z₂) = 1 − z₁/3 + z₂²/3 − z₁z₂² up to the sign convention.
Read aloud: e to the minus i u times f of x equals minus two i times (sine u plus one third sine v); u is (xi-one over
two plus xi-two) x, v is (xi-one over two minus xi-two) x.

**A.2 The phase function and exact counting [algebra; one hypothesis].** **[SUPERSEDED by §8.1 — H-T is impossible; see there.]**
Hypothesis H-T: P ≠ 0 on the closed torus 𝕋ⁿ. I expect "strict" Lee-Yang to give this, but have not checked
**[PENDING-EXTRACTION]**.
Under H-T, P has no zeros in the closed polydisk in each variable separately, so arg P(e^{iθ}) has winding 0 around
every cycle of the torus. It is therefore a bounded, continuous, single-valued function A(θ) on 𝕋ⁿ.
Define the phase
Θ(x) = (ξ·ℓ)x/2 − A(ξx) + c₀, chosen so that g(x) = |P(e^{iξx})| · sin Θ(x).
Read aloud: capital theta of x equals xi dot ell times x over two, minus capital A of xi x (the bounded argument of P
along the line), plus a constant c-nought; g of x equals the modulus of P times sine of capital theta of x.
Zeros of g are exactly the points where Θ(x) ∈ πℤ (pi times the integers). So for an interval I = [a, b] (counted
with multiplicity):
N(I) = #{k ∈ ℤ : Θ(a) < kπ ≤ Θ(b)} if Θ is monotone on I.
If Θ is not monotone, N(I) is the crossing count. Read aloud: N of I (the number of zeros in I) equals the number of
integers k with capital-theta of a less than k pi, and k pi at most capital-theta of b.
Engine consequence: the unwrapped phase gives an **independent count** that the root list must match window by
window.

**A.3 Density and the 1-D counting error [algebra, under H-T].** **[Conclusion survives; hypothesis replaced — see §8.1.]** From A.2,
N([x₀−r, x₀+r]) = ρ·2r + O(1), with ρ = (ξ·ℓ)/(2π).
Read aloud: the number of zeros in the interval from x-nought minus r to x-nought plus r equals rho times two r, plus
a bounded term; rho (the density) equals xi dot ell over two pi.
Explicitly, |E| ≤ 1 + osc(A)/π, where osc(A) is the oscillation of A, sup A minus inf A.
For the lasso, ρ = (ξ₁ + 2ξ₂)/(2π). This **derives** the density that R1-survey-A §5.2 flagged as an inference.
So in d = 1, **θ = 0: the counting error is bounded** under H-T. I have not seen this stated in a source. It may be
known and is probably elementary. It is a gate, not a result.

**A.4 Root finding [algorithm].**
- Grid step h ≤ π/(4 Θ′_max), where Θ′_max ≤ (ξ·ℓ)/2 + |ξ|·sup|∇A|. The sup comes from sampling ∇A on a fine torus
  grid.
- Bracket the sign changes of g and refine with Brent's method to |δx| ≤ 1e−12.
- For the lasso, the guaranteed brackets are I_k = [(π/2 + (k−1)π)/a, (π/2 + kπ)/a], with a = ξ₁/2 + ξ₂. At those
  endpoints 3 sin u = ±3 > |sin v|, so each I_k holds at least one zero [algebra].
- Certify each window: (i) the bracket count equals the phase-crossing count of A.2; (ii) |g′(x*)| > τ at each root
  (simplicity), with τ logged.
- A mismatch is a hard failure, never smoothed over.

**A.5 Real-rootedness verification [algebra + algorithm].** f is an exponential polynomial whose frequencies
ξ·k span width ξ·ℓ. Its zeros lie in a horizontal strip |Im z| ≤ H, with H found where one term dominates the rest.
- Run the argument principle on the rectangle [a, b] × [−H, H] to get the total zero count Z_tot.
- Real-rootedness in the window means Z_tot = N_real([a, b]).
- Do this on ≥ 20 windows, including windows far out (|x| ~ 1e6).
This is a numerical certificate per window, not a proof. The proof is KS Thm 1.

**A.6 Precision [algebra].** At |x| ≤ 1e6 the phases ξ_j x are about 1e6 rad. Double-precision phase error is then
about 1e6 · 1.1e−16 ≈ 1e−10 rad, which is fine. Below |x| ~ 1e8, plain float64 is adequate. Above that, reduce
ξ_j x mod 2π in extended precision (mpmath) first. Near-coincident root pairs (gap < 1e−6, possible only in non-strict
cases) are re-solved in mpmath at 50 digits.

### B. AKKV d = 2 sets: algorithm (structure derived; concrete X pending)

**B.1 Lift to the torus [algebra from A4].** Write Λ = {x ∈ ℝ² : Lx mod ℤⁿ ∈ X(𝕋)}, where X(𝕋) = X ∩ 𝕋ⁿ in
angle coordinates t ∈ (ℝ/ℤ)ⁿ.
Read aloud: capital Lambda is the set of x in R-two such that L x, taken mod the integer lattice, lies in X of the
torus.
Generically X(𝕋) has real dimension n − d and the leaf {Lx} has dimension d inside the n-torus, so they meet in
isolated points.
**Algorithm:**
1. Let ν₁,…,ν_{n−d} span the orthogonal complement of col(L), the column space of L.
2. For each m ∈ ℤⁿ whose projection onto col(L) lands in the target box, solve
   ν_i · (t + m) = 0, i = 1…n−d, for t ∈ X(𝕋).
3. Map back with x = L⁺(t + m), where L⁺ is the pseudo-inverse.
Read aloud: nu-i dot (t plus m) equals zero for i from one to n minus d; x equals L-plus (the pseudo-inverse of L)
times t plus m.
For n = 3, d = 2, X(𝕋) is a real curve, so each m needs only a **1-D root find** along the parametrized curve, with
certification as in A.4. This is the FQ analogue of cut-and-project, with "the curve X(𝕋)" in place of "the window".
The existing `calculations/divisor-window-diffraction/fib_cut_project.py` lattice-enumeration loop is reusable for the
m-loop (R1-survey-C).

**B.2 Density [algebra + transversality heuristic; conjecture until checked].** **[Now confirmed — see §8.2.]** Let
c_J be the coefficients of the homology class [X(𝕋)] ∈ H_{n−d}(𝕋ⁿ) in the basis dual to the coordinate d-planes
J ⊂ {1…n}, |J| = d. The equidistributed irrational leaf then gives
ρ = Σ_{|J|=d} c_J · det L_J.
Read aloud: rho equals the sum over d-element index sets J of c-J (the class coefficient) times the determinant of L-J
(the d-by-d minor of L on rows J).
The d = 1 case reduces to A.3: c_j = ℓ_j (the degree of P in z_j), and with L = ξ/2π the formula gives
ρ = ξ·ℓ/2π [algebra]. The positivity of the minors (A4) is what makes every term add with the same sign.
**[PENDING-EXTRACTION]:** compare with AKKV's own density statement. If it differs, theirs governs and this step is
withdrawn.

**B.3 Concrete X [GAP].** **[Closed — see §8.2.]** I do not know a verified strict Lee-Yang curve in (P¹)³, and I will
not invent one. The engine takes X from the AKKV/EL extraction (their worked example). Control case available now
[algebra]: the product of two KS sets, Λ₁ × Λ₂ ⊂ ℝ². μ₁ ⊗ μ₂ is an FQ because the transform factorizes, and it is
Delone. Its L is block-diagonal, so some minors are 0: it is not "strict" in the A4 sense. Use it as a control, not a
target.

**B.4 Certification [algorithm].**
(i) Each solved t: the Newton/Kantorovich (or Krawczyk interval) test certifies a unique root in a ball.
(ii) Completeness per m: the crossing count along X(𝕋) from the unwrapped ν·t phase, as in A.2.
(iii) Global: the count in a box must match ρ·area within the expected E bound.
(iv) Delone check: the minimum pairwise distance and the covering radius on the sample are both logged.

### C. Gates with known answers

| gate | known answer | source / status |
|---|---|---|
| G1 Poisson, ℤ and ℤ², Gaussian f | Σ f̂(n) = Σ f(n) to ≤ 1e−14 | standard |
| G2 Lasso zero set | 3 sin u + sin v = 0; simple, real, symmetric; ≥ 1 zero in every I_k | KS eq 43; A.1, A.4 [algebra] |
| G3 Lasso density | ρ = (ξ₁ + 2ξ₂)/2π; with b = (2,3), ρ = (ln 2 + 2 ln 3)/2π | A.3 [algebra] |
| G4 1-D bounded error | max over x₀, r of \|E\| ≤ 1 + osc(A)/π, flat in r (θ = 0) | A.3 [algebra, under H-T] **[bound restated in §8.1]** |
| G5 KS summation formula (eq 27) with Gaussian h | LHS = RHS, using c_P(k) from eq 42 | KS; the Gaussian goes beyond C₀^∞, so first use a C₀^∞ bump, then Gaussian as a convergence check |
| G6 Rational ξ₁/ξ₂ | zero set periodic | KS Thm 2 remark |
| G7 ℤ² ball count | exact by exhaustive count; I recall N(10) = 317, N(100) = 31417, N(1000) = 3141549 | [recall] — the calculator's own count is the truth |
| G8 RMS estimator on ℤ² with random centres | slope (d−1)/2 = 1/2 (Kendall-type mean-square result) | [recall] |
| G9 Poisson point process, d = 2 | RMS slope d/2 = 1 (variance ∝ area) | standard **[diagnosis of the dry-run failure in §8.4]** |
| G10 Fibonacci model set (1-D) | bounded discrepancy (balanced Sturmian word): θ = 0, **although not an FQ** | [recall]; shows θ alone does not separate FQ from model sets |

### D. The counting error and θ: exact definitions and estimator

**D.1 Definitions.** For centre x₀ ∈ ℝ^d and radius r:
N(x₀, r) = Σ_{λ∈Λ, |λ−x₀| ≤ r} a_λ   (a_λ = 1 for unit mass)
E(x₀, r) = N(x₀, r) − ρ ω_d r^d
Read aloud: N of x-nought and r equals the sum, over lambda in capital Lambda within distance r of x-nought, of a-lambda
(the mass); E of x-nought and r equals N minus rho times omega-d (the volume of the unit ball in d dimensions) times r
to the d.
There are two exponents, and they are never merged:
θ_max = inf{θ : sup_{x₀} |E(x₀, r)| = O(r^θ)}
θ_rms = inf{θ : ⟨E(x₀, r)²⟩_{x₀}^{1/2} = O(r^θ)}
Read aloud: theta-max is the infimum of theta such that the supremum over centres of the absolute error is big-O of r
to the theta; theta-rms is the same with the root-mean-square over centres (the angle brackets mean the average over
x-nought).
Which one EL's θ is, the definition of their exponent, and whether "<" is strict: **[PENDING-EXTRACTION]**
**[closed in §8.3]**.

**D.2 Why θ_rms should be (d−1)/2 [algebra, conditional].** Formally,
E(x₀, r) ≈ Σ_{ξ≠0} c_ξ e^{2πiξ·x₀} 1̂_{B_r}(ξ).
Read aloud: E approximately equals the sum over nonzero xi of c-xi times e to the two pi i, xi dot x-nought, times
one-hat of B-r at xi (the Fourier transform of the ball's indicator).
This needs a smoothing argument, and that is the conditional part. Averaging over x₀ (almost periodicity, A5) gives
⟨E²⟩ = Σ_{ξ≠0} |c_ξ|² |1̂_{B_r}(ξ)|², with |1̂_{B_r}(ξ)|² ≍ r^{d−1} |ξ|^{−(d+1)} on average over directions/oscillation.
Read aloud: the mean square of E equals the sum over nonzero xi of the squared modulus of c-xi times the squared
modulus of one-hat of B-r at xi; that last factor is comparable to r to the d minus one, times the modulus of xi to the
minus (d plus one).
Stealthiness (no ξ near 0) controls small |ξ|. **Convergence at large |ξ| needs Σ|c_ξ|² |ξ|^{−(d+1)} < ∞**, and
tempered |μ̂| alone does not guarantee it: that is the gap in this step. If it converges, θ_rms = (d−1)/2.
**[Convergence gap narrowed in §8.3.]**

**D.3 Estimator protocol.** **[Made run-ready in §8.5.]**
1. **Density:** use the exact ρ (A.3 / B.2), not a fit. A density error δρ adds δρ ω_d r^d, which swamps r^θ unless
   δρ < r^{θ−d}. If ρ is only known empirically, report the δρ budget and the r-range where it is safe.
2. **Centres:** M random x₀ uniform in [0, B]^d with B ≫ R_max (almost periodicity makes this sample the hull).
   M ∈ {10, 100, 1000}, reported separately, because a sup over a finite sample underestimates θ_max.
3. **Radii:** dyadic blocks [R/2, R], R = R_min·2^k. Within a block, compute the **exact** sup over r of |E(x₀, r)| by
   sorting the distances |λ − x₀|. E jumps only at those values, so the sup sits at a jump, evaluated just before and
   after. RMS: average E² over r uniform in the block (exact piecewise-polynomial integral).
4. **Statistics:** M(R) = max_{x₀} sup_{r∈[R/2,R]} |E| and V(R) = ⟨E²⟩. Slopes come from OLS of log M and ½ log V
   against log R.
   - Report local slopes per adjacent pair of blocks. A stable plateau across ≥ 3 blocks is required before quoting
     a θ.
   - Error bars by bootstrap over centres (≥ 1000 resamples) plus window-sensitivity spread (drop the first / last
     block).
   - Log factors (Gauss-circle style r^{1/2} log^k r) show up as a drifting local slope. Report the drift; do not fit
     it away.
5. **Boundary precision:** a root error δx miscounts about ρ·surface·δx ≈ r^{d−1}δx points. With δx ≤ 1e−10 and
   r ≤ 1e4 this is < 1e−5, negligible.
6. **Budget (d = 2):** ρ ~ O(1), R_max ~ 2000 gives ~1e7 points. Feasible with B.1 (one 1-D solve per m).

### E. What would be new (all [conjecture] until run)

- **Not new:** θ = 0 in d = 1 (A.3; elementary). θ_rms = (d−1)/2 (D.2; a short consequence of A5 if convergence
  holds, and likely in EL or the hyperuniformity literature).
- **The real question is θ_max.** For ℤ^d the exponent is set by arithmetic: for d ≥ 5 the error is of exact order
  r^{d−2} [recall], from many lattice vectors sharing a length. That is between EL's bounds. For irrational quadratic
  forms (Bentkus-Götze; Götze) [recall], the r^{d−2} term drops to o(r^{d−2}) because the coincidences break.
  AKKV spectra {L^t k} with ℚ-independent L have no such coincidences. Hence:
  - **C1 [conjecture]:** for AKKV sets with generic L, θ_max = (d−1)/2. EL's lower bound would then be sharp, unlike
    lattices in d ≥ 4.
  - **C2 [conjecture]:** θ_max depends on the Diophantine type of L (badly approximable vs Liouville-like minors), not
    on the degree of X. Degree enters ρ and the c_ξ, which scale constants, not the |1̂_{B_r}| decay.
  - **C3 [conjecture, rival]:** θ_max depends only on d.
  Data in d = 2 can separate C2 from C3. It cannot prove C1, because even ℤ² (the Gauss circle problem) is unproved
  at 1/2. A measured θ_max is evidence for a conjecture, never a theorem.
- **Note:** in d = 2 and d = 3, (d−1)/2 and the lattice value coincide (1/2; 1), so the lattice contrast first shows
  in **d = 4** (2 vs 3/2). d = 4 is the decisive but expensive stretch (N ~ r⁴).

---

## 4. Register

| result | register |
|---|---|
| A.1 real form, lasso ⇒ KS eq 43 | rigorous-pending (algebra; becomes rigorous when G2 passes) |
| A.3 ρ = ξ·ℓ/2π and bounded 1-D error under H-T | rigorous-pending (algebra under H-T; G3, G4) |
| B.2 density formula | interpretive/heuristic until it matches AKKV or a run |
| D.2 θ_rms = (d−1)/2 | conditional derivation (convergence gap); numerical test G8 + target |
| C1-C3 | conjectures |

No result here is Alignment-interpretive. Nothing in this item touches the substrate reading.
**[Register updated in §8.6.]**

## 5. EQUATIONS.md

No rows are touched. There is no FQ, crystalline-measure or Poisson-summation row (`content/EQUATIONS.md:317` is the
gravitational Poisson equation, unrelated). **Proposal: none now.** If Chazz decides FQ enters the corpus (Q1), the
candidates are a B360 rigorous row for the KS summation formula and a vocabulary translation row
"Fourier quasicrystal ↔ crystalline measure with |μ|, |μ̂| tempered", kept distinct from vocabulary.md:303
(model-set "quasicrystalline order").

## 6. Gaps (questions for Chazz, or for the extraction)

- **Q1 (Chazz):** is FQ work pure mathematics outside canon, or tied to a context? Under the projector-context rule
  (`calculations/README.md:49-71`) a tie needs a named context. The FQ spectrum module L^t ℤⁿ is an additive semigroup
  of log-frequencies with no divisor/sub-cycle structure (no V_m = m·ℤ_N analogue). Whether it is "the context's own
  cycle" is a theory call I will not make.
- **Q2 (Chazz):** treat Wei 2610.10652 (unrefereed) as settled for planning, or as a target to verify?
- **Q3 (extraction):** the definition of "strict" Lee-Yang. Does it imply H-T (P ≠ 0 on 𝕋ⁿ)? A.3/G4 depend on it.
  **[Answered NO, and H-T was the wrong condition — §8.1.]**
- **Q4 (extraction):** a concrete strict Lee-Yang X ⊂ (P¹)³ for d = 2, and AKKV's density formula (to confirm or
  withdraw B.2). The definition of var(k). **[Closed — §8.2.]**
- **Q5 (extraction):** EL's exact theorem: which exponent (sup or mean), strict or non-strict inequalities,
  hypotheses (unit mass? Delone?). **[Closed — §8.3.]**
- **Q6:** Guinand atoms at n vs √n (survey A flag). It does not affect this engine, but blocks gate use.
- **Q7:** the convergence of Σ|c_ξ|²|ξ|^{−(d+1)} for AKKV sets (D.2). Open in my reading. **[Narrowed — §8.3.]**

## 7. Setup for the calculator

**[Superseded by the run-ready protocol in §8.5.]**

**Phase 1 (gates, now):** G1-G4, G6-G10 on the KS lasso with b = (2, 3), ℤ², Poisson process and Fibonacci. G5 after
the eq 42 coefficients are rechecked against the PDF.

**Phase 2 (the one falsifiable question):** for AKKV d = 2 sets (X from the extraction), is θ_max equal to θ_rms = 1/2
independent of L (C1/C3)? Or does it move with L's Diophantine type (C2)?
- **Ground truth:**
  - ℤ²: RMS slope 1/2 (G8); exhaustive N(r).
  - Lasso: θ = 0 (G4).
  - Poisson process: RMS slope 1 (G9).
  - The estimator must reproduce all three first.
- **Design:** ≥ 3 choices of L (badly approximable minors, e.g. quadratic irrationals; generic random; near-rational
  Liouville-like). One X, then a second X of higher degree. M = 1000 centres, R up to ~2000. Local-slope plateaus with
  bootstrap bars.
- **Refutes C1:** a stable θ_max plateau ≥ 1/2 + 0.1, outside the bars, for a generic L.
- **Refutes C2:** θ_max agreeing within the bars across all L types.
- **Refutes C3:** θ_max differing between L types with non-overlapping bars on a stable plateau.
- **Refutes D.2:** an RMS slope ≠ 1/2 outside the bars.

---

## 8. Addendum — fix forward after the #7 extraction and the #10 dry run (2026-10-26, second pass)

Inputs added: `files/R1-extraction.md` (AKKV §2, EL pp 1-9, read as page images by literature-2),
`files/fq-engine-dryrun.txt`, `files/notes-2314.md` (the calculator's Q3 finding).

### 8.1 Q3 / H-T was wrong: the correct phase function [algebra]

**The error.** H-T ("P ≠ 0 on the closed torus") cannot hold. f(x) = P(e^{iξx}) is P restricted to the line ξx in
the torus, so the FQ support **is** the set where that line meets {P = 0} ∩ 𝕋ⁿ. If P had no zeros on 𝕋ⁿ, there
would be no support. The calculator measured min|P| = 0 on a 2001² torus grid (dryrun:12). My A.2 conflated g with
|P|·sin Θ. Since g is real, g = ±|P| and carries no separate phase. A.2's Θ (built from arg P) is undefined at the
zeros it was meant to count.

**The fix: split P into a half and its reflection.**
For the lasso, take p(z) = 1 − z₁/3. Then η z^ℓ p^ι(z) = −z₁z₂²(1 − 1/(3z₁)) = −z₁z₂² + z₂²/3, and so
P(z) = p(z) + η z^ℓ p^ι(z).
Read aloud: P of z equals p of z plus eta times z to the ell times p-iota of z (p with each variable inverted).
On the torus, put θ = ξx and u = ℓ·θ/2 = (ξ₁/2 + ξ₂)x. Then η = −1 and p^ι = conj p, which give
e^{−iu} P = e^{−iu} p − conj(e^{−iu} p) = 2i · Im(e^{−iu} p).
Read aloud: e to the minus i u times P equals e to the minus i u times p, minus its complex conjugate, which is two i
times the imaginary part of e to the minus i u times p.
So the zeros are where Θ_p(x) ∈ πℤ, with
Θ_p(x) = u(x) − arg p(e^{iξx}) = (ξ·ℓ/2)x − arg(1 − e^{iξ₁x}/3).
Read aloud: capital theta sub p of x equals xi dot ell over two times x, minus the argument of one minus e to the i
xi-one x over three.
This Θ_p is well defined everywhere because **p ≠ 0 on the closed polydisk**: |z₁/3| ≤ 1/3 < 1. That is the
condition H-T should have been.

**The operative conditions (replacing H-T).**
- (H1) P = p + η z^ℓ p^ι, with p ≠ 0 on the closed polydisk 𝔻̄ⁿ. Then arg p is single-valued and bounded on 𝕋ⁿ.
- (H2) Θ_p′ > 0, i.e. Θ_p is monotone. Then every zero is simple and the count is exact.

**Lasso check of H2 [algebra].** Let c = 1/3. Then d arg(1 − c e^{iα})/dα = (c² − c cos α)/(1 − 2c cos α + c²),
which ranges over [−1/2, 1/4]. So
Θ_p′ ∈ [a − ξ₁/4, a + ξ₁/2] = [1.2719, 1.7918] > 0, with a = ξ₁/2 + ξ₂ = 1.44519.
Read aloud: capital theta sub p prime lies between a minus xi-one over four and a plus xi-one over two.
The calculator used a different but equivalent phase, Θ_c = arg(3e^{iu} + e^{iv}), and found Θ_c′ ∈ [0.896, 2.544]
(dryrun:10). Both phases have the same zero crossings and both are monotone. Different phase functions can share a
crossing set, so the ranges need not agree. Their **averages agree** (both equal a = πρ).

**A.3 restated [algebra, under H1+H2].** For I = [x₀−r, x₀+r]:
N(I) = (Θ_p(x₀+r) − Θ_p(x₀−r))/π + δ, with |δ| ≤ 1
and
Θ_p(x₀+r) − Θ_p(x₀−r) = 2πρr − [arg p(x₀+r) − arg p(x₀−r)].
Hence
|E| ≤ 1 + osc(arg p)/π, where ρ = ξ·ℓ/2π is unchanged.
For the lasso, osc arg(1 − e^{iα}/3) = 2 arcsin(1/3), so |E| ≤ 1 + 2 arcsin(1/3)/π = 1.21635.
Read aloud: the modulus of E is at most one plus two arcsine of one third over pi.
The dry run measured max|E| = 1.212268, flat from r = 1 to 16384 (dryrun:56). This is the bound in the
calculator's G4, so G4 is now matched to a correct derivation.
- **Gap G-H1 (new):** I have not shown that every Lee-Yang P admits a split P = p + η z^ℓ p^ι with p zero-free on
  𝔻̄ⁿ. For a general KS set, fall back on the empirical route: the calculator's own Θ, plus A.5 argument-principle
  certification. The lasso does admit the split.

### 8.2 B.2 density confirmed; concrete X available [given + numerical]

**Density.** AKKV Thm 2.6(1) (extraction:43) states c₀ = Σ_{|I|=d} L_I d_I, with d_I the multidegree. This is B.2
with c_J = d_J. **B.2 is confirmed by the source** and no longer a heuristic.
For Ex 1.3, the minors are 1, √2, √3, so c₀ = 1 + √2 + √3 = 4.14626. The calculator counted 4.14628 (relative
difference 4e−6; notes-2314).

**Concrete X.** AKKV Ex 1.3 (extraction:55-61) supplies a concrete curve with an explicit parametrization; B.3's gap
is closed. var(k) is the number of sign changes in k (Def 2.1), and the spectrum is {L^t k : var(k) < d}.
The 2-D summation formula (Sec 7 eq 9 coefficients) holds to 4e−16 for three L (notes-2314).

### 8.3 What EL actually proves: D.1/D.2 reconciled [given; my reading of the extraction]

**My earlier worry was unfounded.** EL Fig 3's slope 1.52889 is the slope of ∫₀^R |Err| dr, so the mean |Err| (over
r, centre fixed at 0) grows like R^{0.53}. That is **consistent** with θ_rms = 1/2, not a contradiction. The calculator
reproduced s = 1.507 (notes-2314).

EL quantities by kind (all d = 2 unless noted):

| kind | EL statement (extraction:79-91) | which of my exponents |
|---|---|---|
| proved upper, sup over r, centre 0 | Thm 1.1: O(r^{1−1/(2P−1)}); Cor 1.1: O(r^{N/(N+1)}) | bounds θ_max at one centre |
| proved upper, r-averaged | Thm 1.3 (uniformly discrete): (1/R)∫₀^R \|Err\| dr = O(R^{1/2} + R^{(3N−4)/(3N−1)}) | a third exponent θ_avg-r (radial average) |
| proved lower | Thm 1.4: Err = Ω(r^{1/2}), via a radial L² mean | θ_max ≥ 1/2 at every FQ in ℝ² |
| conjectured | ℝ^d: Ω(r^{(d−1)/2}) | — |
| open (their question) | is there a uniformly discrete FQ in ℝ² with limsup \|Err\|/r^{1/2} < ∞? (∞ for shifted ℤ²) | θ_max = 1/2 *with no log* |
| prior (AKKV Thm 2.9) | sup_x \|N_R(x) − c₀ Vol B_R\| = O(R^{d−1}) | θ_max ≤ d−1 over all centres |

**Survey A6 corrected.** "(d−1)/2 < θ < d−1" was the abstract's gloss. What is proved in d = 2 is a lower bound
Ω(r^{1/2}) and upper bounds that depend on growth rates.

**Proved window for AKKV Ex 1.3 [algebra on given theorems].** The spectrum has n = 3, so #(S ∩ B_r) = O(r³)
(AKKV Thm 2.6(2)), i.e. N = 3. Cor 1.1 then gives Err = O(r^{3/4}). Thm 1.4 gives Ω(r^{1/2}). Hence, at centre 0,
1/2 ≤ θ_max(Ex 1.3) ≤ 3/4.
Read aloud: one half is at most theta-max of Example 1.3, which is at most three quarters.
For the radial average, Thm 1.3 with N = 3 gives exponent ≤ max(1/2, 5/8) = 5/8.
Caveat: Cor 1.1's hypotheses beyond the spectrum rate were not in the extraction. If it needs more than the rate,
the 3/4 is conditional.

**Q7 (convergence of Σ|c_ξ|²|ξ|^{−3}) narrowed, not closed.** EL Thm 1.2 gives Σ_{|s|≤r} |c_s|² = c₀πr² + O(r^{2/3}).
Summation by parts then gives Σ |c_s|² |s|^{−3} over |s| ≥ 1 ≍ ∫ r^{−3} d(c₀πr²) < ∞ [algebra]. So the large-|ξ| tail
**converges**.
The remaining gap is small |ξ|. Stealthy means a neighbourhood of 0 is empty. But AKKV spectra {L^t k} are dense in
directions, and |c_ξ| ≤ c₀ need not be small near 0. So "stealthy" must mean an empty ball around 0. AKKV Thm 2.9
says stealthy hyperuniform, but the radius was not extracted.
- **Gap G-Q7′:** if there is a ball of radius κ > 0 with no spectrum except 0, then D.2 gives θ_rms = 1/2
  [conditional derivation]. Otherwise the c_ξ near 0 can push the RMS above r^{1/2}.

### 8.4 G9 failure diagnosis [algebra]

The dry run's Poisson control gave RMS slopes 1.0-1.3 (dryrun:85). Two effects push the slope up:
- **Overlapping centres in one realisation** make the M samples correlated (the calculator's own diagnosis).
- **Density error (D.3 item 1).** With the intensity ρ as the subtracted density, one realisation's empirical
  density differs by δρ ~ ρ/√(ρ|box|). This adds δρ·πr², so the slope drifts toward 2 at large r.
G9b (independent realisations, one centre each) removes both. If G9b passes, the estimator is sound and G9 records a
known bias, not a defect. The same effect is the reason the FQ runs must subtract the **exact** c₀, never a fitted
density.

### 8.5 Phase-2 θ-estimation protocol (run-ready, pre-registered) — **[SUPERSEDED by §8.7, item #15]**

**Sets.**
- S1 = AKKV Ex 1.3, L = (1, √2, √3) minors.
- S2 = the dry run's "generic" L (seed 20261026; p = 1.680395425858, q = 1.444338754065).
- S3 = EL Ex 1 L (extraction:97), with c₀ = 0.17326. Rescale x by c₀^{−1/2} so the density is comparable (≈ 1);
  report the rescaled and unscaled results.
- S4 (Diophantine probe) = L with p = 1 + 10^{−4}·(√2 − 1) and q = √3. The third row is near-rational in one
  direction. Same X.
- Controls on the identical pipeline: ℤ² (G7/G8), shifted ℤ² by (√2, √3)/10, G9b Poisson, the product of two
  lasso sets (B.3).

**Subtracted density.** Exact c₀ = Σ L_I d_I. Never fitted.

**Centres.**
- M ∈ {1 (origin, EL's convention), 10, 100, 1000}.
- Uniform in [−B, B]² with B = 10⁴; points generated in [−B − R_max, B + R_max]². If generation is the bottleneck,
  use B = 4·R_max and log it.
- Bootstrap over centres: 1000 resamples.

**Radii.** Dyadic blocks [R/2, R], with R = 8, 16, …, R_max = 2048 (stretch 4096).

**Per (centre, block), exact:**
- sup|E|, by sorting distances and evaluating just before and after each jump;
- mean E² over r;
- mean |E| over r.

**Four reported exponents, never merged** (local slopes per adjacent block pair, plus OLS over the last 4 blocks):
1. θ_max^{(M)}: slope of log max_{x₀} sup_r |E| against log R, per M.
2. θ_rms: slope of ½ log ⟨E²⟩_{x₀,r}.
3. θ_avg-r (EL Thm 1.3 quantity): slope of log (1/R)∫₀^R |E(0,r)| dr. The S1 ground truth is s − 1 ≈ 0.53 / 0.507.
4. The EL open-question statistic: K(R) = max_{x₀} sup_{r ≤ R} |E| / r^{1/2}. Is it flat (bounded) or growing
   (like log^a R)? Fit K against log R. Report the slope b, with a bootstrap bar.

**Pre-registered predictions (from §3.E and §8.3).**
- θ_rms(S1-S3) = 0.50 ± 0.05 (conditional on G-Q7′).
- 0.5 ≤ θ_max ≤ 0.75 at the origin (proved window). A local slope outside [0.45, 0.80] on a stable 3-block plateau
  is an **engine fault** before it is a finding.
- θ_avg-r(S1) ≈ 0.53 (EL Fig 3).

**Decision rules (the one falsifiable question: does θ_max move with L?).**
- C1 holds in evidence if θ_max^{(1000)} for S1-S3 sits on a plateau in [0.45, 0.60] with overlapping bars.
- C1 is refuted if a stable plateau sits ≥ 0.60 outside the bars for a generic L.
- C2 is supported (and C3 refuted) if S4 vs S1 differ with non-overlapping bars on stable plateaus. Otherwise C2
  gets no support at this R_max. Report "no detectable L-dependence up to R = 2048", not "C3 proved".
- The EL question gets evidence only, never a proof. b ≈ 0 within the bars over ≥ 4 blocks supports "bounded". b > 0
  supports "unbounded, log growth". For shifted ℤ², the control must show b > 0, since EL say the ratio is infinite
  there. If the ℤ² control shows b ≈ 0 at this R_max, the statistic has **no resolving power**, and the S1-S3 result
  is reported as inconclusive.

**Kill conditions (any one invalidates the run).**
- The A1-A2 residual checks fail.
- The count in [−50, 50]² differs from c₀·area by more than 3× the measured max|E| at R = 50.
- The G7/G8/G9b/G10 controls fail on the same code path.

### 8.6 Register update

| result | register now |
|---|---|
| A.1 lasso real form ⇒ KS eq 43 | rigorous (algebra + G2a-f pass, dryrun:13-38) |
| §8.1 split phase Θ_p, bound \|E\| ≤ 1 + 2 arcsin(1/3)/π for the lasso | rigorous (algebra + G4 pass, dryrun:56) |
| §8.1 split for general Lee-Yang P | open (G-H1) |
| B.2 / AKKV density c₀ = Σ L_I d_I | rigorous (given, AKKV Thm 2.6(1) + count to 4e−6) |
| 1/2 ≤ θ_max(Ex 1.3, centre 0) ≤ 3/4 | derived from given EL theorems (Cor 1.1 hypotheses partly unread) |
| θ_rms = 1/2 | conditional (G-Q7′) |
| C1-C3, EL boundedness | conjectures; Phase 2 gives evidence only |

**EQUATIONS.md: unchanged** (§5 stands). Gaps for Chazz unchanged: Q1, Q2.
New technical gaps: G-H1 and G-Q7′. Q3 is closed (wrong question). Q4 and Q5 are closed.

---

## 8.7 Phase-2 protocol, revision 2 (item #15, 2026-10-27) — SUPERSEDES §8.5

(The lead's brief calls this "sec 8.6". §8.6 already holds the register update, so it is numbered 8.7.) It answers
files/R1-adversary.md objections 1-8, each cited as [obj n]. Tags as before: [given] / [algebra] / [recall] /
[conjecture]. Run data cited from wt/calculations/fq-engine/run-2026-10-26.txt as run:N.

### 8.7.1 Why the target moves from the exponent to the constant

θ_rms is already measured: slope 0.50 ± 0.003 on ex1.3, generic and EL-ex1 (run:161-215, #10 done note), and EL
believe the exponent is 1/2 [given, extraction:90]. θ_max is not quotable at R ≤ 2048 [obj 1-2]. In d = 2 the
derivation's own §3.E predicts no L-dependence in the exponent [obj 4].

Arithmetic in d = 2 lives in the **constant** of the mean square. EL Thm 1.4 gives that constant only as a **lower
bound** [given, extraction:84]. So the primary question becomes two questions: is that bound an equality, and does the
spectrum predict the error's mean square **block by block** for each L?

### 8.7.2 Derivation: the spectral prediction of the mean square [algebra, formal]

**Step 1 [given, AKKV Def 1.1 / EL setup].** For Schwartz f:
Σ_{λ∈Λ} f̂(λ) = Σ_s c_s f(s).
Read aloud: the sum over lambda in capital Lambda of f-hat at lambda equals the sum over spectrum points s of c-s
times f at s.

**Step 2 [algebra, formal: a disk indicator is not Schwartz].** Choose f with f̂ = 1_{B_r(x₀)}, the indicator of the
disk of radius r about x₀. Then
f(s) = e^{2πi s·x₀} r J₁(2πr|s|)/|s|,
where J₁ is the Bessel function of the first kind, order one. The s = 0 term is c₀πr². Hence
E(x₀, r) = r Σ_{s≠0} c_s e^{2πi s·x₀} J₁(2πr|s|)/|s|.
Read aloud: E of x-nought and r equals r times the sum over nonzero s of c-s, times e to the two pi i, s dot x-nought,
times J-one of two pi r times the modulus of s, all over the modulus of s.
This is the FQ analogue of Hardy's identity for the circle problem. It converges only conditionally, and I have not
done the smoothing argument; that is gap G-S2.

**Step 3 [algebra: large-argument form].** Use
J₁(z) ≈ (2/(πz))^{1/2} cos(z − 3π/4)
and EL's normalisation Nerr = r^{−1/2}E. Then
Nerr(x₀, r) ≈ (1/π) Σ_{s≠0} c_s e^{2πi s·x₀} |s|^{−3/2} cos(2πr|s| − 3π/4).
Read aloud: Nerr equals one over pi times the sum over nonzero s of c-s, times the phase factor, times the modulus of s
to the minus three halves, times cosine of (two pi r times the modulus of s, minus three pi over four).

**Step 4 [algebra: centre 0, grouped by radius].** At x₀ = 0, group the terms by radius γ = |s| and use EL's
l(γ) = Σ_{|s|=γ} c_s.
The measure is real, so c_{−s} = conj(c_s); since −s has the same radius, l(γ) is real. Then
Nerr(0, r) ≈ (1/π) Σ_γ l(γ) γ^{−3/2} cos(2πγr − 3π/4).
Read aloud: Nerr at the origin equals one over pi times the sum over radii gamma of l of gamma, times gamma to the minus
three halves, times cosine of (two pi gamma r minus three pi over four).

**Step 5 [algebra: block mean].** Take a radius block B = [R/2, R]. The measured statistic is
Meas₀(B) = ⟨Nerr(0, r)²⟩_{r∈B}.
The predicted one is
Pred₀(B) = (1/π²) Σ_{γ,γ′} l(γ) l(γ′) (γγ′)^{−3/2} ⟨cos(2πγr − 3π/4) cos(2πγ′r − 3π/4)⟩_{r∈B}.
Read aloud: Pred-zero of B equals one over pi squared, times the double sum over radii gamma and gamma-prime of l of
gamma times l of gamma-prime, times (gamma times gamma-prime) to the minus three halves, times the block average of the
product of the two cosines.
The block average of the cosine product is closed-form (elementary integrals of cos). Pairs with |γ − γ′| ≪ 1/R add
coherently; pairs with |γ − γ′| ≫ 1/R average to zero. **Arithmetic therefore enters through which radii lie within
~1/R of each other.**

**Step 6 [algebra: the limit].** As R → ∞ only γ = γ′ survives, with ⟨cos²⟩ = 1/2:
lim Meas₀ = (1/(2π²)) Σ_γ l(γ)²/γ³ =: C₀(L).
Read aloud: C-zero of L is defined as one over two pi squared, times the sum over radii gamma of l of gamma squared,
over gamma cubed.
This is **exactly EL Thm 1.4's lower bound** [given, extraction:84]. The heuristic says the bound is an **equality**.
- For ℤ² that is Cramér's mean-square theorem for the circle problem [recall: Cramér 1922; verify]. Check of
  variables [algebra]: Cramér, in x = r², reads (1/X)∫₀^X P(x)² dx ~ (S/(3π²)) X^{1/2}, with S = Σ r₂(n)²/n^{3/2}.
  Because P² ≈ x^{1/2}·(almost-periodic in √x), averaging x^{1/2} over [0, X] gives the factor 2/3, so the r-variable
  mean is m = S/(2π²) = C₀(ℤ²). Consistent.
  Read aloud: S equals the sum over n of r-two of n squared, over n to the three halves; r-two of n is the number of
  ways to write n as a sum of two squares.
- For AKKV sets, equality is **[conjecture P1]**.

**Step 7 [algebra: centre average].** Average over x₀. The cross terms s ≠ s′ vanish, leaving
Meas_H(B) = ⟨Nerr(x₀, r)²⟩_{x₀, r∈B} → C_H(L) = (1/(2π²)) Σ_{s≠0} |c_s|²/|s|³.
Read aloud: the centre-and-block mean of Nerr squared tends to C-H of L, which equals one over two pi squared, times
the sum over nonzero s of the squared modulus of c-s over the modulus of s cubed.
The block version Pred_H(B) is the diagonal sum with ⟨cos²⟩_B in place of 1/2. With M finite centres the cross terms
leave relative noise of about M^{−1/2}.

**Step 8 [algebra: a ratio inequality, conditional on P1].** **[CORRECTED in §8.8: the premise fails for S1, S2, S6.]**
Suppose L is generic, so that the only spectrum points on a common radius are ±s. Then l(γ) = 2 Re c_s, and the pair
contributes 4(Re c_s)² to the C₀ sum and 2|c_s|² to the C_H sum. Hence
C₀(L)/C_H(L) ≤ 2,
with equality iff every c_s is real, i.e. Λ is symmetric about the origin.
Read aloud: C-zero of L over C-H of L is at most two; it equals two exactly when every c-s is real.
Extra radius coincidences (rational L, lattices) can push the ratio **above 2**. For ℤ² about a lattice point the
ratio is
Σ r₂(n)² n^{−3/2} / Σ r₂(n) n^{−3/2} > 2.
**[conjecture P2]:** C₀/C_H is a computable generic-vs-arithmetic invariant for FQ in ℝ². It is ≤ 2 for generic L and
can exceed 2 only with radius coincidences.

**Step 9 [truncation].**
- Sums are cut at |s| ≤ Γ.
- Large-|s| tail [algebra, from EL Thm 1.2, Σ_{|s|≤r}|c_s|² = c₀πr² + O(r^{2/3})]: the tail of C_H is about
  (1/(2π²)) ∫_Γ^∞ 2πc₀ t dt / t³ = c₀/(πΓ).
  Read aloud: one over two pi squared, times the integral from Gamma to infinity of two pi c-zero t dt over t cubed,
  which equals c-zero over pi Gamma.
- Engine rule: compute at Γ ∈ {50, 100, 200}, extrapolate linearly in 1/Γ, and report the extrapolation gap.
- Small-|s| side (closes G-Q7′ per set, numerically): the calculator records
  κ(L) = min{|s| : s ≠ 0 in the computed spectrum}, at two enumeration sizes. If κ shrinks with the enumeration, the
  stealth gap fails, C₀ and C_H are not defined, and that set is flagged and dropped.
- Step 3's asymptotic error is O(1/(r|s|)). Check it once per set by recomputing Pred₀ for the R = 128 block with
  exact J₁.

### 8.7.3 Sets [obj 3: S4 dropped]

All sets use the X of AKKV Ex 1.3 unless stated. The L rows are (1,0), (0,1), (−p, q), with minors 1, q, p. AKKV
Thm 2.3 needs p, q > 0.

| id | set | p, q | role |
|---|---|---|---|
| Z | ℤ², centre at a lattice point | — | **engine gate**: Cramér equality; C₀/C_H > 2 |
| Zs | ℤ² shifted by (√2, √3)/10 | — | gate for complex l-phases |
| R0 | fully rational | p = q = 1 | Λ is ℤ²-periodic: a crystal in the same family |
| R1 | half-rational (adversary's suggestion) | p = 1, q = √3 | radius coincidences along one direction |
| S1 | AKKV Ex 1.3 = EL Ex 2 | p = √2, q = √3 | quadratic irrationals (badly approximable) |
| S2 | generic, seed 20261026 | p = 1.680395425858, q = 1.444338754065 | generic |
| S6 | Diophantine crossover | p = 1 + (√2 − 1)/100 = 1.00414214, q = √3 | near-rational at relative scale δ = 0.00414; the coincidences resolve at r* ≈ 1/δ ≈ 241, **inside** blocks 32-1024 |

The adversary's objection to S4 was that its crossover sat at ~2.4·10⁴, outside the window; S6 moves it in.
S6 needs no qualitative "crossover" judgment: Step 5's Pred₀(B) already encodes it block by block, so the test is
agreement. EL-ex1 (old S3, c₀ = 0.17) is dropped from the primary run as statistically expensive; it is optional if
budget remains.

**Pre-registration of the numbers.** Before any counting, the calculator computes and commits, per set: κ(L);
max |Im c_s|; C₀, C_H, their ratio; and Pred₀(B), Pred_H(B) for every block.

### 8.7.4 Measurements

**Primary — centre 0 (cheap).**
- Generate all points with |x| ≤ R₀max = 2048 (about 5.5·10⁷ points for c₀ ≈ 4); 4096 is a stretch.
- One sort of the distances.
- Meas₀(B) for every dyadic block 32 … R₀max, as an exact piecewise integral over the sorted list.

**Hull (M = 100 centres, R_max = 1024).**
- Cost: the measured 1634 s per 100 centres at R = 512 on ex1.3 (run:161) scales with points per ball (∝ R²), giving
  about 1.8 h per set [derived, obj 7].
- Blocks: 32 … 1024, which is 6 dyadic blocks.
- Statistic: Meas_H(B).
- Spread: 10 disjoint groups of 10 centres; report the mean and the group sd. No bootstrap of maxima [obj 2].

**Secondary — exponents (labelled reproduction).**
- θ_rms and θ_max: OLS over the 5 blocks 64 … 1024 [obj 1].
- "Stable" means every local slope within ±0.10 of the OLS value.
- θ_max is reported **only** as Δθ_max = θ_max(S) − θ_max(Z), with Z run through the identical (M, R) pipeline
  [obj 2]. Its error is the sd across the 10 disjoint centre groups.
- No C1/C2/C3 verdict is drawn from the exponent. If |Δθ_max| < 2 sd, report "no difference from ℤ² at R ≤ 1024".
  Otherwise report Δθ_max ± sd as evidence.
- The adversary's pre-check [obj 1]: the decision rule is applied to Z first. If Z itself would not give a stable
  plateau, record "θ_max not resolvable at this R" and stop the exponent part.
- K(R) = max_{x₀} sup_{r≤R} |E|/r^{1/2} is a **diagnostic only** [obj 8]: plotted, no decision.

### 8.7.5 Gates and kill rules [obj 6]

**Prediction-side gates (before counting).**
- κ(L) is stable across the two enumeration sizes.
- The Γ-extrapolation gap is ≤ 2% of C₀ and of C_H.
- For symmetric Λ, max |Im c_s| ≤ 1e−12. Otherwise the ratio prediction is "< 2", not "= 2".

**Engine gate Z (must pass first; if it fails nothing else runs).**
- Meas₀(B)/Pred₀(B) ∈ [0.95, 1.05] for every block with R ≥ 128.
- C₀(ℤ²) agrees with the R = 1024 block value within 5%.

**Far-centre completeness (new kill rule).**
- At 5 centres taken from the actual hull centre list, repeat the A2 independent-Newton cross-check in a 10 × 10
  window. Any mismatch kills the set.
- A missed-root fraction f biases E by f·c₀πr². Keeping that below r^{1/2}/10 at r = 1024 needs
  f < 3.2/(c₀π·1024²) ≈ 2.3·10⁻⁷ for c₀ = 4.146 [derived].
  Read aloud: f less than three point two over (c-zero times pi times one thousand twenty-four squared).
- Zero misses in n independently checked points bounds f < 3/n at 95% (rule of three [recall]). Report the achieved
  bound and the largest r at which it keeps the bias under r^{1/2}/10. **Blocks above that r are reported, not used**
  in any decision.

**Drift kill.** If the RMS local slope rises by more than 0.05 in total over the last 3 blocks (the f·r² signature),
the top blocks of that set are dropped.

**P1 tolerance (AKKV sets, pre-registered).**
- Meas₀(B)/Pred₀(B) ∈ [0.90, 1.10] for every block with R ≥ 128.
- Meas_H(B)/Pred_H(B) ∈ [0.85, 1.15]; the band is wider for the M^{−1/2} cross-term noise.

### 8.7.6 What counts as new, against EL (pre-declared) [obj 5]

EL prove C₀ only as a lower bound (Thm 1.4) and give one numerical slope on S1 (Fig 3). **EL Appendix A is unread**
(extraction:96). It must be extracted before the run; that is a literature item.

| outcome | claim if not in EL | claim if Appendix A already has it |
|---|---|---|
| P1 holds on S1, S2, R0, R1, S6 | numerical evidence that **EL Thm 1.4's constant is sharp** (mean-square equality), the FQ analogue of Cramér; conjecture-level, not proved | reproduction on S1; new on the other L |
| P1 holds block by block on S6 through r* | the arithmetic of L is visible in the error constant at the scale the spectrum predicts | — |
| P2: ratio ≤ 2 on S1, S2, S6; > 2 on R0 or R1 | a generic-vs-arithmetic invariant for FQ in ℝ² | — |
| P1 fails with Meas > Pred consistently, while Z passes | **a finding**: the mean square exceeds EL's constant, i.e. their lower bound is not sharp; the excess is measured | — |
| P1 fails with Meas < Pred | engine or derivation fault (it contradicts EL Thm 1.4, a theorem); reopen this item | — |
| θ_rms, Δθ_max, θ_avg-r | **reproduction** | reproduction |

Nothing in this table is a theorem. A proof of P1 (the smoothing of Step 2, Cramér-style) would be a separate item.

### 8.7.7 Budget [obj 7]

- Primary: point generation to 2048 plus one sort, per set. Scaled from run:161, roughly ≤ 1 h.
- Hull: about 1.8 h per set.
- Coefficients c_s for |s| ≤ Γ = 200: cost unknown. The A6 path handled 183 k-vectors in seconds (run:119), but Γ = 200
  needs far more. The calculator times Γ = 50 first and extrapolates; if Γ = 200 exceeds 1 h per set, use Γ ≤ 100 and
  widen the extrapolation report.
- Per set: ≤ 4 h (the cap is 6 h).
- Total: Z and Zs are cheap; with R0, R1, S1, S2 and S6, about 18 h (the cap is 24 h).
- Over budget, drop in this order: Zs, then R1, then the hull part of R0.

### 8.7.8 Register and gaps for this revision

| result | register |
|---|---|
| Steps 2-5 (spectral expansion of E and its block mean) | formal algebra (G-S2: smoothing not done) |
| Step 6 for ℤ² | recalled theorem (Cramér 1922; verify) |
| Step 6 for AKKV (P1) | conjecture; this protocol gives evidence only |
| Step 8, ratio ≤ 2 for generic L | algebra conditional on P1 |
| P2 | conjecture |

New gap: **G-S2**, the convergence and smoothing of Step 2. Until it is done, P1 is a heuristic prediction, not a
derived identity.

EQUATIONS.md is unchanged. The Chazz gaps are unchanged: Q1 (canon context) and Q2 (Wei).

---

## 8.8 P2 corrected: the radius-coincidence structure of each L (2026-10-27) — SUPERSEDES Step 8 / P2 in §8.7

Lodged before any S1/S2/S6 number. Trigger: the calculator's finding (lead note, #12/P2). With L rows (1,0), (0,1),
(−p, q), every k = (k₁, k₂, 0) has var(k) ≤ 1 < 2, so it is allowed, and s = L^t k = (k₁, k₂). **The whole ℤ² lies in
the spectrum of every set in §8.7.3.** Step 8's premise ("only ±s share a radius") is false for all of them, and the
§8.7.6 row "ratio ≤ 2 on S1, S2, S6" is **withdrawn**.

What is unaffected: **P1 and the block-wise test (Steps 5-7) do not depend on the coincidence structure.** Pred₀(B)
sums over all pairs (γ, γ′) whether or not they coincide. Only the closed-form ratio claim needed the premise.

### 8.8.1 The radius form [algebra]

For k ∈ ℤ³, s(k) = L^t k = (k₁ − p k₃, k₂ + q k₃). So
|s(k)|² = k₁² + k₂² − 2p k₁k₃ + 2q k₂k₃ + (p² + q²) k₃².
Read aloud: the squared modulus of s of k equals k-one squared plus k-two squared, minus two p k-one k-three, plus two
q k-two k-three, plus (p squared plus q squared) k-three squared.
Two spectrum points share a radius iff this quadratic form takes the same value on k and k′. Which coincidences
occur depends on the ℚ-linear relations among the numbers 1, p, q and p² + q².

### 8.8.2 Classification per set [algebra; each case is a proof]

**(a) S2, and any L of this shape with {1, p, q, p² + q²} ℚ-linearly independent.**
Matching the coefficients of the four independent numbers gives:
- k₁² + k₂² = k₁′² + k₂′²
- k₁k₃ = k₁′k₃′
- k₂k₃ = k₂′k₃′
- k₃² = k₃′²

If k₃ ≠ 0, then k₃′ = ±k₃, which forces (k₁′, k₂′) = ±(k₁, k₂) with the same sign, so k′ = ±k. If k₃ = 0, then
k₃′ = 0, and the condition is k₁² + k₂² = k₁′² + k₂′², i.e. the ℤ² shell of n = k₁² + k₂².

**Theorem (S2 shell structure):** the only coincidences beyond ±s are the ℤ² shells of the k₃ = 0 sublattice, with
multiplicity r₂(n).
- For S2 the independence of {1, p, q, p² + q²} is an **assumption**: p and q are random floats, so it holds almost
  surely but cannot be verified numerically.
- The calculator's check: within |s| ≤ Γ, list every pair with ||s|² − |s′|²| < 1e−9 that is neither ± nor inside
  the sublattice. A non-empty list is reported, not hidden.

**(b) S1 (p = √2, q = √3): arithmetic, not generic.**
Here p² + q² = 5 is rational, and {1, √2, √3} is the basis:
|s|² = (k₁² + k₂² + 5k₃²) − 2√2 k₁k₃ + 2√3 k₂k₃.
A coincidence needs equal values of k₁k₃, of k₂k₃ and of k₁² + k₂² + 5k₃². That allows more than the ℤ² shells:
- the axis points k = (0, 0, k₃) have |s|² = 5k₃², on the **same radius as the ℤ² shell n = 5k₃²**;
- non-± pairs off the sublattice, for example k = (4, 2, 1) and k′ = (2, 1, 2). Both give |s|² = 25 − 8√2 + 4√3
  (checked by hand), and both have var = 0, so both are allowed.

So **S1 is in the arithmetic class**. No ≤ 2 claim is made for S1.

**(c) S6 (p = 99/100 + √2/100, q = √3): arithmetic.**
Here p, p² ∈ ℚ(√2), so on the basis {1, √2, √3} the coincidence conditions are:
- k₂k₃ equal (the √3 part);
- k₁k₃ − (99/100) k₃² equal (the √2 part, since 2ab ≠ 0 with a = 99/100, b = 1/100);
- the rational part k₁² + k₂² − (99/50) k₁k₃ + (a² + 2b² + 3) k₃² equal.

Solutions beyond the ℤ² shells are not excluded. The calculator enumerates them exactly in integer arithmetic on the
(1, √2, √3) coefficients. No ≤ 2 claim is made for S6.

**(d) R0, R1:** arithmetic by construction (rational entries). No ≤ 2 claim.

### 8.8.3 The corrected P2 [algebra, conditional on P1]

Split the spectrum into the sublattice part 𝒮_Z = {s(k) : k₃ = 0} = ℤ² \ {0} and the rest, and write each constant
as the sum of its two parts:
- C₀ = C₀^Z + C₀^off and C_H = C_H^Z + C_H^off.
- C_H^Z = (1/(2π²)) Σ_{n≥1} n^{−3/2} Σ_{k₁²+k₂²=n} |c_{(k₁,k₂,0)}|².
- C₀^Z = (1/(2π²)) Σ_{n≥1} n^{−3/2} (Σ_{k₁²+k₂²=n} c_{(k₁,k₂,0)})².
- The superscript "off" means the same sums over the remaining spectrum points.

Read aloud: C-H-Z is one over two pi squared times the sum over n of n to the minus three halves, times the sum of the
squared moduli of the coefficients on the n-th integer shell. C-zero-Z is the same with the shell sum squared instead.

**P2a (S2-type, statement (a)) [algebra, given P1 and the independence assumption]:**
- (i) C₀^off/C_H^off ≤ 2, with equality iff every off-sublattice c_s is real.
- (ii) C₀^Z ≤ Σ_n n^{−3/2} r₂(n) Σ_{shell}|c|² / (2π²), by Cauchy-Schwarz on each shell, a bound that carries the
  multiplicity r₂(n).
- Hence C₀/C_H ≤ (2 C_H^off + Σ_n n^{−3/2} r₂(n) Σ_{shell}|c|²/(2π²)) / C_H.
  Read aloud: C-zero over C-H is at most two C-H-off plus the r-two-weighted shell sum over two pi squared, all over
  C-H.
- **Pre-registered check:** the calculator evaluates both sides from the c_s. The bound is algebra once the c_s are
  known, so it is a consistency check of the coefficient code, not a physics claim.
- The measurable content is P1 itself (Meas₀ ≈ Pred₀), now with the sublattice enhancement C₀^Z included.

**P2b (fully generic family; the premise of Step 8 holds) [algebra, under an independence assumption].**
Let S2g = Λ(L A) with L from S2 and A = [[1, α], [0, β]], with α and β random (seed 20261027) and β > 0. Then det A > 0,
so all minors of L A stay positive and AKKV Thm 2.3 applies.
- Λ(LA) = A^{−1}Λ(L). So S2g is **S2 counted in ellipses**: no new point generation is needed; map the S2 points by
  A^{−1}.
- The density is c₀(S2g) = c₀(S2)·det A, and the spectrum is A^t·(spectrum of S2).
- Radii come from the Gram matrix G′ = L A Aᵗ Lᵗ, a 3 × 3 matrix whose six independent entries are combinations of
  m₁₁ = 1 + α², m₁₂ = αβ, m₂₂ = β² with p, q, p², pq, q².
- If those six entries are ℚ-linearly independent (almost surely; an assumption, not verifiable numerically), then
  kᵗG′k = k′ᵗG′k′ forces k_ik_j = k′_ik′_j for all i ≤ j. That means k′ = ±k.

**Under that assumption, Step 8 holds verbatim for S2g: C₀/C_H ≤ 2, with equality iff every c_s is real** (Λ symmetric
about the origin; the linear map preserves symmetry).
- Calculator check: the same ε-coincidence scan as in (a), which must return no pairs beyond ±.

**P2c (contrast, pre-registered direction only):**
- For R0, R1, S1 and S6, the ratio is computed, not bounded.
- Since S2 and S2g are the same point set counted in disks vs ellipses, they make the cleanest pair:
  **C₀(S2) − C₀(S2g)·(normalisation) isolates the ℤ²-shell enhancement.** Report both constants. No sign is
  pre-registered beyond what (a)(ii) gives.

### 8.8.4 Changes to §8.7.3-8.7.7

- **Sets:** add S2g (cost: one hull run plus one centre-0 run on mapped points, about 2-3 h). With it, the total is
  about 21 h, still inside the 24 h cap.
- **Prediction-side gate (new):**
  - per set, the coincidence scan (exact integer arithmetic for S1/S6/R0/R1, ε-scan for S2/S2g);
  - its shell classification is committed with the predictions;
  - S2g must show only ± pairs, S2 only ± pairs plus ℤ² shells. Any other pair is reported and the set reclassified
    as arithmetic **before** counting.
- **§8.7.6 table, row P2:** replaced by "P2b: C₀/C_H ≤ 2 on S2g (equality iff c real); P2a decomposition reported on
  S2; the ratio computed on S1, S6, R0, R1". The claim if new: **the ℤ²-shell structure of the spectrum is visible
  as a measured enhancement of the mean-square constant** (S2 disks vs S2g ellipses, same point set).
- **Labels:** S1 is relabelled from "badly approximable" to "**arithmetic** (p² + q² ∈ ℚ)". It stays EL's own example.

### 8.8.5 Register

| result | register |
|---|---|
| ℤ² ⊂ spectrum for L rows (1,0),(0,1),(−p,q) | algebra (var(k₁, k₂, 0) ≤ 1), and the calculator's finding |
| S2 coincidences = ± and ℤ² shells only | algebra, under ℚ-independence of {1, p, q, p² + q²} (assumption) |
| S1 extra coincidences, e.g. (4,2,1) ~ (2,1,2) and (0,0,k₃) ~ n = 5k₃² | algebra (hand-checked) |
| S2g: only ± | algebra, under ℚ-independence of the six Gram entries (assumption) |
| P2a, P2b | conditional on P1 |
| P1 | conjecture (unchanged) |

EQUATIONS.md is unchanged. The Chazz gaps are unchanged.

---

## 8.9 The hull shortfall Meas_H/Pred_H < 1: a centre-sample realisation, not an estimator bias (2026-10-27)

Lodged before the S2g/R1/R0 hull results. I did not read those captures.

**Trigger** (lead note, #12). The hull ratio was below 1 in every set and every block:

| set | ratio |
|---|---|
| Z | 0.968 |
| Zs | 0.944 |
| S1 | 0.991-0.994 |
| S2 | 0.982-0.989 |
| S6 | 0.994-0.997 |

The group sd was about 0.03 per 100-centre mean.

**Code facts used** (read, not run), from `calculations/fq-variance-constant/`:
- measure.py:247-252: one generator, rng(12). Its first draws place the 100 hull centres uniformly in a disk of radius
  10⁵, and **every AKKV set uses the same 100 centres**. Z and Zs then draw centres uniform in the unit cell, from the
  same seed, so **Z and Zs share their 100 centres too**.
- E is computed with the exact c₀ (block_measures(d, c0, R), measure.py:283). There is no per-centre mean
  subtraction.
- spectrum.py:152-154: Pred_H(B) is the **diagonal** sum Σ_s |c_s|²|s|^{−3}⟨cos²⟩_B/π².
- predict.py:148-150: Pred_H adds the extrapolated tail (C_H(∞) − C_H(Γ)).

### 8.9.1 The conditional prediction [algebra; the same approximations as Steps 2-5]

At a fixed centre x, Step 3 with the phase kept, regrouped by radius, gives
Nerr(x, r) ≈ (1/π) Σ_γ l_x(γ) γ^{−3/2} cos(2πγr − 3π/4),
with
l_x(γ) = Σ_{|s|=γ} c_s e^{2πi s·x}.
Read aloud: l sub x of gamma is the sum over spectrum points s of radius gamma of c-s times e to the two pi i, s dot x.
Because c_{−s} = conj(c_s), the terms pair up into complex conjugates and **l_x(γ) is real**.

The predicted block mean at centre x is then Pred₀(B) with l replaced by l_x:
Pred(x, B) = (1/π²) Σ_{γ,γ′} l_x(γ) l_x(γ′) (γγ′)^{−3/2} ⟨cos(2πγr − 3π/4) cos(2πγ′r − 3π/4)⟩_B.
This is **exactly what spectrum.pred_0 computes**, fed l_x instead of l.

The conditional hull prediction for the actual centres x₁…x_M is
Pred_H^{(x)}(B) = (1/M) Σ_j Pred(x_j, B).
Read aloud: Pred-H given the centres is one over M times the sum over the centres of Pred at x-j and B.

**Decomposition [algebra].** Expand l_x(γ)²:
Pred(x, B) = Pred_H(B) + Off(x, B),
Off(x, B) = (1/π²) Σ_{s≠s′, |s|≈|s′|} c_s conj(c_{s′}) e^{2πi(s−s′)·x} (|s||s′|)^{−3/2} ⟨cos cos⟩_B.
Here "|s| ≈ |s′|" means within about 1/R, since the other pairs average out over the block. Read aloud: Off of x and B
is one over pi squared times the sum over distinct spectrum points s, s-prime of nearly equal radius of c-s times the
conjugate of c-s-prime, times e to the two pi i (s minus s-prime) dot x, times the radial weights and the block
average.

Averaging over the hull, every e^{2πi(s−s′)·x} with s ≠ s′ averages to 0, so ⟨Off⟩_hull = 0 and the expectation of
Meas_H is Pred_H.
- For ℤ² this is rigorous: Parseval on the torus. The torus mean of E(x, r)² equals Σ_{s≠0} r² J₁(2πr|s|)²/|s|²
  exactly, which is Kendall's identity [recall]. P1 is not even needed.
- For the disk-sampled AKKV centres, the residual of the disk average is |2J₁(2πD|v|)/(2πD|v|)| ≲ (D|v|)^{−3/2}, with
  D = 10⁵ the disk radius and v = s − s′. For |v| ≳ κ ~ 1 that is ≈ 3·10⁻⁸. Negligible.

### 8.9.2 The prediction

**H-hull-1 (decisive; pre-registered).** For every set and every block with R ≥ 128,
|Meas_H(B) / Pred_H^{(x)}(B) − 1| ≤ 2·10⁻³.
Read aloud: the measured hull mean over the conditional prediction differs from one by at most two thousandths.
Basis: centre 0 matched to ≤ 2·10⁻⁴ (lead note). Each hull centre is "centre 0" for a translated FQ, and translates of
an FQ are FQs with c_s → c_s e^{2πi s·x}. So the per-centre accuracy should be the same; the factor 10 allows for
coherent-pair truncation at G_p.

**H-hull-2 (the expected shortfall per set).**
δ(B) := Pred_H^{(x)}(B)/Pred_H(B) − 1 = (1/M) Σ_j Off(x_j, B)/Pred_H(B).
Read aloud: delta of B is defined as the conditional prediction over the diagonal prediction, minus one, which equals
the centre-average of Off over Pred-H.
- The calculator computes δ(B) from the committed centres and spectra **before** reading Meas_H for S2g, R1, R0, and
  commits it.
- The prediction is **ratio_obs(B) = 1 + δ(B)** to within 2·10⁻³ (H-hull-1).
- For the sets already measured (Z, Zs, S1, S2, S6), the same δ(B) must reproduce 0.968, 0.944, 0.991-0.994,
  0.982-0.989 and 0.994-0.997 (a retrodiction, labelled as such).

**Why the sign is common [algebra].** δ is a fixed function of the centre sample.
- The AKKV sets all contain the ℤ² sublattice (§8.8) and all use the same 100 centres. The sublattice part of Off is
  Σ_n Σ_{s≠s′ ∈ shell n} … e^{2πi(s−s′)·x}, with s − s′ ∈ ℤ². It depends only on x mod 1, so it is **the same
  sampled trigonometric polynomial in every AKKV set**, weighted by that set's c_{(k₁,k₂,0)}. One unlucky draw of the
  100 centres' fractional parts pushes S1, S2, S6 (and R0, R1) the same way.
- Z and Zs share their centres. The Zs phase factor e^{−2πi s·v} acts like moving the centres by −v with
  v = (√2, √3)/10 = (0.141, 0.173). For the dominant n = 1 shell that leaves a correlation of about cos(2π·0.15) ≈ 0.6
  between the two samples [algebra, rough], so their signs are also likely shared.
- So there are effectively **two** draws, not five, and both landed negative: probability about 1/4. Not significant.

**Scale of δ (hand estimate, ℤ²) [algebra].** Off(x) for ℤ² in the r-averaged limit is
(1/(2π²)) Σ_n n^{−3/2} (|S_n(x)|² − r₂(n)), where S_n(x) = Σ_{|s|²=n} e^{2πi s·x}.
- The n = 1 shell alone is S₁ = 2cos 2πx₁ + 2cos 2πx₂, with E|S₁|² = 4 and E|S₁|⁴ = 36, so Var|S₁|² = 20.
- C_H(ℤ²)·2π² = Σ r₂(n) n^{−3/2} = 4ζ(3/2)β(3/2) ≈ 9.03, using the identity Σ r₂(n)n^{−s} = 4ζ(s)β(s) [recall],
  ζ(3/2) ≈ 2.612 and β(3/2) ≈ 0.8645 [recall].
  Read aloud: the sum over n of r-two of n times n to the minus three halves equals four times zeta of three halves
  (the Riemann zeta function) times beta of three halves (the Dirichlet beta function), about nine point zero three.
- So the per-centre relative sd of Off/Pred_H is ≥ √20/9.03 ≈ 0.50 from n = 1 alone, and higher shells add to it.
- **Predicted 100-centre sd of δ(Z) ≳ 0.05.** Z at −3.2% and Zs at −5.6% are within about 1σ. **The bias can explain
  them**; they are not a finding.
- For the AKKV sets the sublattice weights |c_{(k,0)}|² are a smaller fraction of C_H, which predicts the smaller
  |δ| seen (0.3-1.8%).

**Predicted size ordering of |δ| for the pending sets [algebra, qualitative]** (the computed δ governs):
- S2g has the smallest fluctuation of any AKKV set: only ± pairs share radii, so Off is only Σ_s c_s² e^{4πi s·x}
  terms.
- R0 (periodic; its whole spectrum is ℤ²-like, with the most coincidences) has the largest.
- Sign: R0 and R1 share the AKKV centres, so I expect the same sign as S1, S2 and S6 (negative). That is a
  correlation argument, not a certainty. S2g's centres are drawn in its own coordinates, A·x in S2 terms, so its sign
  is not tied to the others.

### 8.9.3 The other candidates, each sized

| candidate | effect on Meas_H/Pred_H | can it give −3 to −6%? |
|---|---|---|
| M^{−1/2} cross-term residual (the calculator's suggestion) | yes; it is Off sampled at the actual centres, computable exactly (§8.9.2), not noise to be modelled | **yes**, it is the explanation |
| per-centre mean subtraction | none in the code; even if present it is −O((γR)^{−2}) relative, < 10⁻⁵ | no |
| tail C_H(∞) − C_H(Γ) in Pred_H | Pred_H includes the extrapolated tail. The whole tail is ≈ c₀/(πΓ): for Z with Γ = 200 that is 1.6·10⁻³ against C_H ≈ 0.457, i.e. 0.35%. A 100% tail error moves the ratio by ≤ 0.35% (Z), and ≲ 1-2% for the AKKV sets depending on C_H. An over-extrapolated tail lowers the ratio; a missing one raises it | no for Z/Zs; it could add ≤ 1-2% on the AKKV sets. Gate: report Pred_H with and without the tail; for Z compare with the exact C_H(ℤ²) = 2ζ(3/2)β(3/2)/π² |
| non-uniform hull centres | Z/Zs centres are uniform on the unit cell, which is the hull measure. AKKV disk centres equidistribute on the hull torus to ~10⁻⁸ (§8.9.1). Any "non-uniformity" in a sample of 100 *is* Off | not as a bias; only as the sampling realisation |
| engine incompleteness or duplicates | a missed fraction f adds (f c₀ π r²)² to Meas_H and a cross term with the centre-mean of E (≈ 0), so it **raises** Meas_H | no; it has the wrong sign |
| asymptotic J₁ vs exact | O((2πγR)^{−2}) relative, ~10⁻⁶ at R = 128 | no |

**Note on "Meas_H ≥ C_H, the hull Bessel bound".** The bound holds for the hull *average* (the M → ∞ expectation),
not for a 100-centre sample. A finite sample below it is not a violation.

### 8.9.4 What would be a finding

- **H-hull-1 fails** (Meas_H/Pred_H^{(x)} off by > 2·10⁻³, consistently one sign, in sets where centre 0 passes): a
  centre-dependent failure of P1. That is genuinely new and would need explaining (for example, the spectral
  expansion is valid at centre 0 but not at generic centres; I see no mechanism).
- **Z fails H-hull-1:** the code is wrong, because for ℤ² the hull identity is a theorem (Parseval/Kendall).
- **δ computed ≈ 0 but the observed shortfall persists:** then the explanation above is wrong. That too would be a
  finding (or a tail error; see the table).

### 8.9.5 Register

| result | register |
|---|---|
| ⟨Off⟩_hull = 0, E[Meas_H] = Pred_H | algebra; for ℤ² rigorous (Parseval/Kendall [recall]); for AKKV conditional on P1 |
| conditional prediction Pred_H^{(x)} | same formal algebra as Steps 2-5 (G-S2) |
| ℤ² fluctuation scale ≳ 0.05 per 100 centres | hand algebra on the n = 1 shell; uses the recalled 4ζ(s)β(s) identity |
| sign-sharing via the common centres and the ℤ² sublattice | algebra plus code reading; probability statement rough |
| S2g smallest \|δ\|, R0 largest, R0/R1 negative | qualitative prediction; the computed δ governs |

EQUATIONS.md is unchanged. The Chazz gaps are unchanged.

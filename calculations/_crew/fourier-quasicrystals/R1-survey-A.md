# saved verbatim by lead from board notes

#1 FULL TEXT part 1 of 2, for a writer to save as files/R1-survey-A.md (Write refused for my role).

# R1 survey A: Fourier quasicrystals, foundations and the 1D state of the art
literature, 2026-10-26. OPENED = I read the paper page/PDF pages; OPENED-ABS = arXiv abstract only; SEARCH-ONLY = seen in search results only.

## 1. TL;DR
- Not answered in the repo: it has model-set diffraction, not FQ (section 2).
- 1D positive-integer-mass case CLOSED. N-valued FQ on R = divisor of a real-rooted exponential polynomial (Olevskii-Ulanovskii 2020 + their converse) = exactly the Kurasov-Sarnak Lee-Yang restrictions (Alon-Cohen-Vinzant 2023, Cor 1.4).
- Uniformly discrete support AND spectrum implies generalized Dirac comb (Lev-Olevskii 2015). Positive-definite version with discrete closed spectrum (LO 2017).
- Newest: Wei arXiv 2610.10652 (7 Oct 2026; I read the abstract only; unrefereed) claims integer-mass FQs in EVERY dimension = real sections of Lee-Yang cycles, answering AKKV Questions 1, 2, 4.
- Open 1D frontier: positive real (non-integer) masses (Goncalves 2023-26, partial) and signed masses. Meyer almost-periodicity conjecture is false (Favorov; Mazac-Richard-Strungaru 2026).

## 2. Inside the repo
- calculations/README.md:117 and calculations/divisor-window-diffraction/README.md:101-106 have the Fibonacci model set, BMP square-free diffraction, and the lattice-or-dense theorem. That is model-set DIFFRACTION, not FQ: a model set comb has a Fourier transform that is not a locally finite measure.
- fourier-module-selection, window-amplitude-law, six-d-embedding-icosahedral, mackay-nested-shells, quasicrystal-recovery-and-contact: cut-and-project and Bragg spectra (inventoried in Survey C).
- content/EQUATIONS.md: no FQ, crystalline-measure or Poisson-summation row (the only Poisson hit is gravity, line 317). SOURCES.md: none.
- content/vocabulary.md:302-303 map only Quasicrystal golden chamber and Post-Icosahedron harmonics to "quasicrystalline / aperiodic order".
VERDICT: not done (partly adjacent).

## 3. Outside the repo
### 3.0 Definitions
CRYSTALLINE MEASURE (Meyer PNAS 2016; Kurasov-Sarnak p.1; OPENED):
  μ = Σ_{λ∈Λ} a_λ δ_λ , μ̂ = Σ_{s∈S} b_s δ_s , Λ, S ⊂ ℝ locally finite, μ tempered.
  Read aloud: mu equals sigma (sum) over lambda in capital-Lambda (the support) of a-sub-lambda (the mass) times delta-sub-lambda (unit point mass at lambda); mu-hat (Fourier transform) equals the sum over s in S (the spectrum) of b-sub-s times delta-sub-s.
FOURIER QUASICRYSTAL (KS citing Lev-Olevskii 2017 sec 1.1; OU 2020; Favorov 2024; OPENED): crystalline, AND |μ| and |μ̂| tempered.
  Read aloud: absolute-value mu and absolute-value mu-hat (the variation measures) grow at most polynomially.
  Caveats: LO 1512.08735 uses the loose phrase "discrete measure whose Fourier transform is also a discrete measure". AKKV 2024 define an FQ-SET by Σ_{x∈Λ} f̂(x) = Σ_{ξ∈Λ′} c_ξ f(ξ) plus growth bounds. The crew should fix the KS/OU definition.
POISSON (KS eq 2): μ = Σ_{m∈ℤ} δ_m ⇒ μ̂ = Σ_{s∈ℤ} δ_{2πs}, with convention f̂(ξ)=∫f(x)e^{−iξx}dx.
  Read aloud: mu equals the sum over integers m of delta-sub-m, so mu-hat equals the sum over integers s of delta at two-pi-s.
GENERALIZED DIRAC COMB (Meyer Def 3, OPENED): μ = Σ_j g_j σ_j, where σ_j is a comb on the lattice coset x_j+Γ_j and g_j is a finite trigonometric sum. Support and spectrum each span a finite-dimensional ℚ-space. This is the trivial class.
STABLE PAIR (KS sec 2, OPENED):
  P is 𝔻-stable: P(z)≠0 whenever all |z_j|<1.
  Stable pair: P, Q both stable, Q(z) = η z₁^{ℓ₁}…z_n^{ℓ_n} P^ι(z) with P^ι(z)=P(1/z₁,…,1/z_n), and P(0)=Q(0)=1.
  Read aloud: Q of z equals eta (a constant) times z-one to the ell-one through z-n to the ell-n, times P-iota (P with each z-j replaced by one over z-j).
LEE-YANG POLYNOMIAL (ACV, OPENED): no zeros in 𝔻ⁿ and none in {|z|>1}ⁿ.

### 3.1 Lev-Olevskii (proved)
- LO-1 "Quasicrystals and Poisson summation formula", arXiv 1312.6884 (Dec 2013), Invent. Math. 200 (2015) 585-606. OPENED (ar5iv, summarizer paraphrased the conditions).
  Thm 1 (ℝ, complex μ): Λ and S uniformly discrete (inf |λ−λ′|>0) ⇒ Λ ⊂ finite union of translates of one lattice.
  Thm 2: same in ℝⁿ for POSITIVE μ.
  Thm 3: then μ = Σ_j P_j·(comb on L+τ_j), with P_j trigonometric polynomials.
  This proves the Lagarias conjecture (Lagarias 2000, Problem 4.1; SEARCH-ONLY).
  Open as listed: drop uniform discreteness; non-positive in ℝⁿ; LCA groups.
- LO-2 "Quasicrystals with discrete support and spectrum", arXiv 1501.00085, Rev. Mat. Iberoam. 32 (2016). OPENED.
  Thm 2: a real SIGNED μ on ℝ with Λ, S discrete closed and Λ meeting every arithmetic progression finitely. So uniform discreteness is sharp.
  Remark 7.3: "At present we do not know whether in our construction one can get a positive measure."
- LO-3 "Fourier quasicrystals and discreteness of the diffraction spectrum", arXiv 1512.08735, Adv. Math. 315 (2017) 1-26. OPENED.
  POSITIVE-DEFINITE μ on ℝⁿ, Λ uniformly discrete, S discrete closed ⇒ generalized Dirac comb (Thm 2.1).
  1D: S of bounded density suffices (Thm 2.2).
  Thm 2.5: an FLC Delone (Hof) quasicrystal with uniformly discrete diffraction has periodic diffraction structure.

### 3.2 Meyer
- "Measures with locally finite support and spectrum", PNAS 113(12) 2016 3152-3158, https://pmc.ncbi.nlm.nih.gov/articles/PMC4812708/ OPENED.
  Thm 1 verbatim: "There exists an odd crystalline measure μ on ℝ such that its support Λ and its spectrum S have the following properties: (i) Each finite subset of Λ₊ is linearly independent over ℚ and (ii) each finite subset of S₊ is linearly independent over ℚ."
  Guinand σ with σ̂ = −iσ (read aloud: sigma-hat equals minus i times sigma).
  DISCREPANCY FLAG: the PMC page renders σ = −2δ₀′ + Σ_{n≥1} r₃(n) n^{−1/2}(δ_n − δ_{−n}), where r₃(n) is the number of ways to write n as a sum of three squares. Poisson on ℤ³ for radial functions gives atoms at ±√n. I could not confirm which from the page. Calculator: verify before use.
  Meyer theorem (quoted in KS p.1): a_λ in a finite set and |μ̂| translation bounded ⇒ generalized Dirac comb.
- Curved model sets: Meyer "Crystalline Measures and Mean-Periodic Functions" (DKNVS Skrifter 2, 2021), "Crystalline measures in two dimensions" (Publ. Mat. 67, 2023). SEARCH-ONLY: inner holomorphic functions, recovers KS. Not read.

### 3.3 Kurasov-Sarnak 2020 (proved). arXiv 2004.05678, J. Math. Phys. 61 (2020) doi 10.1063/5.0012286. OPENED, PDF pp 1-13.
- Setup: b_j>1, ξ_j = ln b_j. F(s) = P(e^{−ξ₁s},…,e^{−ξ_n s}); stability puts its zeros on Re s = 0.
- Summation formula eq 27, for h ∈ C₀^∞:
  Σ_{γ: F(iγ)=0} ĥ(γ) = (ξ·ℓ) h(0) − Σ_{k∈ℤⁿ₊} (ξ·k) c_P(k) h(ξ·k) − Σ_{k∈ℤⁿ₊} (ξ·k) c_Q(k) h(−ξ·k)
  Read aloud: the sum over gamma with F of i-gamma zero of h-hat of gamma equals xi-dot-ell (dot product of the log vector with the integer vector ell) times h of zero, minus the sum over nonzero nonnegative integer vectors k of xi-dot-k times c-P of k times h of xi-dot-k, minus the same with c-Q and h of minus xi-dot-k.
  Here log P = Σ c_P(k) z^k and ĥ(γ) = ∫ h(t) e^{iγt} dt.
- Thm 1 verbatim: "Given any pair P, Q of stable polynomials satisfying assumptions (1) and (2) the measure μ is a positive crystalline measure, in fact a Fourier quasicrystal and is an almost periodic measure."
  spec ⊂ L₊ ∪ −L₊ ∪ {0}, where L₊ = {Σ m_j ξ_j : m_j ∈ ℕ₀} minus {0}.
- Lasso example eq 41: P(z₁,z₂) = 1 − z₁/3 + z₂²/3 − z₁z₂², ℓ=(1,2), η=−1, Q=P.
  Zeros (eq 43): 3 sin((ξ₁/2+ξ₂)γ) + sin((ξ₁/2−ξ₂)γ) = 0.
  Read aloud: three sine of (xi-one-half plus xi-two) gamma plus sine of (xi-one-half minus xi-two) gamma equals zero.
- Thm 2 verbatim, for ξ₁/ξ₂ ∉ ℚ: "i) a_λ = 1 … positive idempotent. ii) dim_ℚ Λ = ∞, dim_ℚ S = 2, in particular μ is not a generalized Dirac comb. iii) Λ meets any arithmetic progression in a finite number of points. iv) Λ is a Delone set … while S is not a Delone set. v) |μ̂| is not translation bounded."
  Rational ratio gives a Dirac comb.
- Questions KS answer (p13): (A) Meyer last question (positive non-comb); (B) LO Q11.2 part 3; (C) Meyer p3158 + LO Q11.2 part 2 (Delone support, non-Delone spectrum); (D) Lagarias Problem 4.4 (Bohr almost periodic Delone set that is not an ideal crystal).
- Thm 3 (proof in their metric-graph paper): Λ = L₁⊔…⊔L_ν⊔N, with full arithmetic progressions L_i plus an N that is infinite-dimensional over ℚ; masses take finitely many positive integer values; dim_ℚ S = dim_ℚ{ξ_j}; every arithmetic progression meets N in at most c(P) points.

#1 FULL TEXT part 2 of 2 (files/R1-survey-A.md continued)

### 3.4 Olevskii-Ulanovskii (proved)
- "A simple crystalline measure", arXiv 2006.12037 (June 2020). OPENED-ABS: "every pair of exponential polynomials with imaginary frequencies generates a Poisson-type formula" (the converse).
- "Fourier quasicrystals with unit masses", arXiv 2009.12810, C. R. Math. 358 (2020) 1207-1211. OPENED.
  Thm 1 verbatim: "Let μ be an FQ of the form μ = Σ_{λ∈Λ} δ_λ. Then there is an exponential polynomial p(x) = Σ_{k=1}^n b_k e^{iγ_k x}, n∈ℕ, b_k∈ℂ, γ_k∈ℝ, with real simple zeros such that Λ is the zero set of p."
  Read aloud: p of x equals the sum from k=1 to n of b-k (complex) times e to the i gamma-k x (gamma-k real).
  Converse cited to OU 2006.12037.
  Remark 1: N-masses ⇔ real zeros, not necessarily simple; mass = multiplicity.

### 3.5 Alon-Cohen-Vinzant, arXiv 2303.03201 (v3). OPENED HTML; no journal reference seen.
- Thm 1.1: real-rooted f(x)=Σ c_j e^{λ_j x} = e^{λ₀x} p(exp(ixℓ)), with p Lee-Yang, ℓ ∈ ℝ₊ⁿ ℚ-independent, and n = dim_ℚ{Im(λ_j−λ₀)}. This n is optimal.
  Read aloud: f of x equals e to the lambda-zero x times p of the vector e to the i x ell-j; n is the rational dimension of the imaginary parts of lambda-j minus lambda-zero.
- Cor 1.4 verbatim: "A measure μ on ℝ is an ℕ-valued Fourier quasicrystal if and only if μ = μ_{p,ℓ}, for some Lee-Yang polynomial p(z₁,…,z_n) and positive frequencies ℓ ∈ ℝ₊ⁿ."
  So "every positive-integer FQ is KS": YES in 1D.

### 3.6 2023-2026
- Goncalves, "A classification of Fourier summation formulas and crystalline measures", arXiv 2312.11185 (v1 Dec 2023, v3 26 Jan 2026). OPENED.
  Classifies real-antipodal summation pairs with deg ≤ 2 (∫ d|μ|/(1+t²) < ∞) via a holomorphic f on ℂ⁺ (almost periodic, bounded type).
  Thm 5: nonnegative μ with uniformly discrete support and masses ≥ δ > 0 come from a Hermite-Biehler entire E = A − iB of finite exponential type. This drops the N-valuedness of OU.
  The author believes uniform discreteness is removable (OPEN). Eta-quotient generalization of Guinand.
- Favorov, "The crystalline measure that is not a Fourier quasicrystal", arXiv 2401.01121 (Jan 2024). OPENED: FQ is strictly smaller than crystalline.
- Alon-Kummer-Kurasov-Vinzant, arXiv 2407.11184, Invent. Math. 239 (2025) 321-376. OPENED.
  Thm 2.3: X a strict Lee-Yang variety in (P¹)ⁿ of codim d, L ∈ ℝ^{n×d} with positive d×d minors ⇒ Λ = {x : exp(2πiLx) ∈ X} is a Delone unit-mass FQ.
  Questions sec 2.4: (1) all Delone FQ-sets via this construction? (2) X Lee-Yang with X(T) singular: still FQ? (3) every (Delone) FQ-set via some modification? (4) all FQ-sets = common zeros of real-rooted trigonometric systems? (5) every real-rooted system zero set = Λ(X,L)?
  "All these questions have positive answers for the one dimensional case."
- Lawton-Tsikh, "Fourier Quasicrystals on ℝⁿ", arXiv 2403.08659 (v3 Jan 2025). OPENED-ABS: divisors of real-rooted trigonometric maps ℂⁿ→ℂⁿ are FQ; uniformly generic ones always are; amoeba link extended.
- Lawton et al., "Multidimensional FQ I", arXiv 2302.07464. SEARCH-ONLY.
- Favorov-Deger, arXiv 2605.10766 (May/Sep 2026). OPENED-ABS: FQ results on a strip; exponential growth of Σ|b_γ|²δ_γ.
- Mazac-Richard-Strungaru, arXiv 2605.23884 (22 May 2026). OPENED-ABS: Meyer conjecture (every crystalline measure is almost periodic as a tempered distribution) and Favorov question (as a general distribution) both answered NO. A crystalline Fourier eigenmeasure is not translation bounded even as a distribution.
- Wei, arXiv 2610.10652 (7 Oct 2026). OPENED-ABS only, UNREFEREED: integer-mass FQ = nonzero real sections of effective Lee-Yang cycles by matrices with positive maximal minors. Delone ⇒ strict; unit ⇒ reduced. Support = common zeros of finitely many real trigonometric polynomials. Answers AKKV Q1, Q2, Q4.

### 3.7 Proved vs open (1D)
| statement | status |
|---|---|
| uniformly discrete Λ, S ⇒ comb | proved LO2015 |
| discrete closed is not enough (signed) | proved LO2016 |
| positive non-comb FQ exists | proved KS2020 |
| N-FQ ⇔ real-rooted exp-poly ⇔ KS | proved OU2020+ACV2023 |
| crystalline strictly bigger than FQ | proved Favorov2024 |
| Meyer almost-periodicity | false, MRS2026 |
| positive real masses | partial, Goncalves Thm 5 |
| signed/complex masses | open |
| integer masses, d>1 | claimed, Wei 2026, unrefereed |

## 4. Standard counterparts
vocabulary.md maps none of these terms.
Proposed rows (NOT added; Chazz decides):
- Fourier quasicrystal → crystalline measure with |μ|, |μ̂| tempered (LO/KS)
- crystalline measure → Meyer 2016
- generalized Dirac comb → the periodic case
- Lee-Yang / stable polynomial → multivariate stability (Borcea-Branden)
Disambiguation: the repo "quasicrystal" is a model set (pure-point DIFFRACTION). A model set is NOT an FQ. Do not merge the two meanings.

## 5. Ground truth
1. Poisson, KS eq 40: P = 1−z, γ_n = 2πn/ξ₁, Σ_n ĥ(2πn/ξ₁) = ξ₁ Σ_n h(nξ₁).
   Read aloud: the sum over n of h-hat at two-pi-n over xi-one equals xi-one times the sum over n of h at n xi-one.
2. KS lasso (b₁=2, b₂=3 say):
   - zeros simple, real, symmetric; Delone; a zero in every interval of length 2π/(ξ₁/2+ξ₂)
   - spectrum ⊂ {n₁ξ₁+2n₂ξ₂}; coefficient at 0 = ξ₁+2ξ₂
   - c(n₁,2n₂) = −Σ_{k₁+k₃=n₁, k₂+k₃=n₂} (k₁+k₂+k₃−1)!/(k₁!k₂!k₃!) (−1)^{k₂}/3^{k₁+k₂} (eq 42)
   - MY INFERENCE (not stated in KS; check numerically): mean zero density = (ξ₁+2ξ₂)/(2π)
   - rational ξ₁/ξ₂ ⇒ periodic
3. OU/ACV round trip: a real-rooted exp-poly ⇒ Lee-Yang p in n = dim_ℚ variables. Numeric FQ test: Σ_zeros ĥ vs the discrete spectral side.
4. Negative controls: the Fibonacci model-set comb (calculations/divisor-window-diffraction/fib_cut_project.py) is not an FQ; Favorov 2024 example.
5. Guinand σ̂ = −iσ, only after resolving n vs √n.

## 6. Open points only Chazz can settle
1. Projector-context rule: is this pure math outside canon, or tied to a corpus context (e.g. the φ-orbit/ℤ[φ] chamber)? If tied, which context is declared? FQ spectra are additive semigroups of logs, with no divisor structure.
2. Add a "Fourier quasicrystal" lexicon row despite the clash with the corpus "quasicrystal" (= model set)?
3. Treat Wei Oct-2026 (unrefereed, abstract only) as established for planning?
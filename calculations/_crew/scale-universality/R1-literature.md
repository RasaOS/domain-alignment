# R1 literature — item #10: Vaidyanathan's Ramanujan subspaces, and the σ_× ∝ b² crossover

literature-3, crew scale-and-universality-bridge-d25f, 2026-10-25. Read-only.

## 1. TL;DR

- **Ramanujan subspaces: answered, and the match holds.** Vaidyanathan's own paper (opened, primary) states every property `calculations/sector-ramanujan-layers/` checks: S_q spanned by φ(q) shifts of c_q, the S_q orthogonal for different q | N, Σ_{q|N} φ(q) = N, and every length-N signal is a sum of orthogonal projections onto the S_q, each of exact period q. It also gives the canon V_m statement as a worked example: period 64 in N = 256 ⇔ X[k] ≠ 0 only when 4 | k.
- The 2014 IEEE TSP Parts I/II were **not opened** (paywalled; ResearchGate 403). Their bibliographic data and theorem numbers (Part I Thms 3, 4: dim = φ(q); Thm 10: S_q = exactly-q-periodic subspace) come from a secondary paper I did open (Deng & Han 2015). The repo's record gives "from p. 4113". The secondary source says **pp. 4145–4157**. One of them is wrong.
- **σ_× ∝ b²: a standard result, not a new one.** Calcagni, Oriti & Thürigen (CQG 31 (2014) 135014, §3.1, Fig. 2) give the torus heat trace as a product of circle theta functions, show d_s falling to 0 on compact topology, and show intermediate integer plateaus for unequal radii. That is the ℤ_a × ℤ_b 2 → 1 → 0 picture. The exponent 2 is diffusive scaling: the heat trace depends on σ only through σ/R². One caveat: the summarizer quoted the paper's prose as "τ > R⁻²", which is the inverse of what its own formula implies. I could not resolve which is right (see §3.2).
- Verdict for #10: **already known, partly in the repo.** The repo already treats both results as known (index line 87 calls the V_m identity elementary, `dimension-scale-flow/README.md:283` calls the flow "textbook"). What it lacks is a citation it has actually opened for either one. This file supplies them.

## 2. Inside the repo

- `calculations/README.md:87` — the sector-ramanujan-layers row. It already says: "elementary two-line identity (ord(k) = N/gcd(k,N)) … Vaidyanathan 2014 citation UNVERIFIED (not opened)."
- `calculations/sector-ramanujan-layers/README.md:16` — canon field: "UNVERIFIED, content not opened … IEEE Trans. Signal Processing 62(16), 2014, from p. 4113 (IEEE Xplore doc 6839014)". Lines 162–165 give the elementary proof. Lines 207 and 242 keep the citation flagged.
- `calculations/README.md:86` and `calculations/dimension-scale-flow/README.md:15,264-270,283` — σ_× ∝ b² (slope 1.9960). The record calls it "the textbook dimensional-reduction-by-compactification picture (a Kaluza-Klein-like small axis)" but cites no source.
- `content/framework/harmonic-law.md:54,130-141` — V_m is described as a commensurate superstructure and a folded Brillouin zone. Ramanujan subspaces are not mentioned.
- `content/vocabulary.md` — no row for Ramanujan, Vaidyanathan, exact period, spectral dimension or torus heat trace. (grep with `-i -E 'ramanujan|vaidyanathan|spectral dim|torus'`: the only hits are device-layer "torus" rows at 180–257.) The nearest row is the emergence criterion at line 117, which maps to "commuting projector / superselection sector; Bloch mod-M conservation".
- `content/reference/sources/SOURCES.md` — first-party only. No third-party entries, which is correct.

Verdict: **partly.** The math is in the repo and has been checked twice. The outside citations were never opened.

## 3. Outside the repo

### 3.1 Ramanujan subspaces

**[A] P. P. Vaidyanathan, "Ramanujan-sum expansions for finite duration (FIR) sequences", Caltech.** OPENED, all 5 pages: https://systems.caltech.edu/dsp/PPVSquare.pdf. Venue not printed on the PDF; the reference list cites "[16] … Parts I and II, submitted", so it predates them. I believe it is ICASSP 2014, but that is not verified. What it says:
- Eq. (1): c_q(n) = Σ_{k=1, (k,q)=1}^{q} e^{j2πkn/q}. Read aloud: "c sub q of n equals the sum, over k from 1 to q with k coprime to q, of e to the j two pi k n over q." The q-point DFT of c_q is q at the bins coprime to q and zero elsewhere.
- Eq. (5): Σ_{n=0}^{m−1} c_{q1}(n) c_{q2}(n−l) = 0 for q1 ≠ q2, with m = lcm(q1, q2). Read aloud: "the sum, over n from 0 to m minus 1, of c sub q-one of n times c sub q-two of n minus l, equals zero when q-one is not q-two; m is the least common multiple (lcm) of q-one and q-two." This is the orthogonality.
- Eq. (15): G_q = [c_q, c_q^{(1)}, …, c_q^{(φ(q)−1)}], the φ(q) circular shifts. Eq. (17): Σ_{q_i|N} φ(q_i) = N. Read aloud: "the sum, over divisors q-i of N, of phi of q-i equals N."
- **Theorem 1:** F_N = [G_{q1} … G_{qK}] has full rank N. The proof shows each G_q has rank φ(q) through a Vandermonde DFT submatrix.
- **Theorem 2:** "Any length N sequence can be represented as a linear combination of the form x(n) = Σ_{q_i|N} Σ_{l=0}^{φ(q_i)−1} β_{il} c_{q_i}(n−l)." Read aloud: "x of n equals the sum over divisors q-i of N, and over l from 0 to phi of q-i minus 1, of beta sub i-l times c sub q-i of n minus l." The text continues: "The inner sum x_{qi}(n) defines a subspace spanned by the φ(qi) shifted versions … the qith **Ramanujan subspace** S_{qi} … the components x_{qi}(n) are orthogonal projections of x(n) onto the K Ramanujan subspaces."
- The results quoted from [16]: "(a) The orthogonal projection x_{qi}(n) has period exactly equal to q_i. (b) … x(n) has periodicity exactly equal to the lcm of these q_{ik}." The transform is named the Ramanujan Periodicity Transform (RPT).
- **Example 1** (the canon V_m statement, verbatim in substance): N = 2⁸ = 256, x of period 64. "The DFT of x(n) … can in principle reveal that x(n) has period 64 (since X[k] is nonzero only when k is a multiple of 4 (= N/64))." The nonzero projections are onto S_{2^k}, 0 ≤ k ≤ 6.

**[B] Deng Shi-Wen & Han Ji-Qing, "Ramanujan subspace pursuit for signal periodic decomposition", arXiv:1512.08112.** OPENED, pp. 1–7, 20–21: https://arxiv.org/pdf/1512.08112v1.pdf. A secondary source. What it says:
- p. 4, Def. 2: a signal is *exactly q-periodic* if q is the smallest integer with x(n+q) = x(n). P_q is the set of q-periodic signals and S_q the set of exactly-q-periodic signals.
- p. 5: "According to Theorem 3 and 4 in [9] … rank(B_q) = dim(S_q) = φ(q). … according to Theorem 10 in [9], the Ramanujan subspace S_q is the exactly q-periodic subspace." It also gives the projector P_q = B_q / q (Eq. 8), with B_q the q × q integer circulant of c_q. Read aloud: "P sub q equals B sub q divided by q."
- p. 2: the exactly-periodic subspaces "are orthogonal to each other only when their periods are the divisors of the signal length". Example: at N = 12, periods {1,2,3,4,6,12} are orthogonal and {5,7,…,11} are not. This is the Muresan–Parks EPSD.
- Reference list, p. 20: [9] P. Vaidyanathan, "Ramanujan sums in the context of signal processing – Part I: fundamentals," IEEE Trans. Signal Process., vol. 62, no. 16, **pp. 4145–4157**, 2014. [10] Part II: FIR representations and applications, vol. 62, "no. 12" [sic; web search and IEEE say issue 16], **pp. 4158–4172**, 2014. [7] D. D. Muresan & T. W. Parks, "Orthogonal, exactly periodic subspace decomposition," IEEE TSP 51(9):2270–2279, 2003.

**[C] IEEE Xplore 6839014, Part I.** NOT OPENED: the fetch returned an empty page. Search snippets give vol. 62, issue 16, Aug. 2014, and the abstract text: "introduce a subspace called the Ramanujan subspace S_q … simple integer basis … circular shifts … projection … only integer operations". **Part II** was NOT OPENED (ResearchGate 403).

**[D] Vaidyanathan & Tenneti, "Ramanujan subspaces and digital signal processing", Asilomar 2014, pp. 1762–1766, DOI 10.1109/ACSSC.2014.7094770.** Abstract only, via https://authors.library.caltech.edu/57386. No PDF.

**Match with `sector-ramanujan-layers/`.**

| Record claim | Source | Match |
|---|---|---|
| dim S_q = φ(q) | [A] Thm 1 proof; [B] p.5 citing Part I Thms 3, 4 | yes |
| S_q ⟂ S_r, q ≠ r, q, r \| N | [A] Eq. 5 + Thm 2; [B] p.2 | yes |
| Σ dim = N, complete | [A] Eq. 17, Thm 1 | yes |
| S_q = exact-period-q span | [A] (a); [B] p.5 citing Part I Thm 10 | yes |
| V_m = ⊕_{q\|N/m} S_q = period-N/m fields | [A] (b) (sum of S_q has period = lcm of the q's) + Example 1 (N = 256, m = 4) | yes. A period-N/m field is one whose nonzero layers all have q \| N/m. [A] does not state the identity in this V_m form, but it follows from (a) and (b) together. |
| Projector P_q[i,j] = c_q(i−j)/N (the validator's route) | [B] Eq. 8 P_q = B_q/q on ℝ^q, tiled to ℝ^N by Eq. 12 (1/M)[P_q], N = qM | yes. The entries are c_q(i−j)/(qM) = c_q(i−j)/N. |

One difference in convention: Vaidyanathan works in ℝ^N (real integer bases), and the run works in ℂ^N. Each S_q is spanned by real vectors, so its complex span is the same projector. This changes nothing.

### 3.2 σ_× ∝ b²: spectral dimension on products of circles

**[E] G. Calcagni, D. Oriti, J. Thürigen, "Spectral dimension of quantum geometries", Class. Quantum Grav. 31 (2014) 135014, arXiv:1311.3340.** OPENED through ar5iv (https://ar5iv.labs.arxiv.org/html/1311.3340) using a fetch summarizer, so I did not read it line by line. What came back from §3 and §3.1:
- "a compact topology leads to a fall-off of d_S(τ) to zero … the return probability approaches one after diffusion times τ larger than the circumferences."
- The circle heat trace is P_{S¹}(τ) = Σ_{k∈ℤ} e^{−(k/R)²τ} = θ₃(0, e^{−τ/R²}). Read aloud: "P sub S-one of tau equals the sum, over integers k, of e to the minus k over R squared times tau, which equals the Jacobi theta-three function at zero with nome e to the minus tau over R squared." For the torus with equal radii, P_{T^d} ∝ [P_{S¹}]^d. Read aloud: "P sub T-d is proportional to P sub S-one raised to the d."
- For ordered radii R₁ ≥ … ≥ R_d, d_S takes "plateaux at heights corresponding to intermediate integer dimensions". Fig. 2 shows T² at (R₁, R₂) = (1, 1), (1, √3/2), (3, 1/3).
- **Unresolved:** the summarizer quoted the prose as "d_S(τ) = d = 1 for τ < R⁻² … fall-off to zero for τ > R⁻²". In the quoted formula the trace depends only on τ/R², which puts the fall-off at τ ~ R², the same as the record's σ_× ∝ b². Either the paper uses a different convention for R in the prose, or the summarizer garbled it. I did not see the PDF text myself. Someone should read §3.1 of arXiv:1311.3340 directly before quoting the prose.

The exponent 2 itself is standard diffusion: on a circle of length b the heat trace is a function of σ/b² alone. Poisson summation (the Jacobi theta identity) is what the record's run d already uses (`dimension-scale-flow/README.md:222-225`). The product theorem P_{G×H} = P_G·P_H is the graph version of [E]'s torus factorization. Searched but **not opened**: arXiv:1510.08706 (Thürigen thesis; I checked its abstract and ar5iv, with no torus passage found), 1708.07445 and 2005.14210. None of these is cited here.

## 4. Standard counterparts

| Term in the ask | Mainstream counterpart | In vocabulary.md? |
|---|---|---|
| Sector V_m = m·ℤ_N (period N/m fields) | The q-periodic subspace P_{N/m}, which is the direct sum of the Ramanujan subspaces S_q over q \| N/m (Vaidyanathan [A]; Muresan–Parks EPSD) | **No.** harmonic-law.md gives Bloch folding and commensurate superstructure, but vocabulary has no row |
| Layer S_q | Ramanujan subspace, the exactly-q-periodic subspace | No |
| d(N) sectors / divisor ladder | Ramanujan Periodicity Transform, which splits ℂ^N into K = d(N) orthogonal exact-period pieces | No |
| Spectral-dimension flow on ℤ_a × ℤ_b | Spectral dimension on a torus with unequal radii; compactification dimensional reduction ([E] §3.1) | No (no spectral-dimension row) |

Proposed entries. I have not added them; adding them is a writer's or Chazz's call:
1. **Sector ladder / V_m** → "q-periodic subspace = ⊕_{q|N/m} Ramanujan subspaces S_q (Vaidyanathan 2014; Muresan–Parks 2003 exactly-periodic decomposition)". The selection-rule §3 / harmonic-law sub-cycle row is the place.
2. **Spectral-dimension flow** → "spectral dimension of a compact product (torus with unequal radii): intermediate integer plateaus, crossover at diffusion time ∝ radius²". Source: [E].

## 5. Known answers to check against

- dim S_q = φ(q), with Σ_{q|N} φ(q) = N. At N = 6, the divisors {1, 2, 3, 6} give φ = {1, 1, 2, 2}, and [A] Eq. 19 prints the full 6 × 6 integer matrix F_6.
- Ramanujan sums for q ≤ 5, one period each ([A] p. 2): c₁ = {1}, c₂ = {1, −1}, c₃ = {2, −1, −1}, c₄ = {2, 0, −2, 0}, c₅ = {4, −1, −1, −1, −1}. [B] p. 5 gives c₁₂(n) for n = 0…11 as 4, 0, 2, 0, −2, 0, −4, 0, −2, 0, 2, 0.
- [A] Example 1: N = 256 with x of period 64. The projections onto S_{2⁷} and S_{2⁸} vanish, S_{2^k} is nonzero for k ≤ 6, and the DFT support is the multiples of 4.
- [B] p. 2: at N = 12 the exact-period subspaces for periods dividing 12 are mutually orthogonal, and those for non-divisors are not. This is a ready discrimination control.
- [E]: the T^d trace is the product of circle θ₃ traces. With unequal radii, d_S steps through intermediate integer plateaus. The numbers in the dimension-scale-flow record already reproduce this, though they cite no source.

## 6. Open points for Chazz

1. **Canon citation.** Should selection-rule §3 / harmonic-law name the Ramanujan subspaces (Vaidyanathan 2014; Muresan–Parks 2003) as the standard counterpart of V_m? That is a vocabulary.md entry, and adding one is a canon change.
2. **Page numbers.** The record's "from p. 4113" (`sector-ramanujan-layers/README.md:16`) disagrees with [B]'s pp. 4145–4157. A writer should fix the record once the IEEE page has been opened. I could not open it.
3. **The prose in [E]**, "τ > R⁻²" versus τ ~ R², needs a direct read of arXiv:1311.3340 §3.1 before anyone quotes it.

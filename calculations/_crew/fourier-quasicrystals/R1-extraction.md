# saved verbatim by lead (#7)

note from literature-2: #7 (d) KURASOV-SARNAK arXiv:2004.05678v1 (12 Apr 2020). OPENED: PDF pages 1-11 read directly as images, not a summary.
CONVENTION (differs from AKKV): h^(gamma) = integral h(t) e^(i gamma t) dt, no 2 pi in the exponent. Read: h-hat of gamma equals the integral of h of t times e to the i gamma t, dt.
GENERAL (eq 8-29): P, Q a stable pair with P(z) = 1 + sum_{m in M_P} a_P(m) z^m and Q(z) = eta z^ell P_iota(z), where P_iota(z) is P with z_j replaced by 1/z_j and its coefficients conjugated. log P(z) = sum_{k in Z+^n} c_P(k) z^k with
  c_P(k) = sum_{nu=1}^{|k|} sum_{m_1+...+m_nu = k} (-1)^nu a_P(m_1)...a_P(m_nu) / nu   (eq 12, as printed).
  Read: c-sub-P of k is the sum over nu from 1 to the size of k, and over ways to write k as a sum of nu exponents m from M_P, of (-1) to the nu times the product of the coefficients a_P, divided by nu.
  Careful on signs: log(1+u) = sum (-1)^(nu+1) u^nu / nu, and P = 1 + sum, so eq 10 as printed may carry a sign slip. Derive c_P numerically from log P before use. In the worked example (eq 42) I re-derived the sign below and it is consistent.
  xi_j = ln b_j > 0, F(s) = P(b_1^-s, ..., b_n^-s). Support Lambda_P = {gamma : F(i gamma) = 0}, all real.
  SUMMATION (eq 27): sum_{gamma: F(i gamma)=0} h^(gamma) = (xi.ell) h(0) - sum_k (xi.k) c_P(k) h(xi.k) - sum_k (xi.k) c_Q(k) h(-xi.k).
  Read: the sum over zeros gamma of h-hat of gamma equals xi dot ell times h of zero, minus the sum over k of xi dot k times c_P of k times h of xi dot k, minus the same with c_Q at minus xi dot k.
  Spectrum is contained in L+ union -L+ union {0}, where L+ = {m_1 xi_1 + ... + m_n xi_n, m_j >= 0, not all zero}.
  Sanity case (eq 40): P = 1 - z_1 gives gamma_n = 2 pi n / xi_1, which is Poisson.
FIRST NON-TRIVIAL EXAMPLE (sec 3, eq 41-44):
  P(z1,z2) = 1 - (1/3) z1 + (1/3) z2^2 - z1 z2^2. Self-dual: ell = (1,2), eta = -1, Q = P.
  Read: P of z-one, z-two equals one, minus one third z-one, plus one third z-two squared, minus z-one times z-two squared.
  F(s) = 1 - (1/3) b1^-s + (1/3) b2^-2s - b1^-s b2^-2s.
  ZERO CONDITION (eq 43): 3 sin((xi1/2 + xi2) gamma) + sin((xi1/2 - xi2) gamma) = 0.
  Read: three sine of (xi-one over two plus xi-two) times gamma, plus sine of (xi-one over two minus xi-two) times gamma, equals zero.
  I checked by hand that P(e^ix, e^iy) = -(2i/3) e^(i(x/2+y)) [3 sin(x/2+y) + sin(x/2-y)], so this is right. All zeros are simple, gamma_0 = 0 is a zero, and they are symmetric about 0.
  COEFFICIENTS (eq 42): c(n1, 2 n2) = - sum over k1,k2,k3 >= 0 with k1+k3 = n1 and k2+k3 = n2 of (k1+k2+k3-1)! (-1)^k2 / (k1! k2! k3! 3^(k1+k2)).
  Read: c of n-one, two n-two equals minus the sum over k-one, k-two, k-three, with k-one plus k-three equal n-one and k-two plus k-three equal n-two, of (k-one plus k-two plus k-three minus one) factorial times minus one to the k-two, over k-one factorial k-two factorial k-three factorial times three to the (k-one plus k-two).
  I re-derived this from log F = -sum_k (1/k)((1/3)b1^-s - (1/3)b2^-2s + b1^-s b2^-2s)^k by the multinomial expansion: it matches.
  FORMULA (eq 44): sum_j h^(gamma_j) = (xi1 + 2 xi2) h(0) - sum_{(n1,n2) in Z+^2} c(n1,2n2) (n1 xi1 + 2 n2 xi2) [h(n1 xi1 + 2 n2 xi2) + h(-(n1 xi1 + 2 n2 xi2))].
  Read: the sum over zeros of h-hat at gamma-j equals (xi-one plus two xi-two) times h of zero, minus the sum over pairs of c times (n-one xi-one plus two n-two xi-two) times [h at that point plus h at minus that point].
  TWO TYPOS in the printed eq 44: it says 2 n2 b2 where it should be 2 n2 xi2, and it says c is given by (43) where it should be (42).
  Non-periodic iff xi1/xi2 is irrational (eq 45). Then dim_Q span{gamma_j} = infinity (Lemma 1, via Liardet/Lang). If xi1/xi2 is rational, it is a generalized Dirac comb.
  The paper fixes no specific b1, b2. Pick any b1, b2 > 1 with ln b1 / ln b2 irrational, e.g. b1 = 2, b2 = 3.

note from literature-2: #7 (a) AKKV arXiv:2407.11184v1 (15 Jul 2024; Invent. Math. 239 (2025) 321-376). OPENED: PDF pages 1-10 and 24-27 read as images.
CONVENTION: f^(y) = integral f(x) e^(-2 pi i <x,y>) dx.
DEF 2.1 var(b): the number of sign changes in b_1, ..., b_n after discarding zeros. (Def 3.1 also defines var-bar: zeros get the signs that maximize the changes.)
LEE-YANG POLYNOMIAL (intro): p(z) != 0 whenever all |z_i| < 1 or all |z_i| > 1.
DEF 2.2 STRICT LEE-YANG VARIETY: an equidimensional closed X in (P^1)^n of dimension c = n - d with
  (1) X invariant under z -> 1/conj(z), coordinatewise;
  (2) every z in X has z in X(T) = X cap T^n, or var(log|z|) >= d;
  (3) X(T) lies in the smooth part of X.
CONSTRUCTION (eq 1): Lambda(X,L) = {x in C^d : exp(2 pi i L x) in X}, with L in R^(n x d) and exp taken entrywise.
  Read: Lambda of X, L is the set of complex d-vectors x such that e to the 2 pi i L x lies in X.
THM 2.3: X strict Lee-Yang of dimension n - d, all d x d minors of L positive. Then Lambda(X,L) is real, Delone, an FQ, with spectrum in Lambda prime(L) = {L^t k : k in Z^n, var(k) < d}.
  Read: L-transpose times k, for integer vectors k with fewer than d sign changes.
THM 2.6:
  (1) Bohr almost periodic, with density c_0 = sum_{I, |I|=d} L_I d_I. L_I are the d x d minors; d(X) = (d_J) is the multidegree.
  (2) dim_Q Lambda prime <= n; #(Lambda prime cap B_R) = C R^n + O(R^(n-1)).
  (3) COEFFICIENTS: c_xi = sum_{k in Z^n, L^t k = xi} c_{L,k}, with |c_{L,k}| <= c_0 and c_{L,k} = sum_{|I|=d} L_I m^_{[n] minus I}(k).
SEC 7 (Def 7.1, eq 9), IMPLEMENTABLE: Y(R) = {y in R^n : exp(2 pi i y) in X}, a Z^n-periodic manifold of dimension c. dm_I = |dx_{i1} wedge ... wedge dx_{ic}|, the c-volume in the I coordinates.
  m^_I(k) = integral over Y(R) cap [0,1]^n of e^(-2 pi i <x,k>) dm_I(x).
  Read: m-hat-sub-I of k is the integral over one period cell of the real torus locus of e to the minus 2 pi i x dot k against the I-coordinate volume.
  Lemma 7.2: the support is in {var(k) < d}, and m^_I(0) = d_{[n] minus I}.
  For a CURVE (c = 1, n = 3, d = 2): c_{L,k} = L_{12} m^_3(k) + L_{13} m^_2(k) + L_{23} m^_1(k), where m^_j(k) = integral along the torus curve (unit cell) of e^(-2 pi i <x,k>) |dx_j|. Lemma 4.x orientation details: not read.
THM 2.9: every discrete FQ is stealthy hyperuniform; gamma^ = sum |c_xi|^2 delta_xi; c_0 real positive = density; sup_x |N_R(x) - c_0 Vol(B_R)| = O(R^(d-1)).
THM 2.5 / 6.7: with Q-independent minors and irreducible X not a torus coset, dim_Q Lambda = infinity and |Lambda cap A| < r^(m+1) for dim_Q A = m.
COR 6.10(2), NEW FOR SURVEY B ROW 6: such Lambda meets EVERY cut-and-project set from a lattice in R^d x R^N in at most r^(d+N+1) points. So these FQ are far from model sets.
EXPLICIT d=2 EXAMPLE (Ex 1.3 and 3.7):
  X in C^3: p1 = (1-2i) - z1 - z2 + (1+2i) z1 z2 = 0, p2 = 1 - (1+i) z1 - (1-i) z3 + z1 z3 = 0.
  Parametrization: t -> ((-1+i+t)/(-1-i+t), (-i+t)/(i+t), (1+i+t)/(1-i+t)).
  L x = (x1, x2, -sqrt2 x1 + sqrt3 x2). Its 2x2 minors are 1, sqrt2, sqrt3.
  Lambda solves, with theta = (x1, x2, -sqrt2 x1 + sqrt3 x2):
    -4 sin(pi th1) cos(pi th2) - 4 sin(pi th2)(sin(pi th1) + cos(pi th1)) = 0
    2 sin(pi th1) cos(pi th3) - 2 sin(pi th3)(2 sin(pi th1) + cos(pi th1)) = 0.
  Read: minus four sine pi theta-one cosine pi theta-two, minus four sine pi theta-two times (sine pi theta-one plus cosine pi theta-one), equals zero; and two sine pi theta-one cosine pi theta-three, minus two sine pi theta-three times (two sine pi theta-one plus cosine pi theta-one), equals zero.
  DENSITY = 1 + sqrt2 + sqrt3 (about 4.146).
  Spectrum is in {(k1 - sqrt2 k3, k2 + sqrt3 k3) : sign(k) not (+,-,+) or (-,+,-)}. #(Lambda prime in [-R,R]^2) = (1/9)(10 sqrt2 + 3 sqrt3) R^3 + O(R^2), and vol P is about 2.1487.
  A CHECKABLE GROUND TRUTH: count the points of Lambda in a big disk and divide by area; it should give 4.146.
Remark 6.5: Gr+(2,4) parametrization L(w,x,y,z) = [[1,0],[0,1],[-wy, wxy+z],[-w, wx]] (rows), minors positive iff w,x,y,z > 0.
Q1-Q5 VERBATIM (sec 2.4):
  (1) Can all Delone FQ-sets in every dimension be obtained via our construction, namely as Lambda(X,L) with strict Lee-Yang X and L with positive minors?
  (2) If X is Lee-Yang but X(T) is not smooth, is it still true that Lambda(X,L) is an FQ-set, possibly with multiplicities? If so, can every FQ-set be obtained in this way?
  (3) If there is a negative answer to question (1) or (2), can every (Delone) FQ-set be obtained from some suitable modification of our construction, namely as Lambda(X,L) with an algebraic variety X and a matrix L?
  (4) Can all FQ-sets in every dimension be obtained as the common zeros of a real-rooted system of trigonometric equations?
  (5) Can the zero set of every real-rooted system of trigonometric equations be obtained as Lambda(X,L) with X Lee-Yang and L with positive minors?
  They add: all have positive answers in dimension one, and Q1 holds for Delone FQ from the Lawton-Tsikh construction (Sec 8).

note from literature-2: #7 (b) EDWIN-LIN arXiv:2412.05485v1 (7 Dec 2024, MIT, unrefereed as far as I saw). OPENED: PDF pages 1-9 read as images.
Setup: Lambda in R^d is an FQ via sum f^(lambda) = sum c_s f(s). Coefficient growth rate P: #(Lambda cap B_r) + sum_{s in B_r} |c_s| = O(r^P). Spectrum growth rate N: #(S cap B_r) = O(r^N).
Err(r, Lambda) = #(Lambda cap B_r) - c_0 pi r^2; Nerr = r^(-1/2) Err.
  Read: Err of r is the number of points of Lambda in the disk of radius r, minus c-zero pi r squared.
PROVED:
  Thm 1.1 (d=2, any FQ): #(Lambda cap B_r) = c_0 pi r^2 + O(r^(1 - 1/(2P-1))). A lattice has P = 2, giving r^(2/3).
    Read: big-O of r to the one minus one over (two P minus one).
  Thm 1.2 (d=2, uniformly discrete): sum_{s in B_r} |c_s|^2 = c_0 pi r^2 + O(r^(2/3)).
  Cor 1.1: if #(S cap B_r) = O(r^N), then sum |c_s| = O(r^(1+N/2)) and the error is O(r^(N/(N+1))).
  Thm 1.3 (d=2, uniformly discrete, spectrum rate N): (1/R) integral_0^R |Err| dr = O(R^(1/2) + R^((3N-4)/(3N-1))).
  Thm 1.4 (d=2, any FQ): liminf (1/R) integral_1^R |Nerr|^2 dr >= (1/(2 pi^2)) sum_{gamma in S_rad} |l(gamma)|^2 / gamma^3 > 0, where l(gamma) = sum_{|s| = gamma} c_s. Hence Err = Omega(r^(1/2)).
  Thm 1.5 (R^d, rate P): error O(r^((2P-d)(d-1)/(2P-(d-1)))).
  Thm 1.6 (R^d, uniformly discrete): sum_{s in B_r} |c_s|^2 = c_0 Vol_d(B_r) + O(r^(d(d-1)/(d+1))).
  Cor 1.2: the error is O(r^((N/(N+1))(d-1))).
CONJECTURED or OPEN (their words):
  - In R^d: #(Lambda cap B_r) = c_0 Vol_d(B_r) + Omega(r^((d-1)/2)).
  - It is unclear whether Thm 1.3 is uniformly sharp; for N = 3, 4 they believe 1/2 may be the best exponent.
  - Open question: is there a uniformly discrete FQ in R^2 with limsup |Err| / r^(1/2) < infinity? (It is infinite for shifted Z^2.)
  - Prior bound from AKKV: O(r^(d-1)).
NUMERICS (Ex 2, Fig 3): Lambda = {f = 0, g = 0} with
  f = sin(pi x) cos(pi y) + sin(pi y)(sin(pi x) + cos(pi x)),
  g = sin(pi x) cos(pi(-sqrt2 x + sqrt3 y)) - sin(pi(-sqrt2 x + sqrt3 y))(2 sin(pi x) + cos(pi x)).
  This is EXACTLY AKKV Ex 1.3 (same equations up to constant factors), with N = 3. A log-log fit of integral_0^R |Err| dr against R over log R in about [4.6, 6.0] gives 0.73382 R^1.52889. The mean |Err| therefore grows about like R^0.53, which they read as near 1/2. Their Appendix A has more numerics; I did not read it.
  Ex 1 (eq 1.3) is another d=2 FQ: L = [[-pi/34, -sqrt11 pi/56], [3 sqrt7/65, -3/10], [sqrt5/9, sqrt3/25]] (rows), with X: f1 = (1-2i) - z1 - z2 + (1+2i) z1 z2, f2 = 1 - (1+i) z1 - (1-i) z3 + z1 z3. This is the same X as AKKV Ex 1.3. Its spectrum is in {L^t k : at most 1 sign change}.
GROUND TRUTH FOR THE CALCULATOR: reproduce Fig 3 (slope about 1.529, N = 3) on AKKV Ex 1.3. It is cheap and a direct test of a point-generation pipeline.

note from literature-2: #7 (c) WEI arXiv:2610.10652v2 (25 Oct 2026, 68 pp). OPENED: PDF pages 1-5 and 66-67 read as images. Sections 2-11 (the proofs) NOT read.
PROVENANCE, stated by the paper itself in its Use of AI section, p67, verbatim: The principal mathematical ideas, constructions and proofs were generated by GPT ... Claude reviewed the mathematics ... Codex wrote and revised the exposition, typeset the paper ... The author ... takes responsibility for the entire content.
  I report this without judging it. It is one more reason to treat the classification as UNVERIFIED (Survey B row 2).
DEF 1.1: an FQ measure is mu = sum a_x delta_x whose FT is a measure sum c_xi delta_xi, both supports locally finite, coefficients nonzero, and sum_{B_R} |a_x| + sum_{B_R} |c_xi| <= C R^N0. Kernel e^(-2 pi i <x,xi>).
DEF 1.2: integer-mass means a_x in Z_{>0}.
THM A (Delone classification), verbatim: An integer-mass measure on R^d is an FQ measure with Delone support if and only if it is a section of an effective Lee-Yang cycle with strict Lee-Yang reduced support, by a matrix with positive maximal minors, counted with weighted local intersection degrees. Here Delone support may be replaced by uniformly discrete support: every nonzero integer-mass FQ measure has relatively dense support.
THM B, verbatim: An integer-mass measure mu is an FQ measure if and only if mu = nu_0^(X,L) for an effective Lee-Yang cycle X of codimension d in (P^1)^n for some n >= d, and a matrix L in R^(n x d) with positive maximal minors. The support of the cycle can be required to satisfy ordinary sign variation off the torus. The support of mu is the common complex zero set of finitely many trigonometric polynomials real-valued on R^d, with frequencies in its spectral group. For unit masses the cycle can be chosen reduced, with local intersection degree one at every physical root, equivalently smoothness and transversality there.
THM C: for every real phase theta, the sections nu_theta^(X,L) form a vaguely continuous, uniformly translation-bounded family of FQ measures. Spectra lie in L^t Z^n, with spectral total variation O((1+R)^n) in B_R. Conversely, every integer-mass FQ is such a section.
THM D (linear spectral height): the spectrum generates a free abelian group of finite rank n, and ||k|| <= C_L (1 + ||L^t k||) whenever L^t k is in Lambda prime. So #(Lambda prime cap B_R) = O((1+R)^n).
  Read: the norm of k is at most C-sub-L times one plus the norm of L-transpose k.
COR 12.1: the nonempty Delone FQ in R^d are exactly the Lambda(X,L), strict Lee-Yang X, positive minors. The unit-mass FQ are exactly the sections where every physical root has local intersection degree one.
AKKV status per Wei: Q1 answered (Thm A); Q2 both parts (Thm C plus B); Q4 (Thm B); Q3 does not arise; Q5 NOT addressed (his inverse theorem assumes an FQ measure on the zero set).
CHECKABLE EXAMPLE 1.6 (a collision; it shows unweighted counting fails):
  X = closure of {z1 z2 = 1} union {z1^2 z2 = 1} in (P^1)^2, L = (1, sqrt2)^t.
  Lambda_theta = (Z - th1 - th2)/(1+sqrt2) union (Z - 2 th1 - th2)/(2+sqrt2).
  With a = 1/(1+sqrt2) and b = 1/(2+sqrt2), a/b = sqrt2.
  At theta = 0: nu_0 = sum_j delta_(aj) + sum_j delta_(bj), and nu_0^ = a^-1 sum_j delta_(j/a) + b^-1 sum_j delta_(j/b). This is mass 2 at 0 (collision) and an FQ.
  The unweighted nu_0 - delta_0 has FT nu_0^ - d xi, which has an absolutely continuous part, so it is NOT an FQ.
  At theta = (0, 1/2) the cosets are disjoint: relatively dense but not uniformly discrete.
  Read: nu-zero is the sum over integers j of delta at a j plus delta at b j; its transform is a-inverse times the comb at j over a plus b-inverse times the comb at j over b.
NEW STATED QUESTIONS (sec 13):
  13.1 Can local colengths recover the masses (Cohen-Macaulay case)?
  13.2 Can the number of real trigonometric equations in Thm B always be d?
  13.3 Are there effective bounds on the spectral-group rank and C_L?
  13.4 Is there an intrinsic Lee-Yang representative, independent of L and the compression S?
Also cited there, SEARCH-ONLY: Kummer announced at KTH on 24 Mar 2026 (joint with Alon) that every uniformly discrete FQ is almost periodic of toral type.
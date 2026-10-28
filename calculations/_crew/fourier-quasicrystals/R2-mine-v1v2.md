# saved verbatim by lead

FULL TEXT for files/R2-mine-v1v2.md (Write refused by read-only hook; a writer must save this). Read-only, no script run; 5 range-reading passes over v1 (72 files), v2 (30), analysis (10 + captures). (derived) = my reading of code, not stated in files, not numerically verified.

## 1 TL;DR
- No new math object. ~95% standard: circulant/Toeplitz, heat kernel on a cycle, Schur complement, seesaw, RG running, CMA-ES, Fibonacci-chain Laplacian.
- One family worth carrying to FQ: kernels on Z_360 with Fourier support = divisor set D(360) or triads (n,2n,3n); gcd-class (Ramanujan-span) variant; axiom A4 (divisor-closed DFT support + exactly one zero distance). ~15 files.
- Accidental (derived, two independent passes agree): the triad-kernel embedding search reduces to finding 9 points in Z_360 with all 36 cyclic distances distinct = modular Golomb ruler / Sidon-type problem.
- Validation thin: only chi2 printouts; no file checks a math property (e.g. PSD). analysis/ is standard neutrino algebra, all PASS in run captures.

## 2 Ranked findings
F1 Divisor-spectrum cosine kernel on Z_360. v1/Archived-Notebook-2.md:791-960 (op_C360_stable, op_C360, build_full_divisor_kernel); v1/resonant-pipeline-3.py:82-111; resonant-pipeline-4_.py:36-78,180-205; gcd variant resonant-pipeline-2.py:83-105, triadic-kernel-5.py:143-199 (v2..v5).
 K(d) = Σ_{k|360} w_k cos(2πkd/360), w_k = φ^(−r(k)), φ = 97/60. Reads: K of d equals the sum over every divisor k of 360 of w sub k times cosine of two pi k d over 360; w sub k is phi to the minus r of k, r(k) the rank of k among divisors, phi = 97/60.
 gcd variant: L_gcd(d) = mean |L(dprime)| over gcd(dprime,360) = gcd(d,360).
 No stored run. Counterpart: real part of DFT of weighted indicator of D(360); w>=0 gives positive-definite function (Bochner/Herglotz on Z_N); gcd-class functions = Cohen even functions mod N, basis Ramanujan sums c_q(d), q|N, DFT-closed. Min-max normalisation (triadic-kernel-5.py:736-751, axiom-pipeline-7_.py:355-371) can break PSD. FQ: finite Fourier pair, divisor-supported spectrum; toy for Poisson-type self-duality, joint support/uncertainty, Ramanujan expansions.

F2 Triad parent state + triad kernel; accidental Sidon search. v2/_Harmonic Parent-State on ℤ₃₆₀.py:22-76 state, 83-155 selection, 221-257 kernel, 260-314 score/search, RESULTS 574+; v1/triadic-kernel-1..5 (tk-5:584-616,637-689); v1/axiom-pipeline-7_.py:31-74,219-252,331-424; axiom-pipeline-3.py:33-185; v2/Flavor-Notebook-2.md:22-197.
 Seeds n with n,2n,3n in D(360) iff 6n|360 iff n|60 (I checked). L(d) = Σ_triads |a_n|² [cos nθ + cos 2nθ + cos 3nθ], θ = 2πd/360. Reads: L of d is the sum over triads of the squared magnitude of a sub n times cos n theta plus cos 2n theta plus cos 3n theta, theta = two pi d over 360.
 L depends only on d so toeplitz_err ≡ 0; score = 0.1 × #distinct cyclic distances; recorded 3.6 = all 36 distinct (seed 123). Run: Notebook-1:2157-2169 (20 active freqs, lambda_up 0.2164). Counterpart: autocorrelation of weighted Dirac comb; Sidon/difference sets. FQ: sparse spectrum sampled on set with controlled difference set (Meyer flavour); next step nobody did: replace points by a model set.

F3 Axiom A4: divisor-closed DFT support + one zero distance. v2/360-axioms.txt:21-113 (= Flavor-Notebook-1.md:1-119); code Core 9-Site Library.py:64-91, flavor-pipeline-5-table.py:92-113, utoy-2.py:299-315,949-965, Final 9-parameter….py:20-31.
 n in D and m|n implies m in D, D = {n : khat(n) ≠ 0}; exactly one d* with zero weight; N minimal. Claim N=360, d*=7 left as insert your Proposition (line 119): unproved. A2 (K PSD) never checked. Closest thing to a discrete Poisson-pair support problem; possibly new as a pairing (unchecked against literature).

F4 Divisor-frequency structure factor. v2/toy_emergent_model.py:84-136, utoy-2.py:217-250, toy_emergent_model-4.py:48-108. H_n(d) = |Σ_j v_n(j) e^{−i d φ_j}|². Reads: H sub n of d is the squared magnitude of the sum over sites j of eigenvector n at j times e to the minus i d phi sub j. = Fourier coefficients of point measure Σ_j v(j) δ at φ_j (diffraction amplitude) restricted to divisor frequencies.

F5 κ^d Toeplitz/circulant with deleted distance, as Hadamard multiplier. flavor-pipeline-1.py:54-74, axiom-pipeline-1.py:5-38 (semigroup K_t⊙K_s = K_{t+s}), v6-kernal-* (5-x11_:132-168), align-*.py, matrix.py (κ^d/τ(d)), v2 Forbidden {2,4,7}.py:42-100, v6-17c:93-109. K_ij = κ^{d(i,j)}, 0 at d in F; Φ(X) = K⊙X (⊙ Hadamard). Counterpart: Kac–Murdock–Szegő / symmetric circulant. Open checkable: does deleting a band keep PD? unchecked anywhere. Identity (derived): K⊙(u v*) = D_u K D_v*, so in-sector phases cannot change singular values.

F6 Heat kernel on C_360. uni-toy-2.py:47-194; ops-v1..3 (ops-v3:33-54,80-92). λ_k = 2 − 2cos(2πk/N), K = Φ† diag(e^{−λ_k}) Φ. Entries = e^{−2} Σ_m I_{n+mN}(2): Poisson summation on Z/N. Textbook.

F7 Fibonacci-chain Laplacians. quasi-c1.py:28-75, quasi-cfib.py:39-341, quasi-cfib-2.py:35-130, v2/quasi-cfib-3.py:76-195, v2/Operator-First 2D Fibonacci….py:42-200 (RESULTS 507-558: 273 sites, λmin 0.0222), toy_emergent_model-5.py:53-74. L = D − A; L_int = L_x⊗I + I⊗L_y. Off-diagonal Fibonacci Hamiltonian (Kohmoto–Kadanoff–Tang), square Fibonacci (Damanik–Gorodetski, not re-read). Open-boundary approximants 13/21/34; no trace map, no cut-and-project, no diffraction. No asserts.

F8 Coset projectors/partial DFT: flavor-triadic-1.py:349-394, base.py:28-50, 60-120-180-kernel-2.py:100-150 (K9 = P†K3P rank ≤3; stored fit chi2 56474.5 at kernel.py:983-985). Standard.

F9 Standard tooling: Schur 9→3 + type-I seesaw (all); 1-loop RGEs (resonant-16c.py:447-505, axiom-pipeline-1.py:410-541, n360-pipeline-1.py:217-345); Kuramoto–Daido 5/6 harmonics (emergent-4-x11.py:134-292); Lax-type flow (toy-4:375-406); adjacency spectral embedding (n360:102-168); NCG tests on commutative algebra (emergent-7-color, emergent-9, first-zero-order-tests) pass trivially; CMA-ES best chi2 5.944 with 17 params vs 18 targets (Flavor-Notebook-1.md:6076-6156).

analysis/: all standard, all PASS in captures (bloch_rederivation V1-V3 to 1e-13; d2 Takagi + mu-tau reflection; d3 r* matches lab to 10 digits; full3x3_fourier ground truth). No FQ relevance.

## 3 Outside: no papers opened for this item; counterparts named from standard knowledge, verify before citing.
## 4 Dead ends: d=7 rule on 9-ring never fires (max distance 4); 7 divides 840 and 2520 so the forbidden-7 header is inconsistent; 24-cell NCG Y=0 across eigenspaces (spectrum 0,4^4,8^9,10^8,12^2 correct), not a spectral triple; uni-toy-1 YY† diagonal so no mixing; quasi rotations give CKM = C12 by construction; Final header chi2 6.4 vs pasted 9.46e9.
## 5 Ground truth: n,2n,3n | 360 iff n | 60 (12 seeds); 24-cell spectrum above; ring-9 circulant eigenvalues 1 + 2Σ_{d≤4, d∉F} κ^d cos(2πkd/9); max distinct distances for 9 points = 36.
## 6 For Chazz: is A4 (N=360, d*=7 minimal) an intended theorem, given the proof is blank and 9-site code never realises d*=7? Pursue F1-F3 as an FQ calc topic?
# saved verbatim by lead from board notes

R2-mine-fq (item 6). The read-only hook refuses Write; please have a writer save this as files/R2-mine-fq.md.

TL;DR: ~/rAI/Flavor has almost nothing usable for Fourier quasicrystals. Scope: 207 real .py files (venv, .claude/worktrees and .git excluded) plus .md/.tex. Grep for poisson, almost periodic, Lee-Yang, stable polynomial, exponential polynomial, Dirac comb, spectral measure, structure factor, Bragg, cut-and-project, model set, Penrose, theta function, Ramanujan sum returns ZERO hits. The only quasicrystal content is graph Laplacians on Fibonacci chains, used as flavor-toy internal spaces. No diffraction, no Fourier transform of point sets, no Poisson-type identity, no Z[phi] arithmetic. Nothing is validated against ground truth: the toys print their own outputs and score chi2 against SM targets. The repo inventory (my note on #3) remains the stronger source; for comparison, calculations/divisor-window-diffraction/fib_cut_project.py is a validated 1-D model-set generator.

Findings, ranked by use to R1:

1. Fibonacci substitution word, A->AB, B->A.
   Where: research-development/flavor/v1/quasi-cfib.py:39 fibonacci_word (copies in quasi-cfib-2.py:35, v2/quasi-cfib-3.py:76, v1/quasi-c1.py:28, and the v2 Operator-First 2D Fibonacci script :42); also v2/toy_emergent_model-4.py:~110 (a different, slice-based generator).
   What: the standard Fibonacci substitution sequence, a known object (Sturmian word of slope 1/phi). Correct by construction, not gated.
   Use: a seed for a symbolic Fibonacci point set. It overlaps with fib_word in calculations/fourier-module-selection (:115), which is gated. Low marginal value.

2. Fibonacci-chain tight-binding / Laplacian operators.
   Where: quasi-cfib.py:51 fibonacci_chain_adjacency (bond weights 1.0/1.1/0.9 by local AB pattern, open chain); toy_emergent_model-4.py:122 build_internal_graph_fibonacci (bond A=1.0, B=0.618, open chain); quasi-cfib.py:81 laplacian, :102 cartesian_product_adjacency (graph product G1 box G2, the 2-D patch). Equation: L = D - A. Read aloud: L (the graph Laplacian) equals D (the diagonal degree matrix) minus A (the weighted adjacency matrix).
   Standard counterpart: the off-diagonal (bond-modulated) Fibonacci Hamiltonian. Its spectral measures are a classic object, with a Cantor spectrum of zero Lebesgue measure and purely singular continuous spectrum (Kohmoto, Suto, Damanik and others; from memory, NOT opened).
   Use: this is the only operator-spectral-measure code in the tree. It touches the spectral-measure side of aperiodic order, not crystalline measures. A 13-to-21-site open chain is far too small for spectral-measure work, and the code builds dense O(N^2) matrices.

3. 24-cell graph.
   Where: v2/Operator-First 24Cell Hypercrystal.py:34 vertices_24cell (all permutations of (+-1,+-1,0,0)), :52 adjacency (edges at distance sqrt 2), :81 eigh.
   What: the D4 root-system vertex graph. Its Laplacian spectrum is exact and known.
   Use: only as a lattice-geometry seed for a higher-dimensional Poisson-summation check on D4. Marginal.

4. Divisor-frequency phase energy, a trigonometric polynomial.
   Where: FE/misalignment.py:56 phase_energy and :205 relax_internal_phases. Equation: M = sum over n in D360 and over i,j of (1 - cos(n (phi_i - phi_j))). Read aloud: M (the misalignment) equals the sum over n in D-360 (the divisors of 360) and over site pairs i, j of one minus the cosine of n times phi-i minus phi-j (the phase difference). Operator-Emergence/emergent-1-x76.py:45 and toy_emergent_model-4.py:162 use w6(1 - cos 6 Delta) + w5(1 - cos 5 Delta), with gradient descent at :91 and :170.
   What: an XY-type clock/frustration energy (competing 5- and 6-fold) — standard p-state clock or frustrated XY models.
   Context stamp: FE/misalignment.py uses D360 as a universal selector, which is pre-v0.17.0. Do not reuse it as canon.
   Use for FQ: none directly. A finite cosine sum is periodic, so its zero set is a periodic (trivial) crystalline measure.

5. Fourier-series harmonic analyser.
   Where: analysis/full3x3_fourier.py (header :1-20). It decomposes a function of theta into amplitudes per harmonic k and tests period-pi and reflection symmetry.
   What: a generic DFT of a sampled periodic function. It is audited in its crew context (flavor-obstruction-paper), not for FQ.
   Use: a pattern for harmonic-content gates. Low.

6. Circle Fourier Dirac operator.
   Where: v3/pipe/geometry.py:16, :208. D|n> = n|n>, the number operator on S1 in the Fourier basis.
   What: the same object already in canon spectral-triple.md section 1 and dirac-selection.
   Use: none new.

Not found (each needs new code for the R1 attack):
- FT of Dirac combs or point sets
- Poisson / Guinand / explicit-formula checks
- cut-and-project and windows
- Z[phi] norms
- almost-periodic or Bohr spectra
- exponential polynomials, real-rooted or stable polynomials, Lee-Yang
- spectral measures beyond eigenvalue lists

Feed to R1: the only plausible input is item 2, if the attack wants an operator-side counterexample class (singular continuous spectra, the opposite of pure point). Otherwise R1 should build on the calculations/ model-set code from survey C.

For Chazz: none. Read-only mine, no canon question raised.
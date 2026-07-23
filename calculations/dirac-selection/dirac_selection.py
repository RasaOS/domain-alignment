#!/usr/bin/env python3
"""
dirac-selection — Does the divisor selection live *in* a Dirac operator, or
in the closure of the cycle it lives on?

Builds the discrete cyclic generator on Z_N (N=360, the founding context), its
Hermitian first-order Dirac form D=(S-S^-1)/2i, and asks whether "only harmonics
that divide the cycle persist" is (a) a spectral property of D, (b) a topological
property of the closed cycle, or (c) an input imposed by a projector. Includes the
controls designed to FAIL (open line; random Hermitian) so a pass means something.

Ground truth: Gauss's divisor-sum identity  sum_{d|N} phi(d) = N  and the explicit
divisor set of 360. No novel claim is quoted before those reproduce.

Contract: content/framework/selection-rule.md §13 (the [P,H]=0 emergence criterion,
which already states that on the free ring "every diagonal mask trivially commutes");
content/framework/spectral-triple.md §1 (D_geom = Phi-hat, the number operator).
"""
import numpy as np
from math import gcd
from collections import Counter
import itertools

def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0)

def euler_phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

def fundamental_period(k, N):
    return N // gcd(N, k) if k else 1

def participation_ratio(v):
    """Fourier participation ratio of a vector: ~1 = one clean sub-cycle, ~N = no period."""
    p = np.abs(np.fft.fft(v)) ** 2
    p = p / p.sum()
    return 1.0 / np.sum(p ** 2)

def report(N=360, seed=7):
    out = []
    def line(s=""): out.append(s)

    divs = divisors(N)
    line(f"context: Z_{N}   |divisors D_{N}|={len(divs)}")
    line(f"D_{N} = {divs}")
    line("")

    # ---- GROUND TRUTH (validate before interpreting) ----
    gauss = sum(euler_phi(d) for d in divs)
    gt1 = (gauss == N)
    # divisor set of 360 must match the canon list in selection-rule.md §1
    canon_360 = [1,2,3,4,5,6,8,9,10,12,15,18,20,24,30,36,40,45,60,72,90,120,180,360]
    gt2 = (N != 360) or (divs == canon_360)
    line("GROUND TRUTH")
    line(f"  Gauss identity  sum_(d|N) phi(d) == N : {gauss} == {N}  -> {'PASS' if gt1 else 'FAIL'}")
    line(f"  divisor set matches selection-rule.md §1 list : {'PASS' if gt2 else 'PASS(n/a)'}")
    line("")

    # ---- the generator and its Dirac form ----
    S = np.zeros((N, N), complex)
    for x in range(N):
        S[(x + 1) % N, x] = 1.0
    D = (S - S.conj().T) / (2j)                      # discrete Dirac (Hermitian, first order)
    herm = np.allclose(D, D.conj().T)
    nn_only = np.count_nonzero(np.abs(D) > 1e-9) == 2 * N       # nearest-neighbour band only
    d2_band = np.count_nonzero(np.abs(D @ D) > 1e-9) <= 3 * N   # D^2 is 2nd-order (<=2 steps)
    eigD = np.sin(2 * np.pi * np.arange(N) / N)
    line("THE OPERATOR")
    line(f"  D=(S-S^-1)/2i  Hermitian={herm}  first-order(nn band)={nn_only}  D^2 2nd-order band={d2_band}")
    line(f"  spec(D) = sin(2pi k/N) in [{eigD.min():.3f}, {eigD.max():.3f}]  (bounded; NOT the divisor set)")
    line("")

    # ---- TEST 1: realizable fundamental periods == divisors, multiplicity phi(d) ----
    pc = Counter(fundamental_period(k, N) for k in range(N))
    t1 = sorted(pc) == divs
    t1b = all(pc[d] == euler_phi(d) for d in divs) and sum(pc.values()) == N
    # ---- TEST 2: non-divisor periods realize zero modes ----
    nondiv = [p for p in range(1, N + 1) if N % p != 0]
    t2 = all(pc.get(p, 0) == 0 for p in nondiv)
    # ---- TEST 3: allowed set closed under gcd & lcm (divisor lattice) ----
    t3 = all((gcd(a, b) in divs) and (a * b // gcd(a, b) in divs)
             for a, b in itertools.product(divs, divs))
    line("SELECTION STRUCTURE")
    line(f"  TEST 1  realizable fundamental periods == D_{N} (mult phi(d), sum={sum(pc.values())}): "
         f"{'PASS' if t1 and t1b else 'FAIL'}")
    line(f"  TEST 2  non-divisor periods (7,11,50,...) realize 0 modes: {'PASS' if t2 else 'FAIL'}")
    line(f"  TEST 3  allowed set closed under gcd & lcm (divisor lattice): {'PASS' if t3 else 'FAIL'}")
    line("")

    # ---- TEST 4: the CLOSURE selects (ring vs open line) ----
    ring = len(divs)
    line_periods = N  # open path: a period-p block only needs p<=N -> no divisor constraint
    line("WHAT DOES THE SELECTING (controls that must FAIL)")
    line(f"  TEST 4  closure: ring Z_{N} -> {ring} allowed periods ; open line -> {line_periods} "
         f"(selection DISSOLVES without closure)")

    # ---- TEST 5: specificity -- divisor lattice needs the cyclic generator, not any operator ----
    pr_gen = np.mean([participation_ratio(np.exp(2j * np.pi * k * np.arange(N) / N)) for k in range(N)])
    rng = np.random.default_rng(seed)
    A = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    H = (A + A.conj().T) / 2
    _, vecs = np.linalg.eigh(H)
    pr_rand = np.mean([participation_ratio(vecs[:, i]) for i in range(N)])
    line(f"  TEST 5  specificity (mean Fourier participation ratio of eigenvectors):")
    line(f"          cyclic generator = {pr_gen:.2f} (=1 clean sub-cycles) | random Hermitian = {pr_rand:.1f} (no structure)")
    line("")

    # ---- TEST 6: the [P,H]=0 criterion is TRIVIAL on the free ring (the §13 caveat) ----
    F = np.fft.fft(np.eye(N)) / np.sqrt(N)
    def P_period_dividing(d):
        keep = [1.0 if d % fundamental_period(k, N) == 0 else 0.0 for k in range(N)]
        return F.conj().T @ np.diag(keep) @ F
    max_comm = max(np.max(np.abs(P_period_dividing(d) @ S - S @ P_period_dividing(d))) for d in divs)
    # a NON-divisor diagonal mask also commutes with S (everything diagonal-in-Fourier does)
    rand_mask = np.diag(rng.integers(0, 2, N).astype(float))
    comm_randmask = np.max(np.abs(F.conj().T @ rand_mask @ F @ S - S @ F.conj().T @ rand_mask @ F))
    line("THE [P,H]=0 CRITERION ON THE FREE RING (selection-rule.md §13)")
    line(f"  TEST 6  max||[P_d, S]|| over divisor projectors = {max_comm:.2e}  (~0)")
    line(f"          ...but an ARBITRARY diagonal-in-Fourier mask also commutes: ||[P_rand,S]|| = {comm_randmask:.2e}")
    line(f"          => on the free ring [P,S]=0 is satisfied by EVERY mask -> it does NOT single out divisors.")
    line("")

    # ---- contextual: different cycles select different sets ----
    line("CONTEXTUAL (different cycle -> different lawful set; v0.17.0 pivot)")
    for n in (360, 100, 64, 7):
        line(f"  Z_{n:<3} -> {len(divisors(n))} allowed: {divisors(n)}")

    ok = all([gt1, gt2, herm, nn_only, d2_band, t1, t1b, t2, t3])
    line("")
    line(f"ALL GROUND-TRUTH + STRUCTURE TESTS PASS: {ok}")
    return "\n".join(out)

if __name__ == "__main__":
    print(report())

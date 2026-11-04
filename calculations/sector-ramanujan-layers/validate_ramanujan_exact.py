#!/usr/bin/env python3
"""Validator for sector-ramanujan-layers (crew item #6): an independent route.

The calculator's script builds S_q as the floating-point SVD span of the N shifts
of c_q and compares projectors in the operator 2-norm. This script uses no SVD,
no DFT and no floating point for the main claims. It works in exact integers:

  * c_q(n) from the Moebius/divisor identity c_q(n) = sum_{d | gcd(q,n)} mu(q/d) d
    (integer by construction), checked against the
    defining exponential sum only as a gate.
  * The orthogonal projector onto S_q is the circulant matrix
    P_q[i,j] = c_q(i-j) / N, so A_q := N P_q is an integer circulant.
  * The canon sector V_m (DFT modes k with m | k) has projector
    P_Vm[i,j] = (1/m) [ (N/m) divides (i-j) ], so B_m := N P_Vm is integer.
  * The period-(N/m) fixed space has projector (1/m) sum_{j<m} T^{j N/m}
    (T the cyclic shift), built here as an integer matrix power sum.

Claims checked exactly (integer equality, residue 0 or not):
  [1] trace P_q = phi(q) and P_q is idempotent  (=> dim S_q = phi(q))
  [2] P_q P_r = 0 for q != r                     (orthogonality)
  [3] sum_{q|N} P_q = I                          (completeness, sum dims = N)
  [5] P_Vm = sum_{q | N/m} P_q for every m | N
  [6] P_Vm = period-(N/m) averaging projector
  control: the wrong ladder sum_{q | m} P_q != P_Vm (count of m where it differs)
Parseval [4] follows from [1]-[3] (orthogonal projectors summing to I); it is
also checked numerically on random integer fields, exactly in integers:
  N ||x||^2 = sum_q x^T A_q x.
"""
import sys
import math
import numpy as np

NS = [12, 30, 60, 360, 64]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    if n == 1:
        return 1
    res, m, p = 1, n, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    if m > 1:
        res = -res
    return res


def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def c_int(q, n):
    g = math.gcd(q, n)
    return sum(mobius(q // d) * d for d in divisors(g))


def c_exp(q, n):
    return sum(np.exp(2j * np.pi * k * n / q) for k in range(1, q + 1) if math.gcd(k, q) == 1)


def circulant(kernel):
    N = len(kernel)
    idx = (np.arange(N)[:, None] - np.arange(N)[None, :]) % N
    return kernel[idx]


def main():
    print("== gate V1: integer c_q(n) (Moebius-divisor form) vs defining exponential sum ==")
    worst = 0.0
    for N in NS:
        for q in divisors(N):
            for n in range(N):
                worst = max(worst, abs(c_int(q, n) - c_exp(q, n)))
    print(f"max |c_int - c_exp| over N in {NS}, q|N, 0<=n<N: {worst:.3e}")
    g1 = worst < 1e-9
    print("V1", "PASS" if g1 else "FAIL")

    print("\n== gate V2: N=12, m=3, exact: P_V3 kernel = (1/3)[4 | n] equals period-4 averaging ==")
    N, m = 12, 3
    B = circulant(np.array([1 if n % (N // m) == 0 else 0 for n in range(N)], dtype=np.int64))
    # B = m * P_V3 ; period-4 averaging times m = sum_{j<m} T^{4j}
    T = np.roll(np.eye(N, dtype=np.int64), 1, axis=0)
    Avg = sum(np.linalg.matrix_power(T, j * (N // m)) for j in range(m))
    # DFT-side: modes k with 3 | k, i.e. {0,3,6,9}; (1/12) sum_k w^{k(i-j)} = (1/3)[4|(i-j)]
    F = np.array([[[np.exp(2j * np.pi * k * (i - j) / N) for j in range(N)] for i in range(N)]
                  for k in [0, 3, 6, 9]])
    PF = F.sum(axis=0) / N
    g2a = np.array_equal(B, Avg)
    g2b = np.max(np.abs(PF - B / m))
    print(f"m*P_V3 == sum_j T^(4j) exactly: {g2a};  max|DFT-built P_{{0,3,6,9}} - B/3| = {g2b:.3e}")
    g2 = g2a and g2b < 1e-12
    print("V2", "PASS" if g2 else "FAIL")
    if not (g1 and g2):
        print("gates failed; stopping"); return 1

    for N in NS:
        D = divisors(N)
        print(f"\n== N = {N}; divisors {D} ==")
        # circulants are carried by their kernels (first column); the product of two
        # circulants is the circulant of the cyclic convolution of the kernels.
        a = {q: np.array([c_int(q, n) for n in range(N)], dtype=np.int64) for q in D}
        idx = (np.arange(N)[:, None] - np.arange(N)[None, :]) % N

        def conv(u, v):
            return u[idx] @ v          # (u * v)[n] = sum_l u[n-l] v[l], exact int64

        delta = np.zeros(N, dtype=np.int64); delta[0] = 1
        # [1] idempotence A_q^2 = N A_q ; trace P_q = kernel[0] = phi(q)
        idem = all(np.array_equal(conv(a[q], a[q]), N * a[q]) for q in D)
        trace = all(int(a[q][0]) == phi(q) for q in D)
        dims = {q: int(a[q][0]) for q in D}
        print(f"[1] A_q^2 = N A_q for all q: {idem};  tr(P_q) = phi(q) for all q: {trace};  dims {dims}")
        ortho = all(not np.any(conv(a[q], a[r])) for q in D for r in D if q != r)
        print(f"[2] A_q A_r = 0 exactly for all q != r: {ortho}")
        comp = np.array_equal(sum(a[q] for q in D), N * delta)
        print(f"[3] sum_q P_q = I exactly: {comp};  sum_q dim = {sum(dims.values())} (N = {N})")
        rng = np.random.default_rng(7)
        pars = True
        for _ in range(5):
            x = rng.integers(-1000, 1001, size=N).astype(np.int64)
            pars &= int(N * (x @ x)) == sum(int(x @ a[q][idx] @ x) for q in D)
        print(f"[4] N||x||^2 = sum_q x^T A_q x exactly, 5 random integer fields: {pars}")
        ok5 = ok6 = True
        wrong_diff = 0
        for mm in D:
            t = N // mm
            b = np.array([(N // mm) if n % t == 0 else 0 for n in range(N)], dtype=np.int64)  # N P_Vm
            ok5 &= np.array_equal(b, sum(a[q] for q in D if t % q == 0))
            # period-t averaging: (1/m) sum_{j<m} T^{j t}; T^s has kernel delta_s
            avg = np.zeros(N, dtype=np.int64)
            for j in range(mm):
                avg[(j * t) % N] += N // mm
            ok6 &= np.array_equal(b, avg)
            wrong_diff += int(not np.array_equal(b, sum(a[q] for q in D if mm % q == 0)))
        print(f"[5] N P_Vm == sum_{{q|N/m}} A_q exactly for all {len(D)} m: {ok5}")
        print(f"[6] N P_Vm == period-(N/m) averaging projector exactly for all m: {ok6}")
        print(f"control: wrong ladder sum_{{q|m}} differs from P_Vm at {wrong_diff} / {len(D)} m")
        if N <= 64:   # cross-check the kernel algebra with full integer matrices
            full = all(np.array_equal(a[q][idx] @ a[r][idx], conv(a[q], a[r])[idx]) for q in D for r in D)
            print(f"    full-matrix cross-check of kernel products (N <= 64): {full}")
    print("\ndone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

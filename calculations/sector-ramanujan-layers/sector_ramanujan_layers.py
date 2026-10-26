"""sector-ramanujan-layers: is the canon sector V_m = m.Z_N the direct sum of
the Ramanujan subspaces S_q over q | N/m?

Context: every projector below belongs to the cycle Z_N of the N it is built
for, from that N's own divisors. N = 360 is the Z_360 context, one test
modulus among five; nothing here is a universal selector.

Gates first (G1 von Sterneck closed form, G2 the N=12, m=3 period gate), then
the claims pre-registered in README.md.
"""
import math
import platform
import subprocess
from pathlib import Path

import numpy as np
import scipy

TOL = 1e-10
MODULI = [12, 30, 60, 360, 64]
RNG = np.random.default_rng(20261025)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def mobius(n):
    out, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            out = -out
        p += 1
    return -out if m > 1 else out


def ramanujan_direct(q, n):
    """c_q(n) by its defining sum over k coprime to q."""
    s = sum(np.exp(2j * np.pi * k * n / q) for k in range(1, q + 1) if math.gcd(k, q) == 1)
    return s


def von_sterneck(q, n):
    g = math.gcd(q, n)
    return mobius(q // g) * phi(q) / phi(q // g)


def orth_basis(cols):
    """Orthonormal basis of the column span, with numerical rank."""
    u, s, _ = np.linalg.svd(cols, full_matrices=False)
    r = int(np.sum(s > 1e-9 * s[0]))
    return u[:, :r]


def ramanujan_subspace(N, q):
    """S_q = span of the N cyclic shifts of c_q on Z_N (c_q has period q | N)."""
    c = np.array([ramanujan_direct(q, n) for n in range(N)])
    shifts = np.stack([np.roll(c, l) for l in range(N)], axis=1)
    return orth_basis(shifts)


def fourier_span(N, ks):
    n = np.arange(N)
    F = np.stack([np.exp(2j * np.pi * k * n / N) for k in ks], axis=1)
    return orth_basis(F)


def proj(B):
    return B @ B.conj().T


def shift_fixed_space(N, t):
    """Fields with x(n + t) = x(n): the period-t fields (t | N)."""
    S = np.roll(np.eye(N), t, axis=0)
    w, v = np.linalg.eig(S)
    return orth_basis(v[:, np.abs(w - 1) < 1e-8])


def opnorm(A):
    return np.linalg.norm(A, 2)


def stamp():
    here = Path(__file__).resolve().parent
    version = (here.parent.parent / "VERSION").read_text().strip()
    try:
        branch = subprocess.check_output(["git", "-C", str(here), "branch", "--show-current"], text=True).strip()
    except Exception:
        branch = "unknown"
    print("# calculations run capture - topic: sector-ramanujan-layers")
    print(f"# date 2026-10-25 | corpus: v{version} | session branch: {branch}")
    print(f"# python {platform.python_version()} | numpy {np.__version__} | scipy {scipy.__version__}")
    print("# cmd: python3 calculations/sector-ramanujan-layers/sector_ramanujan_layers.py")
    print()


def gate_g1():
    print("== G1: c_q(n) defining sum vs von Sterneck closed form ==")
    worst = 0.0
    for N in MODULI:
        for q in divisors(N):
            for n in range(N):
                d = ramanujan_direct(q, n)
                worst = max(worst, abs(d - von_sterneck(q, n)))
    print(f"max |c_q(n) - mu(q/g)phi(q)/phi(q/g)| over all N, q|N, n: {worst:.3e}")
    ok = worst < 1e-8
    print("G1", "PASS" if ok else "FAIL")
    return ok


def gate_g2():
    print("\n== G2: N=12, m=3: DFT support {0,3,6,9} <=> period 4 ==")
    N, m = 12, 3
    ks = [0, 3, 6, 9]
    n = np.arange(N)
    a = RNG.normal(size=4) + 1j * RNG.normal(size=4)
    x = sum(a[i] * np.exp(2j * np.pi * k * n / N) for i, k in enumerate(ks))
    r1 = np.max(np.abs(x - np.roll(x, -(N // m))))
    print(f"field with support {ks}: max |x(n+4) - x(n)| = {r1:.3e}")
    y4 = RNG.normal(size=4)
    y = np.tile(y4, N // 4)
    Y = np.fft.fft(y)
    off = [k for k in range(N) if k not in ks]
    r2 = np.max(np.abs(Y[off]))
    on = np.min(np.abs(Y[ks]))
    print(f"random 4-periodic field: max |Y_k| off {{0,3,6,9}} = {r2:.3e}; min |Y_k| on it = {on:.3e}")
    r3 = opnorm(proj(fourier_span(N, ks)) - proj(shift_fixed_space(N, 4)))
    print(f"||P_span{{0,3,6,9}} - P_period4|| = {r3:.3e}")
    ok = r1 < TOL and r2 < TOL and r3 < TOL
    print("G2", "PASS" if ok else "FAIL")
    return ok


def claims(N):
    print(f"\n== N = {N} (cycle Z_{N}); divisors {divisors(N)} ==")
    divs = divisors(N)
    B = {q: ramanujan_subspace(N, q) for q in divs}
    P = {q: proj(B[q]) for q in divs}

    # 1. dim S_q = phi(q)
    bad_dim = [(q, B[q].shape[1], phi(q)) for q in divs if B[q].shape[1] != phi(q)]
    print(f"[1] dim S_q = phi(q) for all {len(divs)} divisors: {'yes' if not bad_dim else 'NO ' + str(bad_dim)}")

    # S_q is the exact-period-q Fourier span: k with gcd(k, N) = N/q
    exact = max(opnorm(P[q] - proj(fourier_span(N, [k for k in range(N) if math.gcd(k, N) == N // q])))
                for q in divs)
    print(f"    max_q ||P_q - P_span{{k: gcd(k,N)=N/q}}|| = {exact:.3e}")

    # 2. mutual orthogonality
    orth = max((np.max(np.abs(B[q].conj().T @ B[r])) for q in divs for r in divs if q < r), default=0.0)
    print(f"[2] max |<S_q, S_r>| over q != r: {orth:.3e}")

    # 3. dimensions sum to N; joint span is C^N
    tot = sum(B[q].shape[1] for q in divs)
    joint = orth_basis(np.concatenate([B[q] for q in divs], axis=1)).shape[1]
    print(f"[3] sum_q dim S_q = {tot} (N = {N}); rank of joint span = {joint}")

    # 4. Parseval and reconstruction for random real fields
    pars, recon = 0.0, 0.0
    for _ in range(20):
        x = RNG.normal(size=N)
        parts = [P[q] @ x for q in divs]
        pars = max(pars, abs(np.linalg.norm(x) ** 2 - sum(np.linalg.norm(p) ** 2 for p in parts)) / np.linalg.norm(x) ** 2)
        recon = max(recon, np.max(np.abs(x - sum(parts))))
    print(f"[4] 20 random real fields: max rel |‖x‖² - Σ‖P_q x‖²| = {pars:.3e}; max |x - Σ P_q x| = {recon:.3e}")

    # 5./6. V_m = (+)_{q | N/m} S_q = period-(N/m) fields; control: wrong direction q | m
    r5 = r6 = 0.0
    ctrl = []
    for m in divs:
        PV = proj(fourier_span(N, [k for k in range(N) if k % m == 0]))
        r5 = max(r5, opnorm(PV - sum(P[q] for q in divisors(N // m))))
        r6 = max(r6, opnorm(PV - proj(shift_fixed_space(N, N // m))))
        ctrl.append(opnorm(PV - sum(P[q] for q in divisors(m))))
    print(f"[5] max_m ||P_V_m - Σ_(q|N/m) P_q|| = {r5:.3e}")
    print(f"[6] max_m ||P_V_m - P_(period N/m)|| = {r6:.3e}")
    nfail = sum(c > 0.5 for c in ctrl)
    print(f"    control (wrong ladder Σ_(q|m) P_q): mismatch for {nfail}/{len(divs)} m; "
          f"matches only at m in {[m for m, c in zip(divs, ctrl) if c < TOL]}")

    # old divisor mask D_N (support on the divisors of N). Any Fourier-diagonal mask
    # commutes with the shift, so that test cannot discriminate; the test is whether
    # D_N is a union of whole layers: for each q, rank(P_D P_q) must be 0 or phi(q).
    PD = proj(fourier_span(N, divs))
    S1 = np.roll(np.eye(N), 1, axis=0)
    comm = opnorm(PD @ S1 - S1 @ PD)
    cut = [q for q in divs
           if 0 < np.linalg.matrix_rank(PD @ P[q], tol=1e-8) < phi(q)]
    print(f"    pre-v0.27.0 mask D_N: ||[P_D, shift]|| = {comm:.3e} (non-discriminating); "
          f"layers cut partially: {len(cut)}/{len(divs)} {cut}")

    ok = (not bad_dim and exact < TOL and orth < TOL and tot == N and joint == N
          and pars < TOL and recon < TOL and r5 < TOL and r6 < TOL)
    print(f"N = {N}: all claims", "HOLD" if ok else "FAIL")
    return ok


def main():
    stamp()
    g1, g2 = gate_g1(), gate_g2()
    if not (g1 and g2):
        print("\nGATE FAILED - claims not run")
        return
    results = {N: claims(N) for N in MODULI}
    print("\n== summary ==")
    for N, ok in results.items():
        print(f"N = {N}: {'HOLD' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()

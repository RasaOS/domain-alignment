"""Independent reproduction of calculations/fq-engine/ (crew item #14, validator).

Four checks, each by a route different from the calculator's:

V1  AKKV Ex 1.3 point set.  The engine solves g_m(t) = k in the curve parameter t
    (bisection in phi = arctan t, relying on monotonicity).  Here the curve is
    re-expressed as Moebius maps z2 = F2(z1), z3 = F3(z1) on the unit circle, the
    scan variable is u1 = l1.x (not t), the lifts of arg z2, arg z3 are unwrapped
    on a grid, and every integer crossing of G_n(u1) = alpha u1 + beta (psi2 + n)
    - psi3 is found by sign change (no monotonicity assumed; grid halved as a
    check).  Points are checked against the Edwin-Lin trig equations, compared
    with the engine's list in [-5,5]^2, and counted in [-100,100]^2 for the
    density 1 + sqrt2 + sqrt3.
V2  KS lasso summation (eq 44).  Zeros by Brent in each KS bracket I_k (not the
    phase bisection, not the grid scan); checked against P itself on the line.
    Coefficients c(n1, 2 n2) by the power-series recurrence P d(log P)/dz1 =
    dP/dz1 in exact rationals (not eq 42's closed sum, not the FFT).  Test
    functions sech(t), sech(t - 0.4) and a Gaussian (the engine used Gaussians).
V3  AKKV 2-D summation (Thm 2.6(3) with Sec 7 eq 9 coefficients).  Points from V1's
    generator; m^_j(k) by adaptive Gauss-Kronrod on t in R (scipy quad_vec), not
    the trapezoid in phi; a shifted Gaussian tests the sign convention; Lemma 7.2
    (m^_j(k) = 0 for var(k) >= 2) re-checked with the same quadrature.
V4  Poisson control (G9b).  Own simulation (different seed, 400 independent
    realisations) and own estimator: the block mean of E^2 is integrated exactly
    (N is constant between jumps) instead of sampled on 2048 radii.
    Known answer: mean of E^2 over r in [R/2, R] = (7 pi / 12) R^2.
"""
import math
import sys
from fractions import Fraction

import numpy as np
import scipy
from scipy.integrate import quad_vec
from scipy.optimize import brentq

SQ2, SQ3 = math.sqrt(2), math.sqrt(3)
RESULTS = []


def gate(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


# ------------------------------------------------------------------ inputs
# AKKV Ex 1.3 curve (record, pre-registration): z_j(t) = (t + c_j)/(t + conj c_j)
C = np.array([-1 + 1j, -1j, 1 + 1j])
L_EX13 = np.array([[1.0, 0.0], [0.0, 1.0], [-SQ2, SQ3]])
L_EL1 = np.array([[-math.pi / 34, -math.sqrt(11) * math.pi / 56],
                  [3 * math.sqrt(7) / 65, -3 / 10],
                  [math.sqrt(5) / 9, SQ3 / 25]])
_rng = np.random.default_rng(20261026)          # same draw as the record's generic L
_p, _q = _rng.uniform(0.5, 2.0, 2)
L_GEN = np.array([[1.0, 0.0], [0.0, 1.0], [-_p, _q]])
LS = {"ex1.3": L_EX13, "EL-ex1": L_EL1, "generic": L_GEN}


def mob(c):
    """2x2 matrix of t -> (t + c)/(t + conj c)."""
    return np.array([[1, c], [1, np.conj(c)]], dtype=complex)


M1inv = np.linalg.inv(mob(C[0]))
F2 = mob(C[1]) @ M1inv   # z2 as a Moebius function of z1
F3 = mob(C[2]) @ M1inv   # z3 as a Moebius function of z1


def apply(F, z):
    return (F[0, 0] * z + F[0, 1]) / (F[1, 0] * z + F[1, 1])


# ------------------------------------------------------------------ V1 generator
def points_uscan(L, lo, hi, h=1e-3):
    """All x in the box [lo0, hi0] x [lo1, hi1] with exp(2 pi i L x) on X.
    Returns (points, max grid step of the lifts, number of crossings)."""
    L = np.asarray(L, float)
    A = L[:2]
    al, be = np.linalg.solve(A.T, L[2])           # l3 = al l1 + be l2
    Ainv = np.linalg.inv(A)
    corners = np.array([[lo[0], lo[1]], [lo[0], hi[1]], [hi[0], lo[1]], [hi[0], hi[1]]])
    U = corners @ A.T
    u1a, u1b = U[:, 0].min() - 1, U[:, 0].max() + 1
    off = h * 0.5 * (math.sqrt(5) - 1)            # irrational offset: no grid node on a root
    u1 = np.arange(u1a + off, u1b + h, h)
    z1 = np.exp(2j * math.pi * u1)
    w2, w3 = apply(F2, z1), apply(F3, z1)
    a2, a3 = np.unwrap(np.angle(w2)), np.unwrap(np.angle(w3))
    step = max(np.abs(np.diff(a2)).max(), np.abs(np.diff(a3)).max())
    psi2, psi3 = a2 / (2 * math.pi), a3 / (2 * math.pi)
    u2lo, u2hi = U[:, 1].min() - 1, U[:, 1].max() + 1
    nlo = math.floor(u2lo - psi2.max()) - 1
    nhi = math.ceil(u2hi - psi2.min()) + 1
    out = []
    ncross = 0
    for n in range(nlo, nhi + 1):
        G = al * u1 + be * (psi2 + n) - psi3
        g0, g1 = G[:-1], G[1:]
        kl = np.ceil(np.minimum(g0, g1)).astype(np.int64)
        kh = np.floor(np.maximum(g0, g1)).astype(np.int64)
        nk = np.maximum(kh - kl + 1, 0)
        if nk.sum() == 0:
            continue
        cell = np.repeat(np.arange(len(g0)), nk)
        k = kl[cell] + (np.arange(nk.sum()) - np.repeat(np.cumsum(nk) - nk, nk))
        ncross += len(k)
        ua, ub = u1[cell], u1[cell + 1]
        p2a, p3a = psi2[cell], psi3[cell]
        za2, za3 = w2[cell], w3[cell]

        def Gloc(u):
            zz = np.exp(2j * math.pi * u)
            q2 = p2a + np.angle(apply(F2, zz) / za2) / (2 * math.pi)
            q3 = p3a + np.angle(apply(F3, zz) / za3) / (2 * math.pi)
            return al * u + be * (q2 + n) - q3 - k, q2

        sa = np.sign(Gloc(ua)[0])
        a, b = ua.copy(), ub.copy()
        for _ in range(60):
            m = 0.5 * (a + b)
            sm = np.sign(Gloc(m)[0])
            same = sm == sa
            a = np.where(same, m, a)
            b = np.where(same, b, m)
        ur = 0.5 * (a + b)
        u2 = Gloc(ur)[1] + n
        x = (Ainv @ np.vstack([ur, u2])).T
        out.append(x)
    P = np.vstack(out) if out else np.zeros((0, 2))
    inb = (P[:, 0] >= lo[0]) & (P[:, 0] <= hi[0]) & (P[:, 1] >= lo[1]) & (P[:, 1] <= hi[1])
    return P[inb], step, ncross


def el_fg(x):
    """Edwin-Lin Ex 2 equations for Ex 1.3 (as transcribed in the record)."""
    X, Y = x[:, 0], x[:, 1]
    th3 = -SQ2 * X + SQ3 * Y
    f = np.sin(np.pi * X) * np.cos(np.pi * Y) + np.sin(np.pi * Y) * (np.sin(np.pi * X) + np.cos(np.pi * X))
    g = np.sin(np.pi * X) * np.cos(np.pi * th3) - np.sin(np.pi * th3) * (2 * np.sin(np.pi * X) + np.cos(np.pi * X))
    return f, g


def match(a, b):
    from scipy.spatial import cKDTree
    da = cKDTree(b).query(a)[0] if len(b) else np.array([np.inf])
    db = cKDTree(a).query(b)[0] if len(a) else np.array([np.inf])
    return da.max(), db.max()


def v1():
    print("\n== V1 AKKV Ex 1.3 point set by u1-scan of the Moebius form ==")
    lo, hi = (-5.0, -5.0), (5.0, 5.0)
    P, step, nc = points_uscan(L_EX13, lo, hi, h=1e-3)
    P2, step2, nc2 = points_uscan(L_EX13, lo, hi, h=5e-4)
    print(f"  grid h=1e-3: {len(P)} points in [-5,5]^2 (max lift step {step:.3f} rad); h=5e-4: {len(P2)}")
    f, g = el_fg(P)
    print(f"  Edwin-Lin residuals at these points: max |f| {np.abs(f).max():.1e}, max |g| {np.abs(g).max():.1e}")
    sys.path.insert(0, "calculations/fq-engine")
    import fq_engine as fq                          # engine run only for the comparison
    E = fq.akkv_points(L_EX13, 7.1)
    E = E[(np.abs(E[:, 0]) <= 5) & (np.abs(E[:, 1]) <= 5)]
    dab, dba = match(P, E)
    print(f"  engine list in [-5,5]^2: {len(E)}; max match validator->engine {dab:.1e}, engine->validator {dba:.1e}")
    gate("V1a count [-5,5]^2", len(P) == len(P2) == len(E) == 415,
         f"validator {len(P)} (h=1e-3), {len(P2)} (h=5e-4), engine {len(E)}, record 415")
    gate("V1b same points", max(dab, dba) <= 1e-8 and max(np.abs(f).max(), np.abs(g).max()) <= 1e-10,
         f"max match {max(dab, dba):.1e} (tol 1e-8); EL residual {max(np.abs(f).max(), np.abs(g).max()):.1e} (tol 1e-10)")
    W = 100.0
    PD, stepd, _ = points_uscan(L_EX13, (-W, -W), (W, W), h=1e-3)
    dens = len(PD) / (2 * W) ** 2
    exact = 1 + SQ2 + SQ3
    rel = dens / exact - 1
    print(f"  [-100,100]^2: N = {len(PD)}; N/area = {dens:.8f}; 1+sqrt2+sqrt3 = {exact:.8f}; rel {rel:+.2e}")
    gate("V1c density", abs(rel) <= 1e-3, f"rel diff {rel:+.2e} (tol 1e-3, the record's A3 tolerance)")


# ------------------------------------------------------------------ V2 KS
def logP_coeffs(n1max, mmax):
    """a[n][m] = coefficient of z1^n z2^m in log P, P = 1 - z1/3 + z2^2/3 - z1 z2^2,
    from P * d(log P)/dz1 = dP/dz1 and a[0][m] = series of log(1 + z2^2/3)."""
    a = [[Fraction(0)] * (mmax + 1) for _ in range(n1max + 1)]
    for kk in range(1, mmax // 2 + 1):
        a[0][2 * kk] = Fraction((-1) ** (kk + 1), kk * 3 ** kk)
    for n in range(1, n1max + 1):
        for m in range(0, mmax + 1):
            rhs = Fraction(0)
            if n == 1 and m == 0:
                rhs += Fraction(-1, 3)
            if n == 1 and m == 2:
                rhs += Fraction(-1)
            rhs += Fraction(n - 1, 3) * a[n - 1][m]
            if m >= 2:
                rhs += -Fraction(n, 3) * a[n][m - 2] + (n - 1) * a[n - 1][m - 2]
            a[n][m] = rhs / n
    return a


def v2():
    print("\n== V2 KS lasso: zeros by Brent per bracket, log P by recurrence, eq 44 ==")
    xi1, xi2 = math.log(2), math.log(3)
    aa, cc = xi1 / 2 + xi2, xi1 / 2 - xi2
    g = lambda x: 3 * math.sin(aa * x) + math.sin(cc * x)  # noqa: E731
    K = 600
    ks = np.arange(-K, K + 1)
    zs = np.array([brentq(g, (math.pi / 2 + (k - 1) * math.pi) / aa, (math.pi / 2 + k * math.pi) / aa,
                          xtol=1e-15, rtol=1e-15) for k in ks])
    Pl = np.abs(1 - np.exp(1j * xi1 * zs) / 3 + np.exp(2j * xi2 * zs) / 3 - np.exp(1j * (xi1 + 2 * xi2) * zs))
    print(f"  {len(zs)} zeros (one per KS bracket, k = -{K}..{K}), span [{zs[0]:.3f}, {zs[-1]:.3f}]; "
          f"max |P(e^(i xi1 x), e^(i xi2 x))| = {Pl.max():.1e}")
    sys.path.insert(0, "calculations/fq-engine")
    import fq_engine as fq
    las = fq.Lasso(2, 3)
    ze = las.roots_phase(-K, K)
    print(f"  engine phase roots, same k range: max |diff| = {np.abs(ze - zs).max():.1e}")
    # |P| at a computed root is limited by rounding in e^{i xi x}: about |x| * 1e-16 per term,
    # so the tolerance scales with |x| (an absolute 1e-12 fails on rounding alone at |x| ~ 1300).
    Prel = (Pl / (1 + np.abs(zs))).max()
    gate("V2a zeros", Prel <= 1e-14 and np.abs(ze - zs).max() <= 1e-9,
         f"max |P|/(1+|x|) on line {Prel:.1e} (tol 1e-14); vs engine {np.abs(ze - zs).max():.1e} (tol 1e-9)")
    # density from the bracket count: zeros in [-X, X]
    X = 1000.0
    nX = int(((zs >= -X) & (zs <= X)).sum())
    rho = (xi1 + 2 * xi2) / (2 * math.pi)
    print(f"  N([-1000,1000]) = {nX}; rho*2X = {rho * 2 * X:.4f}")

    N1, M = 70, 50
    a = logP_coeffs(N1, M)
    worst42 = max(abs(float(a[n1][2 * n2] - fq.ks_c_eq42(n1, n2)))
                  for n1 in range(0, 9) for n2 in range(0, 9) if n1 or n2)
    oddmax = max(abs(a[n1][m]) for n1 in range(N1 + 1) for m in range(1, M + 1, 2))
    print(f"  recurrence vs eq 42 closed form, n1, n2 <= 8: max |diff| = {worst42:.1e}; odd z2 powers max {float(oddmax):.1e}")
    for n1, n2 in ((1, 0), (0, 1), (1, 1), (2, 1)):
        print(f"    c({n1},{2*n2}) = {a[n1][2*n2]} = {float(a[n1][2*n2]):+.15f}")
    gate("V2b coefficients", worst42 == 0 and oddmax == 0,
         f"recurrence = eq 42 exactly (rational), n1, n2 <= 8; odd z2 powers vanish")

    tests = [
        ("sech(t)", lambda t: 1 / np.cosh(t), lambda gm: math.pi / np.cosh(math.pi * gm / 2)),
        ("sech(t-0.4)", lambda t: 1 / np.cosh(t - 0.4),
         lambda gm: np.exp(1j * gm * 0.4) * math.pi / np.cosh(math.pi * gm / 2)),
        ("gauss s=1.3", lambda t: np.exp(-t ** 2 / (2 * 1.3 ** 2)),
         lambda gm: 1.3 * math.sqrt(2 * math.pi) * np.exp(-1.3 ** 2 * gm ** 2 / 2)),
    ]
    worst = 0.0
    np.seterr(over="ignore")                   # cosh overflow -> sech = 0, intended
    for name, h, hh in tests:
        lhs = hh(zs).sum()
        rhs = {}
        for (n1m, mm) in ((60, 40), (N1, M)):
            r = (xi1 + 2 * xi2) * h(0.0)
            for n1 in range(n1m + 1):
                for n2 in range(mm // 2 + 1):
                    if n1 == 0 and n2 == 0:
                        continue
                    s = n1 * xi1 + 2 * n2 * xi2
                    r -= float(a[n1][2 * n2]) * s * (h(s) + h(-s))
            rhs[(n1m, mm)] = r
        R = rhs[(N1, M)]
        rel = abs(lhs - R) / abs(R)
        worst = max(worst, rel)
        print(f"  {name:12s}: LHS {lhs.real:+.15f}{lhs.imag:+.1e}i  RHS {R:+.15f}  rel {rel:.1e}  "
              f"(truncation n1<=60,m<=40 vs <=70,50: {abs(rhs[(60, 40)] - R):.1e})")
    gate("V2c eq 44", worst <= 1e-12, f"max rel err {worst:.1e} (tol 1e-12)")


# ------------------------------------------------------------------ V3 AKKV summation
def var_k(k):
    out = np.zeros(len(k), dtype=int)
    for i, row in enumerate(k):
        s = [v > 0 for v in row if v != 0]
        out[i] = sum(1 for p, q in zip(s, s[1:]) if p != q)
    return out


def mhat_quad(k):
    """m^_j(k) = int_R e^{-2 pi i k.y(t)} |y_j'(t)| dt, y_j = arg(z_j)/(2 pi),
    z_j = (t + c_j)/(t + conj c_j); |y_j'(t)| = |Im c_j| / (pi |t + c_j|^2)."""
    k = np.asarray(k, float)
    nk = len(k)

    def f(t):
        z = (t + C) / (t + np.conj(C))
        y = np.angle(z) / (2 * math.pi)
        e = np.exp(-2j * math.pi * (k @ y))
        w = np.abs(C.imag) / (math.pi * np.abs(t + C) ** 2)
        v = np.outer(e, w).ravel()
        return np.concatenate([v.real, v.imag])

    val, err = quad_vec(f, -np.inf, np.inf, epsabs=1e-14, epsrel=1e-13, limit=20000)
    v = val[:3 * nk] + 1j * val[3 * nk:]
    return v.reshape(nk, 3), err


def v3():
    print("\n== V3 AKKV 2-D summation: V1 points, m^ by Gauss-Kronrod on t in R ==")
    rk = np.arange(-6, 7)
    KK = np.array(np.meshgrid(rk, rk, rk, indexing="ij")).reshape(3, -1).T
    v = var_k(KK)
    mh, err = mhat_quad(np.vstack([np.zeros((1, 3)), KK[v >= 2]]))
    print(f"  m^_j(0) = {np.round(mh[0].real, 13).tolist()}; max |m^_j(k)| over {int((v >= 2).sum())} k with var >= 2, "
          f"|k_i| <= 6: {np.abs(mh[1:]).max():.1e} (quad err est {err:.1e})")
    gate("V3a Lemma 7.2", np.abs(mh[1:]).max() <= 1e-10 and np.abs(mh[0] - 1).max() <= 1e-12,
         f"var>=2 max {np.abs(mh[1:]).max():.1e}; |m^_j(0) - 1| {np.abs(mh[0] - 1).max():.1e}")
    worst = 0.0
    for name, L in LS.items():
        A = L[:2]
        M12 = np.linalg.det(A)
        M13 = np.linalg.det(L[[0, 2]])
        M23 = np.linalg.det(L[[1, 2]])
        for s, x1 in ((1.0, (0.3, -0.7)), (1.5, (0.0, 0.0))):
            x1 = np.array(x1)
            # f(xi) = exp(-pi s^2 |xi|^2) exp(2 pi i xi.x1)  <->  fhat(x) = s^-2 exp(-pi |x - x1|^2 / s^2)
            Rb = 9.0 * s
            P, _, _ = points_uscan(L, x1 - Rb, x1 + Rb, h=1e-3 if name != "EL-ex1" else 2e-4)
            d2 = ((P - x1) ** 2).sum(axis=1)
            lhs = (np.exp(-math.pi * d2 / s ** 2) / s ** 2).sum()
            vals = {}
            for Kb in (35, 50):
                rk = np.arange(-Kb, Kb + 1)
                KK = np.array(np.meshgrid(rk, rk, rk, indexing="ij")).reshape(3, -1).T
                xi = KK @ L
                keep = (xi ** 2).sum(axis=1) <= (5.0 / s) ** 2
                KK, xi = KK[keep], xi[keep]
                keep = var_k(KK) < 2
                KK, xi = KK[keep], xi[keep]
                mh, err = mhat_quad(KK)
                ck = M12 * mh[:, 2] + M13 * mh[:, 1] + M23 * mh[:, 0]
                fv = np.exp(-math.pi * s ** 2 * (xi ** 2).sum(axis=1)) * np.exp(2j * math.pi * (xi @ x1))
                vals[Kb] = ((ck * fv).sum(), len(KK), err)
            rhs = vals[50][0]
            rel = abs(lhs - rhs) / abs(lhs)
            worst = max(worst, rel)
            print(f"  {name:8s} s={s} x1={x1.tolist()}: LHS {lhs:.12f} ({len(P)} pts in box); RHS {rhs.real:.12f}{rhs.imag:+.1e}i "
                  f"({vals[50][1]} k); K=35 vs 50 diff {abs(vals[35][0] - rhs):.1e}; quad err {vals[50][2]:.1e}; rel {rel:.1e}", flush=True)
    gate("V3b AKKV summation", worst <= 1e-10, f"max rel err {worst:.1e} (tol 1e-10)")


# ------------------------------------------------------------------ V4 Poisson
def v4():
    print("\n== V4 Poisson control: independent realisations, exact block integral of E^2 ==")
    rng = np.random.default_rng(424242)
    Rs = [8.0 * 2 ** j for j in range(7)]          # 8 ... 512, as G9b
    Rmax = Rs[-1]
    nrep = 400
    ms = np.zeros((nrep, len(Rs)))
    for i in range(nrep):
        n = rng.poisson(math.pi * Rmax ** 2)
        d = np.sort(Rmax * np.sqrt(rng.uniform(0, 1, n)))
        for j, R in enumerate(Rs):
            a0, b0 = R / 2, R
            inner = d[(d > a0) & (d < b0)]
            br = np.concatenate([[a0], inner, [b0]])
            a, b = br[:-1], br[1:]
            N = np.searchsorted(d, a, side="right").astype(float)
            # int_a^b (N - pi r^2)^2 dr
            I = N ** 2 * (b - a) - 2 * N * math.pi * (b ** 3 - a ** 3) / 3 + math.pi ** 2 * (b ** 5 - a ** 5) / 5
            ms[i, j] = I.sum() / (b0 - a0)
    rms = np.sqrt(ms.mean(axis=0))
    pred = math.sqrt(7 * math.pi / 12) * np.array(Rs)
    boot = np.array([np.sqrt(ms[rng.integers(0, nrep, nrep)].mean(axis=0)) for _ in range(1000)])
    sd = boot.std(axis=0)
    ratio = rms / pred
    sl = np.diff(np.log(rms)) / np.diff(np.log(Rs))
    print("  R:            ", Rs)
    print("  rms E:        ", np.round(rms, 3).tolist())
    print("  sqrt(7pi/12)R:", np.round(pred, 3).tolist())
    print("  ratio:        ", np.round(ratio, 4).tolist())
    print("  bootstrap sd of ratio:", np.round(sd / pred, 4).tolist())
    print("  local slopes: ", np.round(sl, 4).tolist())
    z = np.abs(ratio - 1) / (sd / pred)
    gate("V4 Poisson", np.all(np.abs(ratio - 1) <= 0.1) and np.all(z <= 3) and np.all(np.abs(sl[3:] - 1) <= 0.1),
         f"max |rms/pred - 1| {np.abs(ratio - 1).max():.3f} (tol 0.1), max z {z.max():.2f} (tol 3), "
         f"slopes R>=64 {np.round(sl[3:], 4).tolist()} (1 +- 0.1)")


if __name__ == "__main__":
    v1()
    v2()
    v4()
    v3()
    print("\n== summary ==")
    for n, ok in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {n}")

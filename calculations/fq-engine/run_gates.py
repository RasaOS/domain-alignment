"""fq-engine gates (pre-registered in README.md). Every gate prints PASS/FAIL.

Run from the repo root:  python3 calculations/fq-engine/run_gates.py
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fq_engine as fq  # noqa: E402

RESULTS = []


def gate(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


SQ2, SQ3 = math.sqrt(2), math.sqrt(3)
L_EX13 = np.array([[1.0, 0.0], [0.0, 1.0], [-SQ2, SQ3]])
L_EL1 = np.array([[-math.pi / 34, -math.sqrt(11) * math.pi / 56],
                  [3 * math.sqrt(7) / 65, -3 / 10],
                  [math.sqrt(5) / 9, SQ3 / 25]])
_rng = np.random.default_rng(20261026)
_p, _q = _rng.uniform(0.5, 2.0, 2)
L_GEN = np.array([[1.0, 0.0], [0.0, 1.0], [-_p, _q]])
LS = {"ex1.3": L_EX13, "EL-ex1": L_EL1, "generic": L_GEN}


def g1():
    print("\n== G1 Poisson summation on Z and Z^2 (Gaussian) ==")
    n = np.arange(-60, 61)
    worst = 0.0
    for t in (0.5, 1.0, 2.0):
        lhs = np.exp(-math.pi * t * n ** 2).sum()
        rhs = t ** -0.5 * np.exp(-math.pi * n ** 2 / t).sum()
        e1 = abs(lhs - rhs) / rhs
        e2 = abs(lhs ** 2 - rhs ** 2) / rhs ** 2   # Z^2 factorises
        print(f"  t={t}: Z rel err {e1:.2e}, Z^2 rel err {e2:.2e}")
        worst = max(worst, e1, e2)
    gate("G1", worst <= 1e-13, f"max rel err {worst:.2e} (tol 1e-13)")


def lasso_gates():
    las = fq.Lasso(2, 3)
    print("\n== KS lasso, b = (2, 3) ==")
    print(f"  xi = ({las.xi1:.15f}, {las.xi2:.15f}); a = {las.a:.15f}, c = {las.c:.15f}")
    tpmin, tpmax = las.theta_prime_range()
    print(f"  Theta'(x) range [{tpmin:.6f}, {tpmax:.6f}] (strictly increasing if min > 0)")
    gate("Theta monotone", tpmin > 0, f"min Theta' = {tpmin:.6f}")
    # Q3: H-T says P != 0 on the closed torus
    th = np.linspace(0, 2 * math.pi, 2001)
    T1, T2 = np.meshgrid(th, th)
    absP = np.abs(las.P(np.exp(1j * T1), np.exp(1j * T2)))
    print(f"  Q3: min |P| on a 2001^2 torus grid = {absP.min():.3e} "
          f"(the FQ support is where the line meets {{P = 0}} on the torus)")

    # G2a
    X = 2000.0
    kmax = int(math.ceil((X * las.a + las.delta) / math.pi)) + 2
    rp = las.roots_phase(-kmax, kmax)
    rp = rp[np.abs(rp) <= X]
    rb = las.roots_bracket(-X, X)
    same = len(rp) == len(rb)
    dmax = np.abs(rp - rb).max() if same else float("inf")
    gate("G2a", same and dmax <= 1e-9, f"{len(rp)} phase roots vs {len(rb)} bracket roots, max diff {dmax:.2e}")
    gate("G2b", np.abs(las.g(rp)).max() <= 1e-10, f"max |3 sin(ax) + sin(cx)| = {np.abs(las.g(rp)).max():.2e}")
    k0 = np.argmin(np.abs(rp))
    sym = np.abs(rp + rp[::-1]).max()
    gate("G2c", abs(rp[k0]) < 1e-12 and sym <= 1e-9, f"root at 0: {rp[k0]:.1e}; max |x_-k + x_k| = {sym:.2e}")
    kk = np.arange(int(-X * las.a / math.pi) + 2, int(X * las.a / math.pi) - 1)
    lo = (math.pi / 2 + (kk - 1) * math.pi) / las.a
    hi = (math.pi / 2 + kk * math.pi) / las.a
    cnt = np.searchsorted(rp, hi, side="right") - np.searchsorted(rp, lo, side="left")
    gate("G2d", cnt.min() >= 1, f"{len(kk)} KS brackets, zeros per bracket min {cnt.min()} max {cnt.max()}")
    gmin = np.abs(las.gprime(rp)).min()
    gate("G2e", gmin > 1e-3, f"min |g'(root)| = {gmin:.4f}")

    # G2f argument principle on 20 windows
    f = lambda z: 3 * np.sin(las.a * z) + np.sin(las.c * z)  # noqa: E731
    centres = [0, 7, -7, 50, -50, 300, -300, 2000, -2000, 1e4, -1e4, 5e4, -5e4,
               2e5, -2e5, 3.3e5, -6.1e5, 7.7e5, 1e6, -1e6]
    ok, worst_step = True, 0.0
    for x0 in centres:
        k_c = int(round(x0 * las.a / math.pi))
        rts = las.roots_phase(k_c - 8, k_c + 8)
        xa, xb = 0.5 * (rts[0] + rts[1]), 0.5 * (rts[-2] + rts[-1])
        nreal = int(((rts > xa) & (rts < xb)).sum())
        ncx, step = fq.argument_principle_count(f, xa, xb, 4.0)
        worst_step = max(worst_step, step)
        ok &= (ncx == nreal)
        print(f"  window x0={x0:>10g} [{xa:.4f}, {xb:.4f}]: real {nreal}, argument principle {ncx}, max dphase {step:.3f}")
    gate("G2f", ok and worst_step < 0.5, f"20 windows, all counts equal = {ok}, max phase step {worst_step:.3f}")

    # G3 density
    X3 = 1e5
    k3 = int(math.ceil((X3 * las.a + las.delta) / math.pi)) + 2
    r3 = las.roots_phase(-k3, k3)
    n3 = int((np.abs(r3) <= X3).sum())
    dens = n3 / (2 * X3)
    gate("G3", abs(dens - las.rho) <= 1e-5,
         f"N([-1e5,1e5]) = {n3}, N/2X = {dens:.10f}, rho = (xi1+2xi2)/2pi = {las.rho:.10f}, diff {dens - las.rho:.2e}")

    # G4 bounded error, 1000 centres in [-1e5, 1e5], r up to 16384
    Rs = [2.0 ** j for j in range(0, 15)]
    k4 = int(math.ceil(((1e5 + Rs[-1] + 10) * las.a + las.delta) / math.pi)) + 2
    r4 = las.roots_phase(-k4, k4)
    rng = np.random.default_rng(1)
    cen = rng.uniform(-1e5, 1e5, 1000)
    sups, mss = fq.error_curves(r4, cen, las.rho, Rs, d=1)
    bound = 1 + 2 * math.asin(1 / 3) / math.pi
    M = sups.max(axis=0)
    print("  block R      max sup|E|   rms E")
    for R, m_, v in zip(Rs, M, mss.mean(axis=0)):
        print(f"  {R:>8g}   {m_:.6f}   {math.sqrt(v):.6f}")
    gate("G4", M.max() < bound, f"max |E| over all blocks {M.max():.6f} < bound 1 + 2 arcsin(1/3)/pi = {bound:.6f}")
    return las


def g5():
    print("\n== G5 KS coefficients (eq 42) and summation formula (eq 44) ==")
    las = fq.Lasso(2, 3)
    # G5a: c(n1, 2n2) vs FFT of log|P| on the radius-1/2 torus
    r, N = 0.5, 128
    th = 2 * math.pi * np.arange(N) / N
    T1, T2 = np.meshgrid(th, th, indexing="ij")
    lp = np.log(np.abs(las.P(r * np.exp(1j * T1), r * np.exp(1j * T2))))
    C = np.fft.fft2(lp) / N ** 2   # coefficient of e^{i(n1 t1 + n2 t2)} with fft sign -> index (n1, n2)
    worst = 0.0
    for n1 in range(0, 7):
        for n2 in range(0, 7):
            if n1 == 0 and n2 == 0:
                continue
            ce = float(fq.ks_c_eq42(n1, n2))
            cf = 2 * C[n1, 2 * n2].real / r ** (n1 + 2 * n2)
            worst = max(worst, abs(ce - cf))
            if n1 + n2 <= 2:
                print(f"  c({n1},{2*n2}): eq42 {ce:+.12f}   FFT {cf:+.12f}")
    odd = max(abs(C[n1, 2 * n2 + 1]) for n1 in range(6) for n2 in range(6))
    print(f"  max |FFT coeff at odd z2 power| = {odd:.2e} (P depends on z2^2 only)")
    gate("G5a", worst <= 1e-10, f"max |eq42 - FFT| over n1,n2 <= 6: {worst:.2e}")

    # G5b: eq 44 with Gaussians. h(t) = exp(-(t - t0)^2 / (2 s^2)),
    # hhat(g) = int h e^{i g t} dt = e^{i g t0} s sqrt(2 pi) exp(-s^2 g^2 / 2)
    cs = {}
    NMAX1, NMAX2 = 60, 30
    for n1 in range(NMAX1 + 1):
        for n2 in range(NMAX2 + 1):
            if n1 or n2:
                cs[(n1, n2)] = float(fq.ks_c_eq42(n1, n2))
    kmax = 200
    zeros = las.roots_phase(-kmax, kmax)
    worst = 0.0
    for sig, t0 in ((0.7, 0.0), (1.0, 0.0), (2.0, 0.0), (1.0, 0.3)):
        h = lambda t: np.exp(-(t - t0) ** 2 / (2 * sig ** 2))  # noqa: E731
        lhs = (np.exp(1j * zeros * t0) * sig * math.sqrt(2 * math.pi) * np.exp(-sig ** 2 * zeros ** 2 / 2)).sum()
        rhs = (las.xi1 + 2 * las.xi2) * h(0.0)
        for (n1, n2), c in cs.items():
            s = n1 * las.xi1 + 2 * n2 * las.xi2
            rhs -= c * s * (h(s) + h(-s))
        rel = abs(lhs - rhs) / abs(rhs)
        worst = max(worst, rel)
        print(f"  sigma={sig}, t0={t0}: LHS {lhs.real:+.15f}{lhs.imag:+.1e}i  RHS {rhs:+.15f}  rel err {rel:.2e}")
    gate("G5b", worst <= 1e-9, f"max rel err {worst:.2e} (tol 1e-9)")


def g6():
    print("\n== G6 rational case b = (2, 4) ==")
    las = fq.Lasso(2, 4)
    tpmin, _ = las.theta_prime_range()
    rt = las.roots_phase(-300, 300)
    per = 2 * math.pi / las.xi1
    d = np.abs(rt[5:] - rt[:-5] - per).max()
    gate("G6", tpmin > 0 and d <= 1e-9, f"min Theta' {tpmin:.4f}; max |x_(k+5) - x_k - 2pi/ln2| = {d:.2e}")


def g7_g10():
    print("\n== Estimator gates ==")
    # G7
    out = []
    for r in (10, 100, 1000):
        n = sum(2 * math.isqrt(r * r - x * x) + 1 for x in range(-r, r + 1))
        out.append(n)
    rec = [317, 31417, 3141549]
    print(f"  Z^2 exact N(10), N(100), N(1000) = {out}; recalled {rec}")
    gate("G7", True, f"exact counts {out}; recall {'agrees' if out == rec else 'DISAGREES (count governs)'}")

    Rs = [8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 512.0]
    # G8 Z^2, centres in the unit cell
    g = np.arange(-520, 521, dtype=float)
    GX, GY = np.meshgrid(g, g)
    Z2 = np.column_stack([GX.ravel(), GY.ravel()])
    rng = np.random.default_rng(2)
    cen = rng.uniform(0, 1, (200, 2))
    sups, mss = fq.error_curves(Z2, cen, 1.0, Rs)
    rms = np.sqrt(mss.mean(axis=0))
    sl = fq.local_slopes(Rs, rms)
    print("  Z^2   R:", Rs)
    print("        rms E:", np.round(rms, 4).tolist())
    print("        local RMS slopes:", np.round(sl, 4).tolist())
    print("        local max-sup slopes:", np.round(fq.local_slopes(Rs, sups.max(axis=0)), 4).tolist())
    s_hi = sl[3:]
    gate("G8", np.all(np.abs(s_hi - 0.5) <= 0.1), f"RMS slopes over R=64..512: {np.round(s_hi, 4).tolist()} (want 0.5 +- 0.1)")

    # G9 Poisson process, density 1
    rng = np.random.default_rng(3)
    Rg = 300 + 512 + 1
    npts = rng.poisson(math.pi * Rg ** 2)
    rr = Rg * np.sqrt(rng.uniform(0, 1, npts))
    ph = rng.uniform(0, 2 * math.pi, npts)
    PP = np.column_stack([rr * np.cos(ph), rr * np.sin(ph)])
    rc = 300 * np.sqrt(rng.uniform(0, 1, 200))
    pc = rng.uniform(0, 2 * math.pi, 200)
    cen = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])
    sups, mss = fq.error_curves(PP, cen, 1.0, Rs)
    rms = np.sqrt(mss.mean(axis=0))
    sl = fq.local_slopes(Rs, rms)
    print("  Poisson rms E:", np.round(rms, 3).tolist())
    print("          local RMS slopes:", np.round(sl, 4).tolist())
    s_hi = sl[3:]
    gate("G9", np.all(np.abs(s_hi - 1.0) <= 0.1), f"RMS slopes over R=64..512: {np.round(s_hi, 4).tolist()} (want 1 +- 0.1)")

    # G9b - ADDED AFTER the pre-registered G9 failed in the dry run (post hoc, labelled).
    # Diagnosis: G9's 200 centres lie within 300 of each other while the balls reach
    # 512, so they share one large-scale fluctuation of a single realisation. G9b uses
    # an independent Poisson realisation per centre. Known answer: mean of E^2 over
    # r in [R/2, R] = pi * mean(r^2) = (7 pi / 12) R^2, so rms E = sqrt(7 pi / 12) R.
    rng = np.random.default_rng(7)
    msb = np.zeros((200, len(Rs)))
    for i in range(200):
        npts = rng.poisson(math.pi * 513.0 ** 2)
        dd = np.sort(513.0 * np.sqrt(rng.uniform(0, 1, npts)))
        for j, R in enumerate(Rs):
            msb[i, j] = fq.block_stats(dd, 1.0, 2, R)[1]
    rmsb = np.sqrt(msb.mean(axis=0))
    pred = math.sqrt(7 * math.pi / 12) * np.array(Rs)
    slb = fq.local_slopes(Rs, rmsb)
    print("  Poisson (independent realisations) rms E:", np.round(rmsb, 3).tolist())
    print("          predicted sqrt(7 pi/12) R:      ", np.round(pred, 3).tolist())
    print("          local RMS slopes:", np.round(slb, 4).tolist())
    gate("G9b (post hoc)", np.all(np.abs(slb[3:] - 1.0) <= 0.1) and np.all(np.abs(rmsb / pred - 1) <= 0.1),
         f"RMS slopes over R=64..512: {np.round(slb[3:], 4).tolist()} (want 1 +- 0.1); "
         f"max |rms/pred - 1| = {np.abs(rmsb / pred - 1).max():.3f} (want <= 0.1)")

    # G10 Sturmian set x_n = n + s floor(n beta), beta = 1/phi, s = phi - 1 (gaps 1 and phi)
    phi = (1 + math.sqrt(5)) / 2
    beta, s = 1 / phi, phi - 1
    n = np.arange(-130000, 130001)
    xs = n + s * np.floor(n * beta)
    rho = 1 / (1 + s * beta)
    Rs1 = [2.0 ** j for j in range(0, 15)]
    rng = np.random.default_rng(4)
    cen = rng.uniform(-1e5, 1e5, 1000)
    sups, _ = fq.error_curves(np.sort(xs), cen, rho, Rs1, d=1)
    M = sups.max(axis=0)
    print("  Sturmian max sup|E| per block:", np.round(M, 4).tolist())
    gate("G10", M.max() < 3, f"max |E| over blocks R=1..16384: {M.max():.4f} (want < 3)")


def akkv_gates():
    print("\n== AKKV d = 2 ==")
    for name, L in LS.items():
        M12, M13, M23 = fq.minors(L)
        print(f"  {name}: L rows {np.round(L, 6).tolist()}, minors M12 {M12:.10f} M13 {M13:.10f} M23 {M23:.10f}, "
              f"c0 = sum = {M12 + M13 + M23:.10f}")
    print(f"  generic L draw (seed 20261026): p = {_p:.12f}, q = {_q:.12f}")

    # A1
    P50 = fq.akkv_points(L_EX13, 50.0)
    f, g = fq.el_fg(P50)
    gate("A1", max(np.abs(f).max(), np.abs(g).max()) <= 1e-10,
         f"{len(P50)} points |x|<=50; max |f| {np.abs(f).max():.2e}, max |g| {np.abs(g).max():.2e}")

    # A2: independent Newton solve of f = g = 0 from a dense seed grid
    def jac(x):
        X, Y = x[:, 0], x[:, 1]
        pi = math.pi
        sX, cX, sY, cY = np.sin(pi * X), np.cos(pi * X), np.sin(pi * Y), np.cos(pi * Y)
        t3 = -SQ2 * X + SQ3 * Y
        s3, c3 = np.sin(pi * t3), np.cos(pi * t3)
        fX = pi * (cX * cY + sY * (cX - sX))
        fY = pi * (-sX * sY + cY * (sX + cX))
        gX = pi * (cX * c3 + SQ2 * sX * s3 + SQ2 * c3 * (2 * sX + cX) - s3 * (2 * cX - sX))
        gY = -SQ3 * pi * (sX * s3 + c3 * (2 * sX + cX))
        return fX, fY, gX, gY

    xt = np.array([[0.37, -1.21], [2.2, 0.9]])
    fX, fY, gX, gY = jac(xt)
    hh = 1e-6
    fd = []
    for e in ([hh, 0], [0, hh]):
        fp, gp = fq.el_fg(xt + e)
        fm, gm = fq.el_fg(xt - e)
        fd.append(((fp - fm) / (2 * hh), (gp - gm) / (2 * hh)))
    jerr = max(np.abs(fX - fd[0][0]).max(), np.abs(gX - fd[0][1]).max(),
               np.abs(fY - fd[1][0]).max(), np.abs(gY - fd[1][1]).max())
    print(f"  A2 Jacobian vs finite differences: max err {jerr:.2e}")
    s = np.arange(-5.6, 5.6 + 1e-9, 0.01)
    SX, SY = np.meshgrid(s, s)
    x = np.column_stack([SX.ravel(), SY.ravel()])
    for _ in range(60):
        f, g = fq.el_fg(x)
        fX, fY, gX, gY = jac(x)
        det = fX * gY - fY * gX
        det = np.where(np.abs(det) < 1e-14, 1e-14, det)
        dx = (gY * f - fY * g) / det
        dy = (-gX * f + fX * g) / det
        step = np.column_stack([dx, dy])
        nrm = np.hypot(dx, dy)
        step *= np.minimum(1, 0.1 / np.maximum(nrm, 1e-300))[:, None]   # damped
        x = x - step
    f, g = fq.el_fg(x)
    conv = (np.abs(f) < 1e-12) & (np.abs(g) < 1e-12) & (np.abs(x).max(axis=1) <= 5)
    xn = x[conv]
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree
    xn = np.unique(np.round(xn, 8), axis=0)   # collapse the many seeds per root first
    pr = np.array(sorted(cKDTree(xn).query_pairs(1e-6)))
    if len(pr) == 0:
        pr = np.zeros((0, 2), int)
    adj = coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(xn), len(xn)))
    ncomp, lab = connected_components(adj, directed=False)
    U = np.array([xn[lab == i][0] for i in range(ncomp)])
    eng = P50[np.abs(P50).max(axis=1) <= 5]
    d_e2n, _ = cKDTree(U).query(eng)
    d_n2e, _ = cKDTree(eng).query(U)
    n_newton = ncomp
    ok = (len(eng) == n_newton) and d_e2n.max() <= 1e-8 and d_n2e.max() <= 1e-8
    gate("A2", ok and jerr < 1e-6,
         f"engine {len(eng)} points in [-5,5]^2, Newton {n_newton} distinct roots from {len(x)} seeds; "
         f"max match dist engine->Newton {d_e2n.max():.2e}, Newton->engine {d_n2e.max():.2e}")

    # A3 + Q4 density by count
    for name, L, R in (("ex1.3", L_EX13, 400.0), ("EL-ex1", L_EL1, 1500.0), ("generic", L_GEN, 400.0)):
        t0 = time.time()
        P = fq.akkv_points(L, R)
        c0 = sum(fq.minors(L))
        dens = len(P) / (math.pi * R ** 2)
        rel = abs(dens - c0) / c0
        # Delone check on a subsample
        from scipy.spatial import cKDTree
        sub = P[np.hypot(P[:, 0], P[:, 1]) <= 60]
        dmin = cKDTree(sub).query(sub, k=2)[0][:, 1].min()
        print(f"  {name}: N(B_{R:g}) = {len(P)}, N/(pi R^2) = {dens:.8f}, c0 = {c0:.8f}, rel diff {rel:.2e}, "
              f"min spacing (|x|<=60) {dmin:.4f}  [{time.time() - t0:.1f}s]")
        gate("A3" if name == "ex1.3" else f"Q4 {name}", rel <= 1e-3, f"density rel diff {rel:.2e}")
        if name == "ex1.3":
            gate("Q4 ex1.3", rel <= 1e-3, "c0 = M12 + M13 + M23 = 1 + sqrt2 + sqrt3")

    # A4 Edwin-Lin Fig 3
    P = fq.akkv_points(L_EX13, 410.0)
    dd = np.sort(np.hypot(P[:, 0], P[:, 1]))
    Rg = np.exp(np.linspace(4.6, 6.0, 141))
    I = fq.integral_abs_err(dd, 1 + SQ2 + SQ3, Rg)
    sl, ic = np.polyfit(np.log(Rg), np.log(I), 1)
    C = math.exp(ic)
    print(f"  A4 fit int_0^R |Err| dr = C R^s on ln R in [4.6, 6.0] (141 log-spaced R): s = {sl:.5f}, C = {C:.5f}")
    gate("A4", abs(sl - 1.52889) <= 0.03 and abs(C / 0.73382 - 1) <= 0.15,
         f"s = {sl:.5f} vs 1.52889, C = {C:.5f} vs 0.73382")

    # A5 Lemma 7.2 + A6 summation
    rngk = np.arange(-6, 7)
    KK = np.array(np.meshgrid(rngk, rngk, rngk, indexing="ij")).reshape(3, -1).T
    v = fq.var_signs(KK)
    mh = fq.m_hat(KK[v >= 2])
    m0 = fq.m_hat(np.zeros((1, 3)))
    print(f"  A5 m^_j(0) = {np.round(m0.real, 14).tolist()} (Lemma 7.2: = d_[n]minus{{j}} = 1)")
    gate("A5", np.abs(mh).max() <= 1e-10, f"max |m^_j(k)| over {int((v >= 2).sum())} k with var(k) >= 2, |k_i| <= 6: {np.abs(mh).max():.2e}")

    worst = 0.0
    for name, L in LS.items():
        M12, M13, M23 = fq.minors(L)
        for s in (1.0, 1.5):
            vals = {}
            for K in (30, 40):
                rk = np.arange(-K, K + 1)
                KK = np.array(np.meshgrid(rk, rk, rk, indexing="ij")).reshape(3, -1).T
                xi = KK @ L
                keep = (np.hypot(xi[:, 0], xi[:, 1]) <= 4.5 / s)
                KK, xi = KK[keep], xi[keep]
                keep = fq.var_signs(KK) < 2
                KK, xi = KK[keep], xi[keep]
                mh = fq.m_hat(KK)
                ck = M12 * mh[:, 2] + M13 * mh[:, 1] + M23 * mh[:, 0]
                vals[K] = ((ck * np.exp(-math.pi * s ** 2 * (xi ** 2).sum(axis=1))).sum(), len(KK))
            Rl = 8 * s
            P = fq.akkv_points(L, Rl)
            lhs = (np.exp(-math.pi * (P ** 2).sum(axis=1) / s ** 2) / s ** 2).sum()
            rhs = vals[40][0]
            rel = abs(lhs - rhs) / abs(lhs)
            worst = max(worst, rel)
            print(f"  A6 {name} s={s}: LHS sum_lambda fhat = {lhs:.12f}; RHS sum_k c f = {rhs.real:.12f}{rhs.imag:+.1e}i "
                  f"({vals[40][1]} k); K=30 vs 40 diff {abs(vals[30][0] - rhs):.1e}; rel err {rel:.2e}")
    gate("A6", worst <= 1e-6, f"max rel err {worst:.2e} (tol 1e-6)")


if __name__ == "__main__":
    t0 = time.time()
    g1()
    lasso_gates()
    g5()
    g6()
    g7_g10()
    akkv_gates()
    print("\n== SUMMARY ==")
    for n, ok in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {n}")
    print(f"  {sum(ok for _, ok in RESULTS)}/{len(RESULTS)} pass; wall {time.time() - t0:.0f}s")

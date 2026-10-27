"""FQ engine: Kurasov-Sarnak 1-D lasso and AKKV d = 2 Fourier quasicrystals,
plus the ball-counting error estimator E(r).

Pure mathematics. No projector / allowed-mode set is applied anywhere, so the
projector-context rule has nothing to bind here.

Sources (crew files): R1-derivation.md (spec), R1-extraction.md (KS eq 42-44,
AKKV Ex 1.3 / Thm 2.6 / Sec 7 eq 9, Edwin-Lin Ex 2).
"""
import math
from fractions import Fraction

import numpy as np

# ---------------------------------------------------------------- KS lasso
# P(z1,z2) = 1 - z1/3 + z2^2/3 - z1 z2^2.  On the line z_j = e^{i xi_j x}:
#   e^{-iu} P = -(2i/3) [3 sin u + sin v],  u = a x, v = c x,
#   a = xi1/2 + xi2, c = xi1/2 - xi2.
# 3 sin u + sin v = |3 + e^{iw}| sin Theta,  w = v - u = -2 xi2 x,
#   Theta(x) = a x + arg(3 + e^{iw}),  |arg| <= arcsin(1/3).


class Lasso:
    def __init__(self, b1=2.0, b2=3.0):
        self.xi1, self.xi2 = math.log(b1), math.log(b2)
        self.a = self.xi1 / 2 + self.xi2
        self.c = self.xi1 / 2 - self.xi2
        self.delta = math.asin(1.0 / 3.0)
        self.rho = (self.xi1 + 2 * self.xi2) / (2 * math.pi)

    def g(self, x):
        return 3 * np.sin(self.a * x) + np.sin(self.c * x)

    def gprime(self, x):
        return 3 * self.a * np.cos(self.a * x) + self.c * np.cos(self.c * x)

    def theta(self, x):
        w = -2 * self.xi2 * x
        return self.a * x + np.angle(3 + np.exp(1j * w))

    def roots_phase(self, kmin, kmax, iters=80):
        """Solve Theta(x) = k pi by bisection; Theta is strictly increasing
        (checked by theta_prime_range) and Theta - a x lies in [-delta, delta]."""
        k = np.arange(kmin, kmax + 1, dtype=float)
        lo = (k * math.pi - self.delta) / self.a - 1e-12
        hi = (k * math.pi + self.delta) / self.a + 1e-12
        for _ in range(iters):
            mid = 0.5 * (lo + hi)
            f = self.theta(mid) - k * math.pi
            lo = np.where(f < 0, mid, lo)
            hi = np.where(f < 0, hi, mid)
        return 0.5 * (lo + hi)

    def roots_bracket(self, xmin, xmax, h=None):
        """Independent method: sign changes of g on a fine grid + Brent."""
        from scipy.optimize import brentq
        if h is None:
            h = math.pi / (4 * (self.a + abs(self.c)) * 4)
        xs = np.arange(xmin, xmax + h, h)
        gs = self.g(xs)
        idx = np.nonzero(np.sign(gs[:-1]) * np.sign(gs[1:]) <= 0)[0]
        out = []
        for i in idx:
            if gs[i] == 0:
                out.append(xs[i])
                continue
            if gs[i + 1] == 0:
                continue
            out.append(brentq(self.g, xs[i], xs[i + 1], xtol=1e-14, rtol=1e-15, maxiter=200))
        return np.unique(np.array(out))

    def theta_prime_range(self, n=200001):
        w = np.linspace(0, 2 * math.pi, n)
        # d/dw arg(3+e^{iw}) = (1 + 3 cos w)/(10 + 6 cos w); dw/dx = -2 xi2
        dA = (1 + 3 * np.cos(w)) / (10 + 6 * np.cos(w)) * (-2 * self.xi2)
        tp = self.a + dA
        return tp.min(), tp.max()

    def P(self, z1, z2):
        return 1 - z1 / 3 + z2 ** 2 / 3 - z1 * z2 ** 2


def ks_c_eq42(n1, n2):
    """KS eq 42: c(n1, 2 n2), exact rational."""
    if n1 == 0 and n2 == 0:
        return Fraction(0)
    s = Fraction(0)
    for k3 in range(0, min(n1, n2) + 1):
        k1, k2 = n1 - k3, n2 - k3
        num = math.factorial(k1 + k2 + k3 - 1) * (-1) ** k2
        den = math.factorial(k1) * math.factorial(k2) * math.factorial(k3) * 3 ** (k1 + k2)
        s += Fraction(num, den)
    return -s


def argument_principle_count(f, xa, xb, H, n_per_unit=400):
    """Zeros of entire f in the rectangle [xa,xb] x [-H,H] by winding number.
    Returns (count, max phase step) - max step must stay << pi."""
    L = xb - xa
    nh = max(2000, int(n_per_unit * L))
    nv = max(2000, int(n_per_unit * 2 * H))
    bottom = xa + np.linspace(0, L, nh) - 1j * H
    right = xb + 1j * np.linspace(-H, H, nv)
    top = xb - np.linspace(0, L, nh) + 1j * H
    left = xa + 1j * np.linspace(H, -H, nv)
    z = np.concatenate([bottom, right[1:], top[1:], left[1:]])
    fz = f(z)
    dphi = np.angle(fz[1:] / fz[:-1])
    return int(round(dphi.sum() / (2 * math.pi))), float(np.abs(dphi).max())


# ---------------------------------------------------------------- AKKV d = 2
# AKKV Ex 1.3 variety X in (P^1)^3, torus curve parametrised by real t:
#   z_j(t) = (t + c_j)/(t + conj c_j),  y_j = arg(t + c_j)/pi.
C_EX13 = np.array([-1 + 1j, -1j, 1 + 1j])


def y_of_t(t, c=C_EX13):
    t = np.asarray(t, dtype=float)[..., None]
    return np.angle(t + c) / math.pi


def dy_dt(t, c=C_EX13):
    t = np.asarray(t, dtype=float)[..., None]
    return -c.imag / (math.pi * np.abs(t + c) ** 2)


def minors(L):
    L = np.asarray(L, float)
    M12 = L[0, 0] * L[1, 1] - L[0, 1] * L[1, 0]
    M13 = L[0, 0] * L[2, 1] - L[0, 1] * L[2, 0]
    M23 = L[1, 0] * L[2, 1] - L[1, 1] * L[2, 0]
    return M12, M13, M23


def akkv_points(L, Rg, iters=64, newton=0, c=C_EX13, chunk=2_000_000, x0=(0.0, 0.0)):
    """All points of Lambda(X, L) with |x - x0| <= Rg.

    x = A^{-1}((y1, y2)(t) + m), m in Z^2, with
    g_m(t) = alpha (y1 + m1) + beta (y2 + m2) - y3(t) in Z, alpha = -M23/M12,
    beta = M13/M12.  With all minors > 0 and the curve's signs
    (y1' < 0, y2' > 0, y3' < 0) g_m is strictly increasing in t, so every
    integer strictly inside (g_m(-inf), g_m(+inf)) gives one point; the t = inf
    point y = 0 (mod Z^3) is added where g_m(+inf) is an integer.
    """
    L = np.asarray(L, float)
    M12, M13, M23 = minors(L)
    assert M12 > 0 and M13 > 0 and M23 > 0, "minors must be positive"
    al, be = -M23 / M12, M13 / M12
    A = L[:2, :]
    Ainv = np.linalg.inv(A)
    y_minus = np.where(c.imag > 0, 1.0, -1.0)  # limit t -> -inf: arg(t + c) -> +pi or -pi
    # m range: A x for |x| <= Rg lies in a box of half-width |A row| * Rg
    rowmax = np.abs(A).sum(axis=1) * Rg + 2
    x0 = np.asarray(x0, float)
    mc = A @ x0
    m1 = np.arange(math.floor(mc[0] - rowmax[0]), math.ceil(mc[0] + rowmax[0]) + 1)
    m2 = np.arange(math.floor(mc[1] - rowmax[1]), math.ceil(mc[1] + rowmax[1]) + 1)
    M1, M2 = np.meshgrid(m1, m2, indexing="ij")
    M1, M2 = M1.ravel().astype(float), M2.ravel().astype(float)
    # prefilter m: centre of its cell must be near the disk
    xc = (Ainv @ np.vstack([M1, M2])).T
    cellrad = np.abs(Ainv).sum() + 1
    keep = np.hypot(xc[:, 0] - x0[0], xc[:, 1] - x0[1]) <= Rg + cellrad
    M1, M2 = M1[keep], M2[keep]
    g_hi = al * M1 + be * M2
    g_lo = al * (y_minus[0] + M1) + be * (y_minus[1] + M2) - y_minus[2]
    k_lo = np.floor(g_lo).astype(np.int64) + 1
    k_hi = np.ceil(g_hi).astype(np.int64) - 1
    nk = np.maximum(k_hi - k_lo + 1, 0)
    rep = np.repeat(np.arange(len(M1)), nk)
    offs = np.arange(nk.sum()) - np.repeat(np.cumsum(nk) - nk, nk)
    K = (k_lo[rep] + offs).astype(float)
    MM1, MM2 = M1[rep], M2[rep]
    pts = []
    for s in range(0, len(K), chunk):
        k, a1, a2 = K[s:s + chunk], MM1[s:s + chunk], MM2[s:s + chunk]
        lo = np.full(k.shape, -math.pi / 2)
        hi = np.full(k.shape, math.pi / 2)
        for _ in range(iters):
            mid = 0.5 * (lo + hi)
            y = y_of_t(np.tan(mid), c)
            gv = al * (y[:, 0] + a1) + be * (y[:, 1] + a2) - y[:, 2] - k
            lo = np.where(gv < 0, mid, lo)
            hi = np.where(gv < 0, hi, mid)
        ph = 0.5 * (lo + hi)
        for _ in range(newton):   # Newton polish in phi, kept inside [lo, hi]
            t = np.tan(ph)
            y = y_of_t(t, c)
            gv = al * (y[:, 0] + a1) + be * (y[:, 1] + a2) - y[:, 2] - k
            dy = dy_dt(t, c)
            dg = (al * dy[:, 0] + be * dy[:, 1] - dy[:, 2]) / np.cos(ph) ** 2
            ph = np.clip(ph - gv / dg, lo, hi)
        y = y_of_t(np.tan(ph), c)
        x = (Ainv @ np.vstack([y[:, 0] + a1, y[:, 1] + a2])).T
        pts.append(x)
    pts = np.vstack(pts) if pts else np.zeros((0, 2))
    # t = inf points: y = 0 mod Z^3 -> x = A^{-1} m with alpha m1 + beta m2 integer
    gi = al * M1 + be * M2
    sel = np.abs(gi - np.round(gi)) < 1e-11
    xinf = (Ainv @ np.vstack([M1[sel], M2[sel]])).T
    pts = np.vstack([pts, xinf])
    r = np.hypot(pts[:, 0] - x0[0], pts[:, 1] - x0[1])
    return pts[r <= Rg]


def el_fg(x):
    """Edwin-Lin Ex 2 equations (= AKKV Ex 1.3 up to constants)."""
    X, Y = x[..., 0], x[..., 1]
    th3 = -math.sqrt(2) * X + math.sqrt(3) * Y
    f = np.sin(np.pi * X) * np.cos(np.pi * Y) + np.sin(np.pi * Y) * (np.sin(np.pi * X) + np.cos(np.pi * X))
    g = np.sin(np.pi * X) * np.cos(np.pi * th3) - np.sin(np.pi * th3) * (2 * np.sin(np.pi * X) + np.cos(np.pi * X))
    return f, g


def m_hat(k, nq=8192, c=C_EX13):
    """AKKV Sec 7: m^_j(k) = int e^{-2 pi i k.y(t)} |y_j'(t)| dt, j = 1..3,
    trapezoid in phi (t = tan phi); integrand is smooth periodic in phi."""
    phi = -math.pi / 2 + (np.arange(nq) + 0.5) * math.pi / nq
    t = np.tan(phi)
    jac = 1 / np.cos(phi) ** 2
    y = y_of_t(t, c)                    # (nq, 3)
    w = np.abs(dy_dt(t, c)) * jac[:, None] * (math.pi / nq)   # (nq, 3)
    k = np.atleast_2d(np.asarray(k, float))  # (nk, 3)
    ph = np.exp(-2j * math.pi * (k @ y.T))   # (nk, nq)
    return ph @ w                           # (nk, 3)


def var_signs(k):
    k = np.asarray(k)
    out = np.zeros(len(k), dtype=int)
    for i, row in enumerate(k):
        s = [np.sign(v) for v in row if v != 0]
        out[i] = sum(1 for a, b in zip(s, s[1:]) if a != b)
    return out


# ---------------------------------------------------------------- estimator
def ball_volume(d):
    return math.pi ** (d / 2) / math.gamma(d / 2 + 1)


def block_stats(dist_sorted, rho, d, R, nsamp=2048):
    """For one centre: exact sup over r in [R/2, R] of |E(r)|, and the mean of
    E(r)^2 over r uniform in the block (sampled on nsamp points).
    N(r) counts |lambda - x0| <= r."""
    w = rho * ball_volume(d)
    lo, hi = R / 2, R
    i0 = np.searchsorted(dist_sorted, lo, side="left")
    i1 = np.searchsorted(dist_sorted, hi, side="right")
    dj = dist_sorted[i0:i1]
    idx = np.arange(i0, i1)
    cand = []
    # jumps inside the block: just after (N = idx+1) and just before (N = idx)
    cand.append(np.abs(idx + 1 - w * dj ** d))
    cand.append(np.abs(idx - w * dj ** d))
    n_lo = np.searchsorted(dist_sorted, lo, side="right")
    n_hi = np.searchsorted(dist_sorted, hi, side="right")
    cand.append(np.array([abs(n_lo - w * lo ** d), abs(n_hi - w * hi ** d)]))
    sup = max(c.max() if c.size else 0.0 for c in cand)
    rs = np.linspace(lo, hi, nsamp)
    N = np.searchsorted(dist_sorted, rs, side="right")
    ms = np.mean((N - w * rs ** d) ** 2)
    return sup, ms


def error_curves(points, centres, rho, Rs, d=2, tree=None):
    """M(R) = max over centres of sup |E|; V(R) = mean over centres of the
    block mean of E^2."""
    from scipy.spatial import cKDTree
    pts = points if points.ndim == 2 else points[:, None]
    if tree is None:
        tree = cKDTree(pts)
    Rmax = max(Rs)
    sups = np.zeros((len(centres), len(Rs)))
    mss = np.zeros((len(centres), len(Rs)))
    for i, x0 in enumerate(centres):
        idx = tree.query_ball_point(np.atleast_1d(x0), Rmax * 1.0000001)
        dd = np.sort(np.linalg.norm(pts[idx] - np.atleast_1d(x0), axis=1))
        for j, R in enumerate(Rs):
            sups[i, j], mss[i, j] = block_stats(dd, rho, d, R)
    return sups, mss


def local_slopes(Rs, vals):
    lr = np.log(np.asarray(Rs, float))
    lv = np.log(np.asarray(vals, float))
    return (lv[1:] - lv[:-1]) / (lr[1:] - lr[:-1])


def integral_abs_err(dist_sorted, rho, Rgrid):
    """int_0^R |N(r) - rho pi r^2| dr, exact piecewise, at each R in Rgrid
    (centre fixed; N counts dist <= r)."""
    w = rho * math.pi
    # breakpoints: 0, distances, and Rgrid points
    br = np.unique(np.concatenate([[0.0], dist_sorted[dist_sorted <= Rgrid.max()], Rgrid]))
    a, b = br[:-1], br[1:]
    n = np.searchsorted(dist_sorted, a, side="right").astype(float)  # N constant on [a, b)

    def F(r, n):  # antiderivative of (n - w r^2)
        return n * r - w * r ** 3 / 3

    rz = np.sqrt(n / w)  # sign change of n - w r^2
    inside = (rz > a) & (rz < b)
    val = np.where(inside,
                   np.abs(F(rz, n) - F(a, n)) + np.abs(F(b, n) - F(rz, n)),
                   np.abs(F(b, n) - F(a, n)))
    cum = np.concatenate([[0.0], np.cumsum(val)])
    pos = np.searchsorted(br, Rgrid)
    return cum[pos]

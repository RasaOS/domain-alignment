"""Spectral side of fq-variance-constant: FQ coefficients c_s, radial sums l(gamma),
the constants C0, C_H and the block predictions Pred0(B), Pred_H(B).

AKKV sets use X of AKKV Ex 1.3 (fq-engine) with L rows (1,0), (0,1), (-p, q).
Coefficients (AKKV Thm 2.6(3) + Sec 7 eq 9, validated in fq-engine gate A6):
  c_s = sum_{k : L^t k = s, var(k) < 2} c_{L,k},
  c_{L,k} = M12 m3(k) + M13 m2(k) + M23 m1(k),  M12 = 1, M13 = q, M23 = p,
  m_j(k) = int e^{-2 pi i k.y} |dy_j|  along the torus curve.
Parametrise the curve by u = y1 in (0, 1): then e^{-2 pi i k1 u} factors out and
m_j(k1, k2, k3) is the k1-th Fourier coefficient of
  G_{k2,k3,j}(u) = exp(-2 pi i (k2 y2(u) + k3 y3(u))) |dy_j/du|,
which is smooth and 1-periodic (y2, y3 jump by integers across u = 0 ~ 1).
One FFT per (k2, k3) therefore gives every k1.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "fq-engine"))
import fq_engine as fq  # noqa: E402

C = fq.C_EX13


def curve_u(N):
    """Midpoint grid in u = y1; returns y (N,3) and |dy_j/du| (N,3)."""
    u = (np.arange(N) + 0.5) / N
    t = 1.0 + 1.0 / np.tan(math.pi * u)      # y1(t) = arg(t - 1 + i)/pi = u
    y = fq.y_of_t(t)
    w = np.abs(C.imag)[None, :] * np.abs(t[:, None] + C[0]) ** 2 / np.abs(t[:, None] + C[None, :]) ** 2
    return u, y, w


def akkv_spectrum(p, q, Gam, N=16384, chunk=256, check_var=True):
    """All spectrum points s = (k1 - p k3, k2 + q k3) with 0 < |s| <= Gam and var(k) < 2,
    with c_{L,k}. Returns k (n,3) int, s (n,2), c (n,) complex.
    Completeness: for |s| <= Gam and var(k) < 2, |k3| <= Gam / min(p, q) (k3 > 0 with
    k2 < 0 forces k1 <= 0, so |s1| >= p k3; or k2 >= 0, so |s2| >= q k3; symmetric for k3 < 0)."""
    _, y, w = curve_u(N)
    K3 = int(math.floor(Gam / min(p, q))) + 1
    out_k, out_c = [], []
    pairs = []
    for k3 in range(-K3, K3 + 1):
        k2lo = int(math.ceil(-q * k3 - Gam))
        k2hi = int(math.floor(-q * k3 + Gam))
        for k2 in range(k2lo, k2hi + 1):
            rem = Gam ** 2 - (k2 + q * k3) ** 2
            if rem < 0:
                continue
            wk = math.sqrt(rem)
            k1lo, k1hi = int(math.ceil(p * k3 - wk)), int(math.floor(p * k3 + wk))
            # prune pairs whose whole k1 window has var(k) = 2
            if k3 > 0 and k2 < 0 and k1lo > 0:
                continue
            if k3 < 0 and k2 > 0 and k1hi < 0:
                continue
            pairs.append((k2, k3, k1lo, k1hi))
    maxk1 = max(max(abs(a[2]), abs(a[3])) for a in pairs)
    assert 2 * maxk1 < N, "FFT size too small for the k1 range"
    for s0 in range(0, len(pairs), chunk):
        blk = pairs[s0:s0 + chunk]
        K2 = np.array([b[0] for b in blk], float)
        K3a = np.array([b[1] for b in blk], float)
        ph = np.exp(-2j * math.pi * (K2[:, None] * y[None, :, 1] + K3a[:, None] * y[None, :, 2]))  # (b, N)
        coef = np.zeros((len(blk), N), complex)
        # c_{L,k} = m3 + q m2 + p m1 (linear in m_j, so combine the weights first)
        wc = w[:, 2] + q * w[:, 1] + p * w[:, 0]
        F = np.fft.fft(ph * wc[None, :], axis=1) / N
        for i, (k2, k3, k1lo, k1hi) in enumerate(blk):
            k1 = np.arange(k1lo, k1hi + 1)
            vals = F[i, k1 % N] * np.exp(-1j * math.pi * k1 / N)   # midpoint-grid phase
            kk = np.column_stack([k1, np.full_like(k1, k2), np.full_like(k1, k3)])
            out_k.append(kk)
            out_c.append(vals)
    k = np.vstack(out_k)
    c = np.concatenate(out_c)
    s = np.column_stack([k[:, 0] - p * k[:, 2], k[:, 1] + q * k[:, 2]])
    r = np.hypot(s[:, 0], s[:, 1])
    keep = (r <= Gam) & (r > 0)
    if check_var:
        keep &= var_lt2(k)
    return k[keep], s[keep], c[keep]


def var_lt2(k):
    """var(k) < 2 for k in Z^3: excluded sign patterns (+,-,+) and (-,+,-) after
    dropping zeros; with 3 entries var = 2 only when all are nonzero."""
    sg = np.sign(k)
    bad = (sg[:, 0] != 0) & (sg[:, 1] != 0) & (sg[:, 2] != 0) & (sg[:, 0] == sg[:, 2]) & (sg[:, 0] != sg[:, 1])
    return ~bad


def merge_equal_s(s, c, tol=1e-9):
    """Sum c over k that map to the same s (only happens for rational L)."""
    key = np.round(s / tol).astype(np.int64)
    uk, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.ravel()
    cs = np.zeros(len(uk), complex)
    np.add.at(cs, inv, c)
    ss = np.zeros((len(uk), 2))
    ss[inv] = s
    return ss, cs


def radial_groups(s, c, rtol=1e-10):
    """l(gamma) = sum_{|s| = gamma} c_s, radii merged within relative rtol."""
    r = np.hypot(s[:, 0], s[:, 1])
    o = np.argsort(r)
    r, cc = r[o], c[o]
    brk = np.concatenate([[True], np.diff(r) > rtol * r[1:]])
    gid = np.cumsum(brk) - 1
    gam = r[brk]
    l = np.zeros(len(gam), complex)
    np.add.at(l, gid, cc)
    mult = np.bincount(gid)
    return gam, l, mult


def lattice_spectrum(Gam, shift=None):
    """Z^2 (centre at a lattice point): s in Z^2, c_s = 1. Shifted Z^2 + v:
    c_s = e^{-2 pi i s.v} (|c_s| = 1; l(gamma) is real by the +-s pairing)."""
    g = np.arange(-int(Gam), int(Gam) + 1)
    X, Y = np.meshgrid(g, g)
    s = np.column_stack([X.ravel(), Y.ravel()]).astype(float)
    r = np.hypot(s[:, 0], s[:, 1])
    keep = (r > 0) & (r <= Gam)
    s = s[keep]
    if shift is None:
        c = np.ones(len(s), complex)
    else:
        c = np.exp(-2j * math.pi * (s @ np.asarray(shift)))
    return s, c


def constants(gam, l, s, c):
    """C0 = (1/2pi^2) sum_gamma l^2/gamma^3; C_H = (1/2pi^2) sum_s |c_s|^2/|s|^3."""
    C0 = (np.abs(l) ** 2 / gam ** 3).sum() / (2 * math.pi ** 2)
    rs = np.hypot(s[:, 0], s[:, 1])
    CH = (np.abs(c) ** 2 / rs ** 3).sum() / (2 * math.pi ** 2)
    return C0, CH


def mean_cos2(a, R):
    """<cos^2(a r - 3 pi/4)>_{r in [R/2, R]} = 1/2 - (1/2) <sin(2 a r)>, closed form."""
    b = 2 * a
    return 0.5 - 0.5 * (np.cos(b * R / 2) - np.cos(b * R)) / (b * R / 2)


def pred_H(s, c, R):
    rs = np.hypot(s[:, 0], s[:, 1])
    return (np.abs(c) ** 2 / rs ** 3 * mean_cos2(2 * math.pi * rs, R)).sum() / math.pi ** 2


def pred_0(gam, l, R, Gp, nsamp_per_unit=None):
    """Pred0(B) = < Nerr_pred(0, r)^2 >_{r in [R/2,R]}, with
    Nerr_pred = (1/pi) sum_gamma l(gamma) gamma^{-3/2} cos(2 pi gamma r - 3 pi/4).
    Radii gamma <= Gp are summed coherently on an r grid (all cross terms kept);
    radii in (Gp, max] contribute their diagonal <cos^2>_B only.
    Returns (pred, coherent part, diagonal tail part)."""
    lr = l.real
    a = lr * gam ** -1.5 / math.pi
    lo = gam <= Gp
    if nsamp_per_unit is None:
        nsamp_per_unit = 8 * Gp
    nr = int(nsamp_per_unit * R / 2) + 1
    r = R / 2 + (np.arange(nr) + 0.5) * (R / 2) / nr
    acc = np.zeros(nr)
    chunk = max(1, int(2e7 // nr))
    ga, aa = gam[lo], a[lo]
    for i in range(0, len(ga), chunk):
        acc += (aa[i:i + chunk, None] * np.cos(2 * math.pi * ga[i:i + chunk, None] * r[None, :] - 0.75 * math.pi)).sum(axis=0)
    coh = np.mean(acc ** 2)
    tail = (a[~lo] ** 2 * mean_cos2(2 * math.pi * gam[~lo], R)).sum()
    return coh + tail, coh, tail

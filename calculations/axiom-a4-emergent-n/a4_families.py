"""axiom-a4-emergent-n: exhaustive (N, d*) families for every reading of axiom A4, N <= 400.

Readings and predictions: files/R3-derivation.md sec 3 (theorist-2, crew fourier-quasicrystals).
Source text (not canon): Flavor repo flavor/v2/360-axioms.txt:21-119.

Context note (projector-context rule): no modulus is imported. Every N in 9..NMAX is scanned and
every d* in the zero range is tried; Div(N) below is the divisor set of the ring's OWN N, computed per N.
360 is only read off the finished families as a comparison row.

Unknown: a real kernel kt (k-tilde) on Z_N. Constraints per reading:
  kt(0) = 1; kt(a) = kappa^e on every realized ambient distance a (e = source exponent, A6),
  or 0 when a == d* (A6'); kt(d*) = 0; kt(d) != 0 for every other d in the zero range;
  parity E (kt(d) = kt(N-d)) or O (free); Fourier support rule (none / D0 / D+ / DZN / Dv-sub / Dv-eq).
All right-hand sides are polynomials in kappa of degree <= 8, so "solvable" and "identically zero"
are decided on polynomial coefficients; finitely-many-kappa cases use np.roots.

Usage: python3 a4_families.py [NMAX] [--json OUT.json] [--diff-json OLD.json] [--cache DIR] [--dps D --zero-exp Z]
       [--ref-dps D --ref-zero-exp Z]
"""
import itertools
import json
import math
import os
import sys

import numpy as np

NMAX = 400
DEG = 9            # polynomial coefficients for kappa^0 .. kappa^8
TOL = 1e-9
SITES = 9

EMBS = ["I", "M", "R4", "S", "P9iso", "P9ind"]
PARS = ["E", "O"]
ZEROS = ["Zf", "Zh"]
A6S = ["A6", "A6p"]
DIVS_FAST = ["none", "D0", "Dp", "DZN"]
DV_KINDS = ["Dv", "DvC"]
DIVS_DV = [f"{k}_{w}{a}" for k in DV_KINDS for w in ("sub", "eq") for a in ("", "_A2")]


def dN(x, y, N):
    t = (x - y) % N
    return min(t, N - t)


def d9(i, j):
    return min(abs(i - j), SITES - abs(i - j))


def dpath(i, j):
    return abs(i - j)


# --------------------------------------------------------------------------- embeddings

def iso_images(N, target):
    """All injections iota: {0..8} -> Z_N, iota(0) = 0 (rotation), with dN(iota i, iota j) = target(i, j).
    Exhaustive backtracking over every point of Z_N at every site."""
    out = []
    img = [0]

    def rec(k):
        if k == SITES:
            out.append(tuple(img))
            return
        for x in range(N):
            if x in img:
                continue
            if all(dN(x, img[j], N) == target(j, k) for j in range(k)):
                img.append(x)
                rec(k + 1)
                img.pop()
    rec(1)
    return out


def induced_graph(S, N):
    S = list(S)
    deg = {x: 0 for x in S}
    edges = 0
    for a, b in itertools.combinations(S, 2):
        if dN(a, b, N) == 1:
            deg[a] += 1
            deg[b] += 1
            edges += 1
    # connectivity
    Sset = set(S)
    seen = {S[0]}
    stack = [S[0]]
    while stack:
        x = stack.pop()
        for y in ((x + 1) % N, (x - 1) % N):
            if y in Sset and y not in seen:
                seen.add(y)
                stack.append(y)
    return deg, edges, len(seen) == len(S)


def is_induced_cycle(S, N):
    deg, edges, conn = induced_graph(S, N)
    return conn and all(v == 2 for v in deg.values()) and edges == SITES


def is_induced_path(S, N):
    deg, edges, conn = induced_graph(S, N)
    return conn and edges == SITES - 1 and max(deg.values()) <= 2


def realized_set(S, N):
    return {dN(a, b, N) for a, b in itertools.combinations(S, 2)}


def connected_sets(N):
    """All connected 9-subsets of C_N containing 0, by growth (exhaustive for connected sets)."""
    level = {frozenset([0])}
    for _ in range(SITES - 1):
        nxt = set()
        for S in level:
            for x in S:
                for y in ((x + 1) % N, (x - 1) % N):
                    if y not in S:
                        nxt.add(S | {y})
        level = nxt
    return level


def r4_sets(N):
    """All 9-subsets containing 0 with every pairwise dN <= 4: they lie in the ball B(0, 4)."""
    ball = sorted({x % N for x in range(-4, 5)} - {0})
    out = []
    for rest in itertools.combinations(ball, SITES - 1):
        S = (0,) + rest
        if realized_set(S, N) == {1, 2, 3, 4}:
            out.append(S)
    return out


def images(emb, N):
    """Fast exhaustive enumerators (G-a checks them against brute force for N <= 20)."""
    if N < SITES:
        return []
    if emb == "M":
        return iso_images(N, d9)
    if emb == "P9iso":
        return iso_images(N, dpath)
    if emb == "I":
        return [tuple(sorted(S)) for S in connected_sets(N) if is_induced_cycle(S, N)]
    if emb == "P9ind":
        return [tuple(sorted(S)) for S in connected_sets(N) if is_induced_path(S, N)]
    if emb == "R4":
        return r4_sets(N)
    if emb == "S":
        if N % SITES:
            return []
        s = N // SITES
        return [tuple(s * i for i in range(SITES))]
    raise ValueError(emb)


def profile(emb, N, img):
    """Realized ambient distance a -> kappa exponent e (A6 value kappa^e)."""
    prof = {}
    for i, j in itertools.combinations(range(SITES), 2):
        a = dN(img[i], img[j], N)
        if emb == "S":
            e = a // (N // SITES)
        else:
            e = a          # A1: d is the restriction of d_N (R3-derivation.md sec 1 item 1)
        if a in prof and prof[a] != e:
            raise RuntimeError("inconsistent profile")
        prof[a] = e
    return prof


def canon(S, N):
    """Rotation-canonical form of a subset of Z_N."""
    return min(tuple(sorted((x - r) % N for x in S)) for r in S)


def brute_images(N):
    """G-a ground truth: every 9-subset containing 0, every property checked directly.
    Returns the set of rotation-canonical image sets per embedding type."""
    res = {"I": set(), "M": set(), "R4": set(), "P9iso": set(), "P9ind": set()}
    for rest in itertools.combinations(range(1, N), SITES - 1):
        S = (0,) + rest
        if is_induced_cycle(S, N):
            res["I"].add(canon(S, N))
        if is_induced_path(S, N):
            res["P9ind"].add(canon(S, N))
        if realized_set(S, N) == {1, 2, 3, 4}:
            res["R4"].add(canon(S, N))
        for name, tgt in (("M", d9), ("P9iso", dpath)):
            if subset_iso(S, N, tgt):
                res[name].add(canon(S, N))
    return res


def subset_iso(S, N, target):
    """Is there a bijection {0..8} -> S with dN = target? (backtracking over S only)"""
    S = list(S)
    img = []

    def rec(k):
        if k == SITES:
            return True
        for x in S:
            if x in img:
                continue
            if all(dN(x, img[j], N) == target(j, k) for j in range(k)):
                img.append(x)
                if rec(k + 1):
                    return True
                img.pop()
        return False
    return rec(0)


# --------------------------------------------------------------------------- polynomials in kappa

def mono(e):
    p = np.zeros(DEG)
    p[e] = 1.0
    return p


ZERO_POLY = np.zeros(DEG)
ONE_POLY = mono(0)


def constraints(prof, dstar, a6):
    """Equality constraints [(d, poly)], or None if A6 forbids (d* realized, kappa^e != 0)."""
    if dstar in prof and a6 == "A6":
        return None
    cons = [(0, ONE_POLY)]
    for a, e in sorted(prof.items()):
        cons.append((a, ZERO_POLY if a == dstar else mono(e)))
    if dstar not in prof:
        cons.append((dstar, ZERO_POLY))
    return cons


def zero_range(N, zero):
    return range(1, N) if zero == "Zf" else range(1, N // 2 + 1)


def poly_is_zero(p):
    return np.max(np.abs(p)) < TOL


# --------------------------------------------------------------------------- divisor rules

def closed(D, N, rule):
    if len(D) == N:
        return True
    if rule == "none":
        return True
    for n in D:
        if rule in ("D0", "Dp"):
            if n == 0:
                if rule == "D0" and any(m not in D for m in range(1, N)):
                    return False
                continue
            if any(n % m == 0 and m not in D for m in range(1, n + 1)):
                return False
        elif rule == "DZN":
            for m in range(N):
                div = (n == 0) if m == 0 else (n % math.gcd(m, N) == 0)
                if div and m not in D:
                    return False
    return True


# --------------------------------------------------------------------------- solver 1: coordinates

def fast_solve(N, prof, dstar, par, zero, a6):
    """Returns (feasible_basic, generic_support) or (False, None). Coordinates of kt are the unknowns."""
    cons = constraints(prof, dstar, a6)
    if cons is None:
        return False, None
    orb = (lambda d: min(d, N - d)) if par == "E" else (lambda d: d)
    fixed = {}
    for d, p in cons:
        o = orb(d)
        if o in fixed and not np.allclose(fixed[o], p):
            return False, None
        fixed[o] = p
    for d in zero_range(N, zero):
        if d != dstar and orb(d) in fixed and poly_is_zero(fixed[orb(d)]):
            return False, None
    # generic Fourier support: n is identically zero iff every free coefficient is 0 and fixed part is 0
    free = [o for o in sorted({orb(d) for d in range(N)}) if o not in fixed]
    Z = set()
    if free and (par == "O" or 0 in free or (N % 2 == 0 and N // 2 in free)):
        return True, frozenset(range(N))          # a modulus-1 free coefficient at every n
    for n in range(N):
        has_free = False
        for o in free:
            if par == "O" or o == N - o or o == 0:
                has_free = True          # coefficient omega^{-n o}, modulus 1
                break
            if (4 * n * o) % (2 * N) != N % (2 * N):   # 2 cos(2 pi n o / N) != 0, exact
                has_free = True
                break
        if has_free:
            continue
        fp = np.zeros(DEG, dtype=complex)
        for o, p in fixed.items():
            ds = [o] if (par == "O" or o == 0 or o == N - o) else [o, N - o]
            for d in ds:
                fp += p * np.exp(-2j * np.pi * n * d / N)
        if np.max(np.abs(fp)) < TOL:
            Z.add(n)
    return True, frozenset(range(N)) - Z


# --------------------------------------------------------------------------- solver 2: spectral basis

def freq_classes(N, S):
    reps = sorted({min(n, (N - n) % N) for n in S})
    return reps


def basis(N, S, par):
    """Real basis of kernels with Fourier support in S (S symmetric). Columns; class index per column."""
    d = np.arange(N)
    cols, cls = [], []
    for k, n in enumerate(freq_classes(N, S)):
        cols.append(np.cos(2 * np.pi * n * d / N))
        cls.append(k)
        if par == "O" and n != 0 and 2 * n != N:
            cols.append(np.sin(2 * np.pi * n * d / N))
            cls.append(k)
    return np.array(cols).T, np.array(cls)


def deflate(g):
    """Coefficients (low -> high) of g(kappa) with exact factors kappa and (kappa - 1) removed, returned
    high -> low for np.roots. A multiple root at kappa = 1 (outside (0,1)) otherwise smears into spurious
    roots near 1 under float noise. None if nothing of degree >= 1 is left."""
    c = np.array(g, dtype=float)
    sc = np.abs(c).max()
    c[np.abs(c) < 1e-9 * sc] = 0.0             # double-precision noise is ~1e-12
    nz = np.nonzero(c)[0]
    if len(nz) == 0:
        return None
    c = c[nz[0]:nz[-1] + 1]                       # drop kappa^k factor and top zeros
    while len(c) > 1 and abs(c.sum()) < 1e-9 * np.abs(c).max():
        h = c[::-1]                               # synthetic division by (kappa - 1), high -> low
        q = np.zeros(len(h) - 1)
        acc = 0.0
        for i in range(len(h) - 1):
            acc = acc + h[i]
            q[i] = acc
        c = q[::-1]
    if len(c) < 2:
        return None
    return c[::-1]


def basis_spec(N, S, par):
    """Column spec (n, 'c' | 's') in the same order as basis()."""
    spec = []
    for n in freq_classes(N, S):
        spec.append((n, "c"))
        if par == "O" and n != 0 and 2 * n != N:
            spec.append((n, "s"))
    return spec


def mp_consistency(N, spec, cons, dps=50):
    """Independent 50-digit decision of the kappa-consistency of A c = b(kappa) (mpmath SVD + polyroots).
    Returns ('all', []) or ('roots', sorted consistent kappas in (0,1))."""
    import mpmath as mp
    mp.mp.dps = dps
    rows = [d for d, _ in cons]
    Am = mp.matrix([[(mp.cos if t == "c" else mp.sin)(2 * mp.pi * n * d / N) for (n, t) in spec] for d in rows])
    U, Sv, _ = mp.svd_r(Am, full_matrices=True)
    s0 = max([abs(x) for x in Sv] + [mp.mpf(1)])
    r = sum(1 for x in Sv if abs(x) > mp.mpf(10) ** (-30) * s0)
    P = [[int(round(v)) for v in p] for _, p in cons]
    G = []
    for j in range(r, len(rows)):
        G.append([mp.fsum(U[i, j] * P[i][k] for i in range(len(rows))) for k in range(DEG)])
    gmax = max([abs(x) for g in G for x in g] + [mp.mpf(0)])
    if gmax < mp.mpf(10) ** (-35):
        return "all", []
    g = max(G, key=lambda gg: max(abs(x) for x in gg))
    c = [x if abs(x) > mp.mpf(10) ** (-35) * gmax else mp.mpf(0) for x in g]
    while c and c[-1] == 0:
        c.pop()
    while c and c[0] == 0:
        c.pop(0)
    if len(c) < 2:
        return "roots", []
    roots = mp.polyroots(c[::-1], maxsteps=800, extraprec=400)
    out = []
    for z in roots:
        z = mp.mpc(z)
        if abs(z.imag) > mp.mpf(10) ** (-25) or not (0 < z.real < 1) or abs(1 - z.real) < mp.mpf(10) ** (-25):
            continue
        k = z.real
        if all(abs(mp.fsum(gg[i] * k ** i for i in range(DEG))) < mp.mpf(10) ** (-30) * max(1, gmax) for gg in G):
            out.append(float(k))
    return "roots", sorted(set(round(x, 12) for x in out))


def svd_solve(B, cls, N, prof, dstar, par, zero, a6, need_all_classes=None):
    """Spectral-basis solver. Returns dict: sub (support inside the basis frequencies), eq (every
    frequency class present), path ('all-kappa' | 'roots' | 'none'), cons_kappas (kappa values where the
    equalities are consistent, roots path only), wit (kappa, c0, Nul) for the witness gate."""
    res = {"sub": False, "eq": False, "path": "none", "cons_kappas": [], "wit": None, "near": False}
    cons = constraints(prof, dstar, a6)
    if cons is None:
        return res
    rows = [d for d, _ in cons]
    P = np.array([p for _, p in cons])            # rows x DEG
    A = B[rows]
    U, s, Vt = np.linalg.svd(A, full_matrices=True)
    r = int(np.sum(s > 1e-10 * max(1.0, s[0] if len(s) else 1.0)))
    Y = U[:, r:]
    G = Y.T @ P                                   # consistency polynomials, must vanish
    Ainv = np.linalg.pinv(A, rcond=1e-10)
    C0 = Ainv @ P                                 # m x DEG particular-solution coefficients
    Nul = Vt[r:].T                                # m x (m - r)
    req = [d for d in zero_range(N, zero) if d != dstar]
    Breq = B[req]
    BN = Breq @ Nul if Nul.shape[1] else np.zeros((len(req), 0))
    bn = np.max(np.abs(BN), axis=1) if BN.shape[1] else np.zeros(len(req))
    classes = np.unique(cls)
    nn = np.array([np.abs(Nul[cls == k]).max() if Nul.shape[1] else 0.0 for k in classes])

    def ok_at(c0):
        """c0: m-vector (fixed kappa) or m x DEG (polynomial in kappa). Returns (sub_ok, eq_ok):
        a functional that is not identically zero on the solution set is generically nonzero."""
        Bc = Breq @ c0
        bc = np.max(np.abs(Bc), axis=1) if Bc.ndim == 2 else np.abs(Bc)
        if np.any((bc < 1e-8) & (bn < 1e-8)):
            return False, False
        cc = np.array([np.abs(c0[cls == k]).max() for k in classes])
        return True, not np.any((cc < 1e-8) & (nn < 1e-8))

    if G.size == 0 or np.max(np.abs(G)) < TOL:
        res["path"] = "all-kappa"
        res["sub"], res["eq"] = ok_at(C0)
        res["wit"] = (None, C0, Nul)
        return res
    res["path"] = "roots"
    g = G[np.argmax(np.max(np.abs(G), axis=1))]
    co = deflate(g)
    if co is None:
        return res
    for z in np.roots(co):
        if abs(z.imag) < 1e-3 and -0.01 < z.real < 1.01:
            res["near"] = True                    # a root on or near (0,1): G-h re-decides it in 50 digits
        if abs(z.imag) > 1e-7 or not (1e-9 < z.real < 1 - 1e-9):
            continue
        kap = z.real
        pw = kap ** np.arange(DEG)
        if np.max(np.abs(G @ pw)) > 1e-7 * max(1.0, np.abs(G).max()):
            continue
        res["cons_kappas"].append(kap)
        su, eq = ok_at(C0 @ pw)
        if su and not res["sub"]:
            res["sub"], res["wit"] = True, (kap, C0 @ pw, Nul)
        res["eq"] |= eq
    return res


# --------------------------------------------------------------------------- Dv solver (mpmath)
# Run 1 (run-2026-10-26.txt) decided Dv in double precision; its own checks failed at N >= 80 (constraint
# singular values ~1e-9 hide forced zeros). Run 2 (50 digits, threshold 1e-38) lost 12 digits normalising a
# ~3e-12 residual (24 L6 violations). Run 3 used 80 digits / 1e-40. Item #18 (files/R3-adversary.md obj. 2):
# precision and threshold are CLI parameters (default 120 digits / 1e-60), every thresholded quantity is
# logged as a margin (smallest value called nonzero, largest called zero), and the G-j reference runs at a
# different precision and threshold (default 100 digits / 1e-45).
# The core is conjugate-aware, so the same code solves the real basis (cos/sin, Dv = {0} U +-Div(N)) and the
# literal complex reading (exp(2 pi i n d/N) over {0} U Div(N), no mirror; objection 1).

import mpmath as mp

PREC = {"dps": 120, "zero_exp": 60, "ref_dps": 100, "ref_zero_exp": 45}
MP_DPS = None
MP_ZERO = None


def _mpinit(dps=None, zero_exp=None):
    global MP_DPS, MP_ZERO
    MP_DPS = PREC["dps"] if dps is None else dps
    mp.mp.dps = MP_DPS
    MP_ZERO = mp.mpf(10) ** (-(PREC["zero_exp"] if zero_exp is None else zero_exp))


def note(mg, cat, val, called_zero):
    """Margin log: mg[cat] = [smallest value called nonzero, largest value called zero] (relative units)."""
    v = float(val) if val > mp.mpf(10) ** -300 else 0.0
    e = mg.setdefault(cat, [float("inf"), 0.0])
    if called_zero:
        e[1] = max(e[1], v)
    else:
        e[0] = min(e[0], v)


def merge_mg(dst, src):
    for cat, (nz, z) in src.items():
        e = dst.setdefault(cat, [float("inf"), 0.0])
        e[0] = min(e[0], nz)
        e[1] = max(e[1], z)


def mp_row(N, spec, d, cache):
    if d not in cache:
        row = []
        for (n, t) in spec:
            x = 2 * mp.pi * n * d / N
            row.append(mp.cos(x) if t == "c" else mp.sin(x) if t == "s" else mp.expj(x))
        cache[d] = row
    return cache[d]


def mp_dot(a, b):
    return mp.fsum(x * y for x, y in zip(a, b))


def mp_hdot(a, b):
    """Hermitian inner product <a, b> = sum a conj(b)."""
    return mp.fsum(x * mp.conj(y) for x, y in zip(a, b))


def mp_norm(a):
    return mp.sqrt(mp.fsum(abs(x) ** 2 for x in a))


def mp_roots_consistent(G, mg):
    """G: list of polynomials (mp coefficients, kappa^0..kappa^8; real or complex). Returns ('all', []) or
    ('roots', [kappa in (0,1) where every polynomial vanishes])."""
    gmax = max([abs(x) for g in G for x in g] + [mp.mpf(0)])
    note(mg, "consistency_all_kappa", gmax, gmax < MP_ZERO)
    if gmax < MP_ZERO:
        return "all", []
    g = max(G, key=lambda gg: max(abs(x) for x in gg))
    c = []
    for x in g:
        note(mg, "poly_coeff_trim", abs(x) / gmax, abs(x) <= MP_ZERO * gmax)
        c.append(x if abs(x) > MP_ZERO * gmax else mp.mpf(0))
    while c and c[-1] == 0:
        c.pop()
    while c and c[0] == 0:
        c.pop(0)
    if len(c) < 2:
        return "roots", []
    out = []
    for z in mp.polyroots(c[::-1], maxsteps=1000, extraprec=2 * MP_DPS):
        z = mp.mpc(z)
        if not (-mp.mpf("0.01") < z.real < mp.mpf("1.01")):
            continue
        note(mg, "root_imag", abs(z.imag), abs(z.imag) <= MP_ZERO)
        if abs(z.imag) > MP_ZERO or not (0 < z.real < 1) or abs(1 - z.real) < MP_ZERO:
            continue
        k = z.real
        worst = max(abs(mp.fsum(gg[i] * k ** i for i in range(DEG))) for gg in G) / max(1, gmax)
        note(mg, "root_verify", worst, worst < MP_ZERO)
        if worst < MP_ZERO:
            out.append(k)
    uniq = []
    for k in sorted(out):
        if not uniq or abs(k - uniq[-1]) > mp.mpf(10) ** (-15):
            uniq.append(k)
    return "roots", uniq


def complex_spec(N):
    """Literal reading: k-tilde complex, Fourier support inside {0} U Div(N) (no +- mirror)."""
    S = sorted({d % N for d in range(1, N + 1) if N % d == 0})
    return [(n, "e") for n in S]


def complex_basis(N, spec):
    d = np.arange(N)
    B = np.array([np.exp(2j * np.pi * n * d / N) for (n, _) in spec]).T
    return B, np.arange(len(spec))


class DvBase:
    """mp structure of the base system rows0 = {0} U R for one (N, basis, profile)."""

    def __init__(self, N, prof, spec, B, cls):
        _mpinit()
        self.N, self.prof, self.spec, self.B, self.cls = N, prof, spec, B, cls
        self.m = len(spec)
        self.cplx = any(t == "e" for _, t in spec)
        self.rc = {}
        self.mg = {}
        self.rows0 = [0] + sorted(prof)
        A0 = mp.matrix([mp_row(N, spec, d, self.rc) for d in self.rows0])
        U, Sv, V = (mp.svd_c if self.cplx else mp.svd_r)(A0, full_matrices=True)
        s0 = max([abs(x) for x in Sv] + [mp.mpf(1)])
        for x in Sv:
            note(self.mg, "base_rank_sv", abs(x) / s0, abs(x) <= MP_ZERO * s0)
        self.r0 = sum(1 for x in Sv if abs(x) > MP_ZERO * s0)
        r0, nr = self.r0, len(self.rows0)
        self.V0 = [[V[i, j] for j in range(self.m)] for i in range(r0)]                 # orthonormal rowspace
        self.Y0 = [[mp.conj(U[i, j]) for i in range(nr)] for j in range(r0, nr)]       # left null (conj)
        self.Ap = [[mp.fsum(mp.conj(V[i, a]) * mp.conj(U[b, i]) / Sv[i] for i in range(r0)) for b in range(nr)]
                   for a in range(self.m)]                                               # A0^+ (m x nr)

    @classmethod
    def real(cls, N, S, par, prof):
        B, cl = basis(N, S, par)
        return cls(N, prof, basis_spec(N, S, par), B, cl)

    @classmethod
    def complex(cls, N, prof):
        spec = complex_spec(N)
        B, cl = complex_basis(N, spec)
        return cls(N, prof, spec, B, cl)

    def P0(self, dstar, a6):
        """RHS polys for rows0 (A6' puts 0 at a realized d*)."""
        out = [[mp.mpf(1)] + [mp.mpf(0)] * (DEG - 1)]
        for a in self.rows0[1:]:
            p = [mp.mpf(0)] * DEG
            if not (a6 == "A6p" and a == dstar):
                p[self.prof[a]] = mp.mpf(1)
            out.append(p)
        return out


def poly_mat(Ap, P):
    """(m x nr) times (nr x DEG) in mp."""
    return [[mp.fsum(Ap[a][b] * P[b][k] for b in range(len(P))) for k in range(DEG)] for a in range(len(Ap))]


def poly_eval(p, k):
    return mp.fsum(p[i] * k ** i for i in range(DEG))


def dv_decide(base, dstar, a6):
    """Returns dict: path, kappas, per zero range (Zf, Zh) the sub/eq feasibility, the feasible kappas for each
    (zero range, sub/eq) ('all' = every kappa but finitely many), and the margin log mg."""
    N, m = base.N, base.m
    mg = {}
    res = {"path": "none", "kappas": [], "Zf": (False, False), "Zh": (False, False),
           "kf": {"Zf": ([], []), "Zh": ([], [])}, "mg": mg}
    if dstar in base.prof and a6 == "A6":
        return res
    P = base.P0(dstar, a6)
    C = poly_mat(base.Ap, P)                                  # particular solution of base rows
    G = [[mp.fsum(y[b] * P[b][k] for b in range(len(P))) for k in range(DEG)] for y in base.Y0]
    V = [row[:] for row in base.V0]
    if dstar not in base.prof:
        b = mp_row(N, base.spec, dstar, base.rc)
        coef = [mp_hdot(b, v) for v in base.V0]
        q = [b[j] - mp.fsum(coef[i] * base.V0[i][j] for i in range(len(base.V0))) for j in range(m)]
        nq = mp_norm(q)
        note(mg, "dstar_row_independent", nq, nq <= MP_ZERO)
        bc = [mp_dot(b, [C[a][k] for a in range(m)]) for k in range(DEG)]   # b . C(kappa)
        if nq > MP_ZERO:
            # independent row: shift the particular solution along conj(q), which A0 annihilates
            C = [[C[a][k] - bc[k] * mp.conj(q[a]) / nq ** 2 for k in range(DEG)] for a in range(m)]
            V.append([x / nq for x in q])
        else:
            G.append(bc)                                      # dependent row: b.C(kappa) must equal 0
    path, kaps = mp_roots_consistent(G, mg) if G else ("all", [])
    res["path"], res["kappas"] = path, [float(k) for k in kaps]
    if path == "roots" and not kaps:
        return res
    # forced functionals: rows of B (and unit vectors for Dv-eq) inside rowspace(V)
    Vd = np.array([[complex(x) if base.cplx else float(x) for x in v] for v in V]) if V else np.zeros((0, m))
    Bd = base.B
    resid = np.linalg.norm(Bd - (Bd @ Vd.conj().T) @ Vd, axis=1) if len(V) else np.linalg.norm(Bd, axis=1)
    forced_d = []
    for d in range(1, N):
        if d == dstar:
            continue
        if resid[d] >= 1e-6:
            note(mg, "row_residual_double_prefilter", resid[d], False)
            continue
        r = mp_row(N, base.spec, d, base.rc)
        cf = [mp_hdot(r, v) for v in V]
        rr = mp_norm([r[j] - mp.fsum(cf[i] * V[i][j] for i in range(len(V))) for j in range(m)])
        note(mg, "row_residual_mp", rr, rr < MP_ZERO)
        if rr < MP_ZERO:
            forced_d.append((d, [mp_dot(r, [C[a][k] for a in range(m)]) for k in range(DEG)]))
    E = np.eye(m)
    residE = np.linalg.norm(E - (E @ Vd.conj().T) @ Vd, axis=1) if len(V) else np.ones(m)
    forced_c = []
    for j in range(m):
        if residE[j] >= 1e-6:
            note(mg, "coord_residual_double_prefilter", residE[j], False)
            continue
        rr = mp_norm([(1 if jj == j else 0) - mp.fsum(mp.conj(v[j]) * v[jj] for v in V) for jj in range(m)])
        note(mg, "coord_residual_mp", rr, rr < MP_ZERO)
        if rr < MP_ZERO:
            forced_c.append((j, [C[j][k] for k in range(DEG)]))

    # near-singular systems give particular solutions of size up to ~1/sigma_min^2: zero tests are relative
    cscale = 1 + max(abs(C[a][k]) for a in range(m) for k in range(DEG))

    def is_zero(p, k):
        v = (max(abs(x) for x in p) if k is None else abs(poly_eval(p, k))) / cscale
        z = v < MP_ZERO
        note(mg, "forced_value_rel", v, z)
        return z

    out = {"Zf": [False, False], "Zh": [False, False]}
    for k in (kaps if path == "roots" else [None]):
        zero_d = [d for d, p in forced_d if is_zero(p, k)]
        zf_ok = len(zero_d) == 0
        zh_ok = all(d > N // 2 for d in zero_d)
        zc = {j for j, p in forced_c if is_zero(p, k)}
        eq_ok = not any(all(j in zc for j in np.nonzero(base.cls == c)[0]) for c in np.unique(base.cls))
        kk = "all" if k is None else k                    # mp root kept for the A2 eigenvalue check
        for key, ok in (("Zf", zf_ok), ("Zh", zh_ok)):
            if ok:
                out[key][0] = True
                res["kf"][key][0].append(kk)
                if eq_ok:
                    out[key][1] = True
                    res["kf"][key][1].append(kk)
    res["Zf"], res["Zh"] = tuple(out["Zf"]), tuple(out["Zh"])
    return res


def mp_full_decide(N, prof, dstar, a6, spec, cls, rng=None, dps=None, zero_exp=None):
    """Reference: the whole system in mp at once (SVD of the full constraint matrix, every row of B tested
    against the null space directly), at its OWN precision and threshold (PREC ref_dps / ref_zero_exp).
    Independent of DvBase's incremental rowspace and double prefilter. With rng, also builds an mp witness
    kernel for each feasible (zero range, kappa) and checks it."""
    _mpinit(PREC["ref_dps"] if dps is None else dps, PREC["ref_zero_exp"] if zero_exp is None else zero_exp)
    res = {"Zf": (False, False), "Zh": (False, False), "wit_fail": 0}
    cons = constraints(prof, dstar, a6)
    if cons is None:
        return res
    m = len(spec)
    cplx = any(t == "e" for _, t in spec)
    rows = [d for d, _ in cons]
    P = [[mp.mpf(int(round(v))) for v in p] for _, p in cons]
    cache = {}
    A = mp.matrix([mp_row(N, spec, d, cache) for d in rows])
    U, Sv, V = (mp.svd_c if cplx else mp.svd_r)(A, full_matrices=True)
    s0 = max([abs(x) for x in Sv] + [mp.mpf(1)])
    r = sum(1 for x in Sv if abs(x) > MP_ZERO * s0)
    nr = len(rows)
    G = [[mp.fsum(mp.conj(U[i, j]) * P[i][k] for i in range(nr)) for k in range(DEG)] for j in range(r, nr)]
    path, kaps = mp_roots_consistent(G, {}) if G else ("all", [])
    if path == "roots" and not kaps:
        return res
    Nul = [[mp.conj(V[i, a]) for i in range(r, m)] for a in range(m)]          # m x (m-r), A Nul = 0
    Ap = [[mp.fsum(mp.conj(V[i, a]) * mp.conj(U[b, i]) / Sv[i] for i in range(r)) for b in range(nr)]
          for a in range(m)]
    C = poly_mat(Ap, P)
    out = {"Zf": [False, False], "Zh": [False, False]}
    for k in (kaps if path == "roots" else [mp.mpf("0.4637"), mp.mpf("0.6173")]):
        c0 = [poly_eval(C[a], k) for a in range(m)]
        cz = MP_ZERO * (1 + max(abs(x) for x in c0))          # relative zero threshold
        zero_d = []
        for d in range(1, N):
            if d == dstar:
                continue
            row = mp_row(N, spec, d, cache)
            nn = max([abs(mp_dot(row, [Nul[a][t] for a in range(m)])) for t in range(m - r)] + [mp.mpf(0)])
            if nn < MP_ZERO and abs(mp_dot(row, c0)) < cz:
                zero_d.append(d)
        absent = set()
        for c in np.unique(cls):
            idx = [int(j) for j in np.nonzero(cls == c)[0]]
            if all(abs(c0[j]) < cz and max([abs(x) for x in Nul[j]] + [mp.mpf(0)]) < MP_ZERO for j in idx):
                absent.add(int(c))
        eq_ok = not absent
        zf_ok = not zero_d
        zh_ok = all(d > N // 2 for d in zero_d)
        for key, ok in (("Zf", zf_ok), ("Zh", zh_ok)):
            if ok:
                out[key][0] = True
                out[key][1] |= eq_ok
        if rng is not None and (zf_ok or zh_ok):
            t = [mp.mpf(float(x)) * mp.mpf("0.3") for x in rng.normal(size=m - r)]
            cw = [c0[a] + mp.fsum(Nul[a][i] * t[i] for i in range(m - r)) for a in range(m)]
            kt = [mp_dot(mp_row(N, spec, d, cache), cw) for d in range(N)]
            bad = abs(kt[0] - 1) > cz or abs(kt[dstar]) > cz
            for (d, _), p in zip(cons, P):
                bad |= abs(kt[d] - poly_eval(p, k)) > cz
            rng_req = range(1, N) if zf_ok else range(1, N // 2 + 1)
            bad |= any(abs(kt[d]) < mp.mpf(10) ** (-12) for d in rng_req if d != dstar)
            res["wit_fail"] += int(bad)
    res["Zf"], res["Zh"] = tuple(out["Zf"]), tuple(out["Zh"])
    return res


def psd_min_eig_mp(N, img, prof, dstar, a6, kappa):
    """A2 in mp at the current precision (kappa an mp root, or 'all' -> 1e-3): smallest eigenvalue of K."""
    k = mp.mpf("1e-3") if kappa == "all" else kappa
    K = mp.matrix(SITES, SITES)
    for i in range(SITES):
        for j in range(SITES):
            a = dN(img[i], img[j], N)
            if a == 0:
                K[i, j] = 1
            elif a6 == "A6p" and a == dstar:
                K[i, j] = 0
            else:
                K[i, j] = k ** prof[a]
    return min(mp.eigsy(K, eigvals_only=True))


def psd_min_eig(N, img, prof, dstar, a6, kappa):
    """A2: smallest eigenvalue of the 9x9 K_ij = kt(d_N(iota i, iota j)) at kappa (kappa = 'all' -> 1e-3)."""
    k = 1e-3 if kappa == "all" else kappa
    K = np.zeros((SITES, SITES))
    for i in range(SITES):
        for j in range(SITES):
            a = dN(img[i], img[j], N)
            if a == 0:
                K[i, j] = 1.0
            elif a6 == "A6p" and a == dstar:
                K[i, j] = 0.0
            else:
                K[i, j] = k ** prof[a]
    return float(np.linalg.eigvalsh(K).min())


def div_set(N):
    S = set()
    for d in range(1, N + 1):
        if N % d == 0:
            S.add(d % N)
            S.add((-d) % N)
    S.add(0)
    return frozenset(S)


# --------------------------------------------------------------------------- predictions (R3 sec 3.2/3.4)

def pred(emb, par, zero, a6, N):
    if emb in ("I", "M", "R4"):
        if N != 9:
            return set()
        if par == "E" and zero == "Zf":
            return set()
        if zero == "Zh":
            return set() if a6 == "A6" else set(range(1, 5))
        return set(range(5, 9)) if a6 == "A6" else set(range(1, 9))
    if emb == "S":
        if N % 9:
            return set()
        s = N // 9
        if (par, zero, a6) == ("E", "Zf", "A6"):
            return {N // 2} if N % 18 == 0 else set()
        if (zero, a6) == ("Zh", "A6"):
            return set() if s < 2 else {d for d in range(1, N // 2 + 1) if d % s}
        if (par, zero, a6) == ("O", "Zf", "A6"):
            return set(range(1, N)) - {s, 2 * s, 3 * s, 4 * s}
        return None
    if emb == "P9iso":
        if N < 16:
            return set()
        if (par, zero, a6) == ("E", "Zf", "A6"):
            return {N // 2} if N % 2 == 0 and N >= 18 else set()
        if (par, zero, a6) == ("E", "Zf", "A6p"):
            return {N // 2} if N % 2 == 0 else set()
        if (par, zero, a6) == ("O", "Zf", "A6"):
            return set(range(9, N))
        if (zero, a6) == ("Zh", "A6"):
            return set(range(9, N // 2 + 1))
        if (zero, a6) == ("Zh", "A6p"):
            return set(range(1, N // 2 + 1))
        return None
    if emb == "P9ind":
        if N < 10:
            return set()
        if (par, zero, a6) == ("E", "Zf", "A6p"):
            return {N // 2} if N % 2 == 0 else set()
        if (par, zero, a6) == ("E", "Zf", "A6"):
            return {N // 2} if N % 2 == 0 and N >= 18 else set()
        return None
    raise ValueError(emb)


# --------------------------------------------------------------------------- helpers

def ranges(xs):
    xs = sorted(xs)
    if not xs:
        return "{}"
    out, a, b = [], xs[0], xs[0]
    for x in xs[1:]:
        if x == b + 1:
            b = x
        else:
            out.append(f"{a}" if a == b else f"{a}..{b}")
            a = b = x
    out.append(f"{a}" if a == b else f"{a}..{b}")
    return "{" + ",".join(out) + "}"


def nset(xs):
    """Compress a set of N: try arithmetic progression, else ranges."""
    xs = sorted(xs)
    if len(xs) >= 3:
        st = xs[1] - xs[0]
        if st > 1 and all(xs[i + 1] - xs[i] == st for i in range(len(xs) - 1)):
            return f"{{{xs[0]}, {xs[1]}, ..., {xs[-1]}}} (step {st}, {len(xs)} values)"
    return ranges(xs) + f" ({len(xs)} values)"


def report(title):
    print("\n" + "=" * 100 + "\n" + title + "\n" + "=" * 100)


# --------------------------------------------------------------------------- gates

def gates(gate_n=20, gf_n=60):
    allpass = True

    def chk(name, cond, detail):
        nonlocal allpass
        allpass &= bool(cond)
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}: {detail}")

    report("GATES")
    # G-a
    first = {}
    agree = True
    for N in range(9, gate_n + 1):
        bf = brute_images(N)
        for e in ("I", "M", "R4", "P9iso", "P9ind"):
            fast = {canon(t, N) for t in images(e, N)}
            if bf[e] != fast:
                agree = False
                print(f"     mismatch N={N} {e}: brute {len(bf[e])} fast {len(fast)}")
            if bf[e] and e not in first:
                first[e] = N
            if bf[e]:
                first.setdefault(e + "_all", []).append(N)
        print(f"     N={N:2d} image sets up to rotation (brute): " + str({e: len(v) for e, v in bf.items()}))
    chk("G-a fast enumerators == brute force (N <= %d), image sets up to rotation" % gate_n, agree, "all equal" if agree else "MISMATCH")
    chk("G-a induced C9 only at N=9", first.get("I_all") == [9], f"N with images: {first.get('I_all')}")
    chk("G-a isometric C9 only at N=9", first.get("M_all") == [9], f"{first.get('M_all')}")
    chk("G-a realized {0..4} only at N=9", first.get("R4_all") == [9], f"{first.get('R4_all')}")
    chk("G-a isometric P9 first at N=16", first.get("P9iso") == 16, f"first {first.get('P9iso')}")
    chk("G-a induced P9 first at N=10", first.get("P9ind") == 10, f"first {first.get('P9ind')}")

    # G-b: L5 numerically
    rng = np.random.default_rng(20261026)
    mins_hat, mins_t, bad = np.inf, np.inf, 0
    for N in range(9, 41):
        for ds in range(1, N):
            for par in ("O", "E"):
                if par == "E" and 2 * ds > N:
                    continue
                k = rng.uniform(0.2, 1.0, N) * rng.choice([-1, 1], N)
                if par == "E":
                    k = np.array([k[min(d, N - d)] for d in range(N)])
                k[0] = 1.0
                k[ds] = 0.0
                if par == "E":
                    k[(N - ds) % N] = 0.0
                imposed = {0, ds} | ({(N - ds) % N} if par == "E" else set())
                kh = np.fft.fft(k)
                mins_hat = min(mins_hat, np.abs(kh).min())
                rest = [abs(k[d]) for d in range(1, N) if d not in imposed]
                if rest:
                    mins_t = min(mins_t, min(rest))
                bad += int(np.sum(np.abs(kh) < 1e-9))
    chk("G-b L5: random kt in constraint space has full Fourier support (N 9..40, O and E)", bad == 0,
        f"min |khat(n)| = {mins_hat:.3e}, min |kt(d)| off imposed zeros = {mins_t:.3e}, zero khat count = {bad}")

    # G-c DivGap lcm table
    def lcm_all(xs):
        out = 1
        for x in xs:
            out = out * x // math.gcd(out, x)
        return out
    table = []
    for M in range(7, 13):
        best = None
        for e in range(1, M + 1):
            L = lcm_all([x for x in range(1, M + 1) if x != e])
            if L % e:
                if best is None or L < best[0]:
                    best = (L, e)
        table.append(best)
    chk("G-c known lcm(1..8)=840, lcm(1..9)=2520", lcm_all(range(1, 9)) == 840 and lcm_all(range(1, 10)) == 2520,
        f"{lcm_all(range(1, 9))}, {lcm_all(range(1, 10))}")
    chk("G-c DivGap minimum (N, excluded) for M = 7..12 (lcm arithmetic)",
        table == [(60, 7), (120, 7), (360, 7), (360, 7), (2520, 11), (2520, 11)],
        f"{table}")

    # G-d utoy-2.py:949-960 reimplemented
    def utoy(kappa, forbidden_d):
        K = np.zeros((9, 9))
        for i in range(9):
            for j in range(9):
                d = min(abs(i - j), 9 - abs(i - j))
                K[i, j] = 0 if d == forbidden_d else kappa ** d
        return K
    mx7 = max(np.abs(utoy(k, 7) - utoy(k, None)).max() for k in np.linspace(0.05, 0.95, 19))
    mx2 = min(np.abs(utoy(k, 2) - utoy(k, None)).max() for k in np.linspace(0.05, 0.95, 19))
    chk("G-d utoy-2 ring kernel, forbidden_d=7 == plain kappa^d (zero never fires)", mx7 == 0.0,
        f"max |diff| = {mx7}; control forbidden_d=2 min max|diff| = {mx2:.3e} (> 0)")

    # G-l A2 eigenvalue routine: 9-cycle circulant closed form, and Kac-Murdock-Szego positive definiteness
    cyc = tuple(range(9))
    prof9 = {a: a for a in range(1, 5)}
    errl = 0.0
    for kap in (0.2, 0.6, 0.9):
        closed_min = min(1 + 2 * sum(kap ** d * math.cos(2 * math.pi * kk * d / 9) for d in range(1, 5))
                         for kk in range(9))
        errl = max(errl, abs(psd_min_eig(9, cyc, prof9, 6, "A6", kap) - closed_min))
    path = tuple(range(9))
    profp = {a: a for a in range(1, 9)}
    kms = min(psd_min_eig(40, path, profp, 20, "A6", kap) for kap in np.linspace(0.01, 0.99, 99))
    chk("G-l A2 routine: 9-cycle K min eigenvalue == min_k [1 + 2 sum_d kappa^d cos(2 pi k d/9)]", errl < 1e-12,
        f"max err {errl:.2e}")
    chk("G-l A2 routine: Kac-Murdock-Szego kappa^|i-j| is positive definite for kappa in (0,1)", kms > 0,
        f"min eigenvalue over kappa grid 0.01..0.99 = {kms:.3e}")
    _mpinit()
    errm = max(abs(float(psd_min_eig_mp(9, cyc, prof9, 6, "A6", mp.mpf(kap))) - psd_min_eig(9, cyc, prof9, 6, "A6", kap))
               for kap in (0.2, 0.6, 0.9))
    chk("G-l A2 routine: mp eigenvalue (used when |eig| < 1e-8) == double routine on the 9-cycle", errm < 1e-12,
        f"max diff {errm:.2e}")

    # G-e DFT convention and closed form
    errf, errc = 0.0, 0.0
    for N in (9, 11, 25, 101):
        x = rng.normal(size=N)
        direct = np.array([sum(x[d] * np.exp(-2j * np.pi * n * d / N) for d in range(N)) for n in range(N)])
        errf = max(errf, np.abs(np.fft.fft(x) - direct).max())
        m = (N - 1) // 2
        for kap in (0.3, 0.7):
            k = np.array([kap ** min(d, N - d) for d in range(N)])
            th = 2 * np.pi * np.arange(N) / N
            z = kap * np.exp(1j * th)
            closed_form = 1 + 2 * np.real(z * (1 - z ** m) / (1 - z))
            errc = max(errc, np.abs(np.fft.fft(k) - closed_form).max())
    chk("G-e FFT == direct DFT sum", errf < 1e-12, f"max err {errf:.2e}")
    chk("G-e DFT of kappa^{d_N} == 1 + 2 Re[z(1-z^m)/(1-z)], z = kappa e^{i theta}, N odd", errc < 1e-12,
        f"max err {errc:.2e}")

    # G-f two independent solvers agree (full frequency set)
    n_cmp, n_dis = 0, 0
    for N in range(9, gf_n + 1):
        for emb in EMBS:
            profs = {tuple(sorted(profile(emb, N, im).items())) for im in images(emb, N)}
            for pt in profs:
                prof = dict(pt)
                for par in PARS:
                    B, cls = basis(N, range(N), par)
                    for zero in ZEROS:
                        for a6 in A6S:
                            for ds in zero_range(N, zero):
                                f1, _ = fast_solve(N, prof, ds, par, zero, a6)
                                f2 = svd_solve(B, cls, N, prof, ds, par, zero, a6)["sub"]
                                n_cmp += 1
                                if f1 != f2:
                                    n_dis += 1
                                    if n_dis <= 10:
                                        print(f"     disagree N={N} {emb} {par} {zero} {a6} d*={ds}: fast {f1} svd {f2}")
    chk("G-f coordinate solver == spectral SVD solver with full support (N <= %d)" % gf_n, n_dis == 0,
        f"{n_cmp} cases compared, {n_dis} disagreements")
    return allpass


# --------------------------------------------------------------------------- main scan

def scan_N(N):
    """All readings at one N (worker). Returns (family additions, undecided, image summary, Dv decisions,
    margin logs per (emb, kind, par, A6), A2 eigenvalue margins)."""
    adds, undecided, imgs, cases = [], [], [], []
    mgs, psd_mg, borderline = {}, {}, []
    dv_cache = {}
    for emb in EMBS:
        ims = images(emb, N)
        profs = {tuple(sorted(profile(emb, N, im).items())) for im in ims}
        imgs.append((emb, len(ims), len(profs)))
        for pt in profs:
            prof = dict(pt)
            for par in PARS:
                for zero in ZEROS:
                    for a6 in A6S:
                        for ds in zero_range(N, zero):
                            feas, supp = fast_solve(N, prof, ds, par, zero, a6)
                            for div in DIVS_FAST:
                                if feas:
                                    if closed(supp, N, div):
                                        adds.append(((emb, par, zero, a6, div), ds))
                                    else:
                                        undecided.append((emb, par, zero, a6, div, N, ds))
                # Dv (mp): one decision per (kind, d*, A6) serves both zero ranges; shared by equal profiles
                pimgs = [im for im in ims if tuple(sorted(profile(emb, N, im).items())) == pt]
                for kind in DV_KINDS:
                    bkey = (kind, par, pt)
                    if bkey not in dv_cache:
                        base = dv_base(kind, N, par, prof)
                        dec = {}
                        for ds in range(1, N):
                            for a6 in A6S:
                                r = dv_decide(base, ds, a6)
                                merge_mg(r["mg"], base.mg)
                                dec[(ds, a6)] = r
                                cases.append((N, kind, par, pt, ds, a6, {"Zf": r["Zf"], "Zh": r["Zh"]}))
                        dv_cache[bkey] = dec
                    for (ds, a6), r in dv_cache[bkey].items():
                        merge_mg(mgs.setdefault((emb, kind, par, a6), {}), r["mg"])
                        for zero in ZEROS:
                            if zero == "Zh" and ds > N // 2:
                                continue
                            for which, lab in ((0, "sub"), (1, "eq")):
                                ks = r["kf"][zero][which]
                                if not ks:
                                    continue
                                adds.append(((emb, par, zero, a6, f"{kind}_{lab}"), ds))
                                eigs = [psd_min_eig(N, im, prof, ds, a6, k if k == "all" else float(k))
                                        for k in ks for im in pimgs]
                                best = max(eigs)
                                pm = psd_mg.setdefault((emb, kind, par, a6), {})
                                if abs(best) < 1e-8:
                                    # double cannot sign this eigenvalue (kappa near 1 makes K nearly all-ones).
                                    # Lead's condition: evaluate in mp at TWO precisions (root rounded to 80 digits
                                    # at 80 digits; root at 120 digits at 120 digits). A true zero shrinks with
                                    # precision, a genuine small value converges; otherwise the entry is undecided.
                                    cls_, e80, e120 = a2_two_precision(N, pimgs, prof, ds, a6, ks)
                                    borderline.append(((emb, kind, lab, par, zero, a6), N, ds, e80, e120, cls_))
                                    if cls_ == "undecided":
                                        adds.append(((emb, par, zero, a6, f"{kind}_{lab}_A2undecided"), ds))
                                        continue
                                    psd_ok = cls_ == "zero" or e120 >= 0
                                    note(pm, "A2_best_min_eig_mp_" + cls_, abs(e120), not psd_ok)
                                else:
                                    psd_ok = best >= 0
                                    note(pm, "A2_best_min_eig_double", abs(best), not psd_ok)
                                if psd_ok:
                                    adds.append(((emb, par, zero, a6, f"{kind}_{lab}_A2"), ds))
    return adds, undecided, imgs, cases, mgs, psd_mg, borderline


def a2_two_precision(N, pimgs, prof, ds, a6, ks):
    """Best (largest over kappa roots and images) smallest eigenvalue of K at 120 digits and at 80 digits.
    Class: 'zero' if it shrinks with precision (|e120| < 1e-90 and |e80| < 1e-60), 'converged' if the two agree
    to 1e-6 relative and exceed 1e-30, else 'undecided'."""
    hi = PREC["dps"]
    cands = []
    for k in ks:
        for im in pimgs:
            _mpinit()
            e_hi = psd_min_eig_mp(N, im, prof, ds, a6, k)
            mp.mp.dps = 80
            k80 = k if k == "all" else +k                       # unary plus rounds to the 80-digit context
            e_lo = psd_min_eig_mp(N, im, prof, ds, a6, k80)
            mp.mp.dps = hi
            cands.append((e_hi, e_lo))
    _mpinit()
    e120, e80 = max(cands, key=lambda c: c[0])
    a120, a80 = abs(e120), abs(e80)
    if a120 < mp.mpf(10) ** -90 and a80 < mp.mpf(10) ** -60:
        cls_ = "zero"
    elif a120 > mp.mpf(10) ** -30 and abs(e120 - e80) <= mp.mpf(10) ** -6 * a120:
        cls_ = "converged"
    else:
        cls_ = "undecided"
    return cls_, float(e80), float(e120)


def dv_base(kind, N, par, prof):
    """kind Dv: real kernel, support {0} U +-Div(N) (cos, + sin under O).
    kind DvC: literal complex kernel, support {0} U Div(N) with no mirror. Under O the basis is
    exp(2 pi i n d/N); under E, evenness needs n and N-n both in the support, so the basis is cos over
    S' and -S' together (complex coefficients change nothing for a real system)."""
    if kind == "Dv":
        return DvBase.real(N, div_set(N), par, prof)
    if par == "O":
        return DvBase.complex(N, prof)
    Sp = {d % N for d in range(1, N + 1) if N % d == 0}
    return DvBase.real(N, frozenset(n for n in Sp if (N - n) % N in Sp), "E", prof)


def kind_spec(kind, N, par):
    if kind == "Dv":
        spec = basis_spec(N, div_set(N), par)
        return spec, basis(N, div_set(N), par)[1]
    if par == "O":
        spec = complex_spec(N)
        return spec, complex_basis(N, spec)[1]
    Sp = {d % N for d in range(1, N + 1) if N % d == 0}
    Ssym = frozenset(n for n in Sp if (N - n) % N in Sp)
    return basis_spec(N, Ssym, "E"), basis(N, Ssym, "E")[1]


CACHE_DIR = None


def scan_N_cached(N):
    """Resumable scan: one pickle per N in CACHE_DIR (scratch, not committed)."""
    import pickle
    if CACHE_DIR:
        path = os.path.join(CACHE_DIR, f"N{N:03d}.pkl")
        if os.path.exists(path):
            with open(path, "rb") as fh:
                return pickle.load(fh)
    out = scan_N(N)
    if CACHE_DIR:
        tmp = path + ".tmp"
        with open(tmp, "wb") as fh:
            pickle.dump(out, fh)
        os.replace(tmp, path)
    return out


def ref_check(case):
    N, kind, par, pt, ds, a6, r = case
    spec, cls = kind_spec(kind, N, par)
    ref = mp_full_decide(N, dict(pt), ds, a6, spec, cls, rng=np.random.default_rng(N * 100003 + ds))
    return case, ref


def mp_pool():
    import multiprocessing as mpc
    return mpc.get_context("fork").Pool(processes=max(1, (mpc.cpu_count() or 2) - 1))


def main():
    nmax = NMAX
    out_json = None
    args = sys.argv[1:]
    if args and args[0].isdigit():
        nmax = int(args[0])
    if "--json" in args:
        out_json = args[args.index("--json") + 1]
    diff_json = args[args.index("--diff-json") + 1] if "--diff-json" in args else None
    global CACHE_DIR
    CACHE_DIR = args[args.index("--cache") + 1] if "--cache" in args else None
    if CACHE_DIR:
        os.makedirs(CACHE_DIR, exist_ok=True)
    for flag, key in (("--dps", "dps"), ("--zero-exp", "zero_exp"), ("--ref-dps", "ref_dps"),
                      ("--ref-zero-exp", "ref_zero_exp")):
        if flag in args:
            PREC[key] = int(args[args.index(flag) + 1])
    print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | NMAX = {nmax}")
    print(f"# Dv solver: {PREC['dps']} digits, zero threshold 1e-{PREC['zero_exp']}; "
          f"G-j reference: {PREC['ref_dps']} digits, threshold 1e-{PREC['ref_zero_exp']}")

    ok = gates()
    print(f"\nALL GATES: {'PASS' if ok else 'FAIL'}")
    if not ok:
        print("Gates failed: no family is quoted.")
        sys.exit(1)

    rng = np.random.default_rng(7)
    fam, undecided, img_summary, dv_cases, mgs, psd_mg, borderline = {}, [], {}, [], {}, {}, []
    with mp_pool() as pool:
        for N, (adds, und, imgs, cases, mg_n, pm_n, bl_n) in zip(range(9, nmax + 1),
                                                                  pool.imap(scan_N_cached, range(9, nmax + 1))):
            borderline += bl_n
            for key, mg in mg_n.items():
                merge_mg(mgs.setdefault(key, {}), mg)
            for key, mg in pm_n.items():
                merge_mg(psd_mg.setdefault(key, {}), mg)
            for key, ds in adds:
                fam.setdefault(key, {}).setdefault(N, set()).add(ds)
            undecided += und
            for emb, ni, npf in imgs:
                img_summary.setdefault(emb, []).append((N, ni, npf))
            dv_cases += cases
            if N % 20 == 0:
                print(f"  ... scanned N <= {N}", flush=True)

    report("EMBEDDINGS (exhaustive, N = 9..%d): N admitting an image" % nmax)
    for emb in EMBS:
        Ns = [N for N, ni, _ in img_summary[emb] if ni]
        nprof = sorted({npf for N, ni, npf in img_summary[emb] if ni})
        print(f"  {emb:6s}: N in {nset(Ns)}; distinct realized-distance profiles per N: {nprof}")

    report("Dv SOLVER CHECKS (mpmath %d digits, threshold 1e-%d)" % (PREC["dps"], PREC["zero_exp"]))
    # G-i: real Dv == run-1 double solver for N <= 40 (where run 1's own G-g/G-h passed with 0 failures)
    n_i = d_i = 0
    for (N, kind, par, pt, ds, a6, r) in dv_cases:
        if N > 40 or kind != "Dv":
            continue
        prof = dict(pt)
        B, cls = basis(N, div_set(N), par)
        for zero in ZEROS:
            if zero == "Zh" and ds > N // 2:
                continue
            sv = svd_solve(B, cls, N, prof, ds, par, zero, a6)
            n_i += 1
            if (sv["sub"], sv["eq"]) != tuple(r[zero]):
                d_i += 1
                if d_i <= 10:
                    print(f"     G-i disagree N={N} {par} d*={ds} {a6} {zero}: double {sv['sub'], sv['eq']} mp {r[zero]}")
    print(f"  [{'PASS' if d_i == 0 else 'FAIL'}] G-i real Dv == run-1 double solver, N <= 40: {n_i} decisions, {d_i} disagreements")
    # G-j: == full-mp reference at a DIFFERENT precision and threshold (+ mp witness kernels): per kind, every
    # case N <= 30 and 1000 random cases above
    d_all = wf_all = 0
    for kind in DV_KINDS:
        kc = [c for c in dv_cases if c[1] == kind]
        ref_cases = [c for c in kc if c[0] <= 30]
        big = [c for c in kc if c[0] > 30]
        pick = rng.choice(len(big), size=min(1000, len(big)), replace=False) if big else []
        ref_cases += [big[i] for i in sorted(pick)]
        n_j = d_j = wf = nfeas = 0
        with mp_pool() as pool:
            refs = pool.map(ref_check, ref_cases, chunksize=4)
        for (N, _, par, pt, ds, a6, r), ref in refs:
            wf += ref["wit_fail"]
            for zero in ZEROS:
                if zero == "Zh" and ds > N // 2:
                    continue
                n_j += 1
                nfeas += int(ref[zero][0])
                if tuple(ref[zero]) != tuple(r[zero]):
                    d_j += 1
                    if d_j <= 10:
                        print(f"     G-j disagree {kind} N={N} {par} d*={ds} {a6} {zero}: ref {ref[zero]} main {r[zero]}")
        big_n = sorted({c[0] for c in ref_cases if c[0] > 30})
        print(f"  [{'PASS' if d_j == 0 else 'FAIL'}] G-j {kind}: main ({PREC['dps']} dig, 1e-{PREC['zero_exp']}) == reference "
              f"({PREC['ref_dps']} dig, 1e-{PREC['ref_zero_exp']}): {n_j} decisions ({nfeas} feasible) over all N <= 30 + "
              f"{len(ref_cases) - sum(1 for c in ref_cases if c[0] <= 30)} random cases at N in "
              f"{big_n[0] if big_n else '-'}..{big_n[-1] if big_n else '-'}; {d_j} disagreements")
        print(f"  [{'PASS' if wf == 0 else 'FAIL'}] G-j {kind} mp witness kernels (constraints to threshold x solution scale, "
              f"required nonzeros > 1e-12): {wf} failures")
        d_all += d_j
        wf_all += wf
    # G-k: lemma L6 over the whole scan - under E with Zf, a feasible d* must equal N/2 (every reading, every Div)
    l6 = [(k, N, ds) for k, f in fam.items() if k[1] == "E" and k[2] == "Zf" for N, v in f.items() for ds in v
          if 2 * ds != N]
    print(f"  [{'PASS' if not l6 else 'FAIL'}] G-k lemma L6 (E + Zf => d* = N/2) over every family entry: "
          f"{len(l6)} violations" + (f", first {l6[:3]}" if l6 else ""))
    dv_ok = d_i == 0 and d_all == 0 and wf_all == 0 and not l6
    print(f"  Dv checks: {'PASS' if dv_ok else 'FAIL - Dv families below are NOT validated'}")

    report("MARGINS per reading (Dv kinds): smallest |value| called nonzero / largest |value| called zero, "
           "threshold 1e-%d; relative units as compared" % PREC["zero_exp"])
    glob = {}
    for key in sorted(mgs):
        merge_mg(glob, mgs[key])
    for key in sorted(mgs):
        emb, kind, par, a6 = key
        mg = mgs[key]
        nz = min(v[0] for v in mg.values())
        z = max(v[1] for v in mg.values())
        print(f"  {emb:6s} {kind:3s} {par} {a6:3s}: min nonzero {nz:.3e} | max zero {z:.3e}")
    print("  GLOBAL by category:")
    for cat, (nz, z) in sorted(glob.items()):
        print(f"    {cat:34s} min nonzero {nz:.3e} | max zero {z:.3e}")
    gnz = min(v[0] for c, v in glob.items() if "prefilter" not in c)
    gz = max(v[1] for c, v in glob.items() if "prefilter" not in c)
    print(f"  GLOBAL (mp decisions): smallest value called nonzero {gnz:.3e}; largest value called zero {gz:.3e}; "
          f"threshold 1e-{PREC['zero_exp']}")

    report("A2 (K positive semidefinite at a feasible kappa, any image) post-filter on the Dv families")
    removed = []
    for kind in DV_KINDS:
        for emb in EMBS:
            for par in PARS:
                for zero in ZEROS:
                    for a6 in A6S:
                        for lab in ("sub", "eq"):
                            f = fam.get((emb, par, zero, a6, f"{kind}_{lab}"), {})
                            g = fam.get((emb, par, zero, a6, f"{kind}_{lab}_A2"), {})
                            for N, v in f.items():
                                for ds in sorted(v - g.get(N, set())):
                                    removed.append((emb, kind, lab, par, zero, a6, N, ds))
    print(f"  entries removed by A2: {len(removed)}")
    for x in removed[:60]:
        print("    ", x)
    print(f"  A2 eigenvalues re-decided in mp (double |eig| < 1e-8): {len(borderline)}")
    for c in ("zero", "converged", "undecided"):
        print(f"    class {c}: {sum(1 for b in borderline if b[5] == c)}")
    win = [b for b in borderline if 1e-30 < abs(b[4]) < 1e-8]
    print(f"    deciding eigenvalues with 1e-30 < |eig(120 digits)| < 1e-8: {len(win)}")
    for b in win[:40]:
        print(f"      {b[0]} N={b[1]} d*={b[2]}: eig80 {b[3]:.6e} eig120 {b[4]:.6e} -> {b[5]}")
    zs = [b for b in borderline if b[5] == "zero"]
    if zs:
        print(f"    'zero' class: max |eig80| {max(abs(b[3]) for b in zs):.3e}, max |eig120| {max(abs(b[4]) for b in zs):.3e}")
    und = [b for b in borderline if b[5] == "undecided"]
    print(f"  UNDECIDED A2 entries (listed, not forced into or out of the A2 family): {len(und)}")
    for b in und[:40]:
        print(f"      {b[0]} N={b[1]} d*={b[2]}: eig80 {b[3]:.6e} eig120 {b[4]:.6e}")
    print("  per reading: |best smallest eigenvalue| - passing entries (smallest) / failing entries (largest);")
    print("  double decisions only when |eig| >= 1e-8; below that, two-precision mp classes as listed above")
    for key in sorted(psd_mg):
        for cat, (nz, z) in sorted(psd_mg[key].items()):
            print(f"  {key} {cat}: passing >= {nz:.3e} | failing <= {z:.3e}")

    if diff_json:
        report("DIFF against %s" % os.path.basename(diff_json))
        old = json.load(open(diff_json))
        nd = 0
        for kstr, f in sorted(old.items()):
            key = tuple(kstr.split("|"))
            new = {str(N): ranges(v) for N, v in sorted(fam.get(key, {}).items())}
            if new != f:
                diffN = sorted(int(N) for N in set(new) | set(f) if new.get(N) != f.get(N))
                nd += len(diffN)
                print(f"  DIFFERS {kstr}: N {ranges(diffN)}")
        print(f"  (reading, N) entries that differ from the old run, over the old run's {len(old)} reading keys: {nd}")

    report("UNDECIDED (generic support not divisor-closed; smaller supports not searched)")
    print(f"  count = {len(undecided)}")
    for u in undecided[:20]:
        print("   ", u)

    report("DIVISOR-CLOSURE TEST: are the D0 / D+ / DZN families identical to the no-rule family?")
    nd = 0
    for emb in EMBS:
        for par in PARS:
            for zero in ZEROS:
                for a6 in A6S:
                    base = fam.get((emb, par, zero, a6, "none"), {})
                    for div in ("D0", "Dp", "DZN"):
                        f = fam.get((emb, par, zero, a6, div), {})
                        if f != base:
                            nd += 1
                            diffN = sorted(set(base) ^ set(f) | {N for N in base if N in f and base[N] != f[N]})
                            print(f"  DIFFERS {emb} {par} {zero} {a6} {div}: N {ranges(diffN)}")
    print(f"  readings where a divisor-closure rule changes the family: {nd} (of {len(EMBS)*2*2*2*3})")

    report("FAMILIES vs R3-derivation.md sec 3.2/3.4 predictions (Div = none; D0/D+/DZN shown above)")
    summary = {}
    for emb in EMBS:
        for par in PARS:
            for zero in ZEROS:
                for a6 in A6S:
                    for div in ["none"] + DIVS_DV:
                        f = fam.get((emb, par, zero, a6, div), {})
                        Ns = sorted(f)
                        line = f"{emb:6s} {par} {zero} {a6:3s} {div:6s}| "
                        if not Ns:
                            line += "no model for any N <= %d" % nmax
                        else:
                            mn = Ns[0]
                            uniq = [N for N in Ns if len(f[N]) == 1]
                            half = all(f[N] == {N // 2} and N % 2 == 0 for N in uniq)
                            line += (f"min N = {mn}, d* at min = {ranges(f[mn])}; feasible N: {nset(Ns)}; "
                                     f"d* unique at {len(uniq)} N" + (f" (always N/2)" if uniq and half else ("" if not uniq else " (NOT always N/2)")))
                            line += f"; N=360: " + (ranges(f[360]) if 360 in f else "not in family")
                        if div == "none":
                            mism = []
                            has_pred = False
                            for N in range(9, nmax + 1):
                                p = pred(emb, par, zero, a6, N)
                                if p is None:
                                    continue
                                has_pred = True
                                if p != f.get(N, set()):
                                    mism.append(N)
                            line += ("  || pred: none given" if not has_pred else
                                     f"  || pred MATCH all N" if not mism else f"  || pred MISMATCH at N {ranges(mism)}")
                        print(line)
                        summary["|".join((emb, par, zero, a6, div))] = {str(N): ranges(v) for N, v in sorted(f.items())}
                        if div in DIVS_DV and Ns and len(Ns) <= 40:
                            for N in Ns:
                                print(f"        N={N}: d* in {ranges(f[N])}")

    report("DivGap reading (R3-derivation.md sec 3.3; distance domain, not A4's Fourier text): "
           "N <= %d whose divisors include all of 1..M but exactly one" % nmax)
    for M in range(7, 13):
        hits = []
        for N in range(1, nmax + 1):
            miss = [d for d in range(1, M + 1) if N % d]
            if len(miss) == 1:
                hits.append((N, miss[0]))
        print(f"  M={M:2d}: {len(hits)} N; " + (", ".join(f"({N}, {e})" for N, e in hits) if hits else "none"))

    if out_json:
        with open(out_json, "w") as fh:
            json.dump(summary, fh, sort_keys=True)
        print(f"\nfull families written to {out_json}")


if __name__ == "__main__":
    main()

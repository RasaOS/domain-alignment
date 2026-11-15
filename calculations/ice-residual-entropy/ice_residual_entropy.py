#!/usr/bin/env python3
"""ice-residual-entropy -- how much disorder does the ice rule leave at T = 0?

Context: a 4-coordinated hydrogen-bond network (ice). Each bond carries one
proton, near one end or the other (an arrow). The ICE RULE: every oxygen has
exactly two protons near it (2-in / 2-out). No selection projector is used
anywhere in this script; the only constraint is the ice rule itself.

W = number of ice-rule configurations per molecule, S = R ln W.

  1. Pauling (1935): 2N bonds -> 2^(2N) arrow choices; a vertex satisfies the
     ice rule in 6 of its 16 arrow states -> W ~ 4 * 6/16 = 3/2.
  2. Square ice (2D six-vertex model at the ice point): row transfer matrix on
     periodic strips of width L, W_L = Lambda_max^(1/L); extrapolated in 1/L^2
     and checked against Lieb's exact W = (4/3)^(3/2) (Phys. Rev. 1967).
  3. Cubic ice Ic (3D diamond lattice): layer transfer matrix along z on
     periodic cross-sections of N_c molecules per layer,
     W = Lambda_max^(1/(4 N_c)) (4 layers per z-period).
Every transfer matrix is first checked against brute-force enumeration on
small periodic lattices (exact integer counts), and the diamond bond graph is
checked against a coordinate-based neighbour search.

Run:  python3 calculations/ice-residual-entropy/ice_residual_entropy.py
"""
import itertools
import math
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigs

R_GAS = 8.314462618  # J/(mol K), CODATA 2018 (exact in SI 2019)
CAL = 4.184  # J per thermochemical calorie

# ----------------------------------------------------------------------------
# Brute-force counter (any multigraph): arrow bit 1 on edge (u, v) means u -> v
# (proton near v). need[v] = required in-count = deg(v)/2 + charge[v].
# ----------------------------------------------------------------------------


def count_configs(n_vert, edges, charge=None):
    deg = [0] * n_vert
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    need = [deg[v] // 2 + (0 if charge is None else charge[v]) for v in range(n_vert)]
    remaining = deg[:]
    incount = [0] * n_vert
    E = len(edges)

    def rec(k):
        if k == E:
            return 1
        u, v = edges[k]
        remaining[u] -= 1
        remaining[v] -= 1
        total = 0
        for tgt in (u, v):
            incount[tgt] += 1
            if (incount[u] <= need[u] and incount[u] + remaining[u] >= need[u]
                    and incount[v] <= need[v] and incount[v] + remaining[v] >= need[v]):
                total += rec(k + 1)
            incount[tgt] -= 1
        remaining[u] += 1
        remaining[v] += 1
        return total

    sys.setrecursionlimit(10000)
    return rec(0)


# ----------------------------------------------------------------------------
# 2D square ice
# ----------------------------------------------------------------------------


def square_torus_edges(L, M):
    """L columns (periodic) x M rows (periodic). Vertex (r, c) -> r*L + c."""
    edges = []
    for r in range(M):
        for c in range(L):
            edges.append((r * L + c, r * L + (c + 1) % L))  # horizontal
            edges.append((r * L + c, ((r + 1) % M) * L + c))  # vertical
    return edges


def sq_row_apply(v, L):
    """One row of square ice. v is indexed by the L vertical arrows below the row
    (bit 1 = up); returns w(b) = sum_a T[a, b] v(a) over the arrows above.
    At each vertex the ice rule forces h_out = h_in + a - b (h bit 1 = right),
    so a row is a product of local six-vertex maps with a carried horizontal
    arrow; the periodic seam is closed by carrying h_0 and projecting h_L = h_0.
    """
    aug = np.zeros((2, 2, 2 ** L))
    aug[0, 0] = v
    aug[1, 1] = v
    for i in range(L):
        A = aug.reshape(2, 2, 2 ** i, 2, 2 ** (L - i - 1))
        new = np.empty_like(A)
        mix = A[:, 0, :, 1, :] + A[:, 1, :, 0, :]
        new[:, 0, :, 0, :] = A[:, 0, :, 0, :]  # (h=0,a=0) -> (h'=0,b=0)
        new[:, 1, :, 0, :] = mix  # (0,1),(1,0) -> (1,0)
        new[:, 0, :, 1, :] = mix  # (0,1),(1,0) -> (0,1)
        new[:, 1, :, 1, :] = A[:, 1, :, 1, :]  # (1,1) -> (1,1)
        aug = new.reshape(2, 2, 2 ** L)
    return aug[0, 0] + aug[1, 1]


def dense_from_apply(apply, dim):
    T = np.zeros((dim, dim))
    for a in range(dim):
        e = np.zeros(dim)
        e[a] = 1.0
        T[a] = apply(e)
    return T


def perron(apply, dim, seed=0):
    op = LinearOperator((dim, dim), matvec=apply, dtype=float)
    v0 = np.random.default_rng(seed).random(dim) + 0.5
    vals = eigs(op, k=1, which="LM", v0=v0, tol=1e-13, return_eigenvectors=False)
    return float(vals[0].real)


# ----------------------------------------------------------------------------
# 3D cubic ice Ic (diamond lattice), layered along z (001)
# ----------------------------------------------------------------------------
# Units of the cubic lattice constant a. Each (001) layer of the diamond lattice
# is a square lattice spanned by u=(1/2,1/2), v=(1/2,-1/2) (one molecule per
# primitive cell). Layer k sits at z=k/4 with origin r_k:
R_LAYER = [(0.0, 0.0), (0.25, 0.25), (0.5, 0.0), (0.75, 0.25)]
U_VEC = np.array([0.5, 0.5])
V_VEC = np.array([0.5, -0.5])
# Up-bonds from layer k molecule (m, n) to layer k+1 molecules (index shifts);
# derived from the diamond bond vectors (+-1,+-1,+-1)/4, re-checked below by
# an independent coordinate neighbour search.
GAP_RULE = [
    [(0, 0), (-1, 0)],  # layer 0 (A sites) -> layer 1
    [(0, 0), (0, -1)],  # layer 1 (B sites) -> layer 2
    [(0, 0), (-1, 0)],  # layer 2 (A sites) -> layer 3
    [(1, 0), (1, 1)],  # layer 3 (B sites) -> layer 0 of the next cell
]


class Cross:
    """Periodic in-plane supercell: (m, n) ~ (m, n) + (p, 0) ~ (m, n) + (s, q)."""

    def __init__(self, p, q, s):
        self.p, self.q, self.s = p, q, s
        self.N = p * q

    def idx(self, m, n):
        k = n // self.q
        n2 = n - k * self.q
        m2 = (m - k * self.s) % self.p
        return m2 * self.q + n2

    def mn(self, i):
        return divmod(i, self.q)

    def targets(self, gap, j):
        m, n = self.mn(j)
        return [self.idx(m + dm, n + dn) for dm, dn in GAP_RULE[gap]]

    def valid(self):
        # no double bonds (the two up-bonds of a molecule hit distinct molecules)
        return all(len(set(self.targets(g, j))) == 2 for g in range(4) for j in range(self.N))


def diamond_edges_rule(cs, nz):
    """Bond list of the periodic box (cross-section cs, nz z-periods) from GAP_RULE.
    Molecule (cell c, layer k, j) -> index (c*4 + k)*N + j."""
    N = cs.N
    edges = []
    for c in range(nz):
        for k in range(4):
            for j in range(N):
                lo = (c * 4 + k) * N + j
                c_up, k_up = (c, k + 1) if k < 3 else ((c + 1) % nz, 0)
                for t in cs.targets(k, j):
                    edges.append((lo, (c_up * 4 + k_up) * N + t))
    return edges


def diamond_edges_geometry(cs, nz):
    """Independent check: bonds = pairs at distance sqrt(3)/4 under periodic images."""
    N = cs.N
    pos = []
    for c in range(nz):
        for k in range(4):
            for j in range(N):
                m, n = cs.mn(j)
                xy = np.array(R_LAYER[k]) + m * U_VEC + n * V_VEC
                pos.append([xy[0], xy[1], c + k / 4.0])
    pos = np.array(pos)
    P1 = np.array([*(cs.p * U_VEC), 0.0])
    P2 = np.array([*(cs.s * U_VEC + cs.q * V_VEC), 0.0])
    P3 = np.array([0.0, 0.0, float(nz)])
    d_nn = math.sqrt(3) / 4
    found = {}
    n_at = len(pos)
    for i in range(n_at):
        for j in range(n_at):
            for a, b, c in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                d = pos[j] + a * P1 + b * P2 + c * P3 - pos[i]
                if abs(np.linalg.norm(d) - d_nn) < 1e-9 and d[2] > 0:
                    found[(i, j)] = found.get((i, j), 0) + 1
    return found


def make_layer_apply(cs):
    """Transfer over one z-period, acting on the 2N up-bond arrows of layer 3.
    Bit 1 = arrow points up (proton near the upper molecule). A molecule obeys
    the ice rule iff (#up-arrows below it) == (#up-arrows above it)."""
    N = cs.N
    M = np.zeros((2, 2, 2, 2))
    for d1, d2, u1, u2 in itertools.product((0, 1), repeat=4):
        if d1 + d2 == u1 + u2:
            M[d1, d2, u1, u2] = 1.0
    # down[k][i] = the two bond indices (2*j + t) of gap (k-1 mod 4) ending on
    # molecule i of layer k
    down = []
    for k in range(4):
        g = (k - 1) % 4
        lst = [[] for _ in range(N)]
        for j in range(N):
            for t, tgt in enumerate(cs.targets(g, j)):
                lst[tgt].append(2 * j + t)
        assert all(len(x) == 2 for x in lst)
        down.append(lst)
    nb = 2 * N

    def apply(vec):
        X = vec.reshape((2,) * nb)
        for k in range(4):
            labels = [("d", b) for b in range(nb)]
            for i in range(N):
                p1 = labels.index(("d", down[k][i][0]))
                p2 = labels.index(("d", down[k][i][1]))
                X = np.tensordot(X, M, axes=([p1, p2], [0, 1]))
                for p in sorted((p1, p2), reverse=True):
                    labels.pop(p)
                labels += [("u", 2 * i), ("u", 2 * i + 1)]
            order = [labels.index(("u", b)) for b in range(nb)]
            X = np.transpose(X, order)
        return np.ascontiguousarray(X).reshape(-1)

    return apply, 2 ** nb


def section(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def main():
    t0 = time.time()
    np.set_printoptions(linewidth=120)

    section("0. Pauling's estimate and the literature anchors (inputs, not outputs)")
    W_pauling = 4 * 6 / 16
    lieb = (4.0 / 3.0) ** 1.5
    nagle = 1.50685  # Nagle 1966 series, ice I, +-0.00015
    gs_cal, gs_err_cal = 0.82, 0.05  # Giauque & Stout 1936, cal/(mol K)
    print(f"Pauling W = 4 * 6/16                  = {W_pauling:.6f}")
    print(f"Lieb exact square ice (4/3)^(3/2)     = {lieb:.15f}")
    print(f"Nagle 1966 series, ice I (+-0.00015)  = {nagle:.5f}")
    print(f"R = {R_GAS} J/(mol K);  1 cal = {CAL} J")
    print(f"S_Pauling = R ln(3/2)                 = {R_GAS*math.log(W_pauling):.4f} J/(mol K)"
          f" = {R_GAS*math.log(W_pauling)/CAL:.4f} cal/(mol K)")
    print(f"S_Nagle   = R ln {nagle}             = {R_GAS*math.log(nagle):.4f} J/(mol K)"
          f" = {R_GAS*math.log(nagle)/CAL:.4f} cal/(mol K)")
    print(f"Giauque & Stout 1936 calorimetry      = {gs_cal} +- {gs_err_cal} cal/(mol K)"
          f" = {gs_cal*CAL:.3f} +- {gs_err_cal*CAL:.3f} J/(mol K)")

    section("1. Square ice: transfer matrix vs brute force on L x L tori (exact integers)")
    print(f"{'L':>3} {'brute force':>14} {'Tr(T^L)':>18} {'match':>6} {'W per vertex':>14}")
    for L in range(2, 6):
        brute = count_configs(L * L, square_torus_edges(L, L))
        T = dense_from_apply(lambda x: sq_row_apply(x, L), 2 ** L)
        tr = int(round(np.trace(np.linalg.matrix_power(T, L))))
        print(f"{L:>3} {brute:>14d} {tr:>18d} {str(brute == tr):>6} {brute**(1/(L*L)):>14.6f}")
        assert brute == tr

    section("2. Square ice: infinite strips of width L, W_L = Lambda_max^(1/L)")
    Ls = list(range(4, 19, 2))
    lnW = []
    print(f"{'L':>3} {'Lambda_max':>22} {'W_L':>18} {'W_L - Lieb':>14}")
    for L in Ls:
        lam = perron(lambda x, L=L: sq_row_apply(x, L), 2 ** L)
        WL = lam ** (1.0 / L)
        lnW.append(math.log(WL))
        print(f"{L:>3} {lam:>22.10f} {WL:>18.12f} {WL - lieb:>14.3e}")
    Ls_a = np.array(Ls, float)
    lnW = np.array(lnW)
    fits = {}
    for name, sel in (("L=8..18", Ls_a >= 8), ("L=10..18", Ls_a >= 10), ("L=12..18", Ls_a >= 12)):
        A = np.vstack([np.ones(sel.sum()), Ls_a[sel] ** -2, Ls_a[sel] ** -4]).T
        coef, *_ = np.linalg.lstsq(A, lnW[sel], rcond=None)
        fits[name] = coef
        W_inf = math.exp(coef[0])
        print(f"fit ln W_L = ln W + a/L^2 + b/L^4 over {name:>9}: W = {W_inf:.10f}"
              f"  (Lieb {lieb:.10f}, rel err {abs(W_inf-lieb)/lieb:.2e});"
              f"  a = {coef[1]:.5f}, b = {coef[2]:.4f}")
    W_sq = math.exp(fits["L=10..18"][0])
    print(f"a/(pi/6) = {fits['L=10..18'][1]/(math.pi/6):.4f}"
          "  (central charge c times sound velocity, expected O(1) for a c=1 critical model)")

    section("3. Cubic ice Ic (diamond): geometry check of the bond graph")
    for p, q, s in [(2, 2, 0), (3, 2, 1), (3, 3, 1)]:
        cs = Cross(p, q, s)
        for nz in (1, 2):
            rule = {}
            for e in diamond_edges_rule(cs, nz):
                rule[e] = rule.get(e, 0) + 1
            geo = diamond_edges_geometry(cs, nz)
            deg = np.zeros(4 * nz * cs.N, int)
            for (i, j), mult in rule.items():
                deg[i] += mult
                deg[j] += mult
            print(f"cross-section (p,q,s)=({p},{q},{s}) N_c={cs.N}, nz={nz}: "
                  f"{sum(rule.values())} bonds, all degree 4: {bool((deg == 4).all())}, "
                  f"rule == geometry: {rule == geo}")
            assert rule == geo and (deg == 4).all()

    section("4. Cubic ice Ic: transfer matrix vs brute force on periodic boxes (exact integers)")
    print(f"{'(p,q,s)':>9} {'N_c':>4} {'nz':>3} {'molecules':>9} {'brute force':>14} {'Tr(T^nz)':>14} {'match':>6}")
    for (p, q, s), nz in [((2, 2, 0), 1), ((2, 2, 1), 1), ((3, 2, 1), 1), ((2, 2, 0), 2), ((2, 2, 1), 2)]:
        cs = Cross(p, q, s)
        assert cs.valid()
        brute = count_configs(4 * nz * cs.N, diamond_edges_rule(cs, nz))
        apply, dim = make_layer_apply(cs)
        T = dense_from_apply(apply, dim)
        tr = int(round(np.trace(np.linalg.matrix_power(T, nz))))
        print(f"{str((p,q,s)):>9} {cs.N:>4} {nz:>3} {4*nz*cs.N:>9} {brute:>14d} {tr:>14d} {str(brute == tr):>6}")
        assert brute == tr

    section("5. Cubic ice Ic: infinite columns, W = Lambda_max^(1/(4 N_c))")
    print("For each N_c the valid cross-section with the longest in-plane wrap vector is used")
    print("(short wraps create artificial short loops; equal-wrap cells gave equal W in a survey).")
    print(f"{'N_c':>4} {'(p,q,s)':>11} {'wrap/a':>7} {'W':>12} {'W - 3/2':>10} {'W - Nagle':>11}"
          f" {'S J/(mol K)':>12} {'sec':>6}")
    rows3d = []
    for N in range(4, 13):
        best = None
        for p in range(1, N + 1):
            if N % p:
                continue
            q = N // p
            for s in range(p):
                cs = Cross(p, q, s)
                if not cs.valid():
                    continue
                wrap = min(math.hypot(a * p + b * s, b * q) / math.sqrt(2)
                           for a in range(-3, 4) for b in range(-3, 4) if (a, b) != (0, 0))
                if best is None or wrap > best[0] + 1e-12:
                    best = (wrap, (p, q, s))
        wrap, (p, q, s) = best
        cs = Cross(p, q, s)
        t1 = time.time()
        apply, dim = make_layer_apply(cs)
        W = perron(apply, dim) ** (1.0 / (4 * N))
        rows3d.append((N, W))
        print(f"{N:>4} {str((p,q,s)):>11} {wrap:>7.3f} {W:>12.6f} {W-1.5:>10.5f} {W-nagle:>11.5f}"
              f" {R_GAS*math.log(W):>12.4f} {time.time()-t1:>6.1f}")
    Nn = np.array([r[0] for r in rows3d], float)
    Wn = np.array([r[1] for r in rows3d])
    ext = {}
    for name, cols in (("W_inf + c/N", lambda x: [np.ones_like(x), 1 / x]),
                       ("W_inf + c/N + d/N^2", lambda x: [np.ones_like(x), 1 / x, x ** -2])):
        sel = Nn >= 8
        A = np.vstack(cols(Nn[sel])).T
        coef, *_ = np.linalg.lstsq(A, Wn[sel], rcond=None)
        resid = Wn[sel] - A @ coef
        ext[name] = coef[0]
        print(f"extrapolation {name:<22} over N_c=8..12: W_inf = {coef[0]:.5f}"
              f"  (max resid {np.abs(resid).max():.1e})")
    W12 = Wn[-1]

    section("6. Summary")
    print(f"Square ice: W = {W_sq:.10f} vs Lieb {lieb:.10f}; Pauling 1.5 is "
          f"{100*(lieb-1.5)/lieb:.2f}% low in 2D")
    monotone = bool(np.all(np.diff(Wn) < 0))
    print(f"Ice Ic: column W falls monotonically with N_c: {monotone}; largest (N_c=12) W = {W12:.5f},"
          f" {100*(W12-nagle)/nagle:.2f}% above Nagle {nagle}")
    print(f"   naive extrapolations give {min(ext.values()):.5f}..{max(ext.values()):.5f}, near or below"
          f" Pauling's 1.5 and below Nagle -- the finite-size form of these columns is not established, so the")
    print("   3D numbers are an approach from above (consistency), not a determination of W")
    print(f"Pauling 1.5 is {100*(nagle-1.5)/nagle:.2f}% below Nagle in 3D")
    print(f"Residual entropy J/(mol K): Pauling {R_GAS*math.log(1.5):.3f}, Nagle {R_GAS*math.log(nagle):.3f},"
          f" largest column {R_GAS*math.log(W12):.3f}, measured {gs_cal*CAL:.2f} +- {gs_err_cal*CAL:.2f}")
    print(f"total runtime {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()

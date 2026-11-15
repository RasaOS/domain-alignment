#!/usr/bin/env python3
"""ice-rule-defects -- are ice-rule violations conserved, mobile point charges?

Context: the same 4-coordinated proton-arrow network as ice-residual-entropy
(each bond carries one proton near one end; ice rule = 2-in / 2-out). No
selection projector is used anywhere. A vertex's CHARGE is
    Q_v = n_in(v) - 2     (Q = +1: H3O+-like ionic defect; Q = -1: OH- -like),
so the ice rule is Q_v = 0 everywhere.

  1. Total charge: sum_v Q_v = 0 for EVERY arrow configuration (identity).
  2. Gauss law: for any vertex region R, sum_{v in R} Q_v = (in - out)/2 counted
     over the bonds crossing R's boundary -- charge is readable from the
     boundary alone.
  3. Pair creation: one bond flip in an ice state makes exactly a +1/-1 pair.
  4. Worm sampler (the +1 "head" hops by flipping one of its 3 incoming bonds,
     until it meets the -1 "tail"): validated against exact enumeration of the
     pair weights W(t, h) and of the ice-state ensemble on small lattices.
  5. Charge measured on spheres around the head (Gauss surfaces): +1 while the
     sphere excludes the tail, 0 once it encloses both.
  6. Deconfinement: G(r) = mean number of configurations with the pair at
     separation r, on square ice (2D) and cubic ice Ic (3D, diamond lattice).
     Coulomb-phase expectation: 3D -> entropic 1/r attraction, G -> constant
     (free charges); 2D -> logarithmic, G keeps falling as a power law.

Run:  python3 calculations/ice-rule-defects/ice_rule_defects.py
"""
import math
import os
import random
import sys
import time

import numpy as np

SEED = 20261115
# Step-count multiplier for quick smoke tests only; the logged run uses the default 1.
SCALE = float(os.environ.get("ICE_SCALE", "1"))

# ----------------------------------------------------------------------------
# Lattices: vertices, edges (u, v), integer coordinates, periodic box lengths
# ----------------------------------------------------------------------------


def square_torus(L):
    coords = [(x, y) for y in range(L) for x in range(L)]
    idx = {c: i for i, c in enumerate(coords)}
    edges = []
    for (x, y) in coords:
        edges.append((idx[(x, y)], idx[((x + 1) % L, y)]))
        edges.append((idx[(x, y)], idx[(x, (y + 1) % L)]))
    return np.array(coords), edges, (L, L), 1.0  # nearest-neighbour distance 1


def diamond_box(L1, L2, L3):
    """Conventional cubic diamond cells L1 x L2 x L3, coordinates in units of a/4.
    A sites: FCC points; B = A + (1,1,1). A bonds to A + (1,1,1), (1,-1,-1),
    (-1,1,-1), (-1,-1,1)."""
    box = (4 * L1, 4 * L2, 4 * L3)
    fcc = [(0, 0, 0), (2, 2, 0), (2, 0, 2), (0, 2, 2)]
    coords = []
    for i in range(L1):
        for j in range(L2):
            for k in range(L3):
                for f in fcc:
                    a = (f[0] + 4 * i, f[1] + 4 * j, f[2] + 4 * k)
                    coords.append(a)
                    coords.append((a[0] + 1, a[1] + 1, a[2] + 1))
    idx = {c: n for n, c in enumerate(coords)}
    edges = []
    for c in coords:
        if (c[0] + c[1] + c[2]) % 4 == 0 and c[0] % 2 == 0:  # A site
            for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
                nb = tuple((c[m] + d[m]) % box[m] for m in range(3))
                edges.append((idx[c], idx[nb]))
    return np.array(coords), edges, box, math.sqrt(3)  # nn distance sqrt(3) a/4


def ordered_ice(coords, edges, kind):
    """A proton-ordered ice state (o[e] = 1 means the arrow points u -> v)."""
    o = []
    for (u, v) in edges:
        if kind == "square":
            o.append(1)  # all horizontal right, all vertical up: 2 in, 2 out
        else:
            d = (coords[v] - coords[u])  # A -> B bond vector, mod box
            d = tuple(int(x) if abs(x) == 1 else -int(np.sign(x)) for x in d)
            o.append(1 if d in ((1, 1, 1), (1, -1, -1)) else 0)  # 2 A->B, 2 B->A
    return o


def charges(n, edges, o):
    q = np.full(n, -2)
    e = np.array(edges)
    tgt = np.where(np.array(o) == 1, e[:, 1], e[:, 0])
    np.add.at(q, tgt, 1)
    return q


def min_image_d2(coords, box):
    c = coords.astype(np.int64)
    d2 = np.zeros((len(c), len(c)), np.int64)
    for m, Lm in enumerate(box):
        diff = (c[None, :, m] - c[:, None, m] + Lm // 2) % Lm - Lm // 2
        d2 += diff * diff
    return d2


# ----------------------------------------------------------------------------
# Exact enumeration (small graphs)
# ----------------------------------------------------------------------------


def enumerate_configs(n, edges, charge=None, visit=None):
    """Count (and optionally visit) arrow configurations with Q_v = charge[v]."""
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    need = [deg[v] // 2 + (0 if charge is None else charge[v]) for v in range(n)]
    remaining = deg[:]
    incount = [0] * n
    E = len(edges)
    bits = [0] * E

    def rec(k):
        if k == E:
            if visit is not None:
                visit(bits)
            return 1
        u, v = edges[k]
        remaining[u] -= 1
        remaining[v] -= 1
        total = 0
        for b, tgt in ((0, u), (1, v)):
            incount[tgt] += 1
            if (incount[u] <= need[u] and incount[u] + remaining[u] >= need[u]
                    and incount[v] <= need[v] and incount[v] + remaining[v] >= need[v]):
                bits[k] = b
                total += rec(k + 1)
            incount[tgt] -= 1
        remaining[u] += 1
        remaining[v] += 1
        return total

    sys.setrecursionlimit(10000)
    return rec(0)


# ----------------------------------------------------------------------------
# Worm (defect-pair) sampler
# ----------------------------------------------------------------------------


class Worm:
    def __init__(self, n, edges, o, seed):
        self.n = n
        self.eu = [u for u, _ in edges]
        self.ev = [v for _, v in edges]
        self.o = list(o)
        self.inc = [[] for _ in range(n)]
        for e, (u, v) in enumerate(edges):
            self.inc[u].append(e)
            self.inc[v].append(e)
        self.rng = random.Random(seed)

    def incoming(self, x):
        o, eu, ev = self.o, self.eu, self.ev
        return [e for e in self.inc[x] if (ev[e] == x if o[e] else eu[e] == x)]

    def run(self, record=None, check_every=0):
        """One worm from a closed (ice) state back to a closed state.
        record(t, heads) receives the tail and the list of visited head sites."""
        rnd = self.rng.random
        o, eu, ev, inc = self.o, self.eu, self.ev, self.inc
        t = int(rnd() * self.n)
        ins = self.incoming(t)
        assert len(ins) == 2
        e = ins[int(rnd() * 2)]
        o[e] ^= 1
        h = ev[e] if eu[e] == t else eu[e]
        heads = []
        steps = 0
        while True:
            heads.append(h)
            ins = [f for f in inc[h] if (ev[f] == h if o[f] else eu[f] == h)]
            e = ins[int(rnd() * 3)]
            o[e] ^= 1
            w = ev[e] if eu[e] == h else eu[e]
            steps += 1
            if check_every and steps % check_every == 0:
                q = charges(self.n, list(zip(eu, ev)), o)
                nz = {int(i): int(q[i]) for i in np.nonzero(q)[0]}
                assert nz == ({t: -1, w: 1} if w != t else {}), nz
            if w == t:
                break
            h = w
        if record is not None:
            record(t, heads)
        return len(heads)


def section(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    section("1-2. Charge identities on arbitrary (non-ice) arrow configurations")
    for name, (coords, edges, box, _) in (("square L=12", square_torus(12)),
                                          ("diamond 3x3x3", diamond_box(3, 3, 3))):
        n, E = len(coords), np.array(edges)
        worst_total, worst_gauss = 0, 0
        for trial in range(500):
            o = rng.integers(0, 2, len(edges))
            q = charges(n, edges, o)
            worst_total = max(worst_total, abs(int(q.sum())))
            region = rng.random(n) < rng.random()
            tgt = np.where(o == 1, E[:, 1], E[:, 0])
            src = np.where(o == 1, E[:, 0], E[:, 1])
            cross = region[E[:, 0]] != region[E[:, 1]]
            flux_in = int((cross & region[tgt]).sum())
            flux_out = int((cross & region[src]).sum())
            lhs = int(q[region].sum())
            worst_gauss = max(worst_gauss, abs(2 * lhs - (flux_in - flux_out)))
        print(f"{name:>14}: 500 random configs, random regions -> max |sum Q| = {worst_total},"
              f" max |2 sum_R Q - (in - out)| = {worst_gauss}")
        assert worst_total == 0 and worst_gauss == 0

    section("3. Pair creation: one bond flip in an ice state")
    for name, (coords, edges, box, _), kind in (("square L=12", square_torus(12), "square"),
                                                ("diamond 3x3x3", diamond_box(3, 3, 3), "diamond")):
        o = ordered_ice(coords, edges, kind)
        q0 = charges(len(coords), edges, o)
        assert (q0 == 0).all()
        w = Worm(len(coords), edges, o, SEED)
        for _ in range(200):
            w.run()
        ok = 0
        for _ in range(1000):
            e = int(rng.integers(len(edges)))
            w.o[e] ^= 1
            q = charges(len(coords), edges, w.o)
            u, v = edges[e]
            new_tgt = v if w.o[e] else u
            old_tgt = u if w.o[e] else v
            expect = np.zeros(len(coords), int)
            expect[new_tgt] = 1
            expect[old_tgt] = -1
            ok += int((q == expect).all())
            w.o[e] ^= 1
        print(f"{name:>14}: ordered ice state has all Q = 0: True; 1000 single flips (from"
              f" equilibrated ice) give exactly one +1 and one -1 on the bond's ends: {ok}/1000")
        assert ok == 1000

    section("4. Worm sampler vs exact enumeration (small periodic lattices)")
    tests = (("square 4x4 torus", square_torus(4), "square", 2_000_000),
             ("diamond 2x1x1 box", diamond_box(2, 1, 1), "diamond", 2_000_000))
    for name, (coords, edges, box, _), kind, n_steps in tests:
        n_steps = int(n_steps * SCALE)
        n = len(coords)
        W0 = enumerate_configs(n, edges)
        Wth = np.zeros((n, n))
        for t in range(n):
            for h in range(n):
                if h != t:
                    ch = [0] * n
                    ch[t], ch[h] = -1, 1
                    Wth[t, h] = enumerate_configs(n, edges, ch)
        P = Wth / Wth.sum()
        # exact distribution of a closed-state observable: number of arrows with o=1
        # among the even-indexed edges (a polarization; the all-edge count is
        # fixed on the diamond lattice, so it would test nothing there)
        hist_exact = {}

        def visit(bits):
            s = sum(bits[0::2])
            hist_exact[s] = hist_exact.get(s, 0) + 1
        enumerate_configs(n, edges, None, visit)
        o = ordered_ice(coords, edges, kind)
        wm = Worm(n, edges, o, SEED + 1)
        emp = np.zeros((n, n))
        closed = {}

        def rec(t, heads):
            np.add.at(emp[t], heads, 1)
        for _ in range(500):
            wm.run()
        steps = 0
        n_worms = 0
        while steps < n_steps:
            steps += wm.run(rec, check_every=97 if n_worms < 50 else 0)
            n_worms += 1
            s = sum(wm.o[0::2])
            closed[s] = closed.get(s, 0) + 1
        Pe = emp / emp.sum()
        tv = 0.5 * np.abs(Pe - P).sum()
        nwc = sum(closed.values())
        keys = sorted(set(hist_exact) | set(closed))
        tv_closed = 0.5 * sum(abs(closed.get(k, 0) / nwc - hist_exact.get(k, 0) / W0) for k in keys)
        rel = np.abs(Pe[P > 0] / P[P > 0] - 1)
        print(f"{name}: N={n}, ice states W0={W0}, pair configs sum W(t,h)={int(Wth.sum())}")
        print(f"   worm: {n_worms} worms, {steps} head visits; head-tail distribution vs exact:"
              f" total-variation {tv:.4f}, max rel dev per pair {rel.max():.3f}")
        print(f"   closed states vs exact ice ensemble (observable: # o=1 on even edges):"
              f" total-variation {tv_closed:.4f} over {len(keys)} values")
        print(f"   (two defects exactly, at head and tail, asserted every 97 steps in the first 50 worms)")
        assert tv < 0.02 and tv_closed < 0.02

    section("5. Gauss surfaces around the head of an open worm (diamond 6x6x6)")
    coords, edges, box, dnn = diamond_box(6, 6, 6)
    n = len(coords)
    o = ordered_ice(coords, edges, "diamond")
    wm = Worm(n, edges, o, SEED + 2)
    for _ in range(300):
        wm.run()
    # open a worm by hand and walk the head until it is > 4 nn away from the tail
    d2 = min_image_d2(coords, box)
    rnd = wm.rng.random
    while True:
        t = int(rnd() * n)
        ins = wm.incoming(t)
        e = ins[int(rnd() * 2)]
        wm.o[e] ^= 1
        h = wm.ev[e] if wm.eu[e] == t else wm.eu[e]
        closed_ = False
        for _ in range(400):
            ins = wm.incoming(h)
            e = ins[int(rnd() * 3)]
            wm.o[e] ^= 1
            w = wm.ev[e] if wm.eu[e] == h else wm.eu[e]
            if w == t:
                closed_ = True
                break
            h = w
            if d2[t, h] > (4 * 4) * 3:
                break
        if not closed_ and d2[t, h] > 48:
            break
        if not closed_:
            # finish this worm and retry
            while True:
                ins = wm.incoming(h)
                e = ins[int(rnd() * 3)]
                wm.o[e] ^= 1
                w = wm.ev[e] if wm.eu[e] == h else wm.eu[e]
                if w == t:
                    break
                h = w
    q = charges(n, edges, wm.o)
    E = np.array(edges)
    tgt = np.where(np.array(wm.o) == 1, E[:, 1], E[:, 0])
    src = np.where(np.array(wm.o) == 1, E[:, 0], E[:, 1])
    r_th = math.sqrt(d2[t, h]) / dnn
    print(f"open pair: tail Q={q[t]}, head Q={q[h]}, separation {r_th:.2f} nn;"
          f" other vertices with Q != 0: {int((q != 0).sum()) - 2}")
    print(f"{'sphere radius (nn)':>18} {'encloses tail':>14} {'sum Q inside':>13} {'(in-out)/2 on surface':>22}")
    for rad in (0.5, 1.5, 2.5, 3.5, r_th - 0.5, r_th + 0.5, r_th + 2.0):
        region = d2[h] <= (rad * dnn) ** 2
        cross = region[E[:, 0]] != region[E[:, 1]]
        flux = (int((cross & region[tgt]).sum()) - int((cross & region[src]).sum())) / 2
        print(f"{rad:>18.2f} {str(bool(region[t])):>14} {int(q[region].sum()):>13d} {flux:>22.1f}")
    # close it
    while True:
        ins = wm.incoming(h)
        e = ins[int(rnd() * 3)]
        wm.o[e] ^= 1
        w = wm.ev[e] if wm.eu[e] == h else wm.eu[e]
        if w == t:
            break
        h = w

    section("6. Deconfinement: defect-pair weight G(r) vs separation")
    runs = (("square ice 2D, 48x48 torus", square_torus(48), "square", 24_000_000),
            ("cubic ice Ic 3D, diamond 8x8x8 (4096 sites)", diamond_box(8, 8, 8), "diamond", 24_000_000))
    summary = {}
    for name, (coords, edges, box, dnn), kind, n_steps in runs:
        n_steps = int(n_steps * SCALE)
        t1 = time.time()
        n = len(coords)
        d2 = min_image_d2(coords, box)
        classes, cls = np.unique(d2, return_inverse=True)
        cls = cls.reshape(n, n).astype(np.int32)
        npairs = np.bincount(cls.ravel(), minlength=len(classes)).astype(float)
        H = np.zeros(len(classes))
        o = ordered_ice(coords, edges, kind)
        wm = Worm(n, edges, o, SEED + 3)
        burn = 0
        while burn < n_steps // 10:
            burn += wm.run()

        def rec(t, heads):
            H[:] += np.bincount(cls[t, np.array(heads)], minlength=len(classes))
        steps, worms = 0, 0
        while steps < n_steps:
            steps += wm.run(rec)
            worms += 1
        assert (charges(n, edges, wm.o) == 0).all()
        G = H / npairs
        r = np.sqrt(classes) / dnn
        G = G / G[1]  # normalise to nearest neighbour (classes[0] = 0 is the tail itself)
        print(f"{name}: {worms} worms, {steps} head visits, mean worm length {steps/worms:.0f},"
              f" {time.time()-t1:.0f} s; final state obeys the ice rule: True")
        half = min(box) / 2 / dnn
        print(f"   {'r (nn)':>8} {'G(r)/G(nn)':>11} {'pairs':>8}")
        shown = np.unique(np.round(np.geomspace(1, len(r) - 1, 18)).astype(int))
        for i in shown:
            if r[i] <= half * 1.01:
                print(f"   {r[i]:>8.3f} {G[i]:>11.4f} {int(npairs[i]):>8d}")
        sel = (r >= 2.0) & (r <= 0.8 * half)
        x_c = 1 / r[sel]
        A = np.vstack([np.ones(sel.sum()), x_c]).T
        w8 = np.sqrt(H[sel])  # Poisson weights on counts
        coefC, *_ = np.linalg.lstsq(A * w8[:, None], np.log(G[sel]) * w8, rcond=None)
        resC = np.log(G[sel]) - A @ coefC
        A2 = np.vstack([np.ones(sel.sum()), np.log(r[sel])]).T
        coefP, *_ = np.linalg.lstsq(A2 * w8[:, None], np.log(G[sel]) * w8, rcond=None)
        resP = np.log(G[sel]) - A2 @ coefP
        rmsC = math.sqrt(np.average(resC ** 2, weights=H[sel]))
        rmsP = math.sqrt(np.average(resP ** 2, weights=H[sel]))
        far = (r > 0.6 * half) & (r <= half)
        print(f"   fit over 2 <= r <= {0.8*half:.2f} nn:")
        print(f"     Coulomb 3D form  ln G = ln G_inf + A/r : G_inf/G(nn) = {math.exp(coefC[0]):.4f},"
              f" A = {coefC[1]:.4f}, rms resid {rmsC:.4f}")
        print(f"     power law form   ln G = c - eta ln r  : eta = {-coefP[1]:.4f}, rms resid {rmsP:.4f}")
        print(f"     mean G/G(nn) at 0.6-1.0 of half-box: {np.average(G[far], weights=npairs[far]):.4f}")
        summary[kind] = (math.exp(coefC[0]), coefC[1], rmsC, -coefP[1], rmsP)

    section("7. Summary")
    for kind, label in (("diamond", "3D cubic ice"), ("square", "2D square ice")):
        Ginf, A, rmsC, eta, rmsP = summary[kind]
        better = "Coulomb 1/r (levels off)" if rmsC < rmsP else "power law (keeps falling)"
        print(f"{label:>13}: rms Coulomb-1/r {rmsC:.4f} vs power-law {rmsP:.4f} -> better: {better};"
              f" G_inf/G(nn) = {Ginf:.3f}, eta = {eta:.3f}")
    print(f"total runtime {time.time()-t0:.0f} s")


if __name__ == "__main__":
    main()

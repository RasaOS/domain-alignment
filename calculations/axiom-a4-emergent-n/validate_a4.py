"""Independent reproduction of calculations/axiom-a4-emergent-n (crew item #19, validator).

Written from files/R3-derivation.md sec 1, 3 and the topic README's Method section only;
a4_families.py is NOT imported or read for code.  The JSON families-2026-10-27e.json is read
only to compare against at the end.

Own solver.
- Embeddings are built directly (P9-iso: an arc of 9 consecutive sites, N >= 16; P9-ind: the same
  arc, N >= 10, values kappa^(ambient distance); I: brute force over all 9-subsets for N <= 20).
- No divisor rule / D0: coordinate solver on k~(0..N-1) (with k~(d) = k~(N-d) under E), fixed values
  propagated, generic free coordinates; D0 tested on a random generic member's DFT support.
- Dv_sub (support of k^ inside {0} u +-Div(N), real k~, E): k~ = sum_c alpha_c cos(2 pi n_c d / N)
  over the classes c of that support.  The imposed values give B alpha = r(kappa), r polynomial in
  kappa.  Gauss-Jordan elimination in mpmath (not SVD) gives the rank, the polynomial consistency
  conditions in kappa (roots by mp.polyroots), the null space, and which other k~(d) are forced.
  Every decision is taken at 50 and at 90 digits and the two must agree.  Every feasible entry gets
  an explicit witness kernel checked directly: values, zero set, and the support of its DFT.
- A2: K_ij = k~(|i - j|), i, j = 0..8 (P9-iso), smallest eigenvalue in mp at each pinned kappa root.
"""
import itertools
import json
import math
import random
import re
import sys

import mpmath as mp
import numpy as np

HERE = "calculations/axiom-a4-emergent-n/"
RESULTS = []


def gate(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


def divisors(N):
    return [m for m in range(1, N + 1) if N % m == 0]


def tau(N):
    return len(divisors(N))


def parse_set(s):
    out = set()
    for part in s.strip("{}").split(","):
        if ".." in part:
            a, b = part.split("..")
            out |= set(range(int(a), int(b) + 1))
        elif part:
            out.add(int(part))
    return out


# ------------------------------------------------------------ readings: fixed values
def fixed_values(emb, N, dstar, a6p):
    """dict d -> (exponent e) meaning k~(d) = kappa^e, or None meaning k~(d) = 0.
    Returns None if the embedding does not exist at N or a conflict arises."""
    fx = {0: 0}
    if emb == "P9iso":
        if N < 16:
            return None
        pairs = [(t, t) for t in range(1, 9)]          # ambient distance t, exponent t
    elif emb == "P9ind":
        if N < 10:
            return None
        pairs = [(min(t, N - t), min(t, N - t)) for t in range(1, 9)]
    elif emb == "S":
        if N % 9:
            return None
        s = N // 9
        pairs = [(s * d, d) for d in range(1, 5)]
    elif emb == "I":
        if N != 9:                                     # checked by brute force below for N <= 20
            return None
        pairs = [(d, d) for d in range(1, 5)]
    for a, e in pairs:
        val = None if (a6p and a == dstar) else e
        if a in fx and fx[a] != val:
            return None
        fx[a] = val
    return fx


def zero_range(N, zr):
    return range(1, N) if zr == "Zf" else range(1, N // 2 + 1)


# ------------------------------------------------------------ no rule / D0 (coordinate solver)
def solve_coord(emb, par, zr, a6p, N, dstar):
    """Feasible without a divisor rule?  Returns (ok, fixed dict over 0..N-1) ."""
    fx = fixed_values(emb, N, dstar, a6p)
    if fx is None:
        return False, None
    if dstar in fx and fx[dstar] is not None:          # A6 value at d*: kappa^e != 0
        return False, None
    fx = dict(fx)
    fx[dstar] = None
    full = {}
    for d, v in fx.items():
        for dd in ({d, (N - d) % N} if par == "E" else {d}):
            if dd in full and full[dd] != v:
                return False, None
            full[dd] = v
    for d in zero_range(N, zr):
        if d != dstar and d in full and full[d] is None:
            return False, None                          # a second forced zero
    return True, full


def generic_member(full, N, par, kappa, rng):
    k = np.zeros(N)
    for d in range(N):
        if d in full:
            k[d] = 0.0 if full[d] is None else kappa ** full[d]
        elif par == "E" and (N - d) % N in full:
            v = full[(N - d) % N]
            k[d] = 0.0 if v is None else kappa ** v
    free = [d for d in range(N) if d not in full and (par == "O" or (N - d) % N not in full)]
    done = set()
    for d in free:
        if d in done:
            continue
        v = rng.uniform(0.2, 1.0) * rng.choice([-1, 1])
        k[d] = v
        done.add(d)
        if par == "E":
            k[(N - d) % N] = v
            done.add((N - d) % N)
    return k


def d0_closed(k, N):
    kh = np.fft.fft(k)
    D = {n for n in range(N) if abs(kh[n]) > 1e-9 * max(1.0, np.abs(kh).max())}
    # D0: n in D and m | n  =>  m in D, with n over 0..N-1 (every m divides 0)
    if 0 in D:
        return len(D) == N, D
    for n in D:
        for m in range(1, n + 1):
            if n % m == 0 and m not in D:
                return False, D
    return True, D


# ------------------------------------------------------------ Dv_sub (spectral solver, Gauss-Jordan)
def classes(N):
    S = {0} | {m % N for m in divisors(N)} | {(N - m) % N for m in divisors(N)}
    return sorted({min(n, N - n) for n in S})


def rref(A, tol):
    """Gauss-Jordan with partial pivoting on an mp matrix (list of lists). Returns (R, pivots, T)
    where T is the row-operation matrix (R = T A)."""
    m, n = len(A), len(A[0])
    R = [row[:] for row in A]
    T = [[mp.mpf(int(i == j)) for j in range(m)] for i in range(m)]
    piv = []
    r = 0
    for c in range(n):
        if r == m:
            break
        p = max(range(r, m), key=lambda i: abs(R[i][c]))
        if abs(R[p][c]) <= tol:
            for i in range(r, m):
                R[i][c] = mp.mpf(0)
            continue
        R[r], R[p] = R[p], R[r]
        T[r], T[p] = T[p], T[r]
        pv = R[r][c]
        R[r] = [x / pv for x in R[r]]
        T[r] = [x / pv for x in T[r]]
        for i in range(m):
            if i != r and R[i][c] != 0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
                T[i] = [a - f * b for a, b in zip(T[i], T[r])]
        piv.append(c)
        r += 1
    return R, piv, T


def dv_decide(emb, zr, a6p, N, dstar, dps, kappa_free=mp.mpf("0.3141592653589793")):
    """Dv_sub, parity E.  Returns (feasible, info dict)."""
    with mp.workdps(dps):
        tol = mp.mpf(10) ** (-(dps // 2))
        fx = fixed_values(emb, N, dstar, a6p)
        if fx is None:
            return False, {"why": "no embedding / conflict"}
        if dstar in fx and fx[dstar] is not None:
            return False, {"why": "d* realized under A6"}
        if zr == "Zf" and (N - dstar) % N != dstar:
            return False, {"why": "evenness gives a second zero N-d*"}
        fx = dict(fx)
        fx[dstar] = None
        cl = classes(N)
        rows = sorted(fx)
        C = lambda d: [mp.cos(2 * mp.pi * n * d / N) for n in cl]  # noqa: E731
        B = [C(d) for d in rows]
        # rhs coefficient matrix: r_d(kappa) = sum_e P[d][e] kappa^e
        P = [[mp.mpf(int(fx[d] is not None and e == fx[d])) for e in range(9)] for d in rows]
        R, piv, T = rref(B, tol)
        rank = len(piv)
        TP = [[mp.fsum(T[i][j] * P[j][e] for j in range(len(rows))) for e in range(9)] for i in range(len(rows))]
        conds = [TP[i] for i in range(rank, len(rows)) if max(abs(x) for x in TP[i]) > tol]
        if not conds:
            kappas, free = [kappa_free, mp.mpf("0.7182818284590452")], True
        else:
            free = False
            c0 = max(conds, key=lambda p: max(abs(x) for x in p))
            coeffs = list(reversed(c0))                  # highest degree first
            while abs(coeffs[0]) <= tol:
                coeffs = coeffs[1:]
            if len(coeffs) == 1:
                return False, {"why": "inconsistent constant", "rank": rank}
            roots = mp.polyroots(coeffs, maxsteps=400, extraprec=2 * dps)
            kappas = []
            for z in roots:
                if abs(mp.im(z)) <= tol and 0 < mp.re(z) < 1:
                    k = mp.re(z)
                    if all(abs(mp.fsum(p[e] * k ** e for e in range(9))) <= tol * 10 for p in conds):
                        kappas.append(k)
            if not kappas:
                return False, {"why": "no common kappa root in (0,1)", "rank": rank, "nconds": len(conds)}
        # null space of B from the rref
        ncol = len(cl)
        freecols = [c for c in range(ncol) if c not in piv]
        nulls = []
        for fc in freecols:
            v = [mp.mpf(0)] * ncol
            v[fc] = mp.mpf(1)
            for i, pc in enumerate(piv):
                v[pc] = -R[i][fc]
            nulls.append(v)
        others = [d for d in zero_range(N, zr) if d != dstar and d not in fx and (N - d) % N not in fx]
        good = []
        for k in kappas:
            rhs = [mp.fsum(T[i][j] * mp.fsum(P[j][e] * k ** e for e in range(9)) for j in range(len(rows)))
                   for i in range(len(rows))]
            a0 = [mp.mpf(0)] * ncol
            for i, pc in enumerate(piv):
                a0[pc] = rhs[i]
            bad = []
            for d in others:
                cd = C(d)
                forced = all(abs(mp.fsum(x * y for x, y in zip(cd, v))) <= tol for v in nulls)
                if forced and abs(mp.fsum(x * y for x, y in zip(cd, a0))) <= tol:
                    bad.append(d)
            if not bad:
                good.append((k, a0))
        if not good:
            return False, {"why": "a forced zero at another d", "rank": rank}
        return True, {"kappas": [g[0] for g in good], "a0": good[0][1], "nulls": nulls, "cl": cl,
                      "free": free, "rank": rank, "fx": fx}


def witness_ok(N, dstar, zr, info, seed, dps=80):
    """Build an explicit kernel and check every condition directly, in mp (the alpha can be
    large when B is ill-conditioned, so double precision is not enough to evaluate it).
    Exact conditions must hold to 1e-30; nonzero values must exceed 1e-20."""
    rnd = random.Random(seed)
    with mp.workdps(dps):
        cl, a0, nulls = info["cl"], info["a0"], info["nulls"]
        alpha = list(a0)
        for v in nulls:
            c = mp.mpf(rnd.uniform(-0.3, 0.3))
            alpha = [a + c * b for a, b in zip(alpha, v)]
        k = [mp.fsum(a * mp.cos(2 * mp.pi * n * d / N) for a, n in zip(alpha, cl)) for d in range(N)]
        kap = info["kappas"][0]
        errs = [abs(k[0] - 1)]
        for dd, e in info["fx"].items():
            errs.append(abs(k[dd] - (0 if e is None else kap ** e)))
            errs.append(abs(k[(N - dd) % N] - k[dd]))
        rng_ = [x for x in zero_range(N, zr) if x != dstar]
        minnz = min(abs(k[x]) for x in rng_) if rng_ else mp.mpf(1)
        S = {0} | {m % N for m in divisors(N)} | {(N - m) % N for m in divisors(N)}
        off = max((abs(mp.fsum(k[d] * mp.cos(2 * mp.pi * n * d / N) for d in range(N)))
                   for n in range(N) if n not in S), default=mp.mpf(0))
        ok = max(errs) < 1e-30 and minnz > 1e-20 and off < 1e-30 and abs(k[dstar]) < 1e-30
        return ok, (float(max(errs)), float(minnz), float(off))


# ------------------------------------------------------------ item 1
def item1(fam, NMAX):
    print(f"\n== (1) P9iso / P9ind  E Zf A6  Dv_sub, N = 9..{NMAX}, all d* tried; vs tau law ==")
    for emb in ("P9iso", "P9ind"):
        mine = {}
        disagree_prec = 0
        wfail = 0
        for N in range(9, NMAX + 1):
            ds = set()
            for dstar in range(1, N):
                ok50, _ = dv_decide(emb, "Zf", False, N, dstar, 50)
                ok90, info = dv_decide(emb, "Zf", False, N, dstar, 90)
                if ok50 != ok90:
                    disagree_prec += 1
                if ok50:
                    ds.add(dstar)
                    # witness from the 90-digit solve: run 1 (50-digit alpha) missed the 1e-30 bar at
                    # N = 336, 360, 396 (imposed-value error 1e-30..3e-28, B ill-conditioned)
                    w, _ = witness_ok(N, dstar, "Zf", info, seed=N * 1000 + dstar)
                    wfail += (not w)
            if ds:
                mine[N] = ds
        law = {N: {N // 2} for N in range(9, NMAX + 1) if N % 2 == 0 and tau(N) >= 9}
        ref = {int(n): parse_set(s) for n, s in fam[f"{emb}|E|Zf|A6|Dv_sub"].items() if int(n) <= NMAX}
        print(f"  {emb}: {len(mine)} N in family; min {min(mine) if mine else None}; first 10: "
              f"{[(n, sorted(mine[n])) for n in sorted(mine)[:10]]}")
        print(f"    50 vs 90 digits disagreements: {disagree_prec}; witness failures: {wfail}")
        print(f"    vs tau law {{even N : tau(N) >= 9}} ({len(law)} N): equal = {mine == law}; "
              f"sym diff = {sorted(set(mine) ^ set(law))}")
        print(f"    vs families-2026-10-27e.json ({len(ref)} N <= {NMAX}): equal = {mine == ref}; "
              f"sym diff = {sorted(set(mine) ^ set(ref))}")
        gate(f"(1) {emb} E Zf A6 Dv_sub", mine == law == ref and disagree_prec == 0 and wfail == 0,
             f"{len(mine)} N, = tau law, = JSON, d* = N/2 throughout; precision disagreements {disagree_prec}, witness failures {wfail}")


# ------------------------------------------------------------ item 2
def item2(fam, NMAX):
    print(f"\n== (2) L5: D0 changes no family (coordinate solver + generic DFT support), N <= {NMAX} ==")
    rng = random.Random(11)
    for key in ("P9iso|E|Zh|A6|none", "P9iso|O|Zf|A6|none", "S|E|Zf|A6|none", "P9ind|E|Zf|A6p|none"):
        emb, par, zr, a6, _ = key.split("|")
        mine, d0 = {}, {}
        notclosed = 0
        for N in range(9, NMAX + 1):
            for dstar in zero_range(N, zr):
                ok, full = solve_coord(emb, par, zr, a6 == "A6p", N, dstar)
                if not ok:
                    continue
                mine.setdefault(N, set()).add(dstar)
                kap = 0.37
                k = generic_member(full, N, par, kap, rng)
                # sanity of the member itself
                assert abs(k[dstar]) < 1e-15 and all(abs(k[x]) > 1e-12 for x in zero_range(N, zr) if x != dstar)
                c, D = d0_closed(k, N)
                if c:
                    d0.setdefault(N, set()).add(dstar)
                else:
                    notclosed += 1
        ref = {int(n): parse_set(s) for n, s in fam[key].items() if int(n) <= NMAX}
        print(f"  {key}: none-family {len(mine)} N (min {min(mine) if mine else None}); D0 family {len(d0)} N; "
              f"generic support not closed in {notclosed} entries; none = JSON none: {mine == ref}")
        gate(f"(2) L5 {key.replace('|none', '')}", mine == d0 == ref,
             f"my none family = my D0 family = JSON none (the record's D0 = none claim): {mine == d0 == ref}")


# ------------------------------------------------------------ item 3
def item3(fam):
    print("\n== (3) literal reading I O Zf A6 ==")
    ncyc = {}
    for N in range(9, 21):
        cnt = 0
        for rest in itertools.combinations(range(1, N), 8):
            V = (0,) + rest
            Vs = set(V)
            deg = {v: sum(((v + 1) % N in Vs, (v - 1) % N in Vs)) for v in V}
            if all(x == 2 for x in deg.values()):
                # all degrees 2 and connected 9 vertices -> a 9-cycle; check connectivity
                seen, st = {0}, [0]
                while st:
                    v = st.pop()
                    for w in ((v + 1) % N, (v - 1) % N):
                        if w in Vs and w not in seen:
                            seen.add(w)
                            st.append(w)
                if len(seen) == 9:
                    cnt += 1
        ncyc[N] = cnt
    print(f"  induced 9-cycles containing 0, brute force: {ncyc}")
    mine = {}
    for N in range(9, 21):
        if not ncyc[N]:
            continue
        for dstar in range(1, N):
            ok, _ = solve_coord("I", "O", "Zf", False, N, dstar)
            if ok:
                mine.setdefault(N, set()).add(dstar)
    ref = {int(n): parse_set(s) for n, s in fam["I|O|Zf|A6|none"].items()}
    print(f"  family: {mine}; JSON: {ref}")
    gate("(3) literal I O Zf A6", mine == {9: {5, 6, 7, 8}} == ref and [n for n in ncyc if ncyc[n]] == [9],
         "induced C9 only at N = 9 (N <= 20); d* in {5..8}; = JSON")


# ------------------------------------------------------------ item 4
def a2_min_eig(kap, dstar, dps):
    with mp.workdps(dps):
        kv = [mp.mpf(1)] + [mp.mpf(0) if d == dstar else kap ** d for d in range(1, 9)]
        K = mp.matrix(9, 9)
        for i in range(9):
            for j in range(9):
                K[i, j] = kv[abs(i - j)]
        return min(mp.eigsy(K)[0])


def item4(fam):
    print("\n== (4) A2 removal: P9iso E Zh A6' Dv_sub at N = 24, every d* in 1..12 ==")
    N = 24
    sub, a2 = set(), set()
    for dstar in range(1, N // 2 + 1):
        ok50, info = dv_decide("P9iso", "Zh", True, N, dstar, 50)
        ok90, info90 = dv_decide("P9iso", "Zh", True, N, dstar, 90)
        line = f"  d*={dstar:2d}: Dv_sub {ok50} (90 digits {ok90})"
        if ok50:
            sub.add(dstar)
            w, wd = witness_ok(N, dstar, "Zh", info90, seed=dstar)
            line += f", witness {'ok' if w else 'FAIL'}"
            if info["free"]:
                line += ", kappa free"
                ev = a2_min_eig(mp.mpf("0.001"), dstar, 50)
                line += f"; min eig K at kappa=1e-3: {mp.nstr(ev, 6)}"
                if ev >= -1e-12:
                    a2.add(dstar)
            else:
                evs = []
                for k50, k90 in zip(info["kappas"], info90["kappas"]):
                    e50, e90 = a2_min_eig(k50, dstar, 50), a2_min_eig(k90, dstar, 90)
                    evs.append((k90, e50, e90))
                line += "; pinned kappa -> min eig K (50 / 90 digits): " + "; ".join(
                    f"{mp.nstr(k, 12)} -> {mp.nstr(e1, 8)} / {mp.nstr(e2, 8)}" for k, e1, e2 in evs)
                if any(e2 >= -1e-12 for _, _, e2 in evs):
                    a2.add(dstar)
        print(line)
    rs = parse_set(fam["P9iso|E|Zh|A6p|Dv_sub"]["24"])
    ra = parse_set(fam["P9iso|E|Zh|A6p|Dv_sub_A2"]["24"])
    print(f"  mine: Dv_sub {sorted(sub)}, after A2 {sorted(a2)}; JSON: Dv_sub {sorted(rs)}, Dv_sub_A2 {sorted(ra)}")
    gate("(4) A2 at N = 24", sub == rs and a2 == ra and 7 in sub and 7 not in a2,
         f"Dv_sub {sorted(sub)} = JSON; A2 leaves {sorted(a2)} = JSON; d* = 7 removed by A2")


if __name__ == "__main__":
    fam = json.load(open(HERE + "families-2026-10-27e.json"))
    N1 = int(sys.argv[1]) if len(sys.argv) > 1 else 400   # item 1 range
    N2 = int(sys.argv[2]) if len(sys.argv) > 2 else 120   # item 2 range
    item3(fam)
    item4(fam)
    item2(fam, N2)
    item1(fam, N1)
    print("\n== summary ==")
    for n, ok in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {n}")

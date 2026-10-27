"""tau-law-quadrature: R3-derivation.md sec 3.5 recast of the P9 E Zf A6 Dv reading of axiom A4, per even N.

Constraints (N even, N >= 18, so the path distances 0..8 all lie below N/2):
  sum_{j|N} b_j T_d(x_j) = kappa^d,  d = 0..8,   x_j = cos(2 pi / j)          (nine moment equations)
  sum_{j|N} b_j s_j = 0,             s_j = (-1)^(N/j)                         (the zero at N/2)
M = the 10 x tau(N) matrix of these rows. Solvable at kappa iff every left-kernel polynomial
Q_y(kappa) = sum_{d<=8} y_d kappa^d vanishes. Then k-tilde(d) = sum_j b_j cos(2 pi d/j) must be nonzero
for every d in 1..N-1 except N/2 (forced zeros tested in mp).

No modulus is imported: every even N in 18..NMAX is scanned; tau(N) is computed per N.
Every decision is made at two precisions (DPS_LO, DPS_HI) and must agree, else it is reported undecided.

Usage: python3 quadrature.py [NMAX] [--families path/to/families-2026-10-27e.json]
"""
import json
import sys

import mpmath as mp
import numpy as np

NMAX = 400
DPS_LO, DPS_HI = 60, 120
DEG = 9


def divisors(N):
    return [j for j in range(1, N + 1) if N % j == 0]


def node_order(js):
    """Divisors ordered by x_j = cos(2 pi/j) ascending: j = 2, 3, ..., N, then j = 1 (x = 1)."""
    return sorted([j for j in js if j >= 2]) + ([1] if 1 in js else [])


def zero_tol():
    return mp.mpf(10) ** (-(mp.mp.dps // 2))


def polyroots01(c):
    """Real roots in (0,1) of sum c_i k^i (mp coefficients, low -> high)."""
    sc = max(abs(x) for x in c)
    cc = [x if abs(x) > sc * mp.mpf(10) ** (-(mp.mp.dps - 10)) else mp.mpf(0) for x in c]
    while cc and cc[-1] == 0:
        cc.pop()
    while cc and cc[0] == 0:
        cc.pop(0)
    if len(cc) < 2:
        return []
    out = []
    for z in mp.polyroots(cc[::-1], maxsteps=2000, extraprec=4 * mp.mp.dps):
        z = mp.mpc(z)
        if abs(z.imag) < mp.mpf(10) ** (-(mp.mp.dps // 3)) and 0 < z.real < 1:
            out.append(z.real)
    return sorted(out)


def peval(c, k):
    return mp.fsum(c[i] * k ** i for i in range(len(c)))


def sylvester_res(p, q):
    """Resultant of two polynomials (low -> high coefficients, trailing zeros trimmed) via Sylvester matrix."""
    def trim(c):
        c = list(c)
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        return c
    p, q = trim(p), trim(q)
    m, n = len(p) - 1, len(q) - 1
    if m < 1 or n < 1:
        return None
    S = mp.zeros(m + n, m + n)
    for i in range(n):
        for k, a in enumerate(reversed(p)):
            S[i, i + k] = a
    for i in range(m):
        for k, a in enumerate(reversed(q)):
            S[n + i, i + k] = a
    return mp.det(S)


def analyze(N, dps):
    mp.mp.dps = dps
    js = divisors(N)
    tau = len(js)
    M = mp.matrix(10, tau)
    for c, j in enumerate(js):
        for d in range(9):
            M[d, c] = mp.cos(2 * mp.pi * d / j)
        M[9, c] = (-1) ** (N // j)
    U, S, V = mp.svd_r(M, full_matrices=True)
    s0 = max(abs(x) for x in S)
    tol = zero_tol()
    r = sum(1 for x in S if abs(x) > tol * s0)
    out = {"N": N, "tau": tau, "rank": r, "sv_min_kept": float(min(abs(S[i]) for i in range(r)) / s0),
           "sv_max_dropped": float(max([abs(S[i]) for i in range(r, len(S))] + [mp.mpf(0)]) / s0)}
    # left-kernel polynomials (coefficients of kappa^0..kappa^8; y_9 multiplies the 0 right-hand side)
    Q = []
    for k in range(r, 10):
        y = [U[i, k] for i in range(10)]
        Q.append(y[:9])
    # sign facts
    order = node_order(js)
    sv = [(-1) ** (N // j) for j in order]
    out["sign_changes"] = sum(1 for a, b in zip(sv, sv[1:]) if a != b)
    if tau == 9:
        A = mp.matrix(9, 9)
        for c, j in enumerate(js):
            for d in range(9):
                A[d, c] = mp.cos(2 * mp.pi * d / j)
        # p = sum c_d T_d interpolates the signs: A^T c = s  (A[d, j] = T_d(x_j))
        cvec = mp.lu_solve(A.T, mp.matrix([(-1) ** (N // j) for j in js]))
        cs = [cvec[i] for i in range(9)]
        out["c0"] = float(cs[0])
        out["Q_tau9_roots"] = [float(x) for x in polyroots01(cs)]
        out["Q_at_1"] = float(peval(cs, 1))
    # feasible kappa set
    if not Q:
        kset = "all"
    else:
        gmax = max(abs(x) for q in Q for x in q)
        if gmax < tol:
            kset = "all"
        else:
            q1 = max(Q, key=lambda q: max(abs(x) for x in q))
            roots = polyroots01(q1)
            kset = []
            worst_res = []
            for rt in roots:
                res = max(abs(peval(q, rt)) / max(abs(x) for x in q) for q in Q)
                worst_res.append(float(res))
                if res < tol:
                    kset.append(rt)
            out["roots_Q1"] = [float(x) for x in roots]
            out["residual_others_at_roots"] = worst_res
            if len(Q) >= 2:
                qn = [[x / max(abs(y) for y in q) for x in q] for q in Q[:2]]
                R = sylvester_res(qn[0], qn[1])
                out["resultant_Q1Q2"] = None if R is None else float(R)
    out["kset"] = "all" if kset == "all" else [float(x) for x in kset]
    # nonvanishing: k-tilde(d), d = 1..N-1 except N/2, at the feasible kappa(s)
    if kset != "all" and not kset:
        out["feasible"] = False
        return out
    r_rows = [[V[i, c] for c in range(tau)] for i in range(r)]          # rowspace basis of M
    Ap = [[mp.fsum(V[i, a] * U[b, i] / S[i] for i in range(r)) for b in range(10)] for a in range(tau)]
    P = [[mp.mpf(1 if (d < 9 and e == d) else 0) for e in range(DEG)] for d in range(10)]
    C = [[mp.fsum(Ap[a][b] * P[b][e] for b in range(10)) for e in range(DEG)] for a in range(tau)]
    cscale = 1 + max(abs(C[a][e]) for a in range(tau) for e in range(DEG))
    forced_zero_any = {}
    for d in range(1, N):
        if d == N // 2:
            continue
        row = [mp.cos(2 * mp.pi * d / j) for j in js]
        cf = [mp.fsum(row[c] * v[c] for c in range(tau)) for v in r_rows]
        rr = mp.sqrt(mp.fsum((row[c] - mp.fsum(cf[i] * r_rows[i][c] for i in range(r))) ** 2 for c in range(tau)))
        if rr > tol:
            continue                                                   # not forced: generically nonzero
        val = [mp.fsum(row[a] * C[a][e] for a in range(tau)) for e in range(DEG)]
        forced_zero_any[d] = val
    feasible = False
    for k in (["all"] if kset == "all" else kset):
        bad = []
        for d, val in forced_zero_any.items():
            v = max(abs(x) for x in val) if k == "all" else abs(peval(val, k))
            if v < tol * cscale:
                bad.append(d)
        if not bad:
            feasible = True
    out["n_forced_rows"] = len(forced_zero_any)
    out["feasible"] = feasible
    return out


def gates():
    ok = True
    mp.mp.dps = DPS_HI
    err = max(abs(mp.chebyt(d, mp.cos(t)) - mp.cos(d * t)) for d in range(9) for t in (mp.mpf("0.3"), mp.mpf("1.7"), mp.mpf("2.9")))
    print(f"  [{'PASS' if err < mp.mpf(10) ** -100 else 'FAIL'}] G1 T_d(cos t) == cos(d t), d <= 8: max err {mp.nstr(err, 3)}")
    ok &= err < mp.mpf(10) ** -100
    mp.mp.dps = 40
    errp = mp.mpf(0)
    for kap in (mp.mpf("0.3"), mp.mpf("0.8")):
        P = lambda t: (1 - kap ** 2) / (1 - 2 * kap * mp.cos(t) + kap ** 2) / (2 * mp.pi)
        for d in range(9):
            mom = mp.quad(lambda t: mp.cos(d * t) * P(t), [-mp.pi, 0, mp.pi])
            errp = max(errp, abs(mom - kap ** d))
    print(f"  [{'PASS' if errp < mp.mpf(10) ** -30 else 'FAIL'}] G1 Poisson moments int cos(d t) P_kappa = kappa^d (kappa 0.3, 0.8): max err {mp.nstr(errp, 3)}")
    ok &= errp < mp.mpf(10) ** -30
    # G3: tau <= 5 positivity certificate
    worst = None
    for N in range(18, 80, 2):
        js = divisors(N)
        if len(js) > 5:
            continue
        xs = [mp.cos(2 * mp.pi / j) for j in js if j >= 3]
        for kap in (mp.mpf("0.05"), mp.mpf("0.5"), mp.mpf("0.95")):
            P = lambda t: (1 - kap ** 2) / (1 - 2 * kap * mp.cos(t) + kap ** 2) / (2 * mp.pi)
            q = lambda t: (1 - mp.cos(t) ** 2) * mp.fprod([(mp.cos(t) - x) ** 2 for x in xs])
            val = mp.quad(lambda t: q(t) * P(t), [-mp.pi, 0, mp.pi])
            worst = val if worst is None or val < worst else worst
    print(f"  [{'PASS' if worst > 0 else 'FAIL'}] G3 tau <= 5 certificate: min over even N in 18..78 and kappa in "
          f"(0.05, 0.5, 0.95) of int q P_kappa = {mp.nstr(worst, 5)} (> 0)")
    ok &= worst > 0
    return ok


def main():
    args = sys.argv[1:]
    nmax = int(args[0]) if args and args[0].isdigit() else NMAX
    fam_path = args[args.index("--families") + 1] if "--families" in args else None
    print(f"# mpmath {mp.__version__} | precisions {DPS_LO} / {DPS_HI} digits | even N in 18..{nmax}")
    print("\nGATES")
    ok = gates()
    run6 = None
    if fam_path:
        fam = json.load(open(fam_path))
        f = fam["P9iso|E|Zf|A6|Dv_sub"]
        run6 = {int(N): v for N, v in f.items()}
    rows = []
    undecided = []
    for N in range(18, nmax + 1, 2):
        lo, hi = analyze(N, DPS_LO), analyze(N, DPS_HI)
        same = (lo["rank"] == hi["rank"] and lo["feasible"] == hi["feasible"]
                and (lo["kset"] == "all") == (hi["kset"] == "all")
                and (lo["kset"] == "all" or len(lo["kset"]) == len(hi["kset"])))
        if hi["tau"] == 9:
            same &= (lo["c0"] > 0) == (hi["c0"] > 0) and len(lo["Q_tau9_roots"]) == len(hi["Q_tau9_roots"])
        if not same:
            undecided.append(N)
        rows.append(hi)
    if run6 is not None:
        g2 = all(((r["N"] in run6) == r["feasible"]) for r in rows if r["N"] in (24, 36, 48))
        print(f"  [{'PASS' if g2 else 'FAIL'}] G2 recast == run 6 at N = 24, 36, 48: "
              + ", ".join(f"N={r['N']} recast {r['feasible']} run6 {r['N'] in run6}" for r in rows if r["N"] in (24, 36, 48)))
        ok &= g2
    print(f"\nALL GATES: {'PASS' if ok else 'FAIL'}")
    print(f"decisions that differ between {DPS_LO} and {DPS_HI} digits (undecided): {undecided}")

    print("\nPER-N FACTS (120 digits)")
    for r in rows:
        t = r["tau"]
        base = f"N={r['N']:3d} tau={t:2d} rank={r['rank']:2d} feasible={r['feasible']}"
        if 6 <= t <= 8:
            base += (f" | roots of Q1 in (0,1) {[round(x, 12) for x in r.get('roots_Q1', [])]}; "
                     f"max residual of the others there {[float('%.3e' % x) for x in r.get('residual_others_at_roots', [])]}; "
                     f"Res(Q1,Q2) {r.get('resultant_Q1Q2', None):.6e}" if r.get('resultant_Q1Q2') is not None else "")
        elif t == 9:
            base += f" | c0 = {r['c0']:+.6e}; roots of Q in (0,1) {[round(x, 12) for x in r['Q_tau9_roots']]}; Q(1) = {r['Q_at_1']:+.3f}"
        elif t >= 10:
            base += f" | sign changes {r['sign_changes']} (>= 9: {r['sign_changes'] >= 9}); kappa set {'all' if r['kset'] == 'all' else r['kset']}"
        if t >= 6:
            print(base)

    print("\nSUMMARY")
    tl = {r["N"] for r in rows if r["tau"] >= 9}
    fe = {r["N"] for r in rows if r["feasible"]}
    print(f"  feasible (recast, nonvanishing tested) == {{tau(N) >= 9}}: {fe == tl}; "
          f"feasible but tau < 9: {sorted(fe - tl)}; tau >= 9 but infeasible: {sorted(tl - fe)}")
    if run6 is not None:
        r6 = {N for N in run6 if N % 2 == 0 and 18 <= N <= nmax}
        print(f"  recast == run 6 family on even N in 18..{nmax}: {fe == r6}; only recast {sorted(fe - r6)}; only run 6 {sorted(r6 - fe)}")
    for t in (6, 7, 8):
        sub = [r for r in rows if r["tau"] == t]
        if not sub:
            continue
        cr = [r for r in sub if r["kset"] != "all" and len(r["kset"]) > 0]
        res = [abs(r["resultant_Q1Q2"]) for r in sub if r.get("resultant_Q1Q2") is not None]
        print(f"  tau={t}: {len(sub)} N; common root in (0,1) at {[r['N'] for r in cr]}; "
              f"rank values {sorted({r['rank'] for r in sub})}; min |Res(Q1,Q2)| (normalised) {min(res):.3e}" if res else
              f"  tau={t}: {len(sub)} N; common root in (0,1) at {[r['N'] for r in cr]}; rank values {sorted({r['rank'] for r in sub})}")
    s9 = [r for r in rows if r["tau"] == 9]
    if s9:
        print(f"  tau=9: {len(s9)} N {[r['N'] for r in s9]}; c0 < 0 at {sum(1 for r in s9 if r['c0'] < 0)}; "
              f"c0 values {[float('%.4e' % r['c0']) for r in s9]}; roots of Q in (0,1) per N {[len(r['Q_tau9_roots']) for r in s9]}")
    s10 = [r for r in rows if r["tau"] >= 10]
    print(f"  tau>=10: {len(s10)} N; >= 9 sign changes at {sum(1 for r in s10 if r['sign_changes'] >= 9)}; "
          f"fewer: {[(r['N'], r['sign_changes']) for r in s10 if r['sign_changes'] < 9]}; "
          f"rank 10 (all kappa) at {sum(1 for r in s10 if r['rank'] == 10)}; not rank 10: {[r['N'] for r in s10 if r['rank'] != 10]}")
    small = [r for r in rows if r["tau"] <= 5]
    print(f"  tau<=5: {len(small)} N, feasible at {[r['N'] for r in small if r['feasible']]}")


if __name__ == "__main__":
    main()

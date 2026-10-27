"""tau-law-quadrature, item #22: (1a)/(1c)/open classification of even N <= 400 with tau(N) >= 10
(R3-derivation.md sec 3.6), rank-10 margins (smallest singular value at 60 and 120 digits), and the G-NV9
nonvanishing check at tau = 9 (min |k-tilde(d)(kappa*)| at two precisions, kappa* to 30 digits).

N = 2^a o (o odd). Plus nodes P = {x_j : 2^a does not divide j}; minus nodes M = {x_j : 2^a | j}; x_j = cos(2 pi/j).
(1a) closed if max(|P|, |M|) >= 9.
(1c) closed if, with all nodes ordered by x ascending, the number of consecutive minus-node pairs with an
     odd number of plus nodes strictly between them exceeds 8 - |P| (|P| <= 8); or the mirror (P <-> M).
Reuses quadrature.py's matrix and root routines (imported, not copied).

Usage: python3 shapes_margins.py [NMAX]
"""
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from quadrature import divisors, polyroots01, peval  # noqa: E402

DPS = (60, 120)


def split(N):
    a = (N & -N).bit_length() - 1
    js = divisors(N)
    P = [j for j in js if j % (2 ** a)]
    M = [j for j in js if j % (2 ** a) == 0]
    return a, N >> a, js, P, M


def xkey(j):
    """Order by x_j = cos(2 pi/j) ascending: j = 2, 3, ... increasing, j = 1 (x = 1) last."""
    return (1, 0) if j == 1 else (0, j)


def odd_gaps(inner, outer, js):
    """Consecutive pairs of `inner` nodes (x order) with an odd number of `outer` nodes strictly between."""
    order = sorted(js, key=xkey)
    pos = {j: i for i, j in enumerate(order)}
    ins = sorted(inner, key=xkey)
    outs = set(outer)
    cnt = 0
    for u, v in zip(ins, ins[1:]):
        between = sum(1 for j in order[pos[u] + 1:pos[v]] if j in outs)
        cnt += between % 2
    return cnt


def classify(N):
    a, o, js, P, M = split(N)
    if max(len(P), len(M)) >= 9:
        return "1a", a, o, len(P), len(M), None, None
    gP = odd_gaps(M, P, js)      # p = 1 + A pi_P: A changes sign across minus-pairs with odd plus count
    gM = odd_gaps(P, M, js)      # mirror p = -1 + B pi_M
    if gP > 8 - len(P) or gM > 8 - len(M):
        return "1c", a, o, len(P), len(M), gP, gM
    return "open", a, o, len(P), len(M), gP, gM


def matrix(N):
    js = divisors(N)
    M = mp.matrix(10, len(js))
    for c, j in enumerate(js):
        for d in range(9):
            M[d, c] = mp.cos(2 * mp.pi * d / j)
        M[9, c] = (-1) ** (N // j)
    return js, M


def svals(N, dps):
    mp.mp.dps = dps
    _, M = matrix(N)
    S = mp.svd_r(M, compute_uv=False)
    return [abs(S[i]) for i in range(len(S))]


def gnv9(N, dps):
    """tau = 9: kappa* = root of Q in (0,1); b solves the consistent 10 x 9 system at kappa*; min |k(d)|."""
    mp.mp.dps = dps
    js, M = matrix(N)
    A = mp.matrix(9, 9)
    for c, j in enumerate(js):
        for d in range(9):
            A[d, c] = mp.cos(2 * mp.pi * d / j)
    cvec = mp.lu_solve(A.T, mp.matrix([(-1) ** (N // j) for j in js]))
    roots = polyroots01([cvec[i] for i in range(9)])
    out = []
    for k in roots:
        b = mp.lu_solve(A, mp.matrix([k ** d for d in range(9)]))      # nine moment rows fix b
        sign_res = abs(mp.fsum(b[c] * (-1) ** (N // j) for c, j in enumerate(js)))
        vals = []
        for d in range(1, N):
            if d == N // 2:
                continue
            vals.append((abs(mp.fsum(b[c] * mp.cos(2 * mp.pi * d / j) for c, j in enumerate(js))), d))
        mn, dmin = min(vals)
        out.append((k, mn, dmin, sign_res, max(abs(b[c]) for c in range(9))))
    return out


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    print(f"# mpmath {mp.__version__} | precisions {DPS} | even N in 18..{nmax}, tau >= 10 for (1)-(2), tau = 9 for (3)")
    print("\nGATES (hand-checked cases in R3-derivation.md sec 3.6 / R3-adversary-21.md)")
    g48 = classify(48)
    g80 = classify(80)
    print(f"  [{'PASS' if g48[0] == '1c' else 'FAIL'}] N=48 closed by (1c): {g48}")
    print(f"  [{'PASS' if g80[0] == 'open' else 'FAIL'}] N=80 not closed by (1c) (even gap; mirror 2 odd gaps <= 6): {g80}")
    adv = sorted([2 * o for o in (45, 63, 75, 81, 99, 105, 117, 135, 147, 153, 165, 171, 175, 189, 195)]
                 + [4 * o for o in (15, 21, 27, 33, 35, 39, 51, 55, 57, 65, 69, 77, 85, 87, 91, 93, 95)]
                 + [16 * o for o in (3, 5, 7, 11, 13, 17, 19, 23)])

    rows = []
    for N in range(18, nmax + 1, 2):
        if len(divisors(N)) >= 10:
            rows.append((N,) + classify(N))
    after1a = [r[0] for r in rows if r[1] != "1a"]
    print(f"  [{'PASS' if after1a == adv else 'DIFF'}] after-(1a) list == adversary's list: computed {len(after1a)} N, "
          f"adversary {len(adv)} N; only computed {sorted(set(after1a) - set(adv))}; only adversary {sorted(set(adv) - set(after1a))}")

    print("\n(1) CLASSIFICATION (tau >= 10)")
    for cls in ("1a", "1c", "open"):
        Ns = [r[0] for r in rows if r[1] == cls]
        print(f"  {cls}: {len(Ns)} N")
    for r in rows:
        if r[1] != "1a":
            N, cls, a, o, nP, nM, gP, gM = r
            print(f"    N={N:3d} = 2^{a}*{o:<3d} tau={len(divisors(N)):2d} |P|={nP} |M|={nM} "
                  f"odd gaps: minus-pairs {gP} vs 8-|P|={8 - nP}; plus-pairs {gM} vs 8-|M|={8 - nM} -> {cls}")
    print("  open list:", [r[0] for r in rows if r[1] == "open"])

    print("\n(2) RANK MARGIN: smallest / largest singular value of the 10 x tau matrix (relative sigma_min/sigma_max)")
    worst = None
    for r in rows:
        N = r[0]
        lo, hi = svals(N, DPS[0]), svals(N, DPS[1])
        rel_lo, rel_hi = min(lo) / max(lo), min(hi) / max(hi)
        agree = abs(rel_lo - rel_hi) <= mp.mpf(10) ** -40 * rel_hi
        if worst is None or rel_hi < worst[1]:
            worst = (N, rel_hi, r[1])
        if r[1] == "open":
            print(f"    N={N:3d} (open) sigma_min/sigma_max = {mp.nstr(rel_hi, 12)} (120 dig) | {mp.nstr(rel_lo, 12)} (60 dig) "
                  f"agree to 1e-40: {agree}; rank tolerance 1e-60 (120 dig)")
        elif not agree:
            print(f"    N={N:3d} ({r[1]}) precision DISAGREEMENT: {mp.nstr(rel_lo, 12)} vs {mp.nstr(rel_hi, 12)}")
    print(f"  smallest relative sigma_min over all {len(rows)} tau >= 10 N: {mp.nstr(worst[1], 12)} at N={worst[0]} ({worst[2]})")
    opens = [r for r in rows if r[1] == "open"]
    if opens:
        mo = min(min(svals(r[0], DPS[1])) / max(svals(r[0], DPS[1])) for r in opens)
        print(f"  smallest relative sigma_min over open N: {mp.nstr(mo, 12)}")

    print("\n(3) G-NV9 at tau = 9: kappa*, min over d != 0, N/2 of |k(d)(kappa*)|, at 60 and 120 digits")
    for N in range(18, nmax + 1, 2):
        if len(divisors(N)) != 9:
            continue
        lo, hi = gnv9(N, DPS[0]), gnv9(N, DPS[1])
        for (k1, m1, d1, s1, b1), (k2, m2, d2, s2, b2) in zip(lo, hi):
            mp.mp.dps = DPS[1]
            print(f"  N={N}: kappa* = {mp.nstr(k2, 30)} (1 - kappa* = {mp.nstr(1 - k2, 6)}); "
                  f"min|k(d)| = {mp.nstr(m2, 8)} at d={d2} (120 dig) | {mp.nstr(m1, 8)} at d={d1} (60 dig); "
                  f"sign-row residual {mp.nstr(s2, 3)} / {mp.nstr(s1, 3)}; max|b_j| {mp.nstr(b2, 6)}; "
                  f"kappa* agree {mp.nstr(abs(k1 - k2), 3)}")
        if len(lo) != len(hi):
            print(f"  N={N}: root count differs between precisions: {len(lo)} vs {len(hi)}")


if __name__ == "__main__":
    main()

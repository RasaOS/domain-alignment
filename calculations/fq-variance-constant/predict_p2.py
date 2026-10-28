"""fq-variance-constant, prediction side for the corrected P2 (R1-derivation sec 8.8),
run and committed BEFORE any S1/S2/S6/S2g counting.
  - coincidence scan per set (exact integer keys on the (1, sqrt2, sqrt3) basis for
    R0, R1, S1, S6; epsilon-scan for S2, S2g), classified as: +-s pair, Z^2 shell
    (every member has k3 = 0, plus S1's axis points), other;
  - P2a decomposition for S2 (sublattice k3 = 0 vs off) and the Cauchy-Schwarz bound;
  - S2g = Lambda(L A) = A^{-1} Lambda(L_S2): constants, ratio, Pred0(B), Pred_H(B).
Writes predictions-p2.json.  Run:  python3 calculations/fq-variance-constant/predict_p2.py
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spectrum as sp  # noqa: E402
from predict import SETS, GP, BLOCKS0, BLOCKSH, extrapolate  # noqa: E402

SCAN_GAMMA = 100
rng = np.random.default_rng(20261027)
ALPHA = rng.uniform(-1.0, 1.0)
BETA = rng.uniform(0.5, 2.0)
A_S2G = np.array([[1.0, ALPHA], [0.0, BETA]])
RESULTS = []


def gate(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def exact_key(name, k):
    """Integer key of |s|^2 on the basis (1, sqrt2, sqrt3) (scaled to integers)."""
    k1, k2, k3 = k[:, 0].astype(np.int64), k[:, 1].astype(np.int64), k[:, 2].astype(np.int64)
    if name == "R0":                     # s = (k1 - k3, k2 + k3): |s|^2 integer
        return np.column_stack([(k1 - k3) ** 2 + (k2 + k3) ** 2])
    if name == "R1":                     # s = (k1 - k3, k2 + sqrt3 k3)
        return np.column_stack([(k1 - k3) ** 2 + k2 ** 2 + 3 * k3 ** 2, 2 * k2 * k3])
    if name == "S1":                     # |s|^2 = (k1^2+k2^2+5k3^2) - 2sqrt2 k1k3 + 2sqrt3 k2k3
        return np.column_stack([k1 ** 2 + k2 ** 2 + 5 * k3 ** 2, -2 * k1 * k3, 2 * k2 * k3])
    if name == "S6":                     # p = 99/100 + sqrt2/100, q = sqrt3; key = 10^4 |s|^2
        u = 100 * k1 - 99 * k3
        return np.column_stack([u ** 2 + 2 * k3 ** 2 + 10 ** 4 * (k2 ** 2 + 3 * k3 ** 2), -2 * u * k3, 2 * 10 ** 4 * k2 * k3])
    raise ValueError(name)


def classify(k, gid):
    """Per radius group: 'pm' (exactly {k, -k}), 'shell' (all members k3 = 0, or S1-type
    axis points (0,0,k3) together with k3 = 0 members), 'other'."""
    order = np.argsort(gid, kind="stable")
    g, kk = gid[order], k[order]
    starts = np.concatenate([[0], np.nonzero(np.diff(g))[0] + 1, [len(g)]])
    counts = {"single": 0, "pm": 0, "shell": 0, "other": 0}
    examples = []
    for a, b in zip(starts[:-1], starts[1:]):
        m = kk[a:b]
        if len(m) == 1:
            counts["single"] += 1
        elif len(m) == 2 and np.all(m[0] == -m[1]):
            counts["pm"] += 1
        elif np.all((m[:, 2] == 0) | ((m[:, 0] == 0) & (m[:, 1] == 0))):
            counts["shell"] += 1
        else:
            counts["other"] += 1
            if len(examples) < 5:
                examples.append(m.tolist()[:6])
    return counts, examples


def scan(name, p, q):
    k, s, c = sp.akkv_spectrum(p, q, SCAN_GAMMA)
    if name in ("R0", "R1", "S1", "S6"):
        key = exact_key(name, k)
        _, gid = np.unique(key, axis=0, return_inverse=True)
        gid = gid.ravel()
        how = "exact integer key"
    else:
        r2 = (s ** 2).sum(axis=1)
        o = np.argsort(r2)
        brk = np.concatenate([[True], np.diff(r2[o]) >= 1e-9])
        gid = np.empty(len(r2), int)
        gid[o] = np.cumsum(brk) - 1
        how = "epsilon-scan, | |s|^2 - |s'|^2 | < 1e-9"
    if name == "R0":
        # R0: different k can give the SAME s (rational L); those merge into one c_s,
        # so classify distinct s, keeping one representative k per s
        _, first = np.unique(np.round(s, 9), axis=0, return_index=True)
        k, gid = k[first], gid[first]
    counts, ex = classify(k, gid)
    print(f"  coincidence scan {name} (Gamma {SCAN_GAMMA}, {how}): {len(k)} spectrum points, radius groups {counts}")
    for e in ex:
        print(f"    'other' example (k vectors): {e}")
    return counts, ex


def p2a_S2(p, q, gams):
    print("\n==================== P2a decomposition (S2) ====================")
    parts = []
    for G in gams:
        k, s, c = sp.akkv_spectrum(p, q, G)
        sub = k[:, 2] == 0
        r = np.hypot(s[:, 0], s[:, 1])
        CHZ = (np.abs(c[sub]) ** 2 / r[sub] ** 3).sum() / (2 * math.pi ** 2)
        CHo = (np.abs(c[~sub]) ** 2 / r[~sub] ** 3).sum() / (2 * math.pi ** 2)
        gam, l, _ = sp.radial_groups(s[sub], c[sub])
        C0Z = (np.abs(l) ** 2 / gam ** 3).sum() / (2 * math.pi ** 2)
        gam, l, _ = sp.radial_groups(s[~sub], c[~sub])
        C0o = (np.abs(l) ** 2 / gam ** 3).sum() / (2 * math.pi ** 2)
        # Cauchy-Schwarz shell bound: sum_n n^{-3/2} r2(n) sum_shell |c|^2 / (2 pi^2)
        n = np.round((s[sub] ** 2).sum(axis=1)).astype(np.int64)
        un, inv, r2n = np.unique(n, return_inverse=True, return_counts=True)
        shell = np.zeros(len(un))
        np.add.at(shell, inv.ravel(), np.abs(c[sub]) ** 2)
        CS = (un.astype(float) ** -1.5 * r2n * shell).sum() / (2 * math.pi ** 2)
        gam, l, _ = sp.radial_groups(s, c)
        C0, CH = sp.constants(gam, l, s, c)
        bound = (2 * CHo + CS) / CH
        parts.append((C0Z, C0o, CHZ, CHo, CS, C0, CH))
        print(f"  Gamma={G}: C0^Z {C0Z:.8f}, C0^off {C0o:.8f}, C_H^Z {CHZ:.8f}, C_H^off {CHo:.8f}; "
              f"C0 {C0:.8f} (= C0^Z + C0^off: {abs(C0 - C0Z - C0o):.1e}), C_H {CH:.8f}")
        print(f"     off ratio C0^off/C_H^off = {C0o / CHo:.6f} (P2a(i): <= 2); C0^Z <= CS bound {CS:.8f}: {C0Z <= CS + 1e-15}; "
              f"C0/C_H = {C0 / CH:.6f} <= (2 C_H^off + CS)/C_H = {bound:.6f}: {C0 / CH <= bound + 1e-12}")
    C0o, CHo = parts[-1][1], parts[-1][3]
    gate("P2a(i) S2 off-sublattice ratio <= 2", C0o / CHo <= 2 + 1e-12, f"{C0o / CHo:.6f} at Gamma {gams[-1]}")
    gate("P2a(ii) S2 Cauchy-Schwarz", all(pt[0] <= pt[4] + 1e-15 for pt in parts), "C0^Z <= CS at every Gamma")
    return {"C0Z": parts[-1][0], "C0off": parts[-1][1], "CHZ": parts[-1][2], "CHoff": parts[-1][3], "CS": parts[-1][4]}


def s2g(p, q, gams):
    print("\n==================== S2g = A^{-1} Lambda(L_S2) ====================")
    At = A_S2G.T
    smin = np.linalg.svd(At, compute_uv=False).min()
    c0 = (1 + p + q) * np.linalg.det(A_S2G)
    print(f"  alpha = {ALPHA:.12f}, beta = {BETA:.12f} (seed 20261027); det A = {np.linalg.det(A_S2G):.12f}; "
          f"sigma_min(A^t) = {smin:.6f}; c0(S2g) = c0(S2) det A = {c0:.12f}")
    L2 = np.array([[1.0, 0.0], [0.0, 1.0], [-p, q]]) @ A_S2G
    fq = sp.fq
    M = fq.minors(L2)
    print(f"  minors of L A: {[round(m, 10) for m in M]} (all > 0 required): {all(m > 0 for m in M)}")
    C0s, CHs, tabs = [], [], {}
    gams_p = [G * smin for G in gams]
    for G, Gp_ in zip(gams, gams_p):
        k, s, c = sp.akkv_spectrum(p, q, G)
        s2 = s @ A_S2G          # A^t s, row-vector form
        r = np.hypot(s2[:, 0], s2[:, 1])
        keep = r <= Gp_          # complete inside |s'| <= sigma_min G
        # Lambda' = A^{-1} Lambda: mu'^ = det(A) (A^t)_* mu^, so c'_{A^t s} = det(A) c_s
        k, s2, c = k[keep], s2[keep], np.linalg.det(A_S2G) * c[keep]
        gam, l, mult = sp.radial_groups(s2, c)
        C0, CH = sp.constants(gam, l, s2, c)
        C0s.append(C0)
        CHs.append(CH)
        tabs[G] = (k, s2, c, gam, l, mult)
        print(f"  Gamma'={Gp_:.3f}: {len(s2)} spectrum points, {len(gam)} radii, max multiplicity {mult.max()}, "
              f"kappa {gam[0]:.9f}, C0 {C0:.8f}, C_H {CH:.8f}, ratio {C0 / CH:.6f}")
    C0i, CHi = extrapolate(gams_p, C0s), extrapolate(gams_p, CHs)
    g0, gH = abs(C0i - C0s[-1]) / C0i, abs(CHi - CHs[-1]) / CHi
    gate("P-e S2g", g0 <= 0.02 and gH <= 0.02, f"C0(inf) {C0i:.8f} (gap {g0:.2%}), C_H(inf) {CHi:.8f} (gap {gH:.2%})")
    k, s2, c, gam, l, mult = tabs[gams[-1]]
    # summation identity on the mapped points (checks the det A coefficient scaling)
    Ainv = np.linalg.inv(A_S2G)
    nA = np.linalg.norm(A_S2G, 2)
    worst = 0.0
    for sw in (1.0, 1.5):
        P = fq.akkv_points(np.array([[1.0, 0.0], [0.0, 1.0], [-p, q]]), 8 * sw * nA + 1) @ Ainv.T
        P = P[np.hypot(P[:, 0], P[:, 1]) <= 8 * sw]
        lhs = (np.exp(-math.pi * (P ** 2).sum(axis=1) / sw ** 2) / sw ** 2).sum()
        rhs = c0 + (c * np.exp(-math.pi * sw ** 2 * (s2 ** 2).sum(axis=1))).sum()
        worst = max(worst, abs(lhs - rhs.real) / lhs)
        print(f"    S2g identity s={sw}: LHS {lhs:.13f}, RHS {rhs.real:.13f}{rhs.imag:+.1e}i")
    gate("P-c S2g summation identity", worst <= 1e-10, f"rel err {worst:.2e}")
    # epsilon scan on the S2g radii
    r2 = (s2 ** 2).sum(axis=1)
    o = np.argsort(r2)
    brk = np.concatenate([[True], np.diff(r2[o]) >= 1e-9])
    gid = np.empty(len(r2), int)
    gid[o] = np.cumsum(brk) - 1
    sel = np.hypot(s2[:, 0], s2[:, 1]) <= SCAN_GAMMA * smin
    counts, ex = classify(k[sel], gid[sel])
    print(f"  coincidence scan S2g (|s'| <= {SCAN_GAMMA * smin:.2f}, epsilon-scan): radius groups {counts}")
    for e in ex:
        print(f"    'other' example (k vectors): {e}")
    gate("scan S2g only +-", counts["shell"] == 0 and counts["other"] == 0, f"{counts}")
    imc = np.abs(c.imag).max()
    print(f"  max |Im c_s| = {imc:.3e} (equality C0/C_H = 2 needs every c_s real)")
    gate("P2b S2g ratio <= 2", C0i / CHi <= 2 + 1e-9, f"C0/C_H = {C0i / CHi:.6f} (extrapolated), {C0s[-1] / CHs[-1]:.6f} at top Gamma'")
    p0, pH = {}, {}
    tail0, tailH = C0i - C0s[-1], CHi - CHs[-1]
    for R in BLOCKS0:
        pr, coh, dg = sp.pred_0(gam, l, R, GP, nsamp_per_unit=4 * GP)
        p0[str(int(R))] = pr + tail0
        print(f"    R={R:>6g}: Pred0 {pr + tail0:.8f}  (coherent {coh:.8f}, diagonal {dg:.8f})")
    for R in BLOCKSH:
        pH[str(int(R))] = sp.pred_H(s2, c, R) + tailH
        print(f"    R={R:>6g}: Pred_H {pH[str(int(R))]:.8f}")
    sel = np.nonzero(np.abs(l.real) >= 0.1)[0][:3]
    lem = [[float(gam[i]), float(l.real[i])] for i in sel]
    print("  Lemma 6.1 targets (gamma, l):", [(round(a, 12), round(b, 12)) for a, b in lem])
    return {"set": "S2g", "c0": c0, "alpha": ALPHA, "beta": BETA, "kappa": float(gam[0]),
            "C0_inf": C0i, "CH_inf": CHi, "ratio_inf": C0i / CHi, "pred0": p0, "predH": pH, "lemma61": lem,
            "scan": counts}


if __name__ == "__main__":
    t0 = time.time()
    out = {"scans": {}}
    print("==================== coincidence scans ====================")
    for name in ("R0", "R1", "S1", "S2", "S6"):
        p, q = SETS[name]
        counts, ex = scan(name, p, q)
        out["scans"][name] = {"counts": counts, "examples": ex}
        if name == "S2":
            gate("scan S2 only +- and Z^2 shells", counts["other"] == 0, f"{counts}")
    p, q = SETS["S2"]
    out["P2a_S2"] = p2a_S2(p, q, (50, 100, 200))
    out["S2g"] = s2g(p, q, (50, 100, 200))
    json.dump(out, open(os.path.join(HERE, "predictions-p2.json"), "w"), indent=1, default=float)
    print("\n== SUMMARY ==")
    for n, ok in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {n}")
    print(f"  wall {time.time() - t0:.0f}s")

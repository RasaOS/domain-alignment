"""validate-survivor: independent reproduction of the fix-forward #21 survivor P4c-e1-T1 (validator-2, item #26, R1).

EVERY CONFIGURATION IS A MODIFICATION, NOT CANON (R1-derivation Part 3), as in the record.

Built from the README 'Fix-forward (#21)' text only. fixforward_modifications.py, fixforward_check.py and
sector_modifications.py are not imported. The scoring, data and closed-form C7 direction (J - 1)/sqrt6 come
from this topic's validator script validate_modifications.py (validator-2's own code, item #18).

Reading of the record:
  m_D = D_F + r H*,  H* = (J - 1)/sqrt6;  pin n = |5>;  y = 1/M = sinh t
  N(y) = m_D (1 - y P_n) m_D^T
  T1 (type-I): m_nu = N(y), masses |eig|.  E2: H_nu = N(y) as mass-squared, admissible only if PSD.
  e1: U_e = 1 with the e, mu, tau rows on flavor points chosen by a row labelling (record: |5>, |1>, |2>).
  Spectrum-consistent columns: m1 < m2, m3 above both (NO) or below both (IO).
  chi2_4 = chi2_ang (ruling F, asymmetric sigma) + ((R - b_R)/sigma_R)^2, R = dm21/|dm3l|.
  D = max_k (distance outside the 3sigma range)_k / sigma_k on that side.
Routes that differ from the calculator's: a direct evaluation at the record point; a fresh global search over
(r, t) with differential evolution + multistart Nelder-Mead over every row labelling and both orderings; a local
fine grid that measures the island; an E2 check at the same point and an E2 search on its PSD region y <= 1.
"""
import itertools
import math
import os
import sys

import numpy as np
from scipy import optimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_modifications as vm  # noqa: E402  (validator-2's own item #18 script)

KAPPA = 0.24
D = vm.DF(KAPPA)
H = vm.J1
PIN = 2                       # flavor point |5> is index 2 of (1, 2, 5)
PT = {0: "|1>", 1: "|2>", 2: "|5>"}
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def N(r, y):
    mD = D + r * H
    Pn = np.zeros((3, 3)); Pn[PIN, PIN] = 1
    return mD @ (np.eye(3) - y * Pn) @ mD.T


def spectrum(r, y, reading):
    w, V = np.linalg.eigh(N(r, y))
    if reading == "T1":
        m = np.abs(w)
    else:                                   # E2: mass-squared, PSD required
        if w.min() < -1e-12 * abs(w).max():
            return None
        m = np.sqrt(np.clip(w, 0, None))
    return m, V


def label(m, V, ordering):
    """spectrum-consistent columns: NO = ascending; IO = (m1 < m2 the two heavier, m3 the lightest)."""
    o = np.argsort(m)
    if ordering == "NO":
        cols = [o[0], o[1], o[2]]
    else:
        cols = [o[1], o[2], o[0]]
    return m[cols], V[:, cols]


def observe(r, y, rows, ordering, reading):
    s = spectrum(r, y, reading)
    if s is None:
        return None
    m, V = label(*s, ordering)
    U = V[list(rows), :]                    # U = U_e^dag U_nu with U_e = permutation putting e, mu, tau on `rows`
    t12, t13, t23 = vm.angles(U)
    d21 = m[1] ** 2 - m[0] ** 2
    d3 = abs(m[2] ** 2 - (m[0] ** 2 if ordering == "NO" else m[1] ** 2))
    J = float(np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])))
    return dict(t12=t12, t13=t13, t23=t23, R=d21 / d3 if d3 > 0 else np.inf), m, J


def chi2_4(o, ordering):
    return vm.chi2(o, f"IC24 {ordering}")[0]


def box_D(o, ordering):
    row = vm.NU[f"IC24 {ordering}"]
    worst = 0.0
    for a in ("t12", "t13", "t23"):
        t, x = row[a], o[a]
        if x < t["lo"]:
            worst = max(worst, (t["lo"] - x) / t["dn"])
        elif x > t["hi"]:
            worst = max(worst, (x - t["hi"]) / t["up"])
    b, s = row["R"]
    worst = max(worst, max(0.0, abs(o["R"] - b) - 3 * s) / s)
    return worst


def objective(x, rows, ordering, reading):
    r, t = x
    res = observe(r, math.sinh(t), rows, ordering, reading)
    if res is None:
        return 1e12
    o, _, _ = res
    return chi2_4(o, ordering) if np.isfinite(o["R"]) else 1e12


def search(rows, ordering, reading, tbounds, seed):
    f = lambda x: objective(x, rows, ordering, reading)
    de = optimize.differential_evolution(f, [(-5, 5), tbounds], seed=seed, tol=1e-10, maxiter=400, popsize=25,
                                         polish=False)
    rng = np.random.default_rng(seed)
    starts = [de.x] + [np.array([rng.uniform(-5, 5), rng.uniform(*tbounds)]) for _ in range(24)]
    best = (np.inf, None)
    for s in starts:
        r = optimize.minimize(f, s, method="Nelder-Mead", bounds=[(-5, 5), tbounds],
                              options={"xatol": 1e-11, "fatol": 1e-12, "maxiter": 20000})
        if r.fun < best[0]:
            best = (r.fun, r.x)
    return best


def main():
    print("validate P4c-e1-T1 (validator-2, item #26): own code, record-only; MODIFICATION, NOT CANON")
    print(f"IC24 NO R target {vm.NU['IC24 NO']['R'][0]:.6f} +- {vm.NU['IC24 NO']['R'][1]:.6f}")
    # gates
    rng = np.random.default_rng(2626)
    dev = 0.0
    for _ in range(50):
        r, y = rng.uniform(-5, 5), rng.uniform(-3, 3)
        w1, V1 = np.linalg.eigh(N(r, y))
        dev = max(dev, np.abs(N(r, y) - V1 @ np.diag(w1) @ V1.T).max(), np.abs(N(r, y) - N(r, y).T).max())
    gate("S1 N(y) real symmetric, eigen-decomposition reconstructs it", dev < 1e-11, f"{dev:.1e}")
    w0 = np.linalg.eigvalsh(N(1.3, 0.0))
    mD = D + 1.3 * H
    gate("S2 y = 0: N = m_D m_D^T (PSD)", w0.min() > 0 and np.allclose(N(1.3, 0.0), mD @ mD.T), f"min eig {w0.min():.3e}")
    # PSD <=> y <= 1 when m_D is invertible: N = m_D diag-like (1 - y P) m_D^T is congruent to 1 - y P_n
    mis = 0
    for _ in range(4000):
        r, y = rng.uniform(-5, 5), rng.uniform(-3, 3)
        if abs(np.linalg.det(D + r * H)) < 1e-6:
            continue
        psd = np.linalg.eigvalsh(N(r, y)).min() >= -1e-12 * np.abs(np.linalg.eigvalsh(N(r, y))).max()
        mis += psd != (y <= 1)
    gate("S3 Sylvester: N(y) PSD <=> y <= 1 (congruent to 1 - y P_n)", mis == 0, f"{mis} mismatches / 4000")
    # labelling gate: a NuFIT-bfp U recovered through observe's row/column handling
    t = [vm.NU["IC24 NO"][k]["b"] for k in ("t12", "t13", "t23")]
    c, s = np.cos(np.radians(t)), np.sin(np.radians(t))
    U0 = (np.array([[1, 0, 0], [0, c[2], s[2]], [0, -s[2], c[2]]]) @ np.array([[c[1], 0, s[1]], [0, 1, 0], [-s[1], 0, c[1]]])
          @ np.array([[c[0], s[0], 0], [-s[0], c[0], 0], [0, 0, 1]]))
    perm = [2, 0, 1]
    V = np.empty((3, 3)); V[perm, :] = U0                  # rows scrambled onto points
    back = vm.angles(V[perm, :])
    gate("S4 row labelling round trip on NuFIT bfp U", np.allclose(back, t, atol=1e-10), f"{np.round(back, 6)}")

    # 1. direct evaluation at the record point
    r0, t0 = 2.7217475, 1.9408967
    y0 = math.sinh(t0)
    rows0 = (2, 0, 1)                      # e, mu, tau on |5>, |1>, |2>
    o, m, J = observe(r0, y0, rows0, "NO", "T1")
    c4 = chi2_4(o, "NO")
    print(f"\n[1] record point (r, t) = ({r0}, {t0}), y = 1/M = sinh t = {y0:.6f}; rows e,mu,tau on |5>,|1>,|2>; T1; NO")
    print(f"    angles t12/t13/t23 = {o['t12']:.4f}/{o['t13']:.4f}/{o['t23']:.4f} deg; R = {o['R']:.5f}")
    print(f"    m1:m2:m3 = {m[0]:.4f} : {m[1]:.4f} : {m[2]:.4f}; m_lightest/m_heaviest = {m[0] / m[2]:.5f}; J = {J:.1e}")
    print(f"    chi2_4 = {c4:.4f} (dof 2), log10 p_loc = {vm.log10_p(c4, 2):.4f}; D4 = {box_D(o, 'NO'):.4f}; "
          f"IC19 NO chi2_4 = {vm.chi2(o, 'IC19 NO')[0]:.4f}")
    wN = np.linalg.eigvalsh(N(r0, y0))
    print(f"    eig N(y) = {np.round(wN, 6)}: E2 reading at this point is {'PSD' if wN.min() >= 0 else 'INDEFINITE'} "
          f"(y = {y0:.4f} > 1: 1 - y P_5 has entry {1 - y0:.4f})")
    MRinv = np.eye(3); MRinv[PIN, PIN] = 1 - y0
    print(f"    type-I M_R^-1 = 1 - y P_5 = diag{tuple(np.round(np.diag(MRinv), 6))}")
    o2 = observe(r0, y0, rows0, "NO", "E2")
    print(f"    E2 at this point: {'inadmissible (indefinite)' if o2 is None else o2[0]}")
    # same eigenvectors -> same angles; compare to E2 reading with sqrt|eig| (what a silent sqrt would give)
    w, Vv = np.linalg.eigh(N(r0, y0))
    m_e2 = np.sqrt(np.abs(w))
    m_l, V_l = label(m_e2, Vv, "NO")
    oo = vm.angles(V_l[list(rows0), :])
    print(f"    E2 with silent sqrt|eig| (not admissible, shown for the difference): angles {np.round(oo, 4)}, "
          f"masses {np.round(m_l, 4)}, R = {(m_l[1]**2 - m_l[0]**2) / (m_l[2]**2 - m_l[0]**2):.5f}")

    # 2. island: local fine grid
    rr = np.linspace(r0 - 0.02, r0 + 0.02, 401)
    tt = np.linspace(t0 - 0.02, t0 + 0.02, 401)
    inbox, cmin = 0, (np.inf, None)
    for a in rr:
        for b in tt:
            res = observe(a, math.sinh(b), rows0, "NO", "T1")
            oo_, _, _ = res
            d = box_D(oo_, "NO")
            inbox += d == 0
            c = chi2_4(oo_, "NO")
            if c < cmin[0]:
                cmin = (c, (a, b))
    print(f"\n[2] island: 401 x 401 grid on r +- 0.02, t +- 0.02 (step 1e-4): {inbox} of {rr.size * tt.size} points in the D4 box; "
          f"grid min chi2_4 {cmin[0]:.4f} at {np.round(cmin[1], 6).tolist()}")
    rmin = optimize.minimize(lambda x: objective(x, rows0, "NO", "T1"), [r0, t0], method="Nelder-Mead",
                             options={"xatol": 1e-12, "fatol": 1e-13, "maxiter": 20000})
    o3, m3, _ = observe(rmin.x[0], math.sinh(rmin.x[1]), rows0, "NO", "T1")
    print(f"    local polish from the record point: chi2_4 {rmin.fun:.4f} at (r, t) = {np.round(rmin.x, 7).tolist()}; "
          f"angles {o3['t12']:.4f}/{o3['t13']:.4f}/{o3['t23']:.4f}, R {o3['R']:.5f}, m {np.round(m3, 4).tolist()}")

    # 3. fresh global search: every row labelling x NO/IO, T1 (t in [-6, 6] covers y in +-201) and E2 (y <= 1)
    print("\n[3] fresh search, r in [-5, 5]: every e-row labelling x {NO, IO}; T1 over t in [-6, 6], E2 over t in [-6, asinh 1]")
    results = []
    for reading, tb in (("T1", (-6.0, 6.0)), ("E2", (-6.0, math.asinh(1.0)))):
        for k, rows in enumerate(itertools.permutations(range(3))):
            for ordering in ("NO", "IO"):
                c, x = search(rows, ordering, reading, tb, seed=260 + k + (10 if ordering == "IO" else 0) + (100 if reading == "E2" else 0))
                res = observe(x[0], math.sinh(x[1]), rows, ordering, reading)
                if res is None:
                    continue
                o4, m4, _ = res
                d4 = box_D(o4, ordering)
                results.append((c, reading, rows, ordering, x, o4, d4, m4))
                print(f"    {reading} rows {''.join(PT[i] for i in rows)} {ordering}: min chi2_4 {c:.4f} at (r, t) = "
                      f"{np.round(x, 6).tolist()}; D4 {d4:.3f}; angles {o4['t12']:.2f}/{o4['t13']:.2f}/{o4['t23']:.2f} R {o4['R']:.5f}")
    for reading in ("T1", "E2"):
        sub = sorted([q for q in results if q[1] == reading], key=lambda q: q[0])
        b = sub[0]
        inside = [f"{''.join(PT[i] for i in q[2])} {q[3]}" for q in sub if q[6] == 0]
        print(f"  RESULT {reading}: best chi2_4 {b[0]:.4f} ({''.join(PT[i] for i in b[2])} {b[3]}), D4 {b[6]:.3f}; "
              f"configurations with D4 = 0: {inside}")

    # 4. the E2 (PSD) best point found in [3]: direct evaluation and island
    for q in sorted([q for q in results if q[1] == "E2"], key=lambda q: q[0])[:1]:
        c, _, rows, ordering, x, _, _, _ = q
        y = math.sinh(x[1])
        w = np.linalg.eigvalsh(N(x[0], y))
        o5, m5, J5 = observe(x[0], y, rows, ordering, "E2")
        print(f"\n[4] E2 best: rows {''.join(PT[i] for i in rows)} {ordering}, (r, t) = {x.tolist()}, y = {y:.6f} (<= 1: {y <= 1})")
        print(f"    eig N(y) = {np.round(w, 6)} (PSD: {bool(w.min() >= 0)}); masses sqrt(eig) m1:m2:m3 = "
              f"{m5[0]:.4f} : {m5[1]:.4f} : {m5[2]:.4f}; J = {J5:.1e}")
        print(f"    angles {o5['t12']:.4f}/{o5['t13']:.4f}/{o5['t23']:.4f}; R {o5['R']:.5f}; chi2_4 {chi2_4(o5, ordering):.4f} "
              f"(dof 2) log10 p_loc {vm.log10_p(chi2_4(o5, ordering), 2):.4f}; D4 {box_D(o5, ordering):.4f}; "
              f"IC19 {ordering} chi2_4 {vm.chi2(o5, 'IC19 ' + ordering)[0]:.4f}")
        ot = observe(x[0], y, rows, ordering, "T1")
        print(f"    same point under T1 (|eig|): angles {ot[0]['t12']:.4f}/{ot[0]['t13']:.4f}/{ot[0]['t23']:.4f}, R {ot[0]['R']:.5f}, "
              f"chi2_4 {chi2_4(ot[0], ordering):.4f}")
        rr = np.linspace(x[0] - 0.02, x[0] + 0.02, 401)
        tt = np.linspace(x[1] - 0.02, x[1] + 0.02, 401)
        nin = sum(box_D(observe(a, math.sinh(b), rows, ordering, "E2")[0], ordering) == 0
                  for a in rr for b in tt if observe(a, math.sinh(b), rows, ordering, "E2") is not None)
        print(f"    island: {nin} of {rr.size * tt.size} points of the r +- 0.02, t +- 0.02 grid (step 1e-4) in the D4 box")
    print("\nVALIDATOR GATE SUMMARY:", "ALL PASS" if not FAILS else "FAIL " + ", ".join(FAILS))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    raise SystemExit(main())

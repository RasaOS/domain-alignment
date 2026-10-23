#!/usr/bin/env python3
"""theta23-majorana-phase -- T2 QUESTION (R1-T2, candidate D2), item #15.

Question, null and refutation as written before the run in README.md section
"T2 question -- written before the run". Gate: majorana_gate.py / run-2026-10-23.txt (passed);
this script re-checks its helper library (majorana_lib.py) against the GL/HS gate first.

PART 0  helper re-validation (GL hep-ph/0305309 Eqs.4,13,21,22; refl_rho = 0 on the BMV form)
PART 1  (a)-(c) at eps -> 0: frame freedom left on the degenerate nu2-nu3 pair by H_nu vs m_nu, and whether the
        m_nu-allowed direction moves theta23 (vs relative Majorana phase / CP parity); reflection case; R2a.
PART 2  (d) the reflection-odd breaking the NuFIT 6.0 data require: size rho, orientation, theta23 vs delta split,
        vs m_lightest and CP parities.
PART 3  (d) null: random reflection-odd breaking of matched norm on a reflection seed; (b) the one data-fixed
        reflection-odd direction (tau Yukawa: m -> E m E, E = diag(1,1,e^-eta), exact constant-P flow of gate B).
PART 4  (e) what is scorable without theta23 input: delta = +-90 vs data; |m_ee| discrete set.

Inputs (relayed, not fetched here): NuFIT 6.0 Table 1 central values, as transcribed by the paper crew
(analysis/data/nufit6_central.csv, flavor-paper worktree); theta23 3-sigma ranges as read by the paper crew
(quoted in calculations/theta23-rg-running/README.md); Sum m_nu bound 0.12 eV (LCDM, as relayed in T0).
Deterministic: numpy rng seed 20261023.
"""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize, brentq

from majorana_lib import S, takagi, pdg_params, pdg_U, bmv, rephase, odd_part, refl_rho, odd_fractions

rng = np.random.default_rng(20261023)
D2R = np.pi / 180
FAILS = []

# NuFIT 6.0 central values (paper-crew transcription; dm21 1e-5, dm3l 1e-3 eV^2; dm3l = dm31 NO / dm32 IO)
NUFIT = [
    # label,       ordering, th12,  th13, th23, delta, dm21,  dm3l,   3-sigma th23 range (paper crew)
    ("NO IC19", "NO", 33.68, 8.52, 48.5, 177, 7.49, 2.534, (41.0, 50.5)),
    ("NO IC24", "NO", 33.68, 8.56, 43.3, 212, 7.49, 2.513, (41.3, 49.9)),
    ("IO IC19", "IO", 33.68, 8.58, 48.6, 285, 7.49, -2.510, (41.4, 50.6)),
    ("IO IC24", "IO", 33.68, 8.59, 47.9, 274, 7.49, -2.484, (41.5, 49.8)),
]
SUM_BOUND = 0.12
ML_GRID = [0.0, 0.001, 0.005, 0.01, 0.02, 0.03, 0.05]
PATTERNS = [(0.0, 0.0), (np.pi, 0.0), (0.0, np.pi), (np.pi, np.pi)]  # (alpha21, alpha31): trivial CP parities


def check(name, value, tol, cmp="lt"):
    ok = (value < tol) if cmp == "lt" else (value > tol)
    if not ok:
        FAILS.append(name)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {value:.3e} (need {'<' if cmp == 'lt' else '>'} {tol:g})")


def masses(order, ml, dm21, dm3l):
    dm21, dm3l = dm21 * 1e-5, dm3l * 1e-3
    if order == "NO":
        return np.array([ml, np.sqrt(ml**2 + dm21), np.sqrt(ml**2 + dm3l)])
    m3 = ml
    m2 = np.sqrt(ml**2 - dm3l)  # dm32 < 0
    return np.array([np.sqrt(m2**2 - dm21), m2, m3])


def build_m(U, m):
    """GL Eq.(8) inverted: U^T m U = diag(m)  =>  m_nu = U* diag(m) U^dag."""
    return U.conj() @ np.diag(m) @ U.conj().T


def angles_deg(M, order="NO"):
    """Takagi columns come mass-ascending; relabel to physical nu1,nu2,nu3 (IO: m3 < m1 < m2)."""
    U, m = takagi(M)
    if order == "IO":
        perm = [1, 2, 0]
        U, m = U[:, perm], m[perm]
    p = pdg_params(U)
    return dict(th12=p["th12"] / D2R, th13=p["th13"] / D2R, th23=p["th23"] / D2R,
                delta=(p["delta"] / D2R) % 360, a21=p["a21"], a31=p["a31"], m=m)


def ang_dist(a, b):
    return abs((a - b + 180) % 360 - 180)


# =====================================================================================
print("=" * 88)
print("PART 0: helper re-validation (majorana_lib vs the GL/HS gate)")
print("=" * 88)
w = dict(mod=0, th23=0, s13cd=0, X=0, maj=0, rho=0)
for _ in range(200):
    a, b = rng.normal(size=2)
    r, s = rng.normal(size=2) + 1j * rng.normal(size=2)
    M = bmv(a, b, r, s)
    U, m = takagi(M)
    A = np.abs(U)
    p = pdg_params(U)
    X = U.conj().T @ S @ U.conj()
    w["mod"] = max(w["mod"], np.abs(A[1] - A[2]).max())
    w["th23"] = max(w["th23"], abs(p["th23"] / D2R - 45))
    w["s13cd"] = max(w["s13cd"], abs(np.sin(p["th13"]) * p["cd"]))
    w["X"] = max(w["X"], np.abs(X - np.diag(np.sign(np.real(np.diag(X))))).max())
    w["maj"] = max(w["maj"], *(min(abs((x - c + np.pi) % (2 * np.pi) - np.pi) for c in (0, np.pi))
                               for x in (p["a21"], p["a31"])))
    Mr = rephase(M, rng.uniform(-np.pi, np.pi, 3))  # hide the reflection basis
    w["rho"] = max(w["rho"], refl_rho(Mr, rng, nstart=6)[0])
Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
rho_gen = refl_rho(Z + Z.T, rng)[0]
check("GL Eq.(4) max| |U_mu j|-|U_tau j| |", w["mod"], 1e-10)
check("GL Eq.(21) max|theta23-45| (deg)", w["th23"], 1e-8)
check("GL Eq.(22) max|s13 cos delta|", w["s13cd"], 1e-9)
check("GL Eq.(13) X = diag(+-1) residual", w["X"], 1e-10)
check("Majorana phases in {0,pi} (rad)", w["maj"], 1e-6)
check("refl_rho on randomly rephased BMV matrices (max)", w["rho"], 1e-7)
check("refl_rho on a generic complex-symmetric matrix", rho_gen, 1e-2, cmp="gt")

# =====================================================================================
print()
print("=" * 88)
print("PART 1: (a)-(c) at eps -> 0. Frame freedom left by H_nu vs m_nu; does the m_nu-allowed direction move th23?")
print("=" * 88)


def u3_basis():
    B = []
    for j in range(3):
        E = np.zeros((3, 3), complex); E[j, j] = 1j; B.append(E)
    for j, k in [(0, 1), (0, 2), (1, 2)]:
        E = np.zeros((3, 3), complex); E[j, k], E[k, j] = 1, -1; B.append(E)
        E = np.zeros((3, 3), complex); E[j, k], E[k, j] = 1j, 1j; B.append(E)
    return B


BASIS = u3_basis()


def null_gens(D, kind):
    """real null space of G -> [G, D^2] (kind 'H') or G^T D + D G (kind 'm'), G in u(3)."""
    cols = []
    for G in BASIS:
        L = G @ D @ D - D @ D @ G if kind == "H" else G.T @ D + D @ G
        cols.append(np.concatenate([L.real.ravel(), L.imag.ravel()]))
    A = np.array(cols).T
    u, sv, vt = np.linalg.svd(A)
    tol = 1e-10 * max(sv.max(), 1e-300)
    rank = int((sv > tol).sum())
    ns = vt[rank:]
    return [sum(c * G for c, G in zip(v, BASIS)) for v in ns]


def block_gens(gens, pair):
    """null generators acting inside the pair block (zero outside it)."""
    i, j = pair
    k = 3 - i - j
    out = []
    for G in gens:
        if np.abs(G[k, :]).max() < 1e-9 and np.abs(G[:, k]).max() < 1e-9:
            out.append(G)
    return out


def dangles(U, G, h=1e-6):
    pp = pdg_params(U @ expm(h * G))
    pm = pdg_params(U @ expm(-h * G))
    return {k: (pp[k] - pm[k]) / (2 * h) for k in ("th12", "th13", "th23")}  # rad per rad = deg per deg


label, order, th12, th13, th23, dl, dm21, dm3l, rng3 = NUFIT[0]
m_lift = masses(order, 0.01, dm21, dm3l)
for pair, pname in [((1, 2), "nu2-nu3 (E, atmospheric)"), ((0, 1), "nu1-nu2 (R2a, solar)")]:
    print(f"\n  pair {pname}; data U = NuFIT {label} angles, delta {dl}; m_lightest 0.01 eV")
    Dl = np.diag(m_lift)
    md = m_lift.copy()
    md[pair[1]] = md[pair[0]]  # eps -> 0: degenerate pair at the lower mass
    Dd = np.diag(md)
    for kind in ("H", "m"):
        gl = null_gens(Dl, kind)
        gd = null_gens(Dd, kind)
        print(f"    {'H_nu = m m^dag' if kind == 'H' else 'm_nu (Takagi)':16s}: dim of residual frame freedom "
              f"lifted {len(gl)}, degenerate {len(gd)}; inside the pair block (degenerate): {len(block_gens(gd, pair))}")
    # H_nu-allowed directions inside the degenerate block: the obstruction
    U0 = pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R)
    gH = block_gens(null_gens(Dd, "H"), pair)
    worst = max(abs(dangles(U0, G)["th23" if pair == (1, 2) else "th12"]) for G in gH)
    print(f"    H_nu block directions: max |d th{'23' if pair == (1, 2) else '12'}/d phi| = {worst:.4f} deg/deg (free: the obstruction)")
    print(f"    m_nu-allowed direction vs relative Majorana phase psi = a_j - a_i of the pair (psi 0 = same CP parity):")
    print(f"      {'psi(deg)':>8s} {'dth12':>9s} {'dth13':>9s} {'dth23':>9s}   (deg per deg of the residual rotation)")
    for psi_deg in [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330]:
        psi = psi_deg * D2R
        a = [0.0, 0.0, 0.0]
        a[pair[1]] = psi  # Majorana factor on the pair's second column
        U = pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, a[1], a[2]) if pair == (1, 2) else \
            pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, psi, 0.0)
        gm = block_gens(null_gens(Dd, "m"), pair)
        assert len(gm) == 1
        d = dangles(U, gm[0])
        print(f"      {psi_deg:8d} {d['th12']:+9.4f} {d['th13']:+9.4f} {d['th23']:+9.4f}")

# reflection-symmetric seed, degenerate pair: does the m_nu-allowed direction preserve the reflection?
print("\n  reflection seed (th23 = 45, delta = +90, th12/th13 data), degenerate pair, each CP-parity pattern:")
print(f"    {'pair':8s} {'(a21,a31)/pi':12s} {'X diag':16s} {'|XG-GX|':>9s} {'max|th23-45| on phi in [0,pi]':>30s} {'th13 range':>16s}")
refl_summary = {}
for pair in [(1, 2), (0, 1)]:
    md = m_lift.copy()
    md[pair[1]] = md[pair[0]]
    Dd = np.diag(md)
    gm = block_gens(null_gens(Dd, "m"), pair)[0]
    for a21, a31 in PATTERNS:
        U = pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, 90 * D2R, a21, a31)
        M = build_m(U, md)
        rho, x, Mp = refl_rho(M, rng)
        Up = np.diag(np.exp(-1j * x)) @ U  # U' = D* U puts m in its reflection basis
        X = Up.conj().T @ S @ Up.conj()
        Xd = np.real(np.diag(X))
        comm = np.abs(X @ gm - gm @ X).max()
        devs, t13 = [], []
        for ph in np.linspace(0, np.pi, 181):
            p = pdg_params(Up @ expm(ph * gm))
            devs.append(abs(p["th23"] / D2R - 45))
            t13.append(p["th13"] / D2R)
        refl_summary[(pair, a21, a31)] = (comm, max(devs))
        print(f"    nu{pair[0]+1}-nu{pair[1]+1}  ({a21/np.pi:.0f},{a31/np.pi:.0f})        "
              f"{np.array2string(np.round(Xd, 6), precision=0):16s} {comm:9.2e} {max(devs):30.3e} "
              f"{min(t13):7.3f}-{max(t13):7.3f}   rho {rho:.1e}")

# =====================================================================================
print()
print("=" * 88)
print("PART 2: (d) reflection-odd breaking required by NuFIT 6.0: rho = min_D ||odd(DmD)|| / ||m||")
print("=" * 88)
print("  odd-structure fractions: [Im m_ee, Im m_mutau, m_mumu - m_tautau*, m_emu - m_etau*]")
REQ = {}
INV = []
CONT = []
for label, order, th12, th13, th23, dl, dm21, dm3l, rng3 in NUFIT:
    dnear = 90 if ang_dist(dl, 90) < ang_dist(dl, 270) else 270
    print(f"\n  {label}: th23 {th23}, delta {dl} (nearest reflection value {dnear}); |th23-45| {abs(th23-45):.1f}, "
          f"|delta-{dnear}| {ang_dist(dl, dnear):.0f}")
    print(f"    {'m_l':>6s} {'Sum':>6s} {'rho(0,0)':>9s} {'rho(pi,0)':>9s} {'rho(0,pi)':>9s} {'rho(pi,pi)':>10s}"
          f" {'rho_min':>8s} {'a21*,a31*/pi':>13s} {'rho_th23':>9s} {'rho_delta':>9s}  fractions at rho_min")
    for ml in ML_GRID:
        m = masses(order, ml, dm21, dm3l)
        rows = []
        for a21, a31 in PATTERNS:
            rows.append(refl_rho(build_m(pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, a21, a31), m), rng)[0])
        rt = min(refl_rho(build_m(pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dnear * D2R, a21, a31), m), rng)[0]
                 for a21, a31 in PATTERNS)
        rd = min(refl_rho(build_m(pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, dl * D2R, a21, a31), m), rng)[0]
                 for a21, a31 in PATTERNS)

        def fa(al):
            return refl_rho(build_m(pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, al[0], al[1]), m),
                            rng, nstart=3)[0]
        best = None
        for start in [(0, 0), (np.pi, 0), (0, np.pi), (np.pi, np.pi), tuple(rng.uniform(-np.pi, np.pi, 2)),
                      tuple(rng.uniform(-np.pi, np.pi, 2))]:
            r = minimize(fa, np.array(start, float), method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-12))
            if best is None or r.fun < best.fun:
                best = r
        a_star = ((best.x + np.pi) % (2 * np.pi) - np.pi)
        rho_min, x, Mp = refl_rho(build_m(pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, *a_star), m), rng, 24)
        fr = odd_fractions(odd_part(Mp))
        REQ[(label, ml)] = dict(rho=rho_min, a=a_star, rows=rows, m=m)
        CONT.append(rho_min - min(rows))
        if ml == 0.0:  # massless state's Majorana phase is unphysical: rho must not depend on it
            pairs = [(0, 3), (1, 2)] if order == "NO" else [(0, 2), (1, 3)]
            INV.append(max(abs(rows[i] - rows[j]) / rows[i] for i, j in pairs))
        print(f"    {ml:6.3f} {m.sum():6.3f} {rows[0]:9.4f} {rows[1]:9.4f} {rows[2]:9.4f} {rows[3]:10.4f}"
              f" {rho_min:8.4f} {a_star[0]/np.pi:+6.3f},{a_star[1]/np.pi:+6.3f} {rt:9.4f} {rd:9.4f}  "
              f"[{fr[0]:.3f} {fr[1]:.3f} {fr[2]:.3f} {fr[3]:.3f}]" + ("" if m.sum() <= SUM_BOUND else "  (Sum > 0.12)"))

print()
check("rephasing-minimizer consistency: at m_l = 0, rho independent of the massless phase (max rel diff)",
      max(INV), 1e-4)
check("continuous alpha minimum <= best trivial-parity row: max(rho_min - min rows)", max(CONT), 1e-6)

# =====================================================================================
print()
print("=" * 88)
print("PART 3a: (d) NULL. Reflection seed + random reflection-odd dm of matched norm (rho = rho_min of PART 2)")
print("=" * 88)
NNULL = 4000
print(f"  seed: data masses, th12, th13; th23 = 45; delta = +90 or -90; each CP-parity pattern; {NNULL} draws each")
print("  dm: Gaussian complex-symmetric Z projected to its odd part in the seed's reflection basis, ||dm|| = rho ||m||")
NULLRES = {}
for label, order, th12, th13, th23, dl, dm21, dm3l, rng3 in NUFIT:
    upper = th23 > 45
    for ml in [0.0, 0.01, 0.03]:
        m = masses(order, ml, dm21, dm3l)
        rho_req = REQ[(label, ml)]["rho"]
        tot = dict(oct=0, in3=0, n=0, cos=0, dlt30=0)
        per = []
        for a21, a31 in PATTERNS:
            for sgn in (+1, -1):
                M0 = build_m(pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, sgn * 90 * D2R, a21, a31), m)
                _r, x, Mr = refl_rho(M0, rng)
                nrm = np.linalg.norm(Mr)
                o = i3 = cs = d30 = 0
                for _ in range(NNULL):
                    Zr = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
                    O = odd_part(Zr + Zr.T)
                    O *= rho_req * nrm / np.linalg.norm(O)
                    ang = angles_deg(Mr + O, order)
                    o += (ang["th23"] > 45) == upper
                    i3 += rng3[0] <= ang["th23"] <= rng3[1]
                    cs += np.sign(np.cos(ang["delta"] * D2R)) == np.sign(np.cos(dl * D2R))
                    d30 += ang_dist(ang["delta"], dl) <= 30
                per.append(o / NNULL)
                tot["oct"] += o; tot["in3"] += i3; tot["cos"] += cs; tot["dlt30"] += d30; tot["n"] += NNULL
        NULLRES[(label, ml)] = tot
        print(f"  {label} m_l {ml:.2f} rho {rho_req:.4f}: P(measured octant) {tot['oct']/tot['n']:.3f} "
              f"[per pattern/sign {min(per):.3f}-{max(per):.3f}] | P(th23 in 3sig) {tot['in3']/tot['n']:.3f} | "
              f"P(sign cos delta = data) {tot['cos']/tot['n']:.3f} | P(|delta-data| <= 30) {tot['dlt30']/tot['n']:.3f}")

print()
print("=" * 88)
print("PART 3b: (b) the data-fixed reflection-odd direction: tau-Yukawa splitting m -> E m E, E = diag(1,1,e^-eta)")
print("=" * 88)
print("  reflection seed (th23 45, delta +-90, data th12/th13/masses); eta sign is the model's (C x log scale) choice")
print(f"  {'variant':8s} {'m_l':>5s} {'(a21,a31)/pi':>12s} {'delta0':>6s} {'sgn(th23-45) eta>0':>18s} {'eta<0':>6s}"
      f" {'eta to data th23':>16s} {'delta there':>11s} {'th13 there':>10s} {'r_dm2 drift':>11s} {'overlap w/ req':>14s}")
PROBE = []
for label, order, th12, th13, th23, dl, dm21, dm3l, rng3 in NUFIT:
    for ml in [0.0, 0.01, 0.03]:
        m = masses(order, ml, dm21, dm3l)
        rdm0 = (m[1] ** 2 - m[0] ** 2) / abs(m[2] ** 2 - m[1] ** 2)
        for a21, a31 in PATTERNS:
            for sgn in (+1, -1):
                M0 = build_m(pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, sgn * 90 * D2R, a21, a31), m)

                def th23_of(eta):
                    E = np.diag([1, 1, np.exp(-eta)])
                    return angles_deg(E @ M0 @ E, order)["th23"]
                sp = np.sign(th23_of(1e-4) - 45)
                sm = np.sign(th23_of(-1e-4) - 45)
                # eta reaching data th23: the sign that moves the right way
                eta_sign = 1.0 if np.sign(th23 - 45) == sp else -1.0  # eta>0 moves th23 by sign sp
                g = lambda e: th23_of(eta_sign * e) - th23
                es = np.logspace(-4, 0.5, 120)
                vals = [g(e) for e in es]
                hit = None
                for k in range(len(es) - 1):
                    if np.sign(vals[k]) != np.sign(vals[k + 1]):
                        hit = brentq(g, es[k], es[k + 1], xtol=1e-12)
                        break
                if hit is None:
                    eta_s, dtxt, t13txt, drift = "none<=3.2", "-", "-", "-"
                    ov = np.nan
                else:
                    eta = eta_sign * hit
                    E = np.diag([1, 1, np.exp(-eta)])
                    ang = angles_deg(E @ M0 @ E, order)
                    mm = ang["m"]
                    rdm = (mm[1] ** 2 - mm[0] ** 2) / abs(mm[2] ** 2 - mm[1] ** 2)
                    eta_s, dtxt, t13txt, drift = f"{eta:+.4f}", f"{ang['delta']:.1f}", f"{ang['th13']:.3f}", f"{rdm/rdm0-1:+.3f}"
                    # overlap of the probe's odd part with the data's required odd part (same rephasing basis)
                    Mdat = build_m(pdg_U(th12 * D2R, th13 * D2R, th23 * D2R, dl * D2R, a21, a31), m)
                    _rr, xx, Mp = refl_rho(Mdat, rng)
                    Oreq = odd_part(Mp)
                    Pt = np.diag([0, 0, 1.0])
                    Opr = odd_part(Mp @ Pt + Pt @ Mp)
                    ov = abs(np.real(np.vdot(Oreq, Opr))) / (np.linalg.norm(Oreq) * np.linalg.norm(Opr))
                PROBE.append((label, ml, a21, a31, sgn, sp, sm, hit, ov))
                print(f"  {label:8s} {ml:5.2f}      ({a21/np.pi:.0f},{a31/np.pi:.0f})   {sgn*90:+5d} {int(sp):+18d} {int(sm):+6d}"
                      f" {eta_s:>16s} {dtxt:>11s} {t13txt:>10s} {drift:>11s} {ov:14.3f}")

# =====================================================================================
print()
print("=" * 88)
print("PART 4: (e) scorable without theta23 input")
print("=" * 88)
for label, order, th12, th13, th23, dl, dm21, dm3l, rng3 in NUFIT:
    print(f"  {label}: reflection predicts delta = +-90 (sign free); data {dl}: distance to nearest "
          f"{min(ang_dist(dl, 90), ang_dist(dl, 270)):.0f} deg; cos(delta_data) = {np.cos(dl*D2R):+.3f}")
print("  |m_ee| (eV) discrete set from trivial CP parities, th23 = 45, delta = +90 (|m_ee| is the same at -90):")
print(f"    {'variant':8s} {'m_l':>6s} {'Sum':>6s}  " + "  ".join(f"({a/np.pi:.0f},{b/np.pi:.0f})" for a, b in PATTERNS))
for label, order, th12, th13, th23, dl, dm21, dm3l, rng3 in NUFIT:
    for ml in ML_GRID:
        m = masses(order, ml, dm21, dm3l)
        vals = []
        for a21, a31 in PATTERNS:
            vp = abs(build_m(pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, 90 * D2R, a21, a31), m)[0, 0])
            vm = abs(build_m(pdg_U(th12 * D2R, th13 * D2R, 45 * D2R, -90 * D2R, a21, a31), m)[0, 0])
            assert abs(vp - vm) < 1e-15
            vals.append(vp)
        print(f"    {label:8s} {ml:6.3f} {m.sum():6.3f}  " + "  ".join(f"{v:.5f}" for v in vals))

print()
if FAILS:
    print(f"FAILED checks: {FAILS}")
    sys.exit(1)
print("PART 0 checks passed; PARTS 1-4 printed above.")

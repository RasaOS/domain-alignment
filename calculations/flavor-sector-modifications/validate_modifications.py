"""validate-modifications: independent reproduction of flavor-sector-modifications (validator-2, item #18, R1).

EVERY CONFIGURATION IS A MODIFICATION, NOT CANON (R1-derivation Part 3), exactly as in the record.

Written from the topic record (README.md: rulings A-F, the configuration table, the disclosed deviations
1-6). Neither sector_modifications.py nor triple_candidates.py is imported. Routes differ from the
calculator's:
  - C7 direction: closed form. For Hermitian zero-diagonal H with moduli (a, b, c) and invariant phase psi,
    det H = 2abc cos psi and Tr H^2 = 2(a^2+b^2+c^2), so det H / (Tr H^2)^{3/2} is maximal at a = b = c,
    psi = 0 (AM-GM), giving H* = (J - 1)/sqrt6 and C/Q^1.5 = 2/6^1.5 for every kappa. Checked against an
    own differential_evolution search over the 6 reals of c (not Nelder-Mead/BFGS).
  - TM2 gate: TM2 built as U_TBM . R13(theta) (keeps the trimaximal second column), theta solved for
    |U_e3| = sin theta13; theta23 extracted and compared to the closed form.
  - Scoring re-implemented from the record's ruling F (CSV read directly here).
  - Minimisers: 1-parameter = 2e5-point grid in an arcsinh map of the whole range + bounded refine around
    the 10 best local minima; 2-parameter = scipy differential_evolution (seeded) + Nelder-Mead polish from
    the best of a different grid. Neither is the calculator's grid + single refinement.
  - p-values: exact log upper regularised incomplete gamma via Legendre's continued fraction in log space,
    not the leading asymptotic.
"""
import csv
import math
import os

import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
MASSES = os.path.join(CALC, "flavor-emergence-baseline", "data", "running_masses_hz2020.csv")
NUFIT = os.path.join(CALC, "theta23-littlest-seesaw", "data", "nufit6", "nufit6_ranges.csv")
KAPPA = 0.24
PTS = (1, 2, 5)
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def fnum(s):
    return float(s.split()[0])


# ---------------- data (ruling F) ----------------
NU = {}
for r in rows(NUFIT):
    key = f"{r['variant'].split()[0]} {r['ordering']}"
    d = {}
    for a in ("12", "13", "23"):
        d["t" + a] = dict(b=fnum(r[f"theta{a}_bfp"]), up=fnum(r[f"theta{a}_p1s"]), dn=abs(fnum(r[f"theta{a}_m1s"])),
                          lo=fnum(r[f"theta{a}_3s_lo"]), hi=fnum(r[f"theta{a}_3s_hi"]))
    d21, d3 = fnum(r["dm21_bfp"]), abs(fnum(r["dm3l_bfp"])) * 1e-3 / 1e-5   # both in 1e-5 eV^2
    e21 = (abs(fnum(r["dm21_p1s"])) + abs(fnum(r["dm21_m1s"]))) / 2
    e3 = (abs(fnum(r["dm3l_p1s"])) + abs(fnum(r["dm3l_m1s"]))) / 2 * 100
    R = d21 / d3
    d["R"] = (R, R * math.sqrt((e21 / d21) ** 2 + (e3 / d3) ** 2))
    d["dm21"], d["dm3"] = d21 * 1e-5, d3 * 1e-5
    NU[key] = d

LEP = {}
for r in rows(MASSES):
    if r["scale"] == "MZ" and r["name"] in ("me", "mmu", "mtau"):
        u = 1e-3 if r["unit"] == "MeV" else 1.0
        LEP[r["name"]] = (float(r["value"]) * u, float(r["sigma"]) * u)
ER = {}
for k, n in (("lme", "me"), ("lmu", "mmu")):
    (v, s), (vt, st) = LEP[n], LEP["mtau"]
    ER[k] = (math.log10(v / vt), math.sqrt((s / v) ** 2 + (st / vt) ** 2) / math.log(10))


def chi2(obs, key):
    row = NU[key]
    c, box = 0.0, True
    for a in ("t12", "t13", "t23"):
        t, x = row[a], obs[a]
        s = t["up"] if x > t["b"] else t["dn"]
        c += ((x - t["b"]) / s) ** 2
        box = box and (t["lo"] <= x <= t["hi"])
    if "R" in obs:
        b, s = row["R"]
        c += ((obs["R"] - b) / s) ** 2
        box = box and abs(obs["R"] - b) <= 3 * s
    for k in ("lme", "lmu"):
        if k in obs:
            b, s = ER[k]
            c += ((obs[k] - b) / s) ** 2
            box = box and abs(obs[k] - b) <= 3 * s
    return c, box


def log10_Q(a, x):
    """log10 of the upper regularised incomplete gamma Q(a, x), x > a + 1: Legendre continued fraction
    (modified Lentz), prefactor kept in logs. For x <= a + 1 use scipy (finite there)."""
    if x <= a + 1:
        return math.log10(stats.chi2.sf(2 * x, 2 * a))
    tiny = 1e-300
    b = x + 1 - a
    c = 1 / tiny
    d = 1 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1 / d
        de = d * c
        h *= de
        if abs(de - 1) < 1e-16:
            break
    return (-x + a * math.log(x) - math.lgamma(a) + math.log(h)) / math.log(10)


def log10_p(c, dof):
    return log10_Q(dof / 2, c / 2)


# ---------------- matrices ----------------
def DF(k):
    return np.array([[k ** abs(a - b) for b in PTS] for a in PTS], float)


J1 = (np.ones((3, 3)) - np.eye(3)) / math.sqrt(6)    # closed-form C7 direction


def eigh(M):
    return np.linalg.eigh(M)


def e_sector(M):
    w, V = eigh(M)
    o = np.argsort(np.abs(w))
    return np.abs(w)[o], V[:, o]


def nu_assign(m, V):
    """ruling C: the pair with the smallest |m_i^2 - m_j^2| is (nu1, nu2), m2 >= m1; third nu3; NO iff m3 >= m2."""
    sq = m ** 2
    best = None
    for i, j in ((0, 1), (0, 2), (1, 2)):
        g = abs(sq[i] - sq[j])
        if best is None or g < best[0]:
            best = (g, i, j)
    _, i, j = best
    if m[i] > m[j]:
        i, j = j, i
    k = 3 - i - j
    return m[[i, j, k]], V[:, [i, j, k]], ("NO" if m[k] >= m[j] else "IO")


def nu_dirac(M):
    w, V = eigh(M)
    return nu_assign(np.abs(w), V)


def nu_sq(H):
    w, V = eigh(H)
    return nu_assign(np.sqrt(np.abs(w)), V)


def seesaw(mD, n, M):
    Pn = np.zeros((3, 3)); Pn[n, n] = 1
    h = mD @ mD.conj().T - (mD @ Pn @ mD.T) / M
    return (h + h.conj().T) / 2


def angles(U):
    a = np.abs(U)
    t13 = math.degrees(math.asin(min(1.0, a[0, 2])))
    t12 = math.degrees(math.atan2(a[0, 1], a[0, 0]))
    t23 = math.degrees(math.atan2(a[1, 2], a[2, 2]))
    return t12, t13, t23


def delta_cp(U, t12, t13, t23):
    s12, c12, s13, c13, s23, c23 = (math.sin(math.radians(t12)), math.cos(math.radians(t12)), math.sin(math.radians(t13)),
                                    math.cos(math.radians(t13)), math.sin(math.radians(t23)), math.cos(math.radians(t23)))
    Jcp = np.imag(U[0, 1] * U[1, 2] * np.conj(U[0, 2]) * np.conj(U[1, 1]))
    den = s12 * c12 * s23 * c23 * s13 * c13 ** 2
    if abs(den) < 1e-12:
        return float("nan")
    # |U_mu1|^2 = s12^2 c23^2 + c12^2 s23^2 s13^2 + 2 s12 c12 s23 c23 s13 cos(d)
    cosd = (abs(U[1, 0]) ** 2 - s12 ** 2 * c23 ** 2 - c12 ** 2 * s23 ** 2 * s13 ** 2) / (2 * s12 * c12 * s23 * c23 * s13)
    return math.degrees(math.atan2(Jcp / den, max(-1, min(1, cosd)))) % 360


def observe(Ue, me, Un, mn, ordering, R=True, e=True):
    U = Ue.conj().T @ Un
    t12, t13, t23 = angles(U)
    o = dict(t12=t12, t13=t13, t23=t23)
    if R:
        d21 = mn[1] ** 2 - mn[0] ** 2
        d3 = abs(mn[2] ** 2 - (mn[0] ** 2 if ordering == "NO" else mn[1] ** 2))
        o["R"] = d21 / d3 if d3 > 0 else float("inf")
    if e:
        o["lme"] = math.log10(me[0] / me[2]) if me[0] > 0 else -99.0
        o["lmu"] = math.log10(me[1] / me[2])
    return o, delta_cp(U, t12, t13, t23)


def fmt(o, d=None):
    s = f"t12={o['t12']:.4f} t13={o['t13']:.4f} t23={o['t23']:.4f}"
    if "R" in o:
        s += f" R={o['R']:.5g}"
    if "lme" in o:
        s += f" log10(me/mtau)={o['lme']:.4f} log10(mmu/mtau)={o['lmu']:.4f}"
    if d is not None:
        s += f" delta={d:.2f}"
    return s


# ---------------- gates ----------------
def gates():
    print("=== VALIDATOR GATES ===")
    # V1 TM2 via U_TBM R13
    UT = np.array([[math.sqrt(2 / 3), 1 / math.sqrt(3), 0],
                   [-1 / math.sqrt(6), 1 / math.sqrt(3), -1 / math.sqrt(2)],
                   [-1 / math.sqrt(6), 1 / math.sqrt(3), 1 / math.sqrt(2)]])
    ok_unit = np.allclose(UT @ UT.T, np.eye(3))
    vals, ok = [], ok_unit
    for t13 in (8.18, 8.52):
        th = math.asin(math.sin(math.radians(t13)) * math.sqrt(3 / 2))   # |U_e3| = sqrt(2/3) sin th
        R13 = np.array([[math.cos(th), 0, math.sin(th)], [0, 1, 0], [-math.sin(th), 0, math.cos(th)]])
        U = UT @ R13
        t12, t13x, t23 = angles(U)
        s12, c12, s13 = math.sin(math.radians(t12)), math.cos(math.radians(t12)), math.sin(math.radians(t13x))
        cf = 0.5 * math.degrees(math.atan2(c12 ** 2 - s12 ** 2 * s13 ** 2, 2 * c12 * s12 * s13))
        t23f = min(t23, 90 - t23)
        outside = all(not (NU[k]["t23"]["lo"] <= t23 <= NU[k]["t23"]["hi"]) and
                      not (NU[k]["t23"]["lo"] <= 90 - t23 <= NU[k]["t23"]["hi"]) for k in NU)
        mid = np.allclose(np.abs(U[:, 1]), 1 / math.sqrt(3))
        vals.append(f"t13 {t13x:.4f}: t23 {t23f:.4f} (closed form {cf:.4f}), |U_i2| trimax {mid}, outside all 3sigma {outside}")
        ok &= abs(t13x - t13) < 1e-10 and abs(t23f - cf) < 1e-9 and mid and outside
    gate("V1 TM2 = U_TBM R13: theta23 extracted == closed form, outside all four NuFIT 3sigma", ok, "; ".join(vals))
    # V2 round trip
    rng = np.random.default_rng(1818)
    dev = 0.0
    for _ in range(300):
        t = rng.uniform(0.5, 89.5, 3)
        c, s = np.cos(np.radians(t)), np.sin(np.radians(t))
        U = (np.array([[1, 0, 0], [0, c[2], s[2]], [0, -s[2], c[2]]]) @ np.array([[c[1], 0, s[1]], [0, 1, 0], [-s[1], 0, c[1]]])
             @ np.array([[c[0], s[0], 0], [-s[0], c[0], 0], [0, 0, 1]]))
        dev = max(dev, np.abs(np.array(angles(U)) - t).max())
    gate("V2 PDG round trip", dev < 1e-10, f"{dev:.1e} deg")
    # V3 det H: single commutator zero; general fluctuation closed form
    d3a, d3b = 0.0, 0.0
    D = DF(KAPPA)
    for _ in range(200):
        a = np.diag(rng.standard_normal(3))
        H = 1j * (D @ a - a @ D)
        d3a = max(d3a, abs(np.linalg.det(H)) / np.linalg.norm(H) ** 3)
        c = rng.standard_normal(3) + 1j * rng.standard_normal(3)
        Hg = np.zeros((3, 3), complex)
        for (i, j), v in zip(((0, 1), (1, 2), (0, 2)), c):
            Hg[i, j] = v * KAPPA ** abs(PTS[i] - PTS[j]); Hg[j, i] = np.conj(Hg[i, j])
        cf = 2 * np.real(c[0] * c[1] * np.conj(c[2])) * KAPPA ** 8
        d3b = max(d3b, abs(np.linalg.det(Hg) - cf) / abs(cf), abs(np.trace(Hg @ Hg @ Hg) / 3 - cf) / abs(cf))
    gate("V3 det i[D_F, a] = 0; general fluctuation det = 2Re(c12 c23 c31) k^8 = Tr H^3/3", d3a < 1e-14 and d3b < 1e-10,
         f"{d3a:.1e}; rel {d3b:.1e}")

    # V4 C7 direction: closed form vs differential evolution at several kappa
    def negCQ(x, k):
        Hg = np.zeros((3, 3), complex)
        for n, (i, j) in enumerate(((0, 1), (1, 2), (0, 2))):
            Hg[i, j] = (x[2 * n] + 1j * x[2 * n + 1]) * k ** abs(PTS[i] - PTS[j]); Hg[j, i] = np.conj(Hg[i, j])
        q = np.real(np.trace(Hg @ Hg))
        return -np.real(np.linalg.det(Hg)) / q ** 1.5, Hg

    lines, ok = [], True
    for k in (KAPPA, 0.5, 1.0):
        s = [1 / k, 1 / k ** 3, 1 / k ** 4]
        bnd = [(-s[0], s[0])] * 2 + [(-s[1], s[1])] * 2 + [(-s[2], s[2])] * 2
        res = optimize.differential_evolution(lambda x: negCQ(x, k)[0], bnd, seed=18, tol=1e-14, maxiter=4000,
                                              polish=True)
        Hg = negCQ(res.x, k)[1]
        Hg = Hg / math.sqrt(np.real(np.trace(Hg @ Hg)))
        mods = np.abs(Hg[[0, 1, 0], [1, 2, 2]])
        lines.append(f"k={k}: max C/Q^1.5 {-res.fun:.12f}, |H| {np.round(mods, 8)}")
        ok &= abs(-res.fun - 2 / 6 ** 1.5) < 1e-9 and np.allclose(mods, 1 / math.sqrt(6), atol=1e-5)
    gate("V4 C7 extremum == closed form (J-1)/sqrt6, C/Q^1.5 = 2/6^1.5 = %.12f, kappa-independent" % (2 / 6 ** 1.5), ok,
         "; ".join(lines))
    # V5 S1: real M -> conj(M) = M: zero mixing up to relabelling, for r over the real line
    worst = 0.0
    for r in np.concatenate([np.linspace(-100, 100, 4001), [1e4, -1e4]]):
        M = DF(KAPPA) + r * J1
        _, Ue = e_sector(M)
        _, Un, _ = nu_dirac(np.conj(M))
        A = np.abs(Ue.T @ Un)
        worst = max(worst, np.minimum(A, 1 - A).max())
    gate("V5 S1 at (J-1)/sqrt6: U_e^T U_nu is a signed permutation for every r", worst < 1e-9, f"{worst:.1e}")
    # V6 log10 p: continued fraction vs scipy where both finite
    dev = 0.0
    for c in (50.0, 200.0, 600.0, 1200.0):
        for k in range(1, 7):
            dev = max(dev, abs(log10_p(c, k) - stats.chi2.logsf(c, k) / math.log(10)) / abs(stats.chi2.logsf(c, k) / math.log(10)))
    gate("V6 exact log10 chi2 sf (continued fraction) vs scipy logsf, chi2 50-1200, dof 1-6", dev < 1e-10, f"rel {dev:.1e}")


# ---------------- configurations ----------------
def report(tag, o, d, ordering, nobs, npar):
    print(f"  {tag}: ordering {ordering}; {fmt(o, d)}")
    out = {}
    for v in ("IC24", "IC19"):
        c, box = chi2(o, f"{v} {ordering}")
        dof = nobs - npar
        out[v] = (c, box, dof, log10_p(c, dof))
        print(f"    {v} {ordering}: chi2 {c:.6g} ({nobs} obs, {npar} params, dof {dof}) log10 p_loc {out[v][3]:.6g} "
              f"in-3sigma-all {box}")
    return out


def angles_only(f):
    def g(*x):
        o, d, ordn, me = f(*x)
        return {k: o[k] for k in ("t12", "t13", "t23")}, d, ordn, me
    return g


def cost(f):
    def c(*x):
        o, d, ordn, _ = f(*x)
        return chi2(o, f"IC24 {ordn}")[0]
    return c


def min1(f, lo, hi, mapped=True):
    """grid on an arcsinh-mapped axis (dense near 0) + bounded refinement around the 10 best local minima."""
    if mapped:
        u = np.linspace(math.asinh(lo), math.asinh(hi), 200001)
        x = np.sinh(u)
    else:
        x = np.linspace(lo, hi, 200001)
    cf = cost(f)
    v = np.array([cf(t) for t in x])
    nin = 0
    for t in x[::20]:
        o, _, ordn, _ = f(t)
        nin += chi2(o, f"IC24 {ordn}")[1]
    loc = [i for i in range(1, len(x) - 1) if v[i] <= v[i - 1] and v[i] <= v[i + 1]] + [0, len(x) - 1]
    loc = sorted(loc, key=lambda i: v[i])[:10]
    best = (v[loc[0]], x[loc[0]])
    for i in loc:
        a, b = x[max(i - 1, 0)], x[min(i + 1, len(x) - 1)]
        r = optimize.minimize_scalar(lambda t: cf(t), bounds=(a, b), method="bounded", options={"xatol": 1e-12})
        if r.fun < best[0]:
            best = (r.fun, r.x)
    return best[1], nin, len(x[::20])


def min2(f, b1, b2, seed):
    """differential evolution + a 401 x 241 grid; Nelder-Mead polish from the DE point and from the 30 best
    8-neighbour local minima of the grid."""
    cf = cost(f)
    res = optimize.differential_evolution(lambda x: cf(*x), [b1, b2], seed=seed, tol=1e-10, maxiter=600, popsize=30,
                                          polish=False)
    g1 = np.linspace(*b1, 401)
    g2 = np.linspace(*b2, 241)
    V = np.empty((len(g1), len(g2)))
    nin = 0
    for i, a in enumerate(g1):
        for j, b in enumerate(g2):
            o, d, ordn, _ = f(a, b)
            V[i, j], box = chi2(o, f"IC24 {ordn}")
            nin += box
    Vp = np.pad(V, 1, constant_values=np.inf)
    nb = np.min([Vp[1 + di:1 + di + V.shape[0], 1 + dj:1 + dj + V.shape[1]]
                 for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di, dj) != (0, 0)], axis=0)
    loc = np.argwhere(V <= nb)
    loc = loc[np.argsort(V[loc[:, 0], loc[:, 1]])][:30]
    starts = [res.x] + [np.array([g1[i], g2[j]]) for i, j in loc]
    out = (np.inf, None)
    for s in starts:
        r = optimize.minimize(lambda x: cf(*x), s, method="Nelder-Mead", bounds=[b1, b2], options={"xatol": 1e-11, "fatol": 1e-12, "maxiter": 40000})
        if r.fun < out[0]:
            out = (r.fun, r.x)
    return out[1], nin, V.size, res.fun, V.min()


def rescore(tag, f, x, nobs, npar):
    """the record's reported best point, re-scored with this script's code (cross-check, not a minimum)."""
    o, d, ordn, _ = f(*np.atleast_1d(x))
    c = chi2(o, f"IC24 {ordn}")[0]
    print(f"    cross-check: record best point {np.atleast_1d(x).tolist()} re-scored here: IC24 {ordn} chi2 {c:.6g}; {fmt(o)}")


def run(tag, f, nobs, npar, x, label, extra=""):
    o, d, ordn, _ = f(*np.atleast_1d(x))
    print(f"{tag} {label}: best x = {np.round(np.atleast_1d(x), 8).tolist()} {extra}")
    out = report(tag, o, d, ordn, nobs, npar)
    if tag in REC:
        rescore(tag, f, REC[tag], nobs, npar)
    return out


# best points as printed in the calculator's capture run-2026-10-24.txt (inputs to the cross-check only)
REC = {"P1a": [2.611178], "P1a-ang": [-0.27758089], "P2": [-0.30224478], "P4a": [2.6111781, -0.26659209], "P4b": [2.6111781, -0.26015972], "P4c": [2.6111782, -0.62308012], "P4a-ang": [-0.51815324, -0.31374666], "P4b-ang": [-0.47286574, -0.31218047], "P4c-ang": [3.4037089, -1.2096416], "P6": [2.6066374, 0.00028468582], "P6-ang": [0.98434704, 2.4767236], "P7": [2.6066371, 2.3124985e-09], "P7-ang": [0.92980261, 0.41357505]}


def main():
    print("validate flavor-sector-modifications (validator-2, item #18): own code, record-only")
    print("EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON (R1-derivation Part 3).")
    for k, d in NU.items():
        print(f"  {k}: t12 {d['t12']} t13 {d['t13']} t23 {d['t23']} R {d['R'][0]:.6f} +- {d['R'][1]:.6f}")
    print(f"  e ratios M_Z (log10, sigma): {ER}")
    gates()
    if FAILS:
        print("gate failure: stop")
        return 1
    D = DF(KAPPA)
    me_, mm_, mt_ = LEP["me"][0], LEP["mmu"][0], LEP["mtau"][0]
    He = np.diag([me_ ** 2, mm_ ** 2, mt_ ** 2])

    print("\n=== ZERO-PARAMETER (MODIFICATION, NOT CANON) ===")
    Z = {}
    mn, Un, ordn = nu_dirac(D)
    o, d = observe(np.eye(3), None, Un, mn, ordn, R=True, e=False)
    print("Z1 M2(C6): U_e = 1, M_nu = D_F(0.24)")
    Z["Z1"] = report("Z1", o, d, ordn, 4, 0)
    ke = math.sqrt(mm_ / mt_)
    kn = (NU["IC24 NO"]["dm21"] / NU["IC24 NO"]["dm3"]) ** 0.25
    me, Ue = e_sector(DF(ke))
    mn, Un, ordn = nu_dirac(DF(kn))
    o, d = observe(Ue, me, Un, mn, ordn, R=False, e=False)
    print(f"Z2 M3xC6: kappa_e = {ke:.6f}, kappa_nu = {kn:.6f}")
    Z["Z2"] = report("Z2", o, d, ordn, 3, 0)
    for n in range(3):
        v = D[:, n] / np.linalg.norm(D[:, n])          # the rank-1 H_nu = D_F P_n D_F^T has range span(v)
        Q, _ = np.linalg.qr(np.column_stack([v, np.eye(3)]))
        E = Q[:, 1:3]                                    # orthonormal complement of v (own construction)
        w, a = eigh(E.T @ He @ E)
        Un = np.column_stack([E @ a, v])
        o, d = observe(np.eye(3), None, Un, None, "NO", R=False, e=False)
        print(f"Z{3 + n} S3 on point {PTS[n]} (null plane basis from H_e|_E ascending)")
        Z[f"Z{3 + n}"] = report(f"Z{3 + n}", o, d, "NO", 3, 0)
    T0 = len(Z)
    for v in ("IC24", "IC19"):
        tag = max(Z, key=lambda t: Z[t][v][3])
        lp = Z[tag][v][3]
        print(f"  T0 = {T0}; {v}: best {tag} chi2 {Z[tag][v][0]:.6g} log10 p_loc {lp:.6g}; family-wise "
              f"log10 [1-(1-p)^T] = {lp + math.log10(T0):.6g} (p tiny, so = log10 T p); any in 3sigma: "
              f"{any(Z[t][v][1] for t in Z)}")

    print("\n=== ONE/TWO-PARAMETER (MODIFICATION, NOT CANON) ===")
    P, PA = {}, {}

    def M1(sign):
        def f(r):
            me, Ue = e_sector(D + sign * r * J1)
            mn, Un, ordn = nu_dirac(D - sign * r * J1)
            o, d = observe(Ue, me, Un, mn, ordn)
            return o, d, ordn, me
        return f

    for tag, s in (("P1a", 1), ("P1b", -1)):
        f = M1(s)
        x, nin, ng = min1(f, -100, 100)
        P[tag] = run(tag, f, 6, 1, x, f"M1 e = D_F {'+' if s > 0 else '-'} rH", f"(grid in-3sigma {nin}/{ng})")
        x, nin, ng = min1(angles_only(f), -100, 100)
        PA[tag + "-ang"] = run(tag + "-ang", angles_only(f), 3, 1, x, "angles only", f"(grid in-3sigma {nin}/{ng})")

    def f2(r):
        me, Ue = e_sector(DF(ke) + r * J1)
        mn, Un, ordn = nu_dirac(DF(kn) + r * J1)
        o, d = observe(Ue, me, Un, mn, ordn, R=False, e=False)
        return o, d, ordn, me
    x, nin, ng = min1(f2, -100, 100)
    P["P2"] = run("P2", f2, 3, 1, x, "M3xC7 common r, both +(J-1)/sqrt6", f"(grid in-3sigma {nin}/{ng})")

    for n in range(3):
        def f3(lm, n=n):
            me, Ue = e_sector(D)
            mn, Un, ordn = nu_sq(seesaw(D, n, 10.0 ** lm))
            o, d = observe(Ue, me, Un, mn, ordn, R=True, e=False)
            return o, d, ordn, me
        tag = f"P3{'abc'[n]}"
        x, nin, ng = min1(f3, -3, 3, mapped=False)
        P[tag] = run(tag, f3, 4, 1, x, f"M5xC6 n={PTS[n]}, log10 M", f"(grid in-3sigma {nin}/{ng})")
        x, nin, ng = min1(angles_only(f3), -3, 3, mapped=False)
        PA[tag + "-ang"] = run(tag + "-ang", angles_only(f3), 3, 1, x, "angles only")

    for n in range(3):
        v = D[:, n] / np.linalg.norm(D[:, n])
        Q, _ = np.linalg.qr(np.column_stack([v, np.eye(3)]))
        E = Q[:, 1:3]

        def f5(th, E=E, v=v):
            R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
            Un = np.column_stack([E @ R, v])
            o, d = observe(np.eye(3), None, Un, None, "NO", R=False, e=False)
            return o, d, "NO", None
        tag = f"P5{'abc'[n]}"
        x, nin, ng = min1(f5, 0, math.pi, mapped=False)
        P[tag] = run(tag, f5, 3, 1, x, f"S5 n={PTS[n]}, theta (own E basis)", f"(grid in-3sigma {nin}/{ng})")

    for n in range(3):
        def f4(r, lm, n=n):
            mD = D + r * J1
            me, Ue = e_sector(mD)
            mn, Un, ordn = nu_sq(seesaw(mD, n, 10.0 ** lm))
            o, d = observe(Ue, me, Un, mn, ordn)
            return o, d, ordn, me
        tag = f"P4{'abc'[n]}"
        x, nin, ng, de, gb = min2(f4, (-100, 100), (-3, 3), 40 + n)
        P[tag] = run(tag, f4, 6, 2, x, f"M5xC7 n={PTS[n]} (r, log10 M)", f"(DE {de:.6g}, grid best {gb:.6g}, grid in-3sigma {nin}/{ng})")
        x, nin, ng, de, gb = min2(angles_only(f4), (-100, 100), (-3, 3), 50 + n)
        PA[tag + "-ang"] = run(tag + "-ang", angles_only(f4), 3, 2, x, "angles only", f"(DE {de:.6g}, grid best {gb:.6g}, grid in-3sigma {nin}/{ng})")

    def Hphi(phi):
        H = J1.astype(complex)
        H[0, 1] = H[0, 1] * np.exp(1j * phi); H[1, 0] = np.conj(H[0, 1])
        return H

    def f6(r, phi):
        M = D + r * Hphi(phi)
        me, Ue = e_sector(M)
        mn, Un, ordn = nu_dirac(np.conj(M))
        o, d = observe(Ue, me, Un, mn, ordn)
        return o, d, ordn, me

    def f7(r, phi):
        me, Ue = e_sector(D + r * Hphi(phi))
        mn, Un, ordn = nu_dirac(D - r * Hphi(phi))
        o, d = observe(Ue, me, Un, mn, ordn)
        return o, d, ordn, me

    for tag, f, lab in (("P6", f6, "S2xS1 e = D_F + rH_phi, nu = conj"), ("P7", f7, "S2xM1 e = D_F + rH_phi, nu = D_F - rH_phi")):
        x, nin, ng, de, gb = min2(f, (-100, 100), (0, 2 * math.pi), 60 if tag == "P6" else 70)
        P[tag] = run(tag, f, 6, 2, x, lab, f"(DE {de:.6g}, grid best {gb:.6g}, grid in-3sigma {nin}/{ng})")
        x, nin, ng, de, gb = min2(angles_only(f), (-100, 100), (0, 2 * math.pi), 61 if tag == "P6" else 71)
        PA[tag + "-ang"] = run(tag + "-ang", angles_only(f), 3, 2, x, "angles only", f"(DE {de:.6g}, grid best {gb:.6g}, grid in-3sigma {nin}/{ng})")

    PA.update({t: P[t] for t in ("P2", "P5a", "P5b", "P5c")})   # 3-observable configs are angles-only already
    for name, S in (("pre-registered observables", P), ("angles only", PA)):
        TP = len(S)
        for v in ("IC24", "IC19"):
            tag = max(S, key=lambda t: S[t][v][3])
            c, box, dof, lp = S[tag][v]
            print(f"  T_P = {TP} ({name}) {v}: best {tag} chi2 {c:.6g} dof {dof} log10 p_loc {lp:.6g}; family-wise log10 "
                  f"{lp + math.log10(TP):.6g}; inside 3sigma at best point: {[t for t in S if S[t][v][1]]}")
    print("\nVALIDATOR GATE SUMMARY:", "ALL PASS" if not FAILS else "FAIL " + ", ".join(FAILS))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""flavor-sector-modifications: score the labelled sector-difference modifications of
files/R1-derivation.md Part 3 against NuFIT 6.0 (+ lepton mass ratios where predicted).

EVERY CONFIGURATION HERE IS A MODIFICATION, NOT CANON. Canon states no mechanism that makes two
fermion sectors differ (R1-derivation Part 3 sec 3.2). Pre-registration: README.md (committed first).

Context: the flavor points {1, 2, 5} and D_F(kappa) are the Z_360 founding instance of the flavor
triple (spectral-triple.md sec 1). No selection projector is applied here; P_n below is the rank-one
projector on one flavor point (a basis vector of A_F = C^3), not a divisor/sector projector.

Reuses D_F, angles, pdg_U, read_csv, lepton_masses, NUFIT path from flavor-triple-candidates (imported).
"""
import math
import os
import sys

import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(CALC, "flavor-triple-candidates"))
import triple_candidates as tc  # noqa: E402  (guarded main; import has no side effects)

KAPPA = tc.KAPPA
DIST = tc.DIST
RNG = np.random.default_rng(20261024)
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def log10_sf(x, k):
    """log10 chi^2 survival; scipy where finite, else the leading asymptotic of the upper incomplete gamma
    (same form as flavor-emergence-baseline's log10_chi2_sf; checked against scipy in gate G8)."""
    v = stats.chi2.logsf(x, k)
    if np.isfinite(v):
        return v / math.log(10)
    a, y = k / 2.0, x / 2.0
    return ((a - 1) * math.log(y) - y - math.lgamma(a)) / math.log(10)


# ---------------------------------------------------------------- targets
def num(x):
    return float(str(x).split()[0])


def nufit_rows():
    rows = {}
    for r in tc.read_csv(tc.NUFIT):
        lab = f"{r['variant'].split()[0]} {r['ordering']}"
        d = {"ordering": r["ordering"]}
        for ij in ("12", "13", "23"):
            d[f"t{ij}"] = (num(r[f"theta{ij}_bfp"]), num(r[f"theta{ij}_p1s"]), -num(r[f"theta{ij}_m1s"]),
                           num(r[f"theta{ij}_3s_lo"]), num(r[f"theta{ij}_3s_hi"]))
        d21, d3 = num(r["dm21_bfp"]) * 1e-5, abs(num(r["dm3l_bfp"])) * 1e-3
        s21 = 0.5 * (num(r["dm21_p1s"]) - num(r["dm21_m1s"])) * 1e-5
        s3 = 0.5 * (abs(num(r["dm3l_p1s"])) + abs(num(r["dm3l_m1s"]))) * 1e-3
        R = d21 / d3
        d["R"] = (R, R * math.hypot(s21 / d21, s3 / d3))
        d["dm21"], d["dm3"] = d21, d3
        rows[lab] = d
    return rows


def eratio_targets(scale="MZ"):
    m = {}
    for r in tc.read_csv(tc.MASSES):
        if r["scale"] == scale and r["name"] in ("me", "mmu", "mtau"):
            f = 1e-3 if r["unit"] == "MeV" else 1.0
            m[r["name"]] = (float(r["value"]) * f, float(r["sigma"]) * f)
    out = {}
    for k, a in (("lme", "me"), ("lmu", "mmu")):
        (va, sa), (vb, sb) = m[a], m["mtau"]
        out[k] = (math.log10(va / vb), math.hypot(sa / va, sb / vb) / math.log(10))
    return out, {k: v[0] for k, v in m.items()}


ROWS = nufit_rows()
ER, MLEP = eratio_targets()


# ---------------------------------------------------------------- assignment rules (ruling C)
def order_e(w, V):
    o = np.argsort(np.abs(w))
    return np.abs(w)[o], V[:, o]


def order_nu(m, V):
    """m = masses (>=0). Closest-|m^2| pair = (nu1, nu2) with m2 >= m1; third = nu3. NO iff nu3 heaviest."""
    m2 = m ** 2
    pairs = [(0, 1), (0, 2), (1, 2)]
    i, j = min(pairs, key=lambda p: abs(m2[p[0]] - m2[p[1]]))
    k = ({0, 1, 2} - {i, j}).pop()
    if m[i] > m[j]:
        i, j = j, i
    o = [i, j, k]
    ordering = "NO" if m[k] >= m[j] else "IO"
    return m[o], V[:, o], ordering


def pmns_angles(U):
    """(t12, t13, t23, delta) in degrees; delta from J and the |U_mu1| relation (NaN when undefined)."""
    t12, t13, t23 = tc.angles(U)
    s12, c12 = math.sin(math.radians(t12)), math.cos(math.radians(t12))
    s13, c13 = math.sin(math.radians(t13)), math.cos(math.radians(t13))
    s23, c23 = math.sin(math.radians(t23)), math.cos(math.radians(t23))
    den = 2 * s12 * c12 * s23 * c23 * s13
    if abs(den) < 1e-9:
        return t12, t13, t23, float("nan")
    cosd = (abs(U[1, 0]) ** 2 - s12**2 * c23**2 - c12**2 * s23**2 * s13**2) / den
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    sind = J / (den / 2 * c13**2) if c13 > 0 else 0.0
    return t12, t13, t23, math.degrees(math.atan2(sind, max(-1.0, min(1.0, cosd)))) % 360


def chi2_obs(obs, lab):
    """obs: t12,t13,t23 (deg), optional R, lme, lmu. Asymmetric sigma on the model's side for angles."""
    row = ROWS[lab]
    c, inbox = 0.0, True
    for k in ("t12", "t13", "t23"):
        b, sp, sm, lo, hi = row[k]
        x = obs[k]
        c += ((x - b) / (sp if x > b else sm)) ** 2
        inbox &= lo <= x <= hi
    if "R" in obs:
        b, s = row["R"]
        c += ((obs["R"] - b) / s) ** 2
        inbox &= abs(obs["R"] - b) <= 3 * s
    for k in ("lme", "lmu"):
        if k in obs:
            b, s = ER[k]
            c += ((obs[k] - b) / s) ** 2
            inbox &= abs(obs[k] - b) <= 3 * s
    return c, bool(inbox)


def observe(Ue, me, Un, mn, ordering, use_R=True, use_e=True):
    U = Ue.conj().T @ Un
    t12, t13, t23, d = pmns_angles(U)
    o = {"t12": t12, "t13": t13, "t23": t23}
    if use_R:
        lo = (mn[1] ** 2 - mn[0] ** 2)
        hi = abs(mn[2] ** 2 - (mn[1] ** 2 if ordering == "IO" else mn[0] ** 2))
        # dm3l = dm31 (NO), dm32 (IO), as NuFIT Table 1
        o["R"] = lo / hi if hi > 0 else float("inf")
    if use_e:
        o["lme"] = math.log10(me[0] / me[2]) if me[0] > 0 else -99.0
        o["lmu"] = math.log10(me[1] / me[2])
    return o, d


def score(o, ordering):
    out = {}
    for v in ("IC24", "IC19"):
        out[v] = chi2_obs(o, f"{v} {ordering}")
    return out


# ---------------------------------------------------------------- C7 on the general fluctuation
def H_general(x, k):
    """x = 6 reals -> c12, c23, c13 complex; H_ij = c_ij kappa^d_ij, Hermitian, zero diagonal."""
    c = {(0, 1): x[0] + 1j * x[1], (1, 2): x[2] + 1j * x[3], (0, 2): x[4] + 1j * x[5]}
    H = np.zeros((3, 3), complex)
    for (i, j), v in c.items():
        H[i, j] = v * k ** DIST[(i, j)]
        H[j, i] = np.conj(H[i, j])
    return H


def C_over_Q(x, k):
    H = H_general(x, k)
    q = np.real(np.trace(H @ H))
    return np.real(np.linalg.det(H)) / q ** 1.5


def c7_extremum(k, nstart=40, method="Nelder-Mead"):
    best = None
    for _ in range(nstart):
        x0 = RNG.normal(size=6)
        r = optimize.minimize(lambda x: -C_over_Q(x, k), x0, method=method,
                              options={"maxiter": 20000, "xatol": 1e-12, "fatol": 1e-15} if method == "Nelder-Mead"
                              else {"maxiter": 20000})
        if best is None or r.fun < best.fun:
            best = r
    return best


def real_rephase(H):
    """Diagonal-unitary rephasing making h12, h23 real-positive; returns H' (h13 carries the invariant phase)."""
    a12, a23 = np.angle(H[0, 1]), np.angle(H[1, 2])
    D = np.diag([1.0, np.exp(1j * a12), np.exp(1j * (a12 + a23))])
    return D @ H @ D.conj().T


def c7_direction(k):
    r = c7_extremum(k)
    H = H_general(r.x, k)
    H = H / math.sqrt(np.real(np.trace(H @ H)))
    return real_rephase(H), r


# ---------------------------------------------------------------- mass matrices
def eig_e(M):
    w, V = np.linalg.eigh(M)
    return order_e(w, V)


def eig_nu_dirac(M):
    w, V = np.linalg.eigh(M)
    return order_nu(np.abs(w), V)


def eig_nu_sq(Hn):
    w, V = np.linalg.eigh(Hn)
    return order_nu(np.sqrt(np.abs(w)), V)


def P(n_idx):
    p = np.zeros((3, 3))
    p[n_idx, n_idx] = 1.0
    return p


def H_seesaw(mD, n_idx, M):
    """Ruling E2: H_nu = m_D m_D^dag - (1/M) m_D P_n m_D^T (Hermitian part taken)."""
    h = mD @ mD.conj().T - (1.0 / M) * (mD @ P(n_idx) @ mD.T)
    return 0.5 * (h + h.conj().T)


POINT_NAME = {0: "|1>", 1: "|2>", 2: "|5>"}


def fmt(o, d=None):
    s = f"t12={o['t12']:.4f} t13={o['t13']:.4f} t23={o['t23']:.4f}"
    if "R" in o:
        s += f" R={o['R']:.5g}"
    if "lme" in o:
        s += f" log10(me/mtau)={o['lme']:.4f} log10(mmu/mtau)={o['lmu']:.4f}"
    if d is not None:
        s += f" delta={d:.2f}"
    return s


def report(tag, o, d, ordering, nobs, npar):
    sc = score(o, ordering)
    print(f"  {tag}: ordering {ordering}; {fmt(o, d)}")
    for v, (c, ib) in sc.items():
        dof = nobs - npar
        lp = log10_sf(c, dof) if dof > 0 else float("nan")
        print(f"    {v} {ordering}: chi2 {c:.6g} ({nobs} obs, {npar} params, dof {dof}) log10 p_loc {lp:.6g} "
              f"in-3sigma-all {ib}")
    return sc


# ---------------------------------------------------------------- gates
def gates():
    print("=== GATES ===")
    # G1 KNS / TM2
    ok = True
    for lab, t13 in (("IC19 NO 3s lo", 8.18), ("IC19 NO bfp", 8.52)):
        s13 = math.sin(math.radians(t13))
        s12sq = 1.0 / (3 * (1 - s13**2))
        t12 = math.degrees(math.asin(math.sqrt(s12sq)))
        s12, c12 = math.sqrt(s12sq), math.sqrt(1 - s12sq)
        c13 = math.sqrt(1 - s13**2)
        t23cf = 0.5 * math.degrees(math.atan2(c12**2 - s12**2 * s13**2, 2 * c12 * s12 * s13))
        # numerical TM2: scan t23 for |U_mu2| = |U_tau2| with delta = 0
        f = lambda t23: abs(tc.pdg_U(t12, t13, t23)[1, 1]) - abs(tc.pdg_U(t12, t13, t23)[2, 1])
        t23n = optimize.brentq(f, 30.0, 44.9)
        U = tc.pdg_U(t12, t13, t23n)
        col2 = np.abs(U[:, 1])
        a = tc.angles(U)
        outside = all(not (ROWS[r]["t23"][3] <= a[2] <= ROWS[r]["t23"][4]) and
                      not (ROWS[r]["t23"][3] <= 90 - a[2] <= ROWS[r]["t23"][4]) for r in ROWS)
        kns = 45 - t13 / math.sqrt(2)
        print(f"    TM2 at t13={t13} ({lab}): sin2t12={s12sq:.4f} t23 closed form {t23cf:.4f} numeric {t23n:.4f} "
              f"extracted {a[2]:.4f} (complement {90 - a[2]:.4f}); KNS approx {kns:.4f}; |U_i2|={col2.round(6)}; "
              f"outside all four NuFIT 3sigma t23 ranges: {outside}")
        ok &= abs(t23cf - t23n) < 1e-8 and abs(a[2] - t23n) < 1e-8 and np.allclose(col2, 1 / math.sqrt(3)) \
            and 38.9 <= a[2] <= 39.2 and outside
    gate("G1 KNS/TM2 theta23 closed form + extraction + outside 3sigma", ok)
    # G2 PDG round trip
    dev = 0.0
    for _ in range(200):
        t = RNG.uniform([1, 1, 1], [89, 89, 89])
        dev = max(dev, max(abs(x - y) for x, y in zip(tc.angles(tc.pdg_U(*t)), t)))
    gate("G2 PDG angle round trip", dev < 1e-10, f"max dev {dev:.2e} deg")
    # G3 det H readings
    dmax_single, dmax_gen = 0.0, 0.0
    for _ in range(200):
        a = RNG.normal(size=3)
        Hs = 1j * tc.H_antisym(a, KAPPA)
        dmax_single = max(dmax_single, abs(np.linalg.det(Hs)) / np.linalg.norm(Hs) ** 3)
        x = RNG.normal(size=6)
        H = H_general(x, KAPPA)
        c12, c23, c13 = x[0] + 1j * x[1], x[2] + 1j * x[3], x[4] + 1j * x[5]
        cf = 2 * np.real(c12 * c23 * np.conj(c13)) * KAPPA**8
        d = np.linalg.det(H)
        dmax_gen = max(dmax_gen, abs(d - cf), abs(d - np.trace(H @ H @ H) / 3))
    gate("G3a single commutator i[D_F,A_F]: det H = 0", dmax_single < 1e-14, f"max |det|/|H|^3 {dmax_single:.1e}")
    gate("G3b general fluctuation: det H = 2Re(c12 c23 c31) k^8 = Tr H^3/3", dmax_gen < 1e-13, f"max dev {dmax_gen:.1e}")
    # G4 extremum: two optimisers agree; kappa = 1 symmetric
    r1 = c7_extremum(KAPPA, method="Nelder-Mead")
    r2 = c7_extremum(KAPPA, method="BFGS")
    H1 = real_rephase(H_general(r1.x, KAPPA)); H1 /= np.linalg.norm(H1)
    H2 = real_rephase(H_general(r2.x, KAPPA)); H2 /= np.linalg.norm(H2)
    agree = abs(r1.fun - r2.fun) < 1e-10 and np.allclose(np.abs(H1), np.abs(H2), atol=1e-6)
    gate("G4a C7 extremum: Nelder-Mead and BFGS agree", agree,
         f"max C/Q^1.5 {-r1.fun:.12f} vs {-r2.fun:.12f}; |H| NM {np.abs(H1[[0, 1, 0], [1, 2, 2]]).round(8)} "
         f"BFGS {np.abs(H2[[0, 1, 0], [1, 2, 2]]).round(8)}")
    r3 = c7_extremum(1.0)
    H3 = real_rephase(H_general(r3.x, 1.0)); H3 /= np.linalg.norm(H3)
    e3 = np.abs(H3[[0, 1, 0], [1, 2, 2]])
    gate("G4b kappa = 1 extremum S3-symmetric (|H12|=|H23|=|H13|)", np.ptp(e3) < 1e-6, f"|H| {e3.round(8)}")
    # G7 assignment rule
    Vi = np.eye(3)
    m_no, _, o_no = order_nu(np.array([0.05, 0.0, 0.0086]), Vi)
    m_io, _, o_io = order_nu(np.array([0.0495, 0.0, 0.0503]), Vi)
    gate("G7 assignment rule NO/IO", o_no == "NO" and np.allclose(m_no, [0, 0.0086, 0.05]) and o_io == "IO"
         and np.allclose(m_io, [0.0495, 0.0503, 0.0]), f"NO -> {m_no} {o_no}; IO -> {m_io} {o_io}")
    # G8 asymptotic log sf against scipy where scipy is finite
    dv = max(abs(((k / 2 - 1) * math.log(x / 2) - x / 2 - math.lgamma(k / 2)) / math.log(10)
                 - stats.chi2.logsf(x, k) / math.log(10)) / abs(stats.chi2.logsf(x, k) / math.log(10))
             for x in (1000.0, 1400.0) for k in (1, 2, 3, 4, 5))
    gate("G8 asymptotic log10 chi2 sf vs scipy at chi2 1000/1400, dof 1-5", dv < 1e-2, f"max rel dev {dv:.1e}")
    return H1


# ---------------------------------------------------------------- configurations
def scan_min(f, grid):
    """f(x) -> (chi2_IC24, o, d, ordering, inbox24); returns grid best + bounded refinement + in-box fraction."""
    vals = [f(x) for x in grid]
    c = np.array([v[0] for v in vals])
    ib = np.array([v[4] for v in vals])
    i = int(np.argmin(c))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    rr = optimize.minimize_scalar(lambda x: f(x)[0], bounds=(lo, hi), method="bounded",
                                  options={"xatol": 1e-10})
    xb = rr.x if rr.fun < c[i] else grid[i]
    return xb, f(xb), ib.mean(), c


def angles_only(f):
    """Same configuration scored on the three angles only (addition to the pre-registration: the e-ratio sigma
    ~1e-4 dex dominates the full chi2, so the full minimiser ignores the angles)."""
    def g(*x):
        _, o, d, ordering, _ = f(*x)
        oa = {k: o[k] for k in ("t12", "t13", "t23")}
        c, ib = chi2_obs(oa, f"IC24 {ordering}")
        return c, oa, d, ordering, ib
    return g


def main():
    print("# EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON (R1-derivation Part 3).")
    print(f"kappa = {KAPPA}; points {tc.POINTS}; D_F =\n{tc.D_F(KAPPA)}")
    print("NuFIT 6.0 rows (angle bfp, +1s, -1s, 3s lo, 3s hi; R = dm21/|dm3l| with sigma):")
    for lab, r in ROWS.items():
        print(f"  {lab}: t12 {r['t12']} t13 {r['t13']} t23 {r['t23']} R {tuple(round(x, 6) for x in r['R'])}")
    print(f"e ratios M_Z (log10, sigma): {ER}")
    Hst = gates()
    print(f"\nC7 general-fluctuation direction at kappa {KAPPA} (unit Frobenius, rephased):\n{np.round(Hst, 10)}")
    inv = np.angle(Hst[0, 1] * Hst[1, 2] * np.conj(Hst[0, 2]))
    print(f"  |H12|,|H23|,|H13| = {np.abs(Hst[[0, 1, 0], [1, 2, 2]])}; invariant phase arg(h12 h23 h31) = {inv:.3e} rad")
    print(f"  c_ij = H_ij / kappa^d_ij = {np.abs(Hst[[0, 1, 0], [1, 2, 2]]) / KAPPA ** np.array([1, 3, 4])}")
    Hr = np.real(Hst)
    print(f"  max |Im H| after rephasing {np.max(np.abs(np.imag(Hst))):.2e}")
    DF = tc.D_F(KAPPA)

    # G5 S1 gate
    perm_dev = 0.0
    for r in np.linspace(-100, 100, 2001):
        M = DF + r * Hr
        me, Ue = eig_e(M)
        mn, Un, _ = eig_nu_dirac(np.conj(M))
        A = np.abs(Ue.conj().T @ Un)
        perm_dev = max(perm_dev, np.max(np.minimum(A, np.abs(1 - A))))
    gate("G5 S1 at C7 extremum: U_e^dag U_nu is a signed permutation (zero mixing) for all r in [-100,100]",
         perm_dev < 1e-9, f"max dist of |U| entries from {{0,1}}: {perm_dev:.1e}")

    # G6 S3 beta independence
    mD = DF
    bdev = 0.0
    for n in range(3):
        Hn = mD @ P(n) @ mD.T
        w, V = np.linalg.eigh(Hn)
        E = V[:, np.abs(w) < 1e-12 * np.max(np.abs(w))]
        He = np.diag([MLEP["me"] ** 2, MLEP["mmu"] ** 2, MLEP["mtau"] ** 2])
        ref = None
        for beta in (0.0, 0.3, 1.0, 7.0):
            A = E.T @ (He + beta * Hn) @ E
            _, a = np.linalg.eigh(A)
            vec = E @ a
            if ref is None:
                ref = vec
            bdev = max(bdev, np.max(np.abs(np.abs(vec) - np.abs(ref))))
    gate("G6 S3: eigvecs of P_E (aH_e + bH_nu) P_E independent of b at exact degeneracy", bdev < 1e-12,
         f"max dev {bdev:.1e}")

    if FAILS:
        print(f"\nGATE FAILURES {FAILS}: stopping before any flavor number.")
        return 1

    print("\n=== ZERO-PARAMETER CONFIGURATIONS (MODIFICATION, NOT CANON) ===")
    Z = {}
    # Z1 M2 (C6)
    mn, Un, ordn = eig_nu_dirac(DF)
    o, d = observe(np.eye(3), None, Un, mn, ordn, use_R=True, use_e=False)
    print(f"Z1 M2(C6): U_e = 1, M_nu = D_F({KAPPA}); nu masses {mn}")
    Z["Z1"] = (report("Z1", o, d, ordn, 4, 0), 4)
    # Z2 M3 x C6
    kap_e = math.sqrt(MLEP["mmu"] / MLEP["mtau"])
    r24 = ROWS["IC24 NO"]
    kap_n = (r24["dm21"] / r24["dm3"]) ** 0.25
    print(f"Z2 M3xC6: kappa_e = sqrt(mmu/mtau) = {kap_e:.6f}; kappa_nu = (dm21/dm31)^(1/4) (m1 = 0, IC24 NO) = {kap_n:.6f}")
    me, Ue = eig_e(tc.D_F(kap_e))
    mn, Un, ordn = eig_nu_dirac(tc.D_F(kap_n))
    o, d = observe(Ue, me, Un, mn, ordn, use_R=False, use_e=False)
    Z["Z2"] = (report("Z2", o, d, ordn, 3, 0), 3)
    print("  Z2 sensitivity (not scored): kappa_nu = sqrt(m2/m3) as m1 varies (NO, IC24 bfp splittings); "
          "no Sigma m_nu bound is committed in the repo, so none is marked")
    for m1 in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1):
        m2, m3 = math.sqrt(m1**2 + r24["dm21"]), math.sqrt(m1**2 + r24["dm3"])
        kn = math.sqrt(m2 / m3)
        mn_, Un_, ordn_ = eig_nu_dirac(tc.D_F(kn))
        o_, d_ = observe(Ue, me, Un_, mn_, ordn_, use_R=False, use_e=False)
        print(f"    m1={m1:.3f} eV sum={m1 + m2 + m3:.4f} eV kappa_nu={kn:.5f} ordering {ordn_}: {fmt(o_)}")
    # Z3-Z5 S3
    He = np.diag([MLEP["me"] ** 2, MLEP["mmu"] ** 2, MLEP["mtau"] ** 2])
    for n in range(3):
        Hn = DF @ P(n) @ DF.T
        w, V = np.linalg.eigh(Hn)
        null = np.abs(w) < 1e-12 * np.max(np.abs(w))
        E, v3 = V[:, null], V[:, ~null]
        a_w, a = np.linalg.eigh(E.T @ He @ E)  # ascending eigenvalue of A|_E -> (nu1, nu2)  (stated choice)
        Un = np.column_stack([E @ a, v3])
        mn = np.array([0.0, 0.0, math.sqrt(abs(w[~null][0]))])
        o, d = observe(np.eye(3), None, Un, mn, "NO", use_R=False, use_e=False)
        tag = f"Z{3 + n}"
        print(f"{tag} S3 on {POINT_NAME[n]}: H_nu = D_F P_n D_F^T (rank 1), basis of E from A|_E = H_e|_E")
        Z[tag] = (report(tag, o, d, "NO", 3, 0), 3)
        Un2 = np.column_stack([E @ a[:, ::-1], v3])
        o2, d2 = observe(np.eye(3), None, Un2, mn, "NO", use_R=False, use_e=False)
        print(f"    disclosure, other order of the degenerate pair (not scored): {fmt(o2)}")
    T0 = len(Z)
    print(f"\nT0 = {T0} zero-parameter configurations scored")
    for v in ("IC24", "IC19"):
        best = None
        for tag, (sc, nobs) in Z.items():
            c, ib = sc[v]
            lp = log10_sf(c, nobs)
            if best is None or lp > best[1]:
                best = (tag, lp, c, ib)
        print(f"  {v}: best log10 p_loc {best[1]:.6g} ({best[0]}, chi2 {best[2]:.6g}, in-3sigma-all {best[3]}); "
              f"family-wise p = 1-(1-p)^{T0} <= {T0} p_loc, log10 <= {best[1] + math.log10(T0):.6g}")
        print(f"  {v}: any Z config inside 3sigma on all scored observables: {any(sc[v][1] for sc, _ in Z.values())}")

    print("\n=== ONE- AND TWO-PARAMETER CONFIGURATIONS (MODIFICATION, NOT CANON) ===")
    Pres = {}
    rgrid = np.linspace(-100, 100, 20001)

    Pang = {}

    def run1(tag, f, grid, nobs, npar, label, dest=None):
        dest = Pres if dest is None else dest
        xb, (c, o, d, ordering, ib), frac, _ = scan_min(f, grid)
        print(f"{tag} {label}: best x = {xb:.8g}; fraction of grid in 3sigma-all (IC24) {frac:.4g}")
        sc = report(tag, o, d, ordering, nobs, npar)
        dest[tag] = (sc, nobs, npar)
        if nobs > 3 and dest is Pres:
            run1(tag + "-ang", angles_only(f), grid, 3, npar, label + " [angles only]", dest=Pang)

    def mk_M1(sign):
        def f(r):
            me, Ue = eig_e(DF + sign * r * Hr)
            mn, Un, ordn = eig_nu_dirac(DF - sign * r * Hr)
            o, d = observe(Ue, me, Un, mn, ordn)
            c, ib = chi2_obs(o, f"IC24 {ordn}")
            return c, o, d, ordn, ib
        return f

    run1("P1a", mk_M1(+1), rgrid, 6, 1, "M1(C7) e = D_F + rH, nu = D_F - rH, r in [-100,100]")
    run1("P1b", mk_M1(-1), rgrid, 6, 1, "M1(C7) e = D_F - rH, nu = D_F + rH")

    He_e = c7_direction(kap_e)[0]
    He_n = c7_direction(kap_n)[0]
    print(f"  P2 directions: |H| at kappa_e {np.abs(He_e[[0, 1, 0], [1, 2, 2]]).round(8)}, "
          f"at kappa_nu {np.abs(He_n[[0, 1, 0], [1, 2, 2]]).round(8)}")

    def f2(r):
        me, Ue = eig_e(tc.D_F(kap_e) + r * np.real(He_e))
        mn, Un, ordn = eig_nu_dirac(tc.D_F(kap_n) + r * np.real(He_n))
        o, d = observe(Ue, me, Un, mn, ordn, use_R=False, use_e=False)
        c, ib = chi2_obs(o, f"IC24 {ordn}")
        return c, o, d, ordn, ib

    run1("P2", f2, rgrid, 3, 1, "M3xC7 common r, both +H")

    lgM = np.linspace(-3, 3, 6001)
    for n in range(3):
        def f3(lm, n=n):
            M = 10.0 ** lm
            me, Ue = eig_e(DF)
            mn, Un, ordn = eig_nu_sq(H_seesaw(DF, n, M))
            o, d = observe(Ue, me, Un, mn, ordn, use_R=True, use_e=False)
            c, ib = chi2_obs(o, f"IC24 {ordn}")
            return c, o, d, ordn, ib
        run1(f"P3{'abc'[n]}", f3, lgM, 4, 1, f"M5xC6 n={POINT_NAME[n]}, e = D_F, m_D = D_F, x = log10 M in [-3,3]")

    thg = np.linspace(0, math.pi, 3601)
    for n in range(3):
        Hn = DF @ P(n) @ DF.T
        w, V = np.linalg.eigh(Hn)
        null = np.abs(w) < 1e-12 * np.max(np.abs(w))
        E, v3 = V[:, null], V[:, ~null]
        mn = np.array([0.0, 0.0, math.sqrt(abs(w[~null][0]))])

        def f5(th, E=E, v3=v3, mn=mn):
            R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
            Un = np.column_stack([E @ R, v3])
            o, d = observe(np.eye(3), None, Un, mn, "NO", use_R=False, use_e=False)
            c, ib = chi2_obs(o, "IC24 NO")
            return c, o, d, "NO", ib
        run1(f"P5{'abc'[n]}", f5, thg, 3, 1, f"S5 n={POINT_NAME[n]}, U_e = 1, theta in [0,pi)")

    # two-parameter scans: grid then Nelder-Mead from the grid best
    def run2(tag, f, g1, g2, nobs, npar, label, dest=None):
        dest = Pres if dest is None else dest
        best, nin, ntot = None, 0, 0
        for a in g1:
            for b in g2:
                v = f(a, b)
                ntot += 1
                nin += v[4]
                if best is None or v[0] < best[0]:
                    best = (v[0], a, b)
        rr = optimize.minimize(lambda x: f(x[0], x[1])[0], [best[1], best[2]], method="Nelder-Mead",
                               options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 20000})
        x = rr.x if rr.fun < best[0] else np.array([best[1], best[2]])
        c, o, d, ordering, ib = f(*x)
        print(f"{tag} {label}: best ({x[0]:.8g}, {x[1]:.8g}); grid points in 3sigma-all (IC24) {nin}/{ntot}")
        sc = report(tag, o, d, ordering, nobs, npar)
        dest[tag] = (sc, nobs, npar)
        if nobs > 3 and dest is Pres:
            run2(tag + "-ang", angles_only(f), g1, g2, 3, npar, label + " [angles only]", dest=Pang)

    rg2 = np.linspace(-100, 100, 401)
    lg2 = np.linspace(-3, 3, 241)
    for n in range(3):
        def f4(r, lm, n=n):
            mD = DF + r * Hr
            me, Ue = eig_e(mD)
            mn, Un, ordn = eig_nu_sq(H_seesaw(mD, n, 10.0 ** lm))
            o, d = observe(Ue, me, Un, mn, ordn)
            c, ib = chi2_obs(o, f"IC24 {ordn}")
            return c, o, d, ordn, ib
        run2(f"P4{'abc'[n]}", f4, rg2, lg2, 6, 2, f"M5xC7 n={POINT_NAME[n]}, e = m_D = D_F + rH, (r, log10 M)")

    phg = np.linspace(0, 2 * math.pi, 181)

    def Hphi(phi):
        H = Hr.astype(complex).copy()
        H[0, 1] *= np.exp(1j * phi)
        H[1, 0] = np.conj(H[0, 1])
        return H

    def f6(r, phi):
        M = DF + r * Hphi(phi)
        me, Ue = eig_e(M)
        mn, Un, ordn = eig_nu_dirac(np.conj(M))
        o, d = observe(Ue, me, Un, mn, ordn)
        c, ib = chi2_obs(o, f"IC24 {ordn}")
        return c, o, d, ordn, ib

    def f7(r, phi):
        me, Ue = eig_e(DF + r * Hphi(phi))
        mn, Un, ordn = eig_nu_dirac(DF - r * Hphi(phi))
        o, d = observe(Ue, me, Un, mn, ordn)
        c, ib = chi2_obs(o, f"IC24 {ordn}")
        return c, o, d, ordn, ib

    run2("P6", f6, rg2, phg, 6, 2, "S2xS1 e = D_F + rH_phi, nu = conj, (r, phi)")
    run2("P7", f7, rg2, phg, 6, 2, "S2xM1 e = D_F + rH_phi, nu = D_F - rH_phi, (r, phi)")

    TP = len(Pres)
    ang_set = {**{k: v for k, v in Pres.items() if v[1] == 3}, **Pang}
    for name, D in (("pre-registered observables", Pres), ("angles only (addition)", ang_set)):
        print(f"\nT_P = {TP} one/two-parameter configurations; family-wise on {name} ({len(D)} entries)")
        for v in ("IC24", "IC19"):
            best = None
            for tag, (sc, nobs, npar) in D.items():
                c, ib = sc[v]
                lp = log10_sf(c, nobs - npar)
                if best is None or lp > best[1]:
                    best = (tag, lp, c, ib, nobs - npar)
            print(f"  {v}: best log10 p_loc {best[1]:.6g} ({best[0]}, chi2 {best[2]:.6g}, dof {best[4]}, "
                  f"in-3sigma-all {best[3]}); family-wise p = 1-(1-p)^{TP} <= {TP} p_loc, "
                  f"log10 <= {best[1] + math.log10(TP):.6g}")
            print(f"  {v}: configs inside 3sigma on all scored observables at their best point: "
                  f"{[t for t, (sc, _, _) in D.items() if sc[v][1]]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""flavor-triple-candidates: the four wave-2 calculator questions of files/R1-derivation.md Part 2.

C1  sub-cycle sector projectors of distinct contexts Z_N1, Z_N2 (N <= 60), embedded in Z_lcm:
    do they commute?
C8  Koide Q of eig(D_F(kappa)) under the reading sqrt(m) = eig(D_F).
C6  eigvecs(D_F(kappa)) read as PMNS (one sector point-diagonal, the other D_F).
C7  extremise det H on Tr(H^2) = 1 (symmetric reading of H, Q7), then |eig(D_F + r H(u*))|
    against the charged-lepton ratios.

Canon: spectral-triple.md sec 1 (n = {1,2,5}, (D_F)_ij = kappa^|n_i-n_j|, kappa = 0.24),
sec 5 (Tr H^2, det H); selection-rule.md (V_m = m Z_N). Projector contexts are named per
projector (Z_N1, Z_N2, embedded in Z_L); no D360 is used anywhere.
Data are read in place from sibling topics (paths relative to this file).
"""
import csv
import itertools
import math
import os
import sys

import numpy as np
from scipy import optimize

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
MASSES = os.path.join(CALC, "flavor-emergence-baseline", "data", "running_masses_hz2020.csv")
NUFIT = os.path.join(CALC, "theta23-littlest-seesaw", "data", "nufit6", "nufit6_ranges.csv")

POINTS = (1, 2, 5)
KAPPA = 0.24
RNG = np.random.default_rng(20261024)
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- data
def read_csv(path):
    with open(path) as f:
        rows = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(rows))


def lepton_masses(scale):
    to_gev = {"GeV": 1.0, "MeV": 1e-3}
    m = {}
    for r in read_csv(MASSES):
        if r["scale"] == scale and r["name"] in ("me", "mmu", "mtau"):
            m[r["name"]] = float(r["value"]) * to_gev[r["unit"]]
    return m


def nufit_ranges():
    out = []
    for r in read_csv(NUFIT):
        out.append({
            "label": f'{r["variant"]} {r["ordering"]}',
            "t12": (float(r["theta12_3s_lo"]), float(r["theta12_3s_hi"])),
            "t13": (float(r["theta13_3s_lo"]), float(r["theta13_3s_hi"])),
            "t23": (float(r["theta23_3s_lo"]), float(r["theta23_3s_hi"])),
        })
    return out


# ---------------------------------------------------------------- canon objects
def D_F(kappa, pts=POINTS):
    n = np.array(pts)
    return kappa ** np.abs(n[:, None] - n[None, :]).astype(float)


DIST = {(0, 1): 1, (0, 2): 4, (1, 2): 3}  # |n_i - n_j| on {1, 2, 5}


def H_sym(d12, d23, kappa):
    """Symmetric reading (Q7): H_ij = H_ji = D_ij kappa^d_ij, D13 = D12 + D23, zero diagonal."""
    d = {(0, 1): d12, (0, 2): d12 + d23, (1, 2): d23}
    H = np.zeros((3, 3))
    for (i, j), v in d.items():
        H[i, j] = H[j, i] = v * kappa ** DIST[(i, j)]
    return H


def H_antisym(a, kappa):
    """Literal reading: H_ij = (a_i - a_j) kappa^d_ij (real antisymmetric)."""
    H = np.zeros((3, 3))
    for (i, j), dd in DIST.items():
        H[i, j] = (a[i] - a[j]) * kappa ** dd
        H[j, i] = (a[j] - a[i]) * kappa ** dd
    return H


def Qform(d12, d23, k):
    return 2 * (d12**2 * k**2 + (d12 + d23)**2 * k**8 + d23**2 * k**6)


def Cform(d12, d23, k):
    return 2 * d12 * (d12 + d23) * d23 * k**8


# ---------------------------------------------------------------- C1
def proj_period(x, q):
    """Orthogonal projector on Z_L onto period-q functions (q | L): average over shifts by q."""
    L = x.shape[0]
    blk = x.reshape(L // q, q).mean(axis=0)
    return np.tile(blk, L // q)


def dense_proj_period(L, q):
    P = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            if (i - j) % q == 0:
                P[i, j] = q / L
    return P


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def c1():
    print("\n=== C1: sub-cycle projectors P_m(Z_N1), P_m'(Z_N2) embedded in Z_lcm ===")
    print("  P_m(Z_N) = projector onto modes m*Z_N = period-(N/m) functions; lifted to Z_L as period-(N/m).")
    # g1: idempotent, rank N/m (dense, small L)
    worst_idem, rank_ok = 0.0, True
    for N in range(1, 25):
        for m in divisors(N):
            P = dense_proj_period(N, N // m)
            worst_idem = max(worst_idem, np.abs(P @ P - P).max())
            rank_ok &= int(round(np.trace(P))) == N // m and np.linalg.matrix_rank(P) == N // m
            # modes check: P's Fourier image is exactly m*Z_N
            F = np.fft.fft(np.eye(N), axis=0) / math.sqrt(N)
            diag = np.real(np.diag(F @ P @ F.conj().T))
            want = np.array([1.0 if k % m == 0 else 0.0 for k in range(N)])
            rank_ok &= np.allclose(diag, want, atol=1e-12)
    gate("C1-g1 idempotent, rank N/m, Fourier image m*Z_N (N<=24)", worst_idem < 1e-12 and rank_ok,
         f"max|P^2-P| = {worst_idem:.1e}")
    # g2: dense commutator vs random-vector estimator for L <= 120
    worst_dense, worst_vec = 0.0, 0.0
    for N1 in range(1, 13):
        for N2 in range(N1, 13):
            L = N1 * N2 // math.gcd(N1, N2)
            if L > 120:
                continue
            for m1 in divisors(N1):
                for m2 in divisors(N2):
                    A, B = dense_proj_period(L, N1 // m1), dense_proj_period(L, N2 // m2)
                    worst_dense = max(worst_dense, np.linalg.norm(A @ B - B @ A, 2))
                    x = RNG.standard_normal(L)
                    c = proj_period(proj_period(x, N2 // m2), N1 // m1) - proj_period(proj_period(x, N1 // m1), N2 // m2)
                    worst_vec = max(worst_vec, np.linalg.norm(c) / np.linalg.norm(x))
    gate("C1-g2 dense ||[P,Q]||_2 and vector estimator (N<=12, L<=120)", worst_dense < 1e-12 and worst_vec < 1e-12,
         f"dense {worst_dense:.1e}, vector {worst_vec:.1e}")
    # g3: positive control - clock X = diag(exp(2 pi i j / L)) vs P
    pos = []
    for L, q in ((12, 3), (12, 4), (60, 5), (60, 12)):
        P = dense_proj_period(L, q)
        X = np.diag(np.exp(2j * np.pi * np.arange(L) / L))
        pos.append(np.linalg.norm(P @ X - X @ P, 2))
    gate("C1-g3 positive control [P, clock] != 0", min(pos) > 0.1, "norms " + ", ".join(f"{p:.3f}" for p in pos))
    # the scan
    worst, npairs, nproj = 0.0, 0, 0
    for N1 in range(1, 61):
        for N2 in range(N1, 61):
            L = N1 * N2 // math.gcd(N1, N2)
            npairs += 1
            xs = RNG.standard_normal((3, L))
            for m1 in divisors(N1):
                for m2 in divisors(N2):
                    nproj += 1
                    q1, q2 = N1 // m1, N2 // m2
                    for x in xs:
                        c = proj_period(proj_period(x, q2), q1) - proj_period(proj_period(x, q1), q2)
                        worst = max(worst, np.linalg.norm(c) / np.linalg.norm(x))
    print(f"  scanned {npairs} context pairs (N1<=N2<=60), {nproj} projector pairs, 3 random vectors each")
    print(f"  RESULT C1: max ||[P_m(N1), P_m'(N2)] x|| / ||x|| = {worst:.3e}  (prediction 0, refute > 1e-12)")
    return worst


# ---------------------------------------------------------------- C8
def koide_eig(kappa):
    lam = np.linalg.eigvalsh(D_F(kappa))
    return np.sum(lam**2) / np.sum(lam)**2, lam


def c8():
    print("\n=== C8: Koide Q with sqrt(m) = eig(D_F(kappa))  [reading Q8, not canon] ===")
    q = lambda v: np.sum(np.asarray(v)**2) / np.sum(v)**2
    gate("C8-g1 Q(1,1,1)=1/3, Q(1,0,0)=1", abs(q([1, 1, 1]) - 1 / 3) < 1e-15 and abs(q([1, 0, 0]) - 1) < 1e-15)
    worst = 0.0
    for k in np.linspace(0.01, 1.5, 150):
        worst = max(worst, abs(koide_eig(k)[0] - (3 + 2 * (k**2 + k**6 + k**8)) / 9))
    gate("C8-g2 numerical Q = (3+2(k^2+k^6+k^8))/9 on k in [0.01,1.5]", worst < 1e-12, f"max dev {worst:.1e}")
    for sc in ("MZ", "1e12"):
        m = lepton_masses(sc)
        print(f"  data reference: Koide Q of Huang-Zhou charged leptons at {sc} = "
              f"{q([math.sqrt(m['me']), math.sqrt(m['mmu']), math.sqrt(m['mtau'])]):.6f}")
    Q24, lam24 = koide_eig(KAPPA)
    print(f"  RESULT C8: Q(kappa=0.24) = {Q24:.6f}; eig(D_F) = {np.round(lam24, 6)}  (prediction 0.346 +- 0.005)")
    k23 = optimize.brentq(lambda k: koide_eig(k)[0] - 2 / 3, 0.5, 3.0)
    Qk, lamk = koide_eig(k23)
    print(f"  RESULT C8: Q = 2/3 at kappa = {k23:.6f} (prediction ~1.2 +- 0.05); eig(D_F) there = {np.round(lamk, 6)}, "
          f"all positive: {bool(np.all(lamk > 0))}")
    print(f"  closed form check: k^2 + k^6 + k^8 at that kappa = {k23**2 + k23**6 + k23**8:.12f} (Q = 2/3 needs 1.5)")
    mm = np.sort(lamk**2)
    m = lepton_masses("MZ")
    print(f"  implied mass ratios there (m = eig^2): m1/m3 = {mm[0] / mm[2]:.4e}, m2/m3 = {mm[1] / mm[2]:.4e}; "
          f"Huang-Zhou MZ m_e/m_tau = {m['me'] / m['mtau']:.4e}, m_mu/m_tau = {m['mmu'] / m['mtau']:.4e}")
    return Q24, k23


# ---------------------------------------------------------------- C6
def angles(U):
    A = np.abs(U)
    s13 = min(A[0, 2], 1.0)
    t12 = math.degrees(math.atan2(A[0, 1], A[0, 0]))
    t23 = math.degrees(math.atan2(A[1, 2], A[2, 2]))
    return t12, math.degrees(math.asin(s13)), t23


def pdg_U(t12, t13, t23):
    s12, c12 = math.sin(math.radians(t12)), math.cos(math.radians(t12))
    s13, c13 = math.sin(math.radians(t13)), math.cos(math.radians(t13))
    s23, c23 = math.sin(math.radians(t23)), math.cos(math.radians(t23))
    R23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]])
    R13 = np.array([[c13, 0, s13], [0, 1, 0], [-s13, 0, c13]])
    R12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]])
    return R23 @ R13 @ R12


def eigvecs_sorted(kappa, descending=False):
    w, V = np.linalg.eigh(D_F(kappa))
    order = np.argsort(w)[::-1] if descending else np.argsort(w)
    return w[order], V[:, order]


def pair_first(kappa):
    """Columns (lowest, highest, middle) eigenvalue: the 1-k / 1+k pair in columns 1, 2."""
    w, V = np.linalg.eigh(D_F(kappa))
    o = np.argsort(w)[[0, 2, 1]]
    return w[o], V[:, o]


def in_box(a, box):
    t12, t13, t23 = a
    return box["t12"][0] <= t12 <= box["t12"][1] and box["t13"][0] <= t13 <= box["t13"][1] and box["t23"][0] <= t23 <= box["t23"][1]


def c6():
    print("\n=== C6: PMNS = eigvecs(D_F(kappa)) (other sector point-diagonal; Q5 open) ===")
    gate("C6-g1 D_F(0) = identity", np.array_equal(D_F(0.0), np.eye(3)))
    dev = 0.0
    for k in np.linspace(0.01, 0.99, 99):
        w, V = np.linalg.eigh(np.array([[1, k], [k, 1]]))
        dev = max(dev, abs(math.degrees(math.atan2(abs(V[0, 1]), abs(V[0, 0]))) - 45.0))
    gate("C6-g2 2x2 [[1,k],[k,1]] mixing angle = 45 deg", dev < 1e-10, f"max dev {dev:.1e} deg")
    dev = 0.0
    for t in RNG.uniform(1, 89, size=(200, 3)):
        dev = max(dev, max(abs(x - y) for x, y in zip(angles(pdg_U(*t)), t)))
    gate("C6-g3 angle extraction recovers PDG-built angles", dev < 1e-10, f"max dev {dev:.1e} deg")
    # kappa -> 0+: eigvecs -> (|1>-|2>)/sqrt2 (1-k), |5> (~1), (|1>+|2>)/sqrt2 (1+k).
    # Ascending order puts |5> in column 2 -> (th12, th13, th23) = (0, 45, 90);
    # pair-first order (1-k, 1+k, ~1) -> (45, 0, 0). (Trial 1 pre-registered (45,0,0) for the
    # ascending order: a comparator error, disclosed in the record.)
    a0 = angles(eigvecs_sorted(1e-6)[1])
    gate("C6-g4a kappa->0+ ascending order limit (0, 45, 90)", a0[0] < 1e-3 and abs(a0[1] - 45) < 1e-3 and abs(a0[2] - 90) < 1e-3,
         f"kappa=1e-6: ({a0[0]:.6f}, {a0[1]:.6f}, {a0[2]:.6f})")
    a0 = angles(pair_first(1e-6)[1])
    gate("C6-g4b kappa->0+ pair-first order limit (45, 0, 0)", abs(a0[0] - 45) < 1e-3 and a0[1] < 1e-3 and a0[2] < 1e-3,
         f"kappa=1e-6: ({a0[0]:.6f}, {a0[1]:.6f}, {a0[2]:.6f})")

    for name, (w, V) in (("ascending", eigvecs_sorted(KAPPA)), ("descending", eigvecs_sorted(KAPPA, True)),
                         ("pair-first", pair_first(KAPPA))):
        t = angles(V)
        print(f"  RESULT C6 kappa=0.24, rows (e,mu,tau)=(1,2,5), columns {name} "
              f"{np.round(w, 6)}: th12 = {t[0]:.4f}, th13 = {t[1]:.4f}, th23 = {t[2]:.4f} deg")
    print("  NuFIT 6.0 3-sigma ranges (th12, th13, th23):")
    boxes = nufit_ranges()
    for b in boxes:
        print(f"    {b['label']:22s} th12 {b['t12']}, th13 {b['t13']}, th23 {b['t23']}")

    ks = np.linspace(1e-5, 1 - 1e-5, 100000)
    canon_hits, perm_hits = {False: [], True: []}, []
    ranges = {False: [[1e9, -1e9] for _ in range(3)], True: [[1e9, -1e9] for _ in range(3)]}
    perms = list(itertools.permutations(range(3)))
    for k in ks:
        w, V = np.linalg.eigh(D_F(k))
        order = np.argsort(w)
        for desc in (False, True):
            o = order[::-1] if desc else order
            t = angles(V[:, o])
            for i in range(3):
                ranges[desc][i][0] = min(ranges[desc][i][0], t[i])
                ranges[desc][i][1] = max(ranges[desc][i][1], t[i])
            if any(in_box(t, b) for b in boxes):
                canon_hits[desc].append(k)
        for pr in perms:
            for pc in perms:
                t = angles(V[np.ix_(pr, pc)])
                for b in boxes:
                    if in_box(t, b):
                        perm_hits.append((k, pr, pc, b["label"], t))
    for desc in (False, True):
        r = ranges[desc]
        print(f"  scan kappa in (0,1), 1e5 pts, canonical {'descending' if desc else 'ascending'}: "
              f"th12 in [{r[0][0]:.3f}, {r[0][1]:.3f}], th13 in [{r[1][0]:.3f}, {r[1][1]:.3f}], "
              f"th23 in [{r[2][0]:.3f}, {r[2][1]:.3f}] deg; joint-3sigma hits: {len(canon_hits[desc])}")
    print(f"  RESULT C6 look-elsewhere (36 row x column permutations x 1e5 kappa x 4 NuFIT rows): {len(perm_hits)} hits")
    if perm_hits:
        kk = sorted({h[0] for h in perm_hits})
        print(f"    hit kappa range [{kk[0]:.5f}, {kk[-1]:.5f}], {len(kk)} distinct kappa; first hits:")
        for h in perm_hits[:6]:
            print(f"    kappa={h[0]:.5f} rows={h[1]} cols={h[2]} {h[3]} angles=({h[4][0]:.3f}, {h[4][1]:.3f}, {h[4][2]:.3f})")
    return canon_hits, perm_hits


# ---------------------------------------------------------------- C7
def critical_points(k, ngrid=200000):
    """Critical points of C on the ellipse Q = 1, parametrised by u(t) = M (cos t, sin t)."""
    # Q(d12, d23) = v^T A v with v = (d12, d23)
    A = 2 * np.array([[k**2 + k**8, k**8], [k**8, k**6 + k**8]])
    w, R = np.linalg.eigh(A)
    M = R @ np.diag(1 / np.sqrt(w))  # v = M (cos t, sin t) has Q = 1

    def u(t):
        return M @ np.array([math.cos(t), math.sin(t)])

    def Ct(t):
        v = u(t)
        return Cform(v[0], v[1], k)

    def dCt(t, h=1e-6):
        return (Ct(t + h) - Ct(t - h)) / (2 * h)

    ts = np.linspace(0, 2 * np.pi, ngrid, endpoint=False)
    vals = np.array([dCt(t) for t in ts])
    crit = []
    for i in range(ngrid):
        a, b = ts[i], ts[(i + 1) % ngrid] + (2 * np.pi if i == ngrid - 1 else 0)
        if vals[i] == 0 or vals[i] * vals[(i + 1) % ngrid] < 0:
            t = optimize.brentq(dCt, a, b, xtol=1e-14)
            v = u(t)
            crit.append((v[0], v[1], Ct(t)))
    return crit, Ct, u


def c7():
    print("\n=== C7: det H on Tr(H^2) = 1  [CONDITIONAL on the symmetric reading of H, Q7] ===")
    # antisymmetric literal reading: det = 0
    dmax = max(abs(np.linalg.det(H_antisym(RNG.standard_normal(3), k))) for k in RNG.uniform(0.05, 1, 1000))
    print(f"  antisymmetric literal H_ij = (a_i - a_j) k^d: max |det H| over 1000 random (a, k) = {dmax:.2e} (det of odd antisymmetric = 0)")
    gate("C7-g0 antisymmetric reading has det H = 0", dmax < 1e-14)
    dev = 0.0
    for _ in range(1000):
        d12, d23, k = *RNG.standard_normal(2), RNG.uniform(0.05, 1)
        H = H_sym(d12, d23, k)
        dev = max(dev, abs(np.linalg.det(H) - Cform(d12, d23, k)), abs(np.trace(H @ H) - Qform(d12, d23, k)))
        dev = max(dev, abs(np.trace(H @ H @ H) / 3 - Cform(d12, d23, k)))
    gate("C7-g1 det H = 2 D12 D13 D23 k^8 = Tr(H^3)/3 and Tr H^2 formula (symmetric build)", dev < 1e-12, f"max dev {dev:.1e}")

    # g2: kappa = 1 symmetry
    crit1, _, _ = critical_points(1.0)
    print(f"  kappa = 1: {len(crit1)} critical points (d12, d23, C):")
    for c in crit1:
        print(f"    ({c[0]:+.6f}, {c[1]:+.6f})  C = {c[2]:+.6f}")
    pts = np.array([[c[0], c[1]] for c in crit1])
    s3_ok = True
    for c in crit1:
        a = (c[0] + c[1], c[1], 0.0)
        for p in itertools.permutations(range(3)):
            b = [a[i] for i in p]
            img = np.array([b[0] - b[1], b[1] - b[2]])
            s3_ok &= np.min(np.linalg.norm(pts - img, axis=1)) < 1e-8
    cmax1 = max(c[2] for c in crit1)
    best1 = max(crit1, key=lambda c: c[2])
    gate("C7-g2a kappa=1 critical set S3-invariant", s3_ok)
    gate("C7-g2b kappa=1 max at D12 = D23 = 1/sqrt12, C = 4/12^1.5",
         abs(cmax1 - 4 / 12**1.5) < 1e-10 and abs(best1[0] - 1 / math.sqrt(12)) < 1e-8 and abs(best1[1] - 1 / math.sqrt(12)) < 1e-8,
         f"C_max = {cmax1:.10f} vs {4 / 12**1.5:.10f}; u = ({best1[0]:.8f}, {best1[1]:.8f})")

    crit, Ct, u = critical_points(KAPPA)
    # second method: SLSQP multistart maximisation of C on Q = 1
    best = None
    for x0 in RNG.standard_normal((200, 2)) * 5:
        r = optimize.minimize(lambda v: -Cform(v[0], v[1], KAPPA), x0, method="SLSQP",
                              constraints=[{"type": "eq", "fun": lambda v: Qform(v[0], v[1], KAPPA) - 1}],
                              options={"ftol": 1e-15, "maxiter": 1000})
        if r.success and abs(Qform(*r.x, KAPPA) - 1) < 1e-9 and (best is None or -r.fun > best[2]):
            best = (r.x[0], r.x[1], -r.fun)
    gmax = max(crit, key=lambda c: c[2])
    gate("C7-g3 grid+brentq global max == SLSQP multistart max (kappa=0.24)",
         abs(gmax[2] - best[2]) <= 1e-9 * abs(gmax[2]) and np.hypot(gmax[0] - best[0], gmax[1] - best[1]) < 1e-5 * np.hypot(*gmax[:2]),
         f"C grid {gmax[2]:.10e} vs SLSQP {best[2]:.10e}; u grid ({gmax[0]:.6e}, {gmax[1]:.6e}) vs SLSQP ({best[0]:.6e}, {best[1]:.6e})")

    print(f"  RESULT C7 kappa = 0.24: {len(crit)} critical points of C on Q = 1 (d12, d23, d13 = d12 + d23, C):")
    for c in sorted(crit, key=lambda c: -c[2]):
        print(f"    D12 = {c[0]:+.6e}, D23 = {c[1]:+.6e}, D13 = {c[0] + c[1]:+.6e}, C = {c[2]:+.6e}, "
              f"D12/D23 = {c[0] / c[1]:+.6e}")
    print(f"  u* (global max of C): D12 : D23 : D13 = 1 : {gmax[1] / gmax[0]:.6e} : {(gmax[0] + gmax[1]) / gmax[0]:.6e}")
    print(f"  |a1-a2| vs |a1-a3|, |a2-a3| at u*: {abs(gmax[0]):.4e} vs {abs(gmax[0] + gmax[1]):.4e}, {abs(gmax[1]):.4e}")

    # masses
    print("  masses: |eig(D_F + r H(u))| sorted, r in [-100, 100] (400001 pts), every critical direction u")
    rs = np.linspace(-100, 100, 400001)
    DF = D_F(KAPPA)
    any_hit = False
    for sc in ("MZ", "1e12"):
        m = lepton_masses(sc)
        print(f"   {sc}: target m_e/m_tau = {m['me'] / m['mtau']:.6e}, m_mu/m_tau = {m['mmu'] / m['mtau']:.6e}")
    targets = {sc: lepton_masses(sc) for sc in ("MZ", "1e12")}
    for ci, c in enumerate(sorted(crit, key=lambda c: -c[2])):
        H = H_sym(c[0], c[1], KAPPA)
        ev = np.sort(np.abs(np.linalg.eigvalsh(DF[None] + rs[:, None, None] * H[None])), axis=1)
        r1, r2 = ev[:, 0] / ev[:, 2], ev[:, 1] / ev[:, 2]
        for sc, m in targets.items():
            t1, t2 = m["me"] / m["mtau"], m["mmu"] / m["mtau"]
            e1, e2 = np.abs(r1 / t1 - 1), np.abs(r2 / t2 - 1)
            worst = np.maximum(e1, e2)
            i = int(np.argmin(worst))
            hit = bool(np.any(worst <= 0.10))
            any_hit |= hit
            if sc == "MZ":
                lim = np.sort(np.abs(np.linalg.eigvalsh(H)))
                print(f"   dir {ci}: |r| -> inf limit ratios |eig H(u)|: m1/m3 = {lim[0] / lim[2]:.4e}, m2/m3 = {lim[1] / lim[2]:.4e}")
            print(f"   dir {ci} (C = {c[2]:+.3e}) {sc}: best r = {rs[i]:+.4f}: m1/m3 = {r1[i]:.4e}, m2/m3 = {r2[i]:.4e}, "
                  f"rel dev ({e1[i]:.3f}, {e2[i]:.3f}); min over r of m1/m3 = {r1.min():.4e}; "
                  f"any r with both within 10%: {hit}")
    print(f"  RESULT C7: any direction/scale/r with both ratios within 10%: {any_hit}  (prediction False)")
    return gmax, any_hit


def main():
    print("flavor-triple-candidates  (files/R1-derivation.md Part 2: C1, C8, C6, C7)")
    print(f"canon: points {POINTS}, kappa = {KAPPA}; D_F(0.24) =\n{np.round(D_F(KAPPA), 8)}")
    c1()
    c8()
    c6()
    c7()
    print("\nGATE SUMMARY:", "ALL PASS" if not FAILS else "FAILED: " + ", ".join(FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

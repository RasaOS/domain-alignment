"""validate-candidates: independent reproduction of flavor-triple-candidates (validator-2, item #17, R1).

Written from the topic record (README.md) only; triple_candidates.py is neither imported nor copied.
Routes differ from the calculator's:
  C1  FFT-mask projector (Fourier side) against an explicit translation-sum projector (position side),
      plus the exact identity P_q P_q' = P_gcd(q,q'); closed-form reason: all are polynomials in the
      one shift operator T, so they commute.
  C8  closed form Q = Tr(D^2)/(Tr D)^2 = (3 + 2(k^2+k^6+k^8))/9; kappa* from numpy.roots of the
      polynomial k^8 + k^6 + k^2 - 3/2; eigenvalues from the characteristic polynomial, not eigh.
  C6  own analytic 3x3 symmetric eigensolver (trigonometric roots + cross-product eigenvectors),
      own kappa grid (2e5 points), all 36 row/column permutations x 4 NuFIT rows.
  C7  homogeneity reduction: C/Q^{3/2} depends only on t = D23/D12, so critical directions are the
      roots of a cubic in t (numpy.roots), no grid and no SLSQP; masses from the characteristic
      polynomial over the whole real r line via s = r/(1-|s|) map plus bounded refinement.
"""
import csv
import itertools
import math
import os

import numpy as np
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
MASSES = os.path.join(CALC, "flavor-emergence-baseline", "data", "running_masses_hz2020.csv")
NUFIT = os.path.join(CALC, "theta23-littlest-seesaw", "data", "nufit6", "nufit6_ranges.csv")
KAPPA = 0.24
PTS = (1, 2, 5)
UNIT = {"GeV": 1.0, "MeV": 1e-3}


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def leptons(scale):
    out = {}
    for r in rows(MASSES):
        if r["scale"] == scale and r["name"] in ("me", "mmu", "mtau"):
            out[r["name"]] = float(r["value"]) * UNIT[r["unit"]]
    return out


def boxes():
    out = []
    for r in rows(NUFIT):
        out.append((f"{r['variant']} {r['ordering']}",
                    [(float(r[f"theta{a}_3s_lo"]), float(r[f"theta{a}_3s_hi"])) for a in ("12", "13", "23")]))
    return out


def DF(k):
    return np.array([[k ** abs(a - b) for b in PTS] for a in PTS], float)


# ---------- own 3x3 symmetric eigensolver (batched) ----------
def eig3(A):
    """A: (n,3,3) real symmetric. Eigenvalues ascending via the trigonometric cubic solution;
    eigenvectors by the largest cross product of two rows of (A - lam I)."""
    A = np.asarray(A, float)
    q = np.trace(A, axis1=1, axis2=2) / 3
    B = A - q[:, None, None] * np.eye(3)
    p = np.sqrt(np.einsum("nij,nij->n", B, B) / 6)
    p_safe = np.where(p > 0, p, 1.0)
    C = B / p_safe[:, None, None]
    r = np.clip(np.linalg.det(C) / 2, -1, 1)
    phi = np.arccos(r) / 3
    l3 = q + 2 * p * np.cos(phi)
    l1 = q + 2 * p * np.cos(phi + 2 * np.pi / 3)
    l2 = 3 * q - l1 - l3
    lam = np.stack([l1, l2, l3], 1)
    V = np.zeros_like(A)
    for j in range(3):
        M = A - lam[:, j, None, None] * np.eye(3)
        cands = np.stack([np.cross(M[:, 0], M[:, 1]), np.cross(M[:, 0], M[:, 2]), np.cross(M[:, 1], M[:, 2])], 1)
        nrm = np.linalg.norm(cands, axis=2)
        best = cands[np.arange(len(A)), np.argmax(nrm, 1)]
        V[:, :, j] = best / np.linalg.norm(best, axis=1)[:, None]
    return lam, V


def pdg_angles(U):
    """U: (n,3,3); PDG convention from |U|: s13 = |Ue3|, t12 = |Ue2|/|Ue1|, t23 = |Umu3|/|Utau3| (deg)."""
    a = np.abs(U)
    t13 = np.degrees(np.arcsin(np.clip(a[:, 0, 2], 0, 1)))
    t12 = np.degrees(np.arctan2(a[:, 0, 1], a[:, 0, 0]))
    t23 = np.degrees(np.arctan2(a[:, 1, 2], a[:, 2, 2]))
    return t12, t13, t23


def pdg_U(t12, t13, t23):
    c, s = np.cos, np.sin
    a, b, g = np.radians([t12, t13, t23])
    R23 = np.array([[1, 0, 0], [0, c(g), s(g)], [0, -s(g), c(g)]])
    R13 = np.array([[c(b), 0, s(b)], [0, 1, 0], [-s(b), 0, c(b)]])
    R12 = np.array([[c(a), s(a), 0], [-s(a), c(a), 0], [0, 0, 1]])
    return R23 @ R13 @ R12


FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


# ---------- C1 ----------
def proj_fft(x, L, q):
    """projector onto period-q functions on Z_L via FFT mask: keep Fourier modes j with j*q = 0 mod L."""
    mask = (np.arange(L) * q) % L == 0
    return np.fft.ifft(np.fft.fft(x, axis=0) * mask[:, None], axis=0).real


def proj_shift(x, L, q):
    """same projector on the position side: the average over the translation orbit {i + jq}, i.e. over
    the residue class i mod q (bincount), returned at every site."""
    cls = np.arange(L) % q
    out = np.empty_like(x)
    for c in range(x.shape[1]):
        out[:, c] = (np.bincount(cls, weights=x[:, c], minlength=q) / (L // q))[cls]
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def c1():
    print("\n=== C1 (validator): sub-cycle projectors, FFT-mask vs translation-sum ===")
    rng = np.random.default_rng(1717)
    # gate: the two implementations agree, idempotent, rank L/q... on small L
    dev, rk = 0.0, True
    for L in range(1, 49):
        I = np.eye(L)
        for q in divisors(L):
            Pf, Ps = proj_fft(I, L, q), proj_shift(I, L, q)
            dev = max(dev, np.abs(Pf - Ps).max(), np.abs(Pf @ Pf - Pf).max())
            rk &= int(round(np.trace(Pf))) == q and np.linalg.matrix_rank(Pf) == q
    gate("V1-g1 FFT-mask == translation-sum projector, idempotent, rank q (L<=48)", dev < 1e-12 and rk, f"max dev {dev:.1e}")
    # positive control: clock (position-diagonal phase) does not commute with a nontrivial projector
    L = 60
    clock = np.exp(2j * np.pi * np.arange(L) / L)
    pc = []
    for q in (2, 3, 5, 12):
        x = rng.standard_normal((L, 3))
        P = lambda y: proj_fft(y.real, L, q) + 1j * proj_fft(y.imag, L, q)
        c = P(clock[:, None] * x) - clock[:, None] * P(x)
        pc.append(np.linalg.norm(c) / np.linalg.norm(x))
    gate("V1-g2 positive control [P, clock] != 0", min(pc) > 0.1, "norms " + ", ".join(f"{v:.3f}" for v in pc))
    # scan: P_m(Z_N) = period-(N/m) projector, lifted to Z_L as period-(N/m)
    nctx, npairs, worst, worst_gcd = 0, 0, 0.0, 0.0
    for N1 in range(1, 61):
        for N2 in range(N1, 61):
            nctx += 1
            L = N1 * N2 // math.gcd(N1, N2)
            x = rng.standard_normal((L, 3))
            for m1 in divisors(N1):
                q1 = N1 // m1
                a = proj_fft(x, L, q1)
                for m2 in divisors(N2):
                    q2 = N2 // m2
                    npairs += 1
                    PQ = proj_fft(proj_shift(x, L, q2), L, q1)       # P(q1) Q(q2) x
                    QP = proj_shift(a, L, q2)                         # Q(q2) P(q1) x
                    worst = max(worst, np.linalg.norm(PQ - QP) / np.linalg.norm(x))
                    g = proj_shift(x, L, math.gcd(q1, q2))
                    worst_gcd = max(worst_gcd, np.linalg.norm(PQ - g) / np.linalg.norm(x))
    print(f"  scanned {nctx} context pairs (N1<=N2<=60), {npairs} projector pairs, 3 random vectors each")
    print(f"  RESULT V-C1: max ||[P_m(N1), P_m'(N2)] x|| / ||x|| = {worst:.3e}")
    print(f"  RESULT V-C1: max ||P_q P_q' x - P_gcd(q,q') x|| / ||x|| = {worst_gcd:.3e}  (exact identity, closed form)")
    return worst


# ---------- C8 ----------
def charpoly_eigs(D):
    """eigenvalues from the characteristic polynomial lam^3 - tr lam^2 + c2 lam - det."""
    tr = np.trace(D)
    c2 = 0.5 * (tr ** 2 - np.trace(D @ D))
    r = np.roots([1, -tr, c2, -np.linalg.det(D)])
    return np.sort(r.real)


def c8():
    print("\n=== C8 (validator): Koide Q, closed form + polynomial root ===")
    Qc = lambda k: (3 + 2 * (k ** 2 + k ** 6 + k ** 8)) / 9
    ev = charpoly_eigs(DF(KAPPA))
    Qe = (ev ** 2).sum() / ev.sum() ** 2
    gate("V8-g1 closed form == charpoly-eigenvalue Q at 0.24", abs(Qc(KAPPA) - Qe) < 1e-13, f"{Qc(KAPPA):.15f} vs {Qe:.15f}")
    print(f"  RESULT V-C8: Q(0.24) = {Qc(KAPPA):.6f}; charpoly eig D_F(0.24) = {np.array2string(ev, precision=6)}")
    roots = np.roots([1, 0, 1, 0, 0, 0, 1, 0, -1.5])   # k^8 + k^6 + k^2 - 1.5
    pos = sorted(r.real for r in roots if abs(r.imag) < 1e-12 and r.real > 0)
    print(f"  positive real roots of k^8 + k^6 + k^2 - 3/2: {pos}")
    ks = pos[0]
    ev2 = charpoly_eigs(DF(ks))
    Q2 = (ev2 ** 2).sum() / ev2.sum() ** 2
    gate("V8-g2 Q at the root == 2/3 (charpoly eigs)", abs(Q2 - 2 / 3) < 1e-12, f"{Q2:.15f}")
    m = ev2 ** 2
    print(f"  RESULT V-C8: kappa* = {ks:.6f}; eig D_F(kappa*) = {np.array2string(ev2, precision=6)}, all positive {bool((ev2 > 0).all())}")
    print(f"  RESULT V-C8: m1/m3 = {m[0] / m[2]:.4e}, m2/m3 = {m[1] / m[2]:.4e}")
    for sc in ("MZ", "1e12"):
        l = leptons(sc)
        s = math.sqrt(l["me"]) + math.sqrt(l["mmu"]) + math.sqrt(l["mtau"])
        print(f"  data {sc}: m_e/m_tau = {l['me'] / l['mtau']:.4e}, m_mu/m_tau = {l['mmu'] / l['mtau']:.4e}, "
              f"Koide Q = {(l['me'] + l['mmu'] + l['mtau']) / s ** 2:.6f}")
    return Qc(KAPPA), ks


# ---------- C6 ----------
def c6():
    print("\n=== C6 (validator): eigvecs(D_F) as PMNS, own 3x3 eigensolver ===")
    rng = np.random.default_rng(1718)
    A = rng.standard_normal((500, 3, 3)); A = A + A.transpose(0, 2, 1)
    lam, V = eig3(A)
    ref = np.linalg.eigh(A)
    res = np.abs(np.einsum("nij,njk->nik", A, V) - V * lam[:, None, :]).max()
    gate("V6-g1 own eig3 vs numpy eigvalsh (500 random symmetric) + residual",
         np.abs(lam - ref[0]).max() < 1e-10 and res < 1e-10, f"eig dev {np.abs(lam - ref[0]).max():.1e}, residual {res:.1e}")
    tt = rng.uniform(1, 89, (200, 3))
    U = np.stack([pdg_U(*t) for t in tt])
    got = np.stack(pdg_angles(U), 1)
    gate("V6-g2 PDG angle round trip", np.abs(got - tt).max() < 1e-10, f"{np.abs(got - tt).max():.1e} deg")
    lam, V = eig3(DF(KAPPA)[None])
    lam, V = lam[0], V[0]
    orders = {"ascending": [0, 1, 2], "descending": [2, 1, 0], "pair-first": [0, 2, 1]}
    for name, o in orders.items():
        a = pdg_angles(V[:, o][None])
        print(f"  RESULT V-C6 kappa=0.24 {name} {np.array2string(lam[o], precision=6)}: "
              f"th12 = {a[0][0]:.4f}, th13 = {a[1][0]:.4f}, th23 = {a[2][0]:.4f} deg")
    # scan
    ks = (np.arange(200000) + 0.5) / 200000
    D = np.stack([DF(k) for k in ks])
    lam, V = eig3(D)
    bx = boxes()
    perms = list(itertools.permutations(range(3)))
    hits, nearest = 0, (np.inf, None)
    for pr in perms:
        for pc in perms:
            U = V[:, pr][:, :, pc]
            t = np.stack(pdg_angles(U), 1)
            for label, b in bx:
                lo = np.array([x[0] for x in b]); hi = np.array([x[1] for x in b])
                out = np.maximum(lo - t, 0) + np.maximum(t - hi, 0)  # deg outside each box side
                worst = out.max(1)
                hits += int((worst == 0).sum())
                i = int(np.argmin(worst))
                if worst[i] < nearest[0]:
                    nearest = (worst[i], (ks[i], pr, pc, label, tuple(np.round(t[i], 3))))
    print(f"  RESULT V-C6: kappa grid 2e5 midpoints on (0,1) x 36 perms x {len(bx)} NuFIT rows: joint 3-sigma hits = {hits}")
    print(f"  closest approach: max per-angle distance outside the box = {nearest[0]:.3f} deg at kappa={nearest[1][0]:.5f}, "
          f"rows {nearest[1][1]}, cols {nearest[1][2]}, {nearest[1][3]}, angles {nearest[1][4]}")
    return hits


# ---------- C7 ----------
def Hsym(d12, d23, k):
    d13 = d12 + d23
    return np.array([[0, d12 * k, d13 * k ** 4], [d12 * k, 0, d23 * k ** 3], [d13 * k ** 4, d23 * k ** 3, 0]])


def crit_t(k):
    """critical t = D23/D12 of f(t) = t(1+t)/Qt^{3/2}, Qt = k^2 + k^6 t^2 + k^8 (1+t)^2.
    f' = 0  <=>  (1+2t) Qt - (3/2) t(1+t) Qt' = 0, a cubic."""
    P = np.polynomial.Polynomial
    t = P([0, 1])
    Qt = k ** 2 + k ** 6 * t ** 2 + k ** 8 * (1 + t) ** 2
    num = (1 + 2 * t) * Qt - 1.5 * t * (1 + t) * Qt.deriv()
    r = num.roots()
    return sorted(x.real for x in r if abs(x.imag) < 1e-10)


def norm_dir(t, k, sign=1.0):
    d12 = sign / math.sqrt(2 * (k ** 2 + k ** 6 * t ** 2 + k ** 8 * (1 + t) ** 2))
    return d12, t * d12


def c7():
    print("\n=== C7 (validator, symmetric reading Q7): critical directions from a cubic in t = D23/D12 ===")
    # gate: kappa = 1 -> equal spacing t = 1, C = 4/12^1.5
    ts1 = crit_t(1.0)
    Cs1 = []
    for t in ts1:
        for s in (1, -1):
            d12, d23 = norm_dir(t, 1.0, s)
            Cs1.append(np.linalg.det(Hsym(d12, d23, 1.0)))
    gate("V7-g1 kappa=1: roots {-2, -1/2, 1}, max C = 4/12^1.5",
         np.allclose(ts1, [-2, -0.5, 1]) and abs(max(Cs1) - 4 / 12 ** 1.5) < 1e-12, f"t = {np.round(ts1, 12)}, Cmax {max(Cs1):.10f}")
    # gate: random-direction check that no direction on Q=1 beats the root maximum (dense independent sample)
    ts = crit_t(KAPPA)
    crit = []
    for t in ts:
        for s in (1, -1):
            d12, d23 = norm_dir(t, KAPPA, s)
            H = Hsym(d12, d23, KAPPA)
            crit.append((d12, d23, np.linalg.det(H), np.trace(H @ H)))
    rng = np.random.default_rng(1719)
    th = rng.uniform(0, 2 * np.pi, 400000)
    best_rand = -np.inf
    d12 = np.cos(th); d23 = np.sin(th) * 30
    Q = 2 * (KAPPA ** 2 * d12 ** 2 + KAPPA ** 6 * d23 ** 2 + KAPPA ** 8 * (d12 + d23) ** 2)
    C = 2 * d12 * d23 * (d12 + d23) * KAPPA ** 8 / Q ** 1.5
    best_rand = C.max()
    cmax = max(c[2] for c in crit)
    gate("V7-g2 Tr H^2 = 1 at roots; random 4e5 directions never exceed root max",
         all(abs(c[3] - 1) < 1e-12 for c in crit) and best_rand <= cmax * (1 + 1e-12), f"root max {cmax:.10e}, random max {best_rand:.10e}")
    print(f"  cubic roots t = D23/D12 at kappa=0.24: {[f'{t:.6e}' for t in ts]}")
    for d12, d23, c, _ in sorted(crit, key=lambda c: -c[2]):
        print(f"    D12 = {d12:+.6e}, D23 = {d23:+.6e}, D13 = {d12 + d23:+.6e}, C = {c:+.6e}")
    g = max(crit, key=lambda c: c[2])
    print(f"  RESULT V-C7: u* D12 : D23 : D13 = 1 : {g[1] / g[0]:.6e} : {(g[0] + g[1]) / g[0]:.6e}")

    # masses: whole real r line via r = s/(1-|s|), s in (-1,1)
    DFk = DF(KAPPA)
    s = np.linspace(-1, 1, 2000001)[1:-1]
    r = s / (1 - np.abs(s))
    print("  masses: |eig(D_F + r H(u))| via own eig3, r over the whole real line (2e6-point s-map + bounded refine)")
    overall_hit = False
    for sc in ("MZ", "1e12"):
        l = leptons(sc)
        T1, T2 = l["me"] / l["mtau"], l["mmu"] / l["mtau"]
        print(f"   {sc}: targets m_e/m_tau = {T1:.6e}, m_mu/m_tau = {T2:.6e}")
        for ci, (d12, d23, c, _) in enumerate(sorted(crit, key=lambda c: -c[2])):
            H = Hsym(d12, d23, KAPPA)

            def worst_of(rr):
                lam, _ = eig3((DFk[None] + np.atleast_1d(rr)[:, None, None] * H[None]))
                m = np.sort(np.abs(lam), 1)
                e1, e2 = np.abs(m[:, 0] / m[:, 2] / T1 - 1), np.abs(m[:, 1] / m[:, 2] / T2 - 1)
                return np.maximum(e1, e2), e1, e2, m

            w = np.empty_like(r)
            for j in range(0, len(r), 200000):
                w[j:j + 200000] = worst_of(r[j:j + 200000])[0]
            i = int(np.argmin(w))
            lo, hi = r[max(i - 1, 0)], r[min(i + 1, len(r) - 1)]
            ref = minimize_scalar(lambda x: worst_of(x)[0][0], bounds=(lo, hi), method="bounded", options={"xatol": 1e-12})
            _, e1, e2, m = worst_of(ref.x)
            hit = bool((w <= 0.10).any())
            overall_hit |= hit
            print(f"   dir {ci} (C = {c:+.3e}) {sc}: best r = {ref.x:+.5f}: m1/m3 = {m[0, 0] / m[0, 2]:.4e}, "
                  f"m2/m3 = {m[0, 1] / m[0, 2]:.4e}, rel dev ({e1[0]:.3f}, {e2[0]:.3f}); any r within 10%: {hit}")
    print(f"  RESULT V-C7: any direction/scale/r with both ratios within 10%: {overall_hit}")


def main():
    print("validate flavor-triple-candidates (validator-2, item #17): own code, record-only")
    print(f"canon: points {PTS}, kappa = {KAPPA}")
    c1()
    c8()
    c6()
    c7()
    print("\nVALIDATOR GATE SUMMARY:", "ALL PASS" if not FAILS else "FAIL " + ", ".join(FAILS))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    raise SystemExit(main())

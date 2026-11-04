#!/usr/bin/env python3
"""
flavor_extra_dimension.py

Question: can an extra orientational dimension (a "stream"/frequency index k
that the 3-D coarse picture sums over) supply the non-inert, externally-oriented
Hermitian Q that the theta23 no-go (theta23_obstruction_paper.tex, Cor. 'External
input required') says is needed?

Model.  E = mu-tau plane (C^2).  Extended space E (x) C^k (k streams).
  H_e^ext  = h_e (x) 1_k                       (charged-lepton side, stream-blind)
  H_nu^ext = (+)_s H_s,  H_s = c_s 1 + (d_s/2) n(2 psi_s)  (stream-resolved)
  Residual freedom: R(theta) (x) 1_k  (the diagonal SO(2); it moves all streams).
Coarse-graining = partial trace over the stream index (what a 3-D observer sees).
Context: all selection here is the (mu,tau) 2-state sector; no divisor mask is
used except in the labelled Z_360 quantization null (G9).
"""
import sys
import numpy as np

rng = np.random.default_rng(20261023)
SX = np.array([[0, 1], [1, 0]], float)
SZ = np.array([[1, 0], [0, -1]], float)
I2 = np.eye(2)

def rot(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])

def herm(gap, xi, c=0.0):
    """real 2x2 symmetric: eigenvalue gap `gap`, eigenvector angle xi."""
    return c * I2 + 0.5 * gap * (np.cos(2 * xi) * SZ + np.sin(2 * xi) * SX)

def fnorm2(M):
    return float(np.sum(np.abs(M) ** 2))

def blockdiag(mats):
    k = len(mats)
    out = np.zeros((2 * k, 2 * k))
    for s, M in enumerate(mats):
        out[2 * s:2 * s + 2, 2 * s:2 * s + 2] = M
    return out

def Hnu_ext(ds, psis, cs=None):
    cs = np.zeros(len(ds)) if cs is None else cs
    return blockdiag([herm(d, p, c) for d, p, c in zip(ds, psis, cs)])

def He_ext(de, xie, k, ce=0.0):
    return np.kron(np.eye(k), herm(de, xie, ce))

def Rext(t, k):
    return np.kron(np.eye(k), rot(t))

def E_fine(He, Hn, t, k):
    R = Rext(t, k)
    Hr = R.T @ Hn @ R
    C = He @ Hr - Hr @ He
    return fnorm2(C)

def overlap(He, Hn, t, k):
    R = Rext(t, k)
    return float(np.trace(He @ R.T @ Hn @ R))

def coarse(Hn, k):
    """partial trace over stream index, as a 2x2 (sum over streams)."""
    return sum(Hn[2 * s:2 * s + 2, 2 * s:2 * s + 2] for s in range(k))

gates = []
def gate(name, ok, detail=""):
    gates.append((name, bool(ok)))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {detail}")

TH = np.linspace(0, np.pi, 721)   # period of everything is pi/2; pi covers it twice

def argmins(f):
    v = np.array([f(t) for t in TH[:-1]])
    return TH[:-1][np.argmin(v)], v

print("=" * 76)
print("G1-G4  ground truth: reproduce the paper's no-go for ONE stream (k=1)")
# G1 overlap formula   Tr(He Hnu(t)) = 2 ce cn + 1/2 de dn cos 2(t+psi0)  [real frame]
worst1 = worst2 = 0.0
for _ in range(200):
    de, dn = rng.uniform(0.2, 3, 2); xe, xn = rng.uniform(0, np.pi, 2)
    ce, cn = rng.uniform(-1, 1, 2); t = rng.uniform(0, np.pi)
    He, Hn = herm(de, xe, ce), herm(dn, xn, cn)
    R = rot(t)
    tr = np.trace(He @ R.T @ Hn @ R)
    # R^T H(xi_n) R = H(xi_n - t): psi0 = xi_e - xi_n, theta advances Bloch by... paper: +theta
    pred = 2 * ce * cn + 0.5 * de * dn * np.cos(2 * (xe - xn + t))
    worst1 = max(worst1, abs(tr - pred))
    C = He @ R.T @ Hn @ R - R.T @ Hn @ R @ He
    worst2 = max(worst2, abs(fnorm2(C) - 0.5 * de**2 * dn**2 * np.sin(2 * (xe - xn + t))**2))
gate("G1 single-invariant overlap formula (Thm 1)", worst1 < 1e-12, f"max err {worst1:.1e}")
gate("G2 commutator closed form C sin^2 (Thm 4)", worst2 < 1e-12, f"max err {worst2:.1e}")
# G3 k=1: stationary points of E are at theta+psi0 in (pi/4)Z for random parameters
bad = 0
for _ in range(100):
    de, dn = rng.uniform(0.2, 3, 2); xe, xn = rng.uniform(0, np.pi, 2)
    He, Hn = He_ext(de, xe, 1), Hnu_ext([dn], [xn])
    v = np.array([E_fine(He, Hn, t, 1) for t in TH])
    dv = np.gradient(v, TH)
    sc = np.where(np.sign(dv[:-1]) * np.sign(dv[1:]) < 0)[0]
    for i in sc:
        t = TH[i]
        x = (t + xe - xn) % (np.pi / 4)
        if min(x, np.pi / 4 - x) > 1.5 * (TH[1] - TH[0]): bad += 1
gate("G3 k=1 stationary set frozen at (pi/4)Z", bad == 0, f"{bad} violations / 100 draws")
# G4 k=1: E is a function of the overlap invariant alone (same overlap => same E)
viol = 0
for _ in range(100):
    de, dn = rng.uniform(0.2, 3, 2); xe, xn = rng.uniform(0, np.pi, 2)
    He, Hn = He_ext(de, xe, 1), Hnu_ext([dn], [xn])
    t1 = rng.uniform(0, np.pi)
    t2 = -t1 - 2 * (xe - xn)          # cos2(t+psi0) equal, sin sign flipped
    o1, o2 = overlap(He, Hn, t1, 1), overlap(He, Hn, t2, 1)
    if abs(o1 - o2) < 1e-10 and abs(E_fine(He, Hn, t1, 1) - E_fine(He, Hn, t2, 1)) > 1e-8: viol += 1
gate("G4 k=1: E(theta) = G(overlap) (single-invariant reduction)", viol == 0, f"{viol} violations")

print("\nG5  extension: does a second stream break the single-invariant reduction?")
# G5 k=2: two thetas with IDENTICAL overlap but DIFFERENT E exist (Thm 1 fails on E (x) C^2)
cnt, tot = 0, 0
for _ in range(200):
    ds = rng.uniform(0.3, 2, 2); ps = rng.uniform(0, np.pi, 2)
    de, xe = rng.uniform(0.3, 2), rng.uniform(0, np.pi)
    He, Hn = He_ext(de, xe, 2), Hnu_ext(ds, ps)
    # overlap(theta) = c + A cos(2 theta + phi); mirror point: theta' with same overlap
    z = sum(ds[s] * np.exp(2j * (xe - ps[s])) for s in range(2))  # Bloch sum
    t0 = rng.uniform(0, np.pi); phi = np.angle(z)
    # overlap ~ Re(z e^{2i t}) ; mirror about argument: 2t' = -2t - 2phi
    t1 = t0; t2 = -t0 - phi
    if abs(overlap(He, Hn, t1, 2) - overlap(He, Hn, t2, 2)) < 1e-9:
        tot += 1
        if abs(E_fine(He, Hn, t1, 2) - E_fine(He, Hn, t2, 2)) > 1e-8: cnt += 1
gate("G5 k=2: E is NOT a function of the overlap alone", cnt > 0.5 * max(tot, 1),
     f"{cnt}/{tot} mirror pairs differ in E")

print("\nG7  coarse-graining: a functional of the COARSE pair stays frozen")
bad = 0; frus = 0
for _ in range(100):
    k = 3
    ds = rng.uniform(0.3, 2, k); ps = rng.uniform(0, np.pi, k)
    de, xe = rng.uniform(0.3, 2), rng.uniform(0, np.pi)
    Hn = Hnu_ext(ds, ps)
    Hc = coarse(Hn, k); He2 = herm(de, xe)
    def Ec(t):
        Hr = rot(t).T @ Hc @ rot(t); C = He2 @ Hr - Hr @ He2; return fnorm2(C)
    # coarse E must be C sin^2 with minimiser 0: check min value ~0 on grid
    vc = np.array([Ec(t) for t in TH])
    HeE = He_ext(de, xe, k)
    vf = np.array([E_fine(HeE, Hn, t, k) for t in TH])
    if vc.min() > 1e-3 * vc.max(): bad += 1
    frus += vf.min() > 1e-3 * vf.max()
gate("G7 coarse functional reaches E=0 (alignment) in every draw; the fine one is frustrated in most",
     bad == 0 and frus > 90, f"coarse violations {bad}/100; fine frustrated {frus}/100")

print("\nG8  the unfrozen minimiser: theta23 from two near-cancelling streams")
# analytic law (near cancellation, d1 ~ d2 = d, stream-2 axis at psi1 + pi/2 + eps/2... )
def theta23_two_stream(d1, d2, p1, p2, xe=0.0, brute=False):
    ds, ps = [d1, d2], [p1, p2]
    He, Hn = He_ext(1.0, xe, 2), Hnu_ext(ds, ps)
    # fine minimiser from the fourth harmonic: E = const - 1/2 sum w cos4(t + xe? ) ...
    Z4 = sum(ds[s]**2 * np.exp(4j * (ps[s] - xe)) for s in range(2))  # E=const-1/2*sum w cos4(t-(psi_s-xe))
    tstar = np.angle(Z4) / 4             # defined mod pi/2
    # verify against brute force
    err = 0.0
    if brute:
        tb, _ = argmins(lambda t: E_fine(He, Hn, t, 2))
        err = abs(((tb - tstar) + np.pi / 4) % (np.pi / 2) - np.pi / 4)
    Hc = coarse(Hn, 2)
    # coarse eigenvector angle (of the + eigenvalue) after rotating by t*: frame vs H_e axis xe
    def th23(t):
        Hr = rot(t).T @ Hc @ rot(t)
        w, v = np.linalg.eigh(Hr)
        a = np.arctan2(v[1, 1], v[0, 1])                     # + eigenvector angle
        psi = (a - xe) % np.pi                                # angle to H_e + axis, mod pi
        return psi if psi <= np.pi / 2 else np.pi - psi        # PMNS |U| fold
    return th23(tstar), th23(tstar + np.pi / 2), err, np.linalg.norm(
        [np.trace(Hc @ SZ), np.trace(Hc @ SX)]) / 2

# closed-form Z4 minimiser equals brute force (ground truth for the fine minimiser)
errs = []
for _ in range(100):
    d1, d2 = rng.uniform(0.3, 2, 2); p1, p2 = rng.uniform(0, np.pi, 2)
    errs.append(theta23_two_stream(d1, d2, p1, p2, brute=True)[2])
gate("G8a closed-form fine minimiser 4*t = +arg sum d_s^2 e^{4i psi_s} == brute force",
     max(errs) < 6e-3, f"max |dt| {max(errs):.1e} rad")
# octant pair: t* and t*+pi/2 give theta23 and pi/2 - theta23
pairs = []
for _ in range(100):
    d1, d2 = rng.uniform(0.3, 2, 2); p1, p2 = rng.uniform(0, np.pi, 2)
    a, b, *_ = theta23_two_stream(d1, d2, p1, p2)
    pairs.append(abs(a + b - np.pi / 2) if abs(a + b - np.pi / 2) < 1 else abs(a - b))
gate("G8b fine functional cannot tell t from t+pi/2 -> theta23 and 90-theta23 degenerate",
     max(pairs) < 2e-3, f"max |a+b-90deg| {np.degrees(max(pairs)):.2e} deg")

print("\nG9  near-cancellation law and what it predicts")
# equal-ish streams; stream 2 axis = stream 1 axis + pi/2 + eps/2  (Bloch antipodal + eps)
print("  streams (d1,d2), eps = Bloch-angle mismatch from exact antipode (rad)")
print("   d1/d2   eps     coarse gap   theta23(deg)   [0.5*atan2(d2*sin eps, d1-d2*cos eps)]")
maxdev = 0
for r in [1.0, 1.02, 1.1, 1.5, 3.0]:
    for eps in [0.01, 0.1, 0.5]:
        d2 = 1.0; d1 = r
        p1 = 0.3; p2 = p1 + np.pi / 2 + eps / 2
        a, b, e, gap = theta23_two_stream(d1, d2, p1, p2)
        # analytic: Bloch sum of stream2 = d2 e^{i(2p1+pi+eps)} -> perpendicular comp d2*sin(eps)
        # coarse axis offset from stream-1 axis = 0.5*atan2(d2*sin(-eps)*(-1)..) ; use magnitude
        pred = 0.5 * np.arctan2(d2 * np.sin(eps), d1 - d2 * np.cos(eps))
        pred = abs(pred) if abs(pred) <= np.pi / 2 else np.pi - abs(pred)
        # fine alignment ~ stream-axes mean; for small eps compare modulo the octant pair
        cand = [a, b]
        dev = min(abs(c - pred) for c in cand) if r < 1.5 else min(abs(c - pred) for c in cand)
        print(f"   {r:5.2f}  {eps:5.2f}   {gap:9.4f}   {np.degrees(a):7.3f}/{np.degrees(b):7.3f}   pred {np.degrees(pred):7.3f}")
        if eps <= 0.1: maxdev = max(maxdev, dev)
# exact closed form for ANY k: theta23 = fold( 1/2 arg B - 1/4 arg Z4 ),  B = sum d_s e^{2i(psi_s-xe)}
def fold(a):
    a = a % np.pi
    return a if a <= np.pi / 2 else np.pi - a
worst = 0
for _ in range(300):
    k = int(rng.integers(2, 6)); xe = rng.uniform(0, np.pi)
    ds = rng.uniform(0.3, 2, k); ps = rng.uniform(0, np.pi, k)
    Hn = Hnu_ext(ds, ps)
    B = np.sum(ds * np.exp(2j * (ps - xe))); Z4 = np.sum(ds**2 * np.exp(4j * (ps - xe)))
    pred = fold(0.5 * np.angle(B) - 0.25 * np.angle(Z4))
    He = He_ext(1.0, xe, k)
    tb, _ = argmins(lambda t: E_fine(He, Hn, t, k))
    Hc = coarse(Hn, k); Hr = rot(tb).T @ Hc @ rot(tb)
    v = np.linalg.eigh(Hr)[1][:, 1]
    num = fold(np.arctan2(v[1], v[0]) - xe)
    # grid resolution + near-degenerate Z4 ambiguity: compare modulo the octant pair
    worst = max(worst, min(abs(num - pred), abs(num - (np.pi / 2 - pred))) if abs(Z4) > 0.3 * np.sum(ds**2) else 0)
gate("G9x exact law theta23 = fold(1/2 arg B - 1/4 arg Z4) == brute force (k=2..5)", worst < 0.02, f"max dev {np.degrees(worst):.2f} deg (grid {np.degrees(TH[1]-TH[0]):.2f})")
gate("G9 small-eps law tan(2 theta23) ~ d2 eps/(d1-d2) tracks the minimiser (to O(eps^2) frame shift)",
     maxdev < np.radians(3.0), f"max dev {np.degrees(maxdev):.2f} deg at eps<=0.1")

print("\nG10  parameter count: does coarse data pin the fine parameters?")
# 2 streams -> free (d1/d2, eps, scale). Observables: coarse gap/scale, theta23. 3 -> 2.
# map random fine draws to (gap, theta23): is the image onto the whole window?
ths, gps = [], []
for _ in range(4000):
    d1 = rng.uniform(0.5, 2); d2 = 1.0; eps = rng.uniform(-np.pi / 2, np.pi / 2)
    p1 = rng.uniform(0, np.pi); p2 = p1 + np.pi / 2 + eps / 2
    a, b, e, gap = theta23_two_stream(d1, d2, p1, p2)
    ths.append(np.degrees(a)); gps.append(gap / (d1 + d2))
ths, gps = np.array(ths), np.array(gps)
near = gps < 0.1
print(f"  fine draws: {len(ths)}; near-cancelling (coarse gap < 10% of stream sum): {near.sum()}")
for lo, hi in [(0, 15), (15, 30), (30, 41), (41, 51), (51, 60), (60, 75), (75, 90)]:
    f_all = np.mean((ths >= lo) & (ths < hi)); f_nc = np.mean((ths[near] >= lo) & (ths[near] < hi))
    print(f"   theta23 in [{lo:2d},{hi:2d}) deg:  all {f_all:5.3f}   near-cancelling {f_nc:5.3f}")
win = (ths >= 41) & (ths <= 51)
gate("G10 image of fine parameters covers theta23 window AND outside (no prediction w/o fixing d1/d2, eps)",
     0.05 < win.mean() < 0.95 and ths.min() < 20 and ths.max() > 70,
     f"window fraction {win.mean():.3f}, range [{ths.min():.1f},{ths.max():.1f}] deg")

print("\nG11  frequency-as-dimension: helical twist psi_k = k*alpha with cycle closure")
print("  K streams (harmonic slots), weights w_k = k^-p, alpha = pi*j/K (closure K*alpha = pi*j)")
rows = []
for K in [2, 3, 4, 6, 12]:
    for p in [0.0, 1.0, 2.0]:
        outs = []
        for j in range(K):
            ks = np.arange(1, K + 1); w = ks**(-p); psi = ks * np.pi * j / K
            Z4 = np.sum(w**2 * np.exp(4j * psi)); Z2 = np.sum(w * np.exp(2j * psi))
            outs.append((abs(Z4) / np.sum(w**2), abs(Z2) / np.sum(w)))
        rows.append((K, p, min(o[0] for o in outs), max(o[0] for o in outs)))
        print(f"   K={K:2d} p={p:3.1f}: |Z4|/sum(w^2) range over j: {rows[-1][2]:.3f}..{rows[-1][3]:.3f}")
unif0 = [r for r in rows if r[1] == 0.0]
gate("G11 uniform weights over a CLOSED cycle often restore a flat direction (Z4=0): symmetry back",
     any(r[2] < 1e-9 for r in unif0), "uniform-weight closed helices with |Z4|=0 exist")

print("\nG12  quantization null: does cycle-closure quantization (Z_360 context) discriminate?")
# simplest closure-quantized candidate: stream offset eps = 2*pi*j/N, N = d | 360.
divs = [d for d in range(1, 361) if 360 % d == 0]
angs = set()
for d in divs:
    for j in range(d):
        eps = 2 * np.pi * j / d
        angs.add(round(np.degrees(0.5 * eps) % 90, 6))
ang = np.array(sorted(angs))
inwin = ((ang >= 41) & (ang <= 51)).sum()
print(f"  distinct quantized theta23 values in [0,90): {len(ang)}; grid min spacing {np.min(np.diff(ang)):.3f} deg")
print(f"  inside 3-sigma window [41,51] deg: {inwin}/{len(ang)} = {inwin/len(ang):.3f} (window is 10/90 = 0.111 of range)")
gate("G12 Z_360 quantization fills the angle range at <=1 deg: zero discriminating power",
     np.max(np.diff(ang)) <= 1.0 + 1e-9, f"max gap {np.max(np.diff(ang)):.3f} deg")

print("\n" + "=" * 76)
nf = [n for n, ok in gates if not ok]
print(f"gates: {len(gates) - len(nf)}/{len(gates)} pass" + (f"; FAILED: {nf}" if nf else ""))
sys.exit(1 if nf else 0)

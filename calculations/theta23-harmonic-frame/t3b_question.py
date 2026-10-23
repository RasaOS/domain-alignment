#!/usr/bin/env python3
"""
theta23-harmonic-frame — T3b QUESTION (R1-T3b, candidate D3b, item #27).

Pre-registration + amendment: README.md (commits 6e6ff74, e92d5af).
Q = R diag(0, c_mu, c_tau) R^T, label ratio r = c_tau / c_mu (direction form, so
r = inf is included).  E = span(nu2, nu3) of the real data U (delta 0 / 180).
theta_min(r)   = min rotation angle t(R) with M23(R) = u2^T Q u3 = 0  (chi23 = 0)
theta_joint(r) = min t(R) with M23 = 0 and M12 = 0                    (solar pair too)
Null: Haar, F(t) = (t - sin t)/pi.  (e): divisor angles 360/d, d = 2..60.

Method: dense axis-angle grid over the rotation ball, then SLSQP refinement from
the best grid candidates.  M23 is linear in the labels: c_mu A(R) + c_tau B(R).

Context declaration (D360 rule): no cycle projector; 360/d appears as an angle
(degrees) only, d scanned 2..60 with its look-elsewhere rate.
Deterministic.  Exit 0 iff every validation check passes.
"""
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame_lib as L  # noqa: E402

T3 = L.load_t3()
pdg, NUFIT, rstar = T3["pdg"], T3["NUFIT"], T3["rstar"]
DEG = 180 / np.pi
FAILS = []


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAILS.append(name)


def off(R, U, i, j, n):
    """u_i^T R diag(n) R^T u_j, vectorised over R (..., 3, 3)."""
    a = np.einsum("...ki,k->...i", R, U[:, i].real)   # R^T u_i
    b = np.einsum("...ki,k->...i", R, U[:, j].real)
    return np.sum(a * np.asarray(n) * b, axis=-1)


def solve(U, n, joint, grid, extra_starts=(), ncand=8, full=False):
    """min t(R) subject to M23 = 0 (and M12 = 0 if joint; all three if full)."""
    W, Rg, tg = grid
    f23 = off(Rg, U, 1, 2, n)
    score = np.abs(f23)
    if joint or full:
        score = np.maximum(score, np.abs(off(Rg, U, 0, 1, n)))
    if full:
        score = np.maximum(score, np.abs(off(Rg, U, 0, 2, n)))
    scale = max(np.max(np.abs(n)), 1e-300)
    ok = score < 0.03 * scale
    idx = np.nonzero(ok)[0]
    idx = list(idx[np.argsort(tg[idx])][:ncand]) if len(idx) else []
    idx += list(np.argsort(score)[:ncand]) + list(np.argsort(tg + 20 * np.pi * score / scale)[:ncand])
    idx = list(dict.fromkeys(int(k) for k in idx))
    starts = [W[k] for k in idx] + list(extra_starts) + struct_starts(U)
    cons = [{"type": "eq", "fun": lambda w: off(L.rodrigues(w), U, 1, 2, n) / scale}]
    if joint or full:
        cons.append({"type": "eq", "fun": lambda w: off(L.rodrigues(w), U, 0, 1, n) / scale})
    if full:
        cons.append({"type": "eq", "fun": lambda w: off(L.rodrigues(w), U, 0, 2, n) / scale})
    best = (np.inf, None)
    for w0 in starts:
        res = optimize.minimize(lambda w: w @ w, w0, jac=lambda w: 2 * w, constraints=cons,
                                method="SLSQP", options={"ftol": 1e-14, "maxiter": 300})
        w = res.x
        viol = max(abs(c["fun"](w)) for c in cons)
        if viol < 1e-10:
            t = float(L.rot_angle(L.rodrigues(w)))
            if t < best[0]:
                best = (t, w)
    return best


def min_rot(x, y):
    """axis-angle vector of the minimal rotation taking unit x to unit y."""
    c = np.cross(x, y)
    sn, cs = np.linalg.norm(c), float(np.dot(x, y))
    if sn < 1e-14:
        return np.zeros(3) if cs > 0 else np.array([np.pi, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, np.pi, 0])
    return c / sn * math.atan2(sn, cs)


def struct_starts(U):
    out = []
    for al in range(3):
        for k in range(3):
            for sg in (1, -1):
                out.append(min_rot(np.eye(3)[al], sg * U[:, k].real))
    return out


def joint_closed_form(U):
    """M12 = M23 = 0  <=>  nu2 is an eigenvector of Q  <=>  R e_alpha = +-nu2: angle min_alpha arccos|U_alpha2|."""
    return float(np.min(np.arccos(np.abs(U[:, 1].real))))


def ray_min(U, n, naxes=3000, nal=1801):
    """independent route: Fibonacci sphere of axes, full 1D root scan of M23 along each ray alpha in (0, pi]."""
    i = np.arange(naxes) + 0.5
    ph = np.arccos(1 - 2 * i / naxes)
    th = np.pi * (1 + 5 ** 0.5) * i
    axes = np.column_stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)])
    al = np.linspace(1e-9, np.pi, nal)
    best = np.inf
    for c0 in range(0, naxes, 300):
        Wc = axes[c0:c0 + 300, None, :] * al[None, :, None]
        f = off(L.rodrigues(Wc), U, 1, 2, n)
        sc = np.sign(f[:, :-1]) * np.sign(f[:, 1:]) <= 0
        has = sc.any(axis=1)
        if has.any():
            first = np.argmax(sc[has], axis=1)
            best = min(best, float(np.min(al[first])))
    return best


def single_axis_bound(U, n):
    """smallest |alpha| with M23 = 0 for rotations about a coordinate axis."""
    al = np.linspace(-np.pi, np.pi, 40001)
    best = np.inf
    for k in range(3):
        W = np.zeros((len(al), 3))
        W[:, k] = al
        f = off(L.rodrigues(W), U, 1, 2, n)
        sc = np.nonzero(np.sign(f[:-1]) * np.sign(f[1:]) <= 0)[0]
        for s in sc:
            def g(a, k=k):
                w = np.zeros(3)
                w[k] = a
                return off(L.rodrigues(w), U, 1, 2, n)
            a0 = optimize.brentq(g, al[s], al[s + 1], xtol=1e-15) if g(al[s]) * g(al[s + 1]) < 0 else al[s]
            best = min(best, abs(a0))
    return best


def full_diag_closed_form(U):
    """min over permutations P and sign matrices S, det(U P S) = +1, of t(U P S)."""
    from itertools import permutations, product
    best = np.inf
    for p in permutations(range(3)):
        P = np.eye(3)[:, p]
        for s in product((1, -1), repeat=3):
            M = U.real @ P @ np.diag(s)
            if np.linalg.det(M) > 0:
                best = min(best, float(L.rot_angle(M)))
    return best


print("# T3b question: harmonic frame R != flavor; minimal tilt aligning Q_E with the eps-frame")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
T0 = time.time()

# axis-angle grid over the ball |w| <= pi
h = 2 * np.pi / 48
ax = np.arange(-np.pi, np.pi + 1e-12, h)
W = np.array(np.meshgrid(ax, ax, ax, indexing="ij")).reshape(3, -1).T
W = W[np.linalg.norm(W, axis=1) <= np.pi]
Rg = L.rodrigues(W)
GRID = (W, Rg, L.rot_angle(Rg))
print(f"# grid: step {h * DEG:.3f} deg, {len(W)} rotations")

SMALL = [Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2), Fraction(3), Fraction(-3),
         Fraction(1, 3), Fraction(-1, 3), Fraction(3, 2), Fraction(-3, 2), Fraction(2, 3), Fraction(-2, 3),
         Fraction(-1)]
nvec = lambda r: (0.0, 1.0, float(r))
CELLS = [(row, dd) for row in NUFIT for dd in (0.0, 180.0)]

# =====================================================================================
print("\nPART 0  validation")
rng = np.random.default_rng(20261023)
w0s = [rng.uniform(-0.3, 0.3, 3) for _ in range(3)]
worst0 = 0.0
for (lab, order, t12, t13, t23, dl, dm21, dm3l, w3), dd in CELLS:
    U = pdg(t12, t13, t23, dd)
    t, _ = solve(U, nvec(rstar(U, 1, 2)), False, GRID, extra_starts=w0s)
    worst0 = max(worst0, t)
check("theta_min(r*) = 0, all 8 cells", worst0 * DEG < 1e-6, f"max {worst0 * DEG:.1e} deg")

U = pdg(33.68, 8.52, 48.5, 0.0)
bad_ax = bad_haar = 0
gap_h = []
q = rng.standard_normal((200000, 4))
q /= np.linalg.norm(q, axis=1, keepdims=True)
ang = 2 * np.arccos(np.clip(np.abs(q[:, 0]), 0, 1))
axis = np.sign(q[:, :1]) * q[:, 1:] / np.maximum(np.linalg.norm(q[:, 1:], axis=1, keepdims=True), 1e-300)
Rh = L.rodrigues(axis * ang[:, None])
th_h = L.rot_angle(Rh)
for r in SMALL:
    n = nvec(r)
    t, _ = solve(U, n, False, GRID)
    sab = single_axis_bound(U, n)
    bad_ax += not (t <= sab + 1e-9)
    Bm = U[:, 1:3].real
    M = np.einsum("ia,nik,k,njk,jb->nab", Bm, Rh, np.array(n), Rh, Bm, optimize=True)
    chi = 0.5 * np.degrees(np.arctan2(2 * M[:, 0, 1], M[:, 0, 0] - M[:, 1, 1]))
    chi = np.where(chi > 45, chi - 90, np.where(chi <= -45, chi + 90, chi))
    sel = np.abs(chi) < 0.01
    if sel.any():
        gap_h.append(np.min(th_h[sel]) - t)
        bad_haar += not (np.min(th_h[sel]) >= t - 1e-6)
check("theta_min <= single-axis bound (13 small r, NO IC19 d0)", bad_ax == 0, f"violations {bad_ax}")
check("theta_min <= dense-Haar bound (200000 Haar R, |chi|<0.01 deg)", bad_haar == 0,
      f"violations {bad_haar}; min (Haar - theta_min) over r = {min(gap_h) * DEG:.3f} deg")
cf = full_diag_closed_form(U)
tf, _ = solve(U, (0.0, 1.0, 2.0), False, GRID, full=True, ncand=24)
check("full diagonalisation: SLSQP (3 constraints) = closed form min t(U P S)", abs(tf - cf) < 1e-7,
      f"SLSQP {tf * DEG:.8f} deg, closed form {cf * DEG:.8f} deg")
bad_j = 0
for r in SMALL:
    tm, _ = solve(U, nvec(r), False, GRID)
    tj, _ = solve(U, nvec(r), True, GRID)
    bad_j += not (tm - 1e-9 <= tj <= cf + 1e-9)
check("theta_min <= theta_joint <= full-diagonal closed form (13 small r)", bad_j == 0, f"violations {bad_j}")
worst_j = 0.0
for (lab, order, t12, t13, t23, dl, dm21, dm3l, w3), dd in CELLS:
    Uc = pdg(t12, t13, t23, dd)
    for r in SMALL:
        tj, _ = solve(Uc, nvec(r), True, GRID)
        worst_j = max(worst_j, abs(tj - joint_closed_form(Uc)))
check("theta_joint = min_alpha arccos|U_alpha2| (nu2 a Q-eigenvector), 13 r x 8 cells", worst_j * DEG < 1e-6,
      f"max |diff| {worst_j * DEG:.1e} deg")
gaps = []
bad_ray = 0
for r in SMALL:
    tm, _ = solve(U, nvec(r), False, GRID)
    tr = ray_min(U, nvec(r))
    gaps.append(tr - tm)
    bad_ray += not (-0.11 / DEG <= tr - tm < 0.5 / DEG)
check("theta_min = ray-scan global min (3000 axes x 1801 angles) within [-0.11, +0.5] deg, 13 small r",
      bad_ray == 0, f"ray - SLSQP in [{min(gaps) * DEG:.4f}, {max(gaps) * DEG:.4f}] deg")
if FAILS:
    print(f"\nVALIDATION FAILED: {FAILS}; no novel number quoted")
    sys.exit(1)
print(f"  -> validation passed; novel numbers follow  [{time.time() - T0:.0f} s]")

# =====================================================================================
print("\nPART 1  small-denominator set: theta_min, theta_joint, Haar F, per cell (degrees)")
DIV = np.array([360.0 / d for d in range(2, 61)])
res_small = {}
for (lab, order, t12, t13, t23, dl, dm21, dm3l, w3), dd in CELLS:
    U = pdg(t12, t13, t23, dd)
    print(f"   {lab} delta={dd:3.0f}: full-diagonal closed form {full_diag_closed_form(U) * DEG:.4f} deg")
    for r in SMALL:
        tm, _ = solve(U, nvec(r), False, GRID)
        tj = joint_closed_form(U)          # validated in PART 0 (= SLSQP joint, 13 r x 8 cells)
        res_small[(lab, dd, r)] = (tm, tj)
        print(f"     r={str(r):>5s}: theta_min {tm * DEG:8.4f}  F {L.F_haar(tm):.5f} | theta_joint {tj * DEG:8.4f}  F {L.F_haar(tj):.5f}")
print("\n   r with F(theta_min) < 0.05 in all four variants at fixed delta:")
for dd in (0.0, 180.0):
    hits = [str(r) for r in SMALL if all(L.F_haar(res_small[(row[0], dd, r)][0]) < 0.05 for row in NUFIT)]
    hitsj = [str(r) for r in SMALL if all(L.F_haar(res_small[(row[0], dd, r)][1]) < 0.05 for row in NUFIT)]
    print(f"   delta={dd:3.0f}: theta_min {hits if hits else 'none'}; theta_joint {hitsj if hitsj else 'none'}")

# =====================================================================================
print("\nPART 2  divisor-angle test (e): theta_min / theta_joint spread over the theta23 window")


def lookelse(hw):
    """fraction of [0, 180] within hw of some 360/d, d = 2..60."""
    x = np.linspace(0, 180, 180001)
    return float(np.mean(np.min(np.abs(x[:, None] - DIV[None, :]), axis=1) <= hw)) if hw > 0 else 0.0


for (lab, order, t12, t13, t23, dl, dm21, dm3l, w3), dd in CELLS:
    wins = [("3sig", w3)] + ([("1sig", (47.6, 49.2))] if lab == "NO IC19" else [])
    for wn, (lo, hi) in wins:
        for kind in ("min", "joint"):
            hitsd = []
            for r in SMALL:
                vals = []
                for tt in np.linspace(lo, hi, 7):
                    Uw = pdg(t12, t13, tt, dd)
                    vals.append((joint_closed_form(Uw) if kind == "joint" else solve(Uw, nvec(r), False, GRID)[0]) * DEG)
                a, b = min(vals), max(vals)
                hw = (b - a) / 2
                cen = (a + b) / 2
                near = DIV[np.argmin(np.abs(DIV - cen))]
                hit = bool(np.any((DIV >= a) & (DIV <= b)))
                if hit:
                    hitsd.append(f"{r}: [{a:.3f},{b:.3f}] contains {360 / near:.0f}->360/{round(360 / near)}, LE {lookelse(hw):.3f}")
                res_small[(lab, dd, r, wn, kind)] = (a, b, hit, lookelse(hw))
            spreads = [res_small[(lab, dd, r, wn, kind)][1] - res_small[(lab, dd, r, wn, kind)][0] for r in SMALL]
            print(f"   {lab} d={dd:3.0f} {wn} theta_{kind}: spread {min(spreads):.3f}-{max(spreads):.3f} deg;"
                  f" divisor hits {len(hitsd)}/13" + ("" if not hitsd else " :: " + " | ".join(hitsd)))

# =====================================================================================
print("\nPART 3  distribution over the symmetric-residue r grid (N = 2..60, n_mu != n_tau)")
rs = set()
for N in range(2, 61):
    L_ = range(-((N - 1) // 2), N // 2 + 1)
    for a in L_:
        for b in L_:
            if a != b:
                rs.add(("inf",) if a == 0 else (Fraction(b, a),))
grid_r = sorted([x[0] for x in rs if x[0] != "inf"]) + ["inf"]
print(f"   distinct r: {len(grid_r)} (incl. inf)")
for (lab, order, t12, t13, t23, dl, dm21, dm3l, w3), dd in CELLS:
    U = pdg(t12, t13, t23, dd)
    tm = []
    for r in grid_r:
        n = (0.0, 0.0, 1.0) if r == "inf" else nvec(r)
        tm.append(solve(U, n, False, GRID, ncand=3)[0])
    tm = np.array(tm) * DEG
    Fv = L.F_haar(tm / DEG)
    qs = np.percentile(tm, [0, 10, 50, 90, 100])
    print(f"   {lab} d={dd:3.0f}: theta_min quantiles (0/10/50/90/100%) = {np.round(qs, 3)};"
          f" share F<0.05 {np.mean(Fv < 0.05):.4f}; share theta_min < 1 deg {np.mean(tm < 1):.4f}  [{time.time() - T0:.0f} s]")
    pct = [f"{r}:{np.mean(tm <= res_small[(lab, dd, r)][0] * DEG + 1e-9):.3f}" for r in SMALL]
    print(f"      small-r percentile of theta_min within the grid: {' '.join(pct)}")

print("\n" + "=" * 78)
print("RUN COMPLETE (validation passed).")

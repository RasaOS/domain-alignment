"""
Validator's independent reproduction of triangle-frustration-spectra (crew flavor-fit-emergence-of-b5a3, item #10).

Different minimizer: L-BFGS-B (scipy) over the Lie algebra, R_i = R0_i expm(A_i), exact gradient through
scipy.linalg.expm_frechet, Haar starts from scipy.stats.ortho_group (both det components), re-centred polish.
No block-Procrustes descent is used anywhere. Bounds (sum B_ij on singular values) are computed in closed form here.

Inputs:
  flavor  built here from the topic's data CSVs (Huang-Zhou M_Z; NuFIT 6.0 IC24 NO, m1 = 0), H = diag(m^p), p = 2, 1
  4b / 4a the calculator's random inputs are recovered by replaying its script with triadic_simplex's descent
          replaced by a stub that draws the SAME rng numbers (restarts x n rand_orth calls; the draws do not depend
          on sweeps) and records the matrices. The calculator's minimizer is never run; only its inputs are reused.
  own     fresh Hermitian isospectral draws from this script's own seed, for the qualitative claim.
"""
import contextlib
import csv
import io
import math
import os
import runpy
import sys

import numpy as np
import scipy
from scipy.linalg import expm, expm_frechet
from scipy.optimize import minimize
from scipy.stats import ortho_group

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
rng = np.random.default_rng(1010)
fails = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {detail}")
    if not ok:
        fails.append(name)


# ------------------------------------------------------------------ functional, bound, minimizer
def E(Rs, Hs, edges):
    return sum(np.sum((Hs[i] @ Rs[j] - Rs[i] @ Hs[j]) ** 2) for i, j in edges)


def egrad(Rs, Hs, edges):
    G = [np.zeros_like(R) for R in Rs]
    for i, j in edges:
        M = Hs[i] @ Rs[j] - Rs[i] @ Hs[j]
        G[j] += 2 * Hs[i].T @ M
        G[i] -= 2 * M @ Hs[j].T
    return G


def bound(Hs, edges):
    sv = [np.sort(np.linalg.svd(H, compute_uv=False)) for H in Hs]
    return sum(float(np.sum((sv[i] - sv[j]) ** 2)) for i, j in edges)


def scale(Hs, edges):
    return sum(np.sum(Hs[i] ** 2) + np.sum(Hs[j] ** 2) for i, j in edges)


def basis(d):
    out = []
    for p in range(d):
        for q in range(p + 1, d):
            B = np.zeros((d, d))
            B[p, q], B[q, p] = 1.0, -1.0
            out.append(B)
    return out


def lbfgs_min(Hs, edges, restarts=40, polish=4):
    n, d = len(Hs), Hs[0].shape[0]
    Bs = basis(d)
    k = len(Bs)
    best, bestR = np.inf, None
    for _ in range(restarts):
        R0 = [ortho_group.rvs(d, random_state=rng) for _ in range(n)]
        for _p in range(polish):
            def f(x):
                As = [sum(c * B for c, B in zip(x[a * k:(a + 1) * k], Bs)) for a in range(n)]
                Rs = [R0[a] @ expm(As[a]) for a in range(n)]
                G = egrad(Rs, Hs, edges)
                g = np.empty(n * k)
                for a in range(n):
                    for b, B in enumerate(Bs):
                        g[a * k + b] = np.sum(G[a] * (R0[a] @ expm_frechet(As[a], B, compute_expm=False)))
                return E(Rs, Hs, edges), g
            res = minimize(f, np.zeros(n * k), jac=True, method="L-BFGS-B",
                           options={"maxiter": 5000, "ftol": 1e-16, "gtol": 1e-14})
            R0 = [R0[a] @ expm(sum(c * B for c, B in zip(res.x[a * k:(a + 1) * k], Bs))) for a in range(n)]
        v = E(R0, Hs, edges)
        if v < best:
            best, bestR = v, R0
    return best, bestR


# ------------------------------------------------------------------ angle readout (own criterion)
def nearest_signed_perm(M):
    P = np.zeros_like(M)
    used = set()
    for r in np.argsort(-np.max(np.abs(M), axis=1)):
        c = max((c for c in range(M.shape[1]) if c not in used), key=lambda c: abs(M[r, c]))
        used.add(c)
        P[r, c] = np.sign(M[r, c])
    return P


def max_angle(M):
    """largest principal rotation angle (deg) between M and its nearest signed permutation."""
    P = nearest_signed_perm(M)
    w = np.linalg.eigvals(P.T @ M)
    return float(np.degrees(np.max(np.abs(np.angle(w)))))


def resolved_max_angle(Rs, Hs, edges, sc, floor=1e-12):
    """per sector: snap R_k to its nearest signed permutation P_k; D_k = P_k^T R_k is what is left. For each plane
    (p,q) the energy cost of D_k's angle there is 1/2 kappa theta^2, kappa = central difference of E rotating P_k
    alone (others snapped). Resolved if the cost exceeds floor * scale. (A per-edge criterion misattributes the
    angle when one frame, e.g. R_nu with |H_nu| ~ 1e-11 GeV, is free.)"""
    Ps = [nearest_signed_perm(R) for R in Rs]
    d = Rs[0].shape[0]
    E0 = E(Ps, Hs, edges)
    worst = 0.0
    for k in range(len(Rs)):
        D = Ps[k].T @ Rs[k]
        for B in basis(d):
            p, q = np.argwhere(B > 0)[0]
            th = abs(math.atan2(D[p, q], D[p, p]))
            h = 1e-3
            Rp = list(Ps); Rp[k] = Ps[k] @ expm(h * B)
            Rm = list(Ps); Rm[k] = Ps[k] @ expm(-h * B)
            kappa = (E(Rp, Hs, edges) - 2 * E0 + E(Rm, Hs, edges)) / h ** 2
            if 0.5 * kappa * th ** 2 > floor * sc:
                worst = max(worst, math.degrees(th))
    return worst, Ps


print("# validate triangle-frustration-spectra (validator, item #10)")
print("# minimizer: L-BFGS-B over so(d) with expm_frechet gradient, ortho_group Haar starts, own seed 1010")

# ------------------------------------------------------------------ V0 minimizer ground truth
print("\nV0  MINIMIZER GROUND TRUTH (Hoffman-Wielandt / von Neumann)")
worst_psd, worst_sv = 0.0, 0.0
for t in range(10):
    H1 = rng.standard_normal((3, 3)); H1 = (H1 + H1.T) / 2
    H2 = rng.standard_normal((3, 3)); H2 = (H2 + H2.T) / 2
    v, _ = lbfgs_min([H1, H2], [(0, 1)], restarts=8)
    worst_sv = max(worst_sv, abs(v - bound([H1, H2], [(0, 1)])) / scale([H1, H2], [(0, 1)]))
    P1, P2 = H1 @ H1, H2 @ H2
    hw = float(np.sum((np.linalg.eigvalsh(P1) - np.linalg.eigvalsh(P2)) ** 2))
    v, _ = lbfgs_min([P1, P2], [(0, 1)], restarts=8)
    worst_psd = max(worst_psd, abs(v - hw) / scale([P1, P2], [(0, 1)]))
check("V0 two-rotation edge min = B on singular values (10 indefinite pairs)", worst_sv < 1e-10, f"max rel {worst_sv:.1e}")
check("V0 PSD pairs: min = Hoffman-Wielandt (10 pairs)", worst_psd < 1e-10, f"max rel {worst_psd:.1e}")

# ------------------------------------------------------------------ flavor cases
print("\nF  SPECTRA-ONLY FLAVOR CASES")


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(r for r in f if not r.startswith("#")))


m = {r["name"]: float(r["value"]) * (1e-3 if r["unit"] == "MeV" else 1.0)
     for r in rows(os.path.join(CALC, "flavor-emergence-baseline", "data", "running_masses_hz2020.csv"))
     if r["scale"] == "MZ"}
nf = next(r for r in rows(os.path.join(CALC, "theta23-littlest-seesaw", "data", "nufit6", "nufit6_ranges.csv"))
          if r["variant"] == "IC24 with SK-atm" and r["ordering"] == "NO")
spec = {"u": [m["mu"], m["mc"], m["mt"]], "d": [m["md"], m["ms"], m["mb"]], "e": [m["me"], m["mmu"], m["mtau"]],
        "nu": [0.0, math.sqrt(float(nf["dm21_bfp"]) * 1e-5) * 1e-9, math.sqrt(float(nf["dm3l_bfp"]) * 1e-3) * 1e-9]}
for k, v in spec.items():
    print(f"  {k:3s}: " + "  ".join(f"{x:.6e}" for x in v) + " GeV")

CAP_SUMB = {  # calculator capture run-2026-10-24.txt lines 88..223, printed to 13 digits
    (2, "(a) canon cycle", "u/d/e"): 1.602448405118e+09, (2, "(a) canon cycle", "e/nu/d"): 9.961535990268e+01,
    (2, "(b) script i<j", "u/d/e"): 1.602448405118e+09, (2, "(b) script i<j", "e/nu/d"): 9.961535990268e+01,
    (2, "(c) K4 i<j", "u/d/e/nu"): 2.403985411906e+09, (2, "(c) K4 4-cycle", "u/d/e/nu"): 1.602617589669e+09,
    (1, "(a) canon cycle", "u/d/e"): 5.509865307049e+04, (1, "(a) canon cycle", "e/nu/d"): 1.229647465925e+01,
    (1, "(b) script i<j", "u/d/e"): 5.509865307049e+04, (1, "(b) script i<j", "e/nu/d"): 1.229647465925e+01,
    (1, "(c) K4 i<j", "u/d/e/nu"): 8.342152610232e+04, (1, "(c) K4 4-cycle", "u/d/e/nu"): 5.568047427270e+04,
}
cases = [("(a) canon cycle", ["u", "d", "e"], [(0, 1), (1, 2), (2, 0)]),
         ("(a) canon cycle", ["e", "nu", "d"], [(0, 1), (1, 2), (2, 0)]),
         ("(b) script i<j", ["u", "d", "e"], [(0, 1), (0, 2), (1, 2)]),
         ("(b) script i<j", ["e", "nu", "d"], [(0, 1), (0, 2), (1, 2)]),
         ("(c) K4 i<j", ["u", "d", "e", "nu"], [(i, j) for i in range(4) for j in range(i + 1, 4)]),
         ("(c) K4 4-cycle", ["u", "d", "e", "nu"], [(0, 1), (1, 2), (2, 3), (3, 0)])]
for p in (2, 1):
    print(f"\n  H = diag(m^{p})")
    for lab, names, ed in cases:
        Hs = [np.diag(np.array(spec[nm]) ** p) for nm in names]
        sb, sc = bound(Hs, ed), scale(Hs, ed)
        eI = E([np.eye(3)] * len(Hs), Hs, ed)
        v, Rs = lbfgs_min(Hs, ed, restarts=12)
        raw = max(max_angle(Rs[i].T @ Rs[j]) for i, j in ed)
        res, Ps = resolved_max_angle(Rs, Hs, ed, sc)
        eP = E(Ps, Hs, ed)
        key = (p, lab, "/".join(names))
        print(f"  {lab:15s} {key[2]:9s} sumB {sb:.12e} (capture {CAP_SUMB[key]:.12e})  E(I) {eI:.12e}")
        print(f"      L-BFGS min {v:.12e}  (min-sumB)/scale {(v - sb) / sc:+.2e}  E(snapped) - sumB {(eP - sb) / sc:+.1e}"
              f"  raw max angle {raw:.2e} deg  resolved max angle {res:.2e} deg")
        nonnu = [(i, j) for i, j in ed if "nu" not in (names[i], names[j])]
        reldiag = all(np.allclose(np.abs(Ps[i].T @ Ps[j]), np.eye(3)) for i, j in nonnu)
        free = 0.0
        if "nu" in names:  # how much energy does the nu frame carry? R_nu random, all others = I
            k = names.index("nu")
            for _ in range(20):
                Rr = [np.eye(3)] * len(Hs); Rr[k] = ortho_group.rvs(3, random_state=rng)
                free = max(free, (E(Rr, Hs, ed) - sb) / sc)
        print(f"      diagnostics: snapped non-nu relative frames diagonal {reldiag}; "
              f"nu frame energy span (random R_nu, rest I) {free:.1e} of scale"
              + ("" if res < 1e-6 else f"; resolved-angle point lies {(v - sb) / sc:+.1e} of scale ABOVE zero mixing"))
        check(f"p={p} {lab} {key[2]}: sumB = capture (13 digits); zero mixing E(I) = sumB = proven bound; "
              f"nothing found below it",
              abs(sb - CAP_SUMB[key]) / sb < 1e-12 and abs(eI - sb) / sc < 1e-14
              and abs(v - sb) / sc < 1e-10 and v - sb > -1e-13 * sc)

# ------------------------------------------------------------------ recover the calculator's random inputs
print("\nR  RECOVER CALCULATOR'S RANDOM INPUTS (stub replays rng draws; its minimizer is not run)")
sys.path.insert(0, os.path.join(CALC, "triadic-simplex"))
import triadic_simplex as ts  # noqa: E402

calls = []


def stub(Hs, pairs, restarts=40, sweeps=400):
    n, d = len(Hs), Hs[0].shape[0]
    for _ in range(restarts):
        for _ in range(n):
            ts.rand_orth(d, special=None)  # identical rng consumption to procrustes_coordinate_descent
    calls.append(([H.copy() for H in Hs], list(pairs)))
    return 0.0, [np.eye(d)] * n


ts.procrustes_coordinate_descent = stub
with contextlib.redirect_stdout(io.StringIO()):
    try:
        runpy.run_path(os.path.join(HERE, "frustration_spectra.py"), run_name="replay")
    except SystemExit:
        pass  # gates "fail" against the stub's zeros; the script exits before its flavor section
print(f"  descent calls recorded: {len(calls)}")
old = calls[0]
asym = max(float(np.linalg.norm(H - H.T)) for H in old[0])
print(f"  4b inputs: edges {old[1]}, max ||H - H^T|| = {asym:.4f} (capture 3.0018)")
check("R 4b inputs recovered (asymmetry matches capture to 4 dp)", abs(asym - 3.0018) < 5e-5)
iso = [c for c in calls if len(c[0]) == 3 and c[0][0].shape[0] in (3, 4)
       and all(np.allclose(H, H.T) for H in c[0]) and bound(c[0], c[1]) < 1e-20 and scale(c[0], c[1]) > 0
       and not all(np.allclose(c[0][0], H) for H in c[0])]
print(f"  4a independent-Q inputs found: {len(iso)} (expected 4: d=4 cyclic, d=4 i<j, d=3 cyclic, d=3 i<j)")

# ------------------------------------------------------------------ 4b / 4a with own minimizer
print("\nG4  FRUSTRATION NUMBERS WITH OWN MINIMIZER (60 restarts)")
v4b, _ = lbfgs_min(old[0], old[1], restarts=60)
check("4b committed non-symmetric inputs: min E_tri = 4.3908", abs(v4b - 4.3908) < 5e-5, f"{v4b:.6f} (capture 4.390791)")
CAP4A = [(4, "canon cycle", 5.062419), (4, "i<j", 5.850716), (3, "canon cycle", 3.824611), (3, "i<j", 12.189677)]
for (Hs, ed), (d, lab, cap) in zip(iso, CAP4A):
    v, _ = lbfgs_min(Hs, ed, restarts=60)
    print(f"  d={d} {lab:11s} edges {ed}: own min {v:.6f}  capture {cap:.6f}  diff {v - cap:+.2e}  rel/scale {v / scale(Hs, ed):.3e}")
    check(f"4a d={d} {lab}: own min agrees with capture (|diff| < 1e-5, or lower)", abs(v - cap) < 1e-5,
          "" if abs(v - cap) < 1e-5 else ("OWN LOWER: capture not global" if v < cap else "own higher"))
    Qs = ortho_group.rvs(d, random_state=rng)
    H0 = Qs.T @ Hs[0] @ Qs
    vs, _ = lbfgs_min([Qs @ H0 @ Qs.T] * 3, ed, restarts=10)
    check(f"4a d={d} {lab}: shared eigenbasis -> min 0", vs / scale(Hs, ed) < 1e-12, f"{vs:.1e}")

print("\nO  OWN DRAWS: Hermitian isospectral, independent eigenbases (qualitative claim)")
for d in (3, 4):
    for lab, ed in (("canon cycle", [(0, 1), (1, 2), (2, 0)]), ("i<j", [(0, 1), (0, 2), (1, 2)])):
        vals = []
        for t in range(5):
            H0 = rng.standard_normal((d, d)); H0 = (H0 + H0.T) / 2
            Hs = [(lambda Q: Q @ H0 @ Q.T)(ortho_group.rvs(d, random_state=rng)) for _ in range(3)]
            v, _ = lbfgs_min(Hs, ed, restarts=20)
            vals.append(v / scale(Hs, ed))
        print(f"  d={d} {lab:11s}: min/scale over 5 draws = " + "  ".join(f"{x:.2e}" for x in vals))
        check(f"O d={d} {lab}: all 5 frustrated (min/scale > 1e-6)", min(vals) > 1e-6)

print(f"\n{'ALL PASS' if not fails else 'FAILED: ' + '; '.join(fails)}")
print(f"python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

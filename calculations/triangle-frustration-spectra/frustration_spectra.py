#!/usr/bin/env python3
"""
triangle-frustration-spectra (R1, item #6).

Question: with spectra-only input (diagonal H_i from measured masses, one common
unit, GeV) and real-orthogonal R_i, does min E_tri give any nonzero mixing angle
or any frustration (min > sum_edges B_ij), for
  (a) the 3-sector canon cycle  E12 + E23 + E31,
  (b) the 3-sector script orientation E12 + E13 + E23,
  (c) K4 on (u, d, e, nu)?

  E_ij = ||H_i R_j - R_i H_j||_F^2          (operator-system.md sec 3)
  B_ij = sum_k (sigma_k^dn(H_i) - sigma_k^dn(H_j))^2   (von Neumann edge bound)

Spec and pre-registration: README.md (this folder), crew file R1-derivation.md sec 7.

The minimizer, the helpers and the Hoffman-Wielandt anchor are imported from
calculations/triadic-simplex/triadic_simplex.py (not copied). Its block-Procrustes
descent takes any ORIENTED edge list (i, j) -> E_ij, which is what (a)/(b) need.
All random draws come from that module's rng (default_rng(20260719)); the gate-4
rerun of the committed 4.3908 is done first so the seed sequence matches the
original capture.

No projector / allowed-mode set is used anywhere in this topic (D360 rule: n/a).
"""

import contextlib
import csv
import io
import itertools
import math
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
CALC = HERE.parent
sys.path.insert(0, str(CALC / "triadic-simplex"))
import triadic_simplex as ts  # noqa: E402

MASSES = CALC / "flavor-emergence-baseline" / "data" / "running_masses_hz2020.csv"
NUFIT = CALC / "theta23-littlest-seesaw" / "data" / "nufit6" / "nufit6_ranges.csv"

REL_TOL = 1e-9        # frustration tolerance, relative to the scale of the functional
UNRES = 1e-12         # an angle whose energy cost is below UNRES * scale is "unresolved"

failures = []


def check(label, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))
    if not ok:
        failures.append(label)


def line(c="-"):
    print(c * 78)


# ----------------------------------------------------------------------------
# functional pieces
# ----------------------------------------------------------------------------
def sv_dn(H):
    return np.sort(np.linalg.svd(H, compute_uv=False))[::-1]


def B_edge(Hi, Hj):
    return float(np.sum((sv_dn(Hi) - sv_dn(Hj)) ** 2))


def sum_B(Hs, edges):
    return sum(B_edge(Hs[i], Hs[j]) for (i, j) in edges)


def scale(Hs, edges):
    """||H_i R_j||^2 + ||R_i H_j||^2 summed: the size of E_tri before cancellation."""
    return sum(ts.fro2(Hs[i]) + ts.fro2(Hs[j]) for (i, j) in edges)


def descend(Hs, edges, restarts=40, sweeps=400):
    return ts.procrustes_coordinate_descent(Hs, edges, restarts=restarts, sweeps=sweeps)


def gen(p, q, d=3):
    G = np.zeros((d, d))
    G[p, q], G[q, p] = 1.0, -1.0
    return G


def curvature_right(Rs, Hs, edges, j, G):
    """Exact d^2 E_tri / d eps^2 at eps = 0 for R_j -> R_j exp(eps G).
    E = const - 2 sum_(a,b) tr(R_b^T H_a R_a H_b); the second derivative of exp(eps G)
    and of its transpose at 0 is G @ G."""
    G2 = G @ G
    k = 0.0
    for (a, b) in edges:
        if b == j:
            k += np.trace(G2 @ Rs[b].T @ Hs[a] @ Rs[a] @ Hs[b])
        if a == j:
            k += np.trace(Rs[b].T @ Hs[a] @ Rs[a] @ G2 @ Hs[b])
    return -2.0 * float(k)


def pdg_angles(M):
    """theta12, theta13, theta23 (deg) from |M| in the PDG parametrization."""
    A = np.abs(M)
    s13 = min(1.0, A[0, 2])
    t13 = math.degrees(math.asin(s13))
    t12 = math.degrees(math.atan2(A[0, 1], A[0, 0]))
    t23 = math.degrees(math.atan2(A[1, 2], A[2, 2]))
    return t12, t13, t23


def readout(Rs, Hs, edges, names, sc):
    """Angles of R_i^T R_j per edge and of each R_i, each angle with its energy cost
    1/2 kappa theta^2 (kappa = curvature for rotating R_j in that plane), flagged
    'unresolved' when the cost is below UNRES * scale."""
    planes = {"th12": (0, 1), "th13": (0, 2), "th23": (1, 2)}
    out = []
    maxres, maxraw = 0.0, 0.0
    for (i, j) in edges:
        M = Rs[i].T @ Rs[j]
        angs = dict(zip(("th12", "th13", "th23"), pdg_angles(M)))
        parts = []
        for key, (p, q) in planes.items():
            th = math.radians(min(angs[key], 90.0 - angs[key]))   # distance to a signed permutation
            kap = curvature_right(Rs, Hs, edges, j, gen(p, q))
            cost = 0.5 * kap * th * th
            res = th == 0.0 or cost >= UNRES * sc
            maxraw = max(maxraw, math.degrees(th))
            if res:
                maxres = max(maxres, math.degrees(th))
            parts.append(f"{key}={angs[key]:9.4f}{'' if res else '(unres)'}")
        out.append(f"    R_{names[i]}^T R_{names[j]}: " + "  ".join(parts))
    for i, nm in enumerate(names):
        a = pdg_angles(Rs[i])
        out.append(f"    R_{nm} itself:  th12={a[0]:9.4f}  th13={a[1]:9.4f}  th23={a[2]:9.4f}  det={np.linalg.det(Rs[i]):+.0f}")
    out.append(f"    largest angle away from a signed permutation, any edge (raw)  = {maxraw:.3e} deg")
    return out, maxres


# ----------------------------------------------------------------------------
# GATE 4b first: rerun the committed construction from the committed seed sequence
# ----------------------------------------------------------------------------
print("# triangle-frustration-spectra: gates 1-5, then the spectra-only flavor cases")
line("=")
print("GATE 4b  rerun of triadic-simplex's frustration line (its own seed sequence)")
line()
with contextlib.redirect_stdout(io.StringIO()):
    ts.report_pairwise()                      # consumes the rng exactly as the original main did
d = 4
H0 = ts.sym(d)
Hs_old = [ts.rand_orth(d).T @ H0 @ ts.rand_orth(d) for _ in range(3)]
val_old, _ = ts.procrustes_coordinate_descent(Hs_old, ts.all_pairs(3), restarts=40)
asym = max(float(np.linalg.norm(H - H.T)) for H in Hs_old)
spec_ok = max(float(np.max(np.abs(np.sort(np.linalg.eigvals(H).real) - np.sort(np.linalg.eigvalsh(H0))))) for H in Hs_old)
print(f"  min E_tri (committed construction Q^T H0 Q', i<j edges) = {val_old:.4f}   (capture: 4.3908)")
print(f"  max ||H - H^T|| over the 3 inputs                       = {asym:.4f}   (0 for Hermitian)")
print(f"  max |sorted Re eig(H) - eig(H0)|                        = {spec_ok:.4f}   (0 if isospectral)")
print(f"  singular values equal H0's: max dev = "
      f"{max(float(np.max(np.abs(sv_dn(H) - sv_dn(H0)))) for H in Hs_old):.2e}")
print(f"  sum_edges B_ij (singular values)                        = {sum_B(Hs_old, ts.all_pairs(3)):.2e}")
check("committed 4.3908 reproduced from the committed seed sequence", abs(val_old - 4.3908) < 5e-5, f"{val_old:.6f}")
check("committed inputs are NOT symmetric (record defect, spec Step 8)", asym > 1e-6, f"{asym:.3f}")

# ----------------------------------------------------------------------------
# GATE 1  Hoffman-Wielandt
# ----------------------------------------------------------------------------
print()
line("=")
print("GATE 1  pairwise min = Hoffman-Wielandt sum (lam_up - lam_up)^2, random symmetric pairs, d = 3")
line()
# E_direct (one rotation) -> HW on signed eigenvalues. The two-rotation edge E_01 (R0, R1
# independent) -> B_01 on singular values (von Neumann; B_01 <= HW, equal when both H are PSD).
worst_an, worst_two, worst_psd, below = 0.0, 0.0, 0.0, 0
for t in range(20):
    H1, H2 = ts.sym(3), ts.sym(3)
    hw = ts.hoffman_wielandt(H1, H2)
    an = ts.E_direct(ts.analytic_min_Edirect(H1, H2), H1, H2)
    two, _ = descend([H1, H2], [(0, 1)], restarts=10, sweeps=3000)
    worst_an = max(worst_an, abs(an - hw) / hw)
    worst_two = max(worst_two, abs(two - B_edge(H1, H2)) / (ts.fro2(H1) + ts.fro2(H2)))
    below += B_edge(H1, H2) < hw - 1e-12
    P1, P2 = H1 @ H1, H2 @ H2                                   # PSD pair: B_01 = HW
    twop, _ = descend([P1, P2], [(0, 1)], restarts=10, sweeps=3000)
    worst_psd = max(worst_psd, abs(twop - ts.hoffman_wielandt(P1, P2)) / (ts.fro2(P1) + ts.fro2(P2)))
print(f"  20 pairs: max rel |E_direct(R*) - HW|                 = {worst_an:.2e}")
print(f"            max |min_(R0,R1) E_01 - B_01|/scale         = {worst_two:.2e}   (B_01 < HW in {below}/20: indefinite H)")
print(f"            PSD pairs H^2: max |min E_01 - HW|/scale     = {worst_psd:.2e}   (B_01 = HW when H >= 0, the flavor case A4)")
check("analytic minimizer reaches HW (Hoffman-Wielandt)", worst_an < 1e-10)
check("descent on the two-rotation edge reaches the von Neumann value B_01", worst_two < REL_TOL)
check("descent on PSD pairs reaches HW", worst_psd < REL_TOL)

# ----------------------------------------------------------------------------
# GATE 2  edge bound E_ij >= B_ij
# ----------------------------------------------------------------------------
print()
line("=")
print("GATE 2  edge bound E_ij >= B_ij, random symmetric H_i, H_j and 10^4 random (R_i, R_j) in O(3)")
line()
worst = math.inf
for t in range(10):
    Hi, Hj = ts.sym(3), ts.sym(3)
    b = B_edge(Hi, Hj)
    for _ in range(1000):
        Ri, Rj = ts.rand_orth(3), ts.rand_orth(3)
        worst = min(worst, (ts.fro2(Hi @ Rj - Ri @ Hj) - b) / (ts.fro2(Hi) + ts.fro2(Hj)))
print(f"  min over 10^4 draws of (E_ij - B_ij)/scale = {worst:.3e}   (must be >= 0)")
check("E_ij >= B_ij in all 10^4 draws", worst >= -1e-14)

# ----------------------------------------------------------------------------
# GATE 3  commuting (diagonal) inputs, descent from random R
# ----------------------------------------------------------------------------
print()
line("=")
print("GATE 3  diagonal positive H_i, entries in one common (ascending) order => min E_tri = sum B_ij")
line()
orients = {"canon cycle (01)(12)(20)": [(0, 1), (1, 2), (2, 0)],
           "script i<j  (01)(02)(12)": [(0, 1), (0, 2), (1, 2)]}
for lab, ed in list(orients.items()) + [("K4 i<j", ts.all_pairs(4))]:
    n = 1 + max(max(e) for e in ed)
    worst = 0.0
    for t in range(5):
        Hs = [np.diag(np.sort(np.abs(ts.rng.standard_normal(3)) * 3)) for _ in range(n)]
        v, _ = descend(Hs, ed)
        worst = max(worst, abs(v - sum_B(Hs, ed)) / scale(Hs, ed))
    print(f"  {lab:26s}: 5 random inputs, max |min - sum B|/scale = {worst:.2e}")
    check(f"commuting gate, {lab}", worst < REL_TOL)
# Observation (not a gate): diagonal entries in INDEPENDENT random orders are diagonal in
# permuted eigenbases, i.e. differing eigenbases (spec Step 5) -> frustration expected.
print("  observation, diagonal entries in independent random orders (permuted eigenbases):")
for lab, ed in orients.items():
    xs = []
    for t in range(5):
        Hs = [np.diag(ts.rng.permutation(np.abs(ts.rng.standard_normal(3)) * 3)) for _ in range(3)]
        v, _ = descend(Hs, ed)
        xs.append((v - sum_B(Hs, ed)) / scale(Hs, ed))
    print(f"    {lab}: (min - sum B)/scale = " + "  ".join(f"{x:.3e}" for x in xs))

# ----------------------------------------------------------------------------
# GATE 4a  corrected frustration test: Hermitian isospectral inputs
# ----------------------------------------------------------------------------
print()
line("=")
print("GATE 4a  Hermitian isospectral H_i = Q_i H0 Q_i^T (sum B_ij = 0 by construction)")
line()
for d in (4, 3):
    H0 = ts.sym(d)
    for lab, ed in orients.items():
        ind = [(lambda Q: Q @ H0 @ Q.T)(ts.rand_orth(d)) for _ in range(3)]
        Qs = ts.rand_orth(d)
        shr = [Qs @ H0 @ Qs.T for _ in range(3)]
        vi, _ = descend(ind, ed)
        vs, _ = descend(shr, ed)
        sc_i = scale(ind, ed)
        print(f"  d={d} {lab}: independent Q_i -> min = {vi:.6f} (rel {vi / sc_i:.3e});  shared Q -> min = {vs:.2e}")
        check(f"d={d} {lab}: independent eigenbases frustrated (min > 0)", vi / sc_i > 1e-6)
        check(f"d={d} {lab}: shared eigenbasis unfrustrated (min = 0)", vs / scale(shr, ed) < REL_TOL)

# ----------------------------------------------------------------------------
# GATE 5  orientation matters
# ----------------------------------------------------------------------------
print()
line("=")
print("GATE 5  same random symmetric inputs, cyclic vs i<j orientation")
line()
ndiff = 0
for t in range(5):
    Hs = [ts.sym(3) for _ in range(3)]
    vc, _ = descend(Hs, orients["canon cycle (01)(12)(20)"])
    vs, _ = descend(Hs, orients["script i<j  (01)(02)(12)"])
    rel = abs(vc - vs) / scale(Hs, orients["canon cycle (01)(12)(20)"])
    ndiff += rel > 1e-6
    print(f"  input {t}: cyclic min = {vc:.6f}   i<j min = {vs:.6f}   |diff|/scale = {rel:.2e}")
check("orientation changes the minimum on generic inputs (>= 4 of 5)", ndiff >= 4, f"{ndiff}/5")

gates_ok = not failures
print()
line("=")
print(f"GATES: {'ALL PASS' if gates_ok else 'FAILED: ' + '; '.join(failures)}")
line("=")
if not gates_ok:
    print("Flavor cases NOT run: a gate failed.")
    sys.exit(1)

# ----------------------------------------------------------------------------
# FLAVOR: spectra-only inputs
# ----------------------------------------------------------------------------
UNIT = {"GeV": 1.0, "MeV": 1e-3}
m = {}
with open(MASSES) as f:
    for r in csv.DictReader(row for row in f if not row.startswith("#")):
        if r["scale"] == "MZ":
            m[r["name"]] = float(r["value"]) * UNIT[r["unit"]]
with open(NUFIT) as f:
    for r in csv.DictReader(row for row in f if not row.startswith("#")):
        if r["variant"] == "IC24 with SK-atm" and r["ordering"] == "NO":
            dm21 = float(r["dm21_bfp"]) * 1e-5           # eV^2
            dm31 = float(r["dm3l_bfp"]) * 1e-3           # eV^2
spectra = {
    "u": [m["mu"], m["mc"], m["mt"]],
    "d": [m["md"], m["ms"], m["mb"]],
    "e": [m["me"], m["mmu"], m["mtau"]],
    "nu": [0.0, math.sqrt(dm21) * 1e-9, math.sqrt(dm31) * 1e-9],     # GeV, m1 = 0 (NO)
}
print()
print("FLAVOR INPUTS (GeV; Huang-Zhou mu = M_Z; NuFIT 6.0 IC24 NO, m1 = 0)")
for k, v in spectra.items():
    print(f"  {k:3s}: " + "  ".join(f"{x:.6e}" for x in v))

cases = [
    ("(a) canon cycle", ["u", "d", "e"], [(0, 1), (1, 2), (2, 0)]),
    ("(a) canon cycle", ["e", "nu", "d"], [(0, 1), (1, 2), (2, 0)]),
    ("(b) script i<j", ["u", "d", "e"], [(0, 1), (0, 2), (1, 2)]),
    ("(b) script i<j", ["e", "nu", "d"], [(0, 1), (0, 2), (1, 2)]),
    ("(c) K4 i<j", ["u", "d", "e", "nu"], ts.all_pairs(4)),
    ("(c) K4 4-cycle", ["u", "d", "e", "nu"], [(0, 1), (1, 2), (2, 3), (3, 0)]),
]
summary = []
for power, plab in ((2, "H = diag(m^2)  [A4, primary]"), (1, "H = diag(m)    [secondary]")):
    print()
    line("=")
    print(f"FLAVOR  {plab}")
    line("=")
    for lab, names, ed in cases:
        Hs = [np.diag(np.array(spectra[nm]) ** power) for nm in names]
        sb, sc = sum_B(Hs, ed), scale(Hs, ed)
        eI = ts.E_tri([np.eye(3)] * len(Hs), Hs, ed)
        v, Rs = descend(Hs, ed, restarts=40, sweeps=2000)
        excess = (v - sb) / sc
        lines, maxres = readout(Rs, Hs, ed, names, sc)
        print(f"{lab}  sectors {names}  edges {ed}")
        print(f"    sum B_ij = {sb:.12e}   E_tri(R = I) = {eI:.12e}   scale = {sc:.3e}")
        print(f"    min E_tri (descent, 40 restarts x 2000 sweeps) = {v:.12e}   (min - sum B)/scale = {excess:+.3e}")
        print("\n".join(lines))
        print(f"    largest RESOLVED angle away from a signed permutation = {maxres:.3e} deg")
        frustrated = excess > REL_TOL
        mixing = maxres > 1e-6
        summary.append((plab.split()[2], lab, "/".join(names), excess, maxres, frustrated, mixing))

print()
line("=")
print("SUMMARY  (prediction: no frustration, no resolved mixing angle, in every case)")
line("=")
print(f"  {'H':8s} {'case':16s} {'sectors':10s} {'(min-sumB)/scale':>17s} {'max resolved angle':>19s}  frustrated  mixing")
for row in summary:
    print(f"  {row[0]:8s} {row[1]:16s} {row[2]:10s} {row[3]:+17.3e} {row[4]:16.3e} deg  {str(row[5]):10s}  {row[6]}")
refuted = any(r[5] or r[6] for r in summary)
print(f"\nPREDICTION {'REFUTED' if refuted else 'HOLDS'} on all {len(summary)} spectra-only cases.")

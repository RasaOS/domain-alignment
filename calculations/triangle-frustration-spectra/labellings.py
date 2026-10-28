#!/usr/bin/env python3
"""
triangle-frustration-spectra / labellings (R1, item #15; adversary objection 7).

Question: E_ij = ||H_i R_j - R_i H_j||_F^2 (operator-system.md sec 3) is not covariant under
relabelling ONE sector's basis (H_j -> P H_j P^T alone). With spectra-only diagonal inputs,
does any assignment of generations to diagonal positions (a "labelling"), including the
inverted neutrino ordering (IO, m3 = 0) in generation order, give frustration
(min E_tri > sum B_ij) or a nonzero, resolved mixing angle; and does any resolved PMNS land
inside NuFIT 6.0 3-sigma?

Labellings: sector 0 keeps generation order (the simultaneous relabel of all sectors is an
exact symmetry, checked as gate L2); every other sector runs over all 3! position orders.
Mixing is read in the GENERATION basis: U_std[g, h] = (R_i^T R_j)[pos_i(g), pos_j(h)].

Same functional, descent and inputs as frustration_spectra.py (this folder); the minimizer and
E_tri are imported from calculations/triadic-simplex/triadic_simplex.py (not copied). The
small helpers below (B_edge, pdg_angles) restate one-liners of frustration_spectra.py, which
cannot be imported (it runs on import).

No projector / allowed-mode set is used (D360 rule: n/a).
"""

import csv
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

REL_TOL = 1e-9     # frustration tolerance, relative to scale (as frustration_spectra.py)
UNRES = 1e-12      # an angle is unresolved if a pi/4 rotation of R_j costs < UNRES * scale
RESTARTS, SWEEPS = 20, 1000
FAILS = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        FAILS.append(name)


def sv_dn(H):
    return np.sort(np.linalg.svd(H, compute_uv=False))[::-1]


def sum_B(Hs, edges):
    return sum(float(np.sum((sv_dn(Hs[i]) - sv_dn(Hs[j])) ** 2)) for (i, j) in edges)


def scale(Hs, edges):
    return sum(ts.fro2(Hs[i]) + ts.fro2(Hs[j]) for (i, j) in edges)


def pdg_angles(M):
    A = np.abs(M)
    return (math.degrees(math.atan2(A[0, 1], A[0, 0])), math.degrees(math.asin(min(1.0, A[0, 2]))),
            math.degrees(math.atan2(A[1, 2], A[2, 2])))


def rot(p, q, th, d=3):
    G = np.eye(d)
    G[p, p] = G[q, q] = math.cos(th)
    G[p, q], G[q, p] = -math.sin(th), math.sin(th)
    return G


def resolution(Rs, Hs, edges, j, sc):
    """max over planes of |E(R_j -> R_j rot(pi/4)) - E| / scale: how much the functional cares
    about R_j's orientation. Below UNRES, the angles of R_j are not fixed by E_tri."""
    e0 = ts.E_tri(Rs, Hs, edges)
    worst = 0.0
    for (p, q) in ((0, 1), (0, 2), (1, 2)):
        R2 = list(Rs)
        R2[j] = Rs[j] @ rot(p, q, math.pi / 4)
        worst = max(worst, abs(ts.E_tri(R2, Hs, edges) - e0) / sc)
    return worst


def perm_distance(U):
    """Largest angle (deg) of U away from a signed permutation, over the three PDG planes."""
    return max(min(a, 90.0 - a) for a in pdg_angles(U))


# ---------------------------------------------------------------- inputs
UNIT = {"GeV": 1.0, "MeV": 1e-3}
m = {}
with open(MASSES) as f:
    for r in csv.DictReader(row for row in f if not row.startswith("#")):
        if r["scale"] == "MZ":
            m[r["name"]] = float(r["value"]) * UNIT[r["unit"]]
nf, boxes = {}, {"NO": [], "IO": []}
with open(NUFIT) as f:
    for r in csv.DictReader(row for row in f if not row.startswith("#")):
        if r["variant"] == "IC24 with SK-atm":
            nf[r["ordering"]] = (float(r["dm21_bfp"]) * 1e-5, float(r["dm3l_bfp"]) * 1e-3)
        boxes[r["ordering"]].append((f'{r["variant"]} {r["ordering"]}',
                                     [(float(r[f"theta{a}_3s_lo"]), float(r[f"theta{a}_3s_hi"])) for a in ("12", "13", "23")]))
dm21, dm31 = nf["NO"]
dm21i, dm32i = nf["IO"]
m2_io = math.sqrt(abs(dm32i))
spectra = {   # GENERATION order (index g = generation 1, 2, 3)
    "u": [m["mu"], m["mc"], m["mt"]],
    "d": [m["md"], m["ms"], m["mb"]],
    "e": [m["me"], m["mmu"], m["mtau"]],
    "nuNO": [0.0, math.sqrt(dm21) * 1e-9, math.sqrt(dm31) * 1e-9],                 # m1 = 0
    "nuIO": [math.sqrt(m2_io**2 - dm21i) * 1e-9, m2_io * 1e-9, 0.0],               # m3 = 0
}
print("triangle-frustration-spectra / labellings  (item #15, adversary objection 7)")
print("INPUTS, generation order (GeV; Huang-Zhou M_Z; NuFIT 6.0 IC24 NO m1 = 0 and IO m3 = 0, bfp):")
for k, v in spectra.items():
    print(f"  {k:5s}: " + "  ".join(f"{x:.6e}" for x in v))
print(f"descent: triadic_simplex.procrustes_coordinate_descent, {RESTARTS} restarts x {SWEEPS} sweeps "
      f"(module rng default_rng(20260719))")

PERMS = list(itertools.permutations(range(3)))


def build(names, labels, power):
    return [np.diag(np.array(spectra[nm])[list(lab)] ** power) for nm, lab in zip(names, labels)]


def std(M, lab_i, lab_j):
    inv_i, inv_j = np.argsort(lab_i), np.argsort(lab_j)
    return M[np.ix_(inv_i, inv_j)]


# ---------------------------------------------------------------- gates
print("\nGATES")
# L1: generation (identity) labelling reproduces the committed zero-mixing capture (run-2026-10-24.txt)
cases = [
    ("(a) canon cycle", ["u", "d", "e"], [(0, 1), (1, 2), (2, 0)]),
    ("(a) canon cycle", ["e", "nu", "d"], [(0, 1), (1, 2), (2, 0)]),
    ("(b) script i<j", ["u", "d", "e"], [(0, 1), (0, 2), (1, 2)]),
    ("(b) script i<j", ["e", "nu", "d"], [(0, 1), (0, 2), (1, 2)]),
    ("(c) K4 i<j", ["u", "d", "e", "nu"], ts.all_pairs(4)),
    ("(c) K4 4-cycle", ["u", "d", "e", "nu"], [(0, 1), (1, 2), (2, 3), (3, 0)]),
]
worst_ex, worst_ang = 0.0, 0.0
for power in (2, 1):
    for lab, names, ed in cases:
        nm = [("nuNO" if x == "nu" else x) for x in names]
        Hs = build(nm, [PERMS[0]] * len(nm), power)
        v, Rs = ts.procrustes_coordinate_descent(Hs, ed, restarts=RESTARTS, sweeps=SWEEPS)
        sc = scale(Hs, ed)
        worst_ex = max(worst_ex, abs(v - sum_B(Hs, ed)) / sc)
        for (i, j) in ed:
            if min(resolution(Rs, Hs, ed, i, sc), resolution(Rs, Hs, ed, j, sc)) >= UNRES:
                worst_ang = max(worst_ang, perm_distance(Rs[i].T @ Rs[j]))
check("L1 generation labelling (NO) reproduces capture: min = sum B, no resolved angle (12 cases)",
      worst_ex <= REL_TOL and worst_ang < 1e-6, f"max |min-sumB|/scale {worst_ex:.2e}, max resolved angle {worst_ang:.2e} deg")
# L2: simultaneous relabel of all sectors is a symmetry; single-sector relabel is not
rs = np.random.default_rng(20261024)
dsim, dsingle = 0.0, 0.0
for _ in range(5):
    Hs = [np.diag(rs.uniform(0.1, 2.0, 3)) for _ in range(3)]
    ed = [(0, 1), (1, 2), (2, 0)]
    v0 = ts.procrustes_coordinate_descent(Hs, ed, restarts=RESTARTS, sweeps=SWEEPS)[0]
    P = np.eye(3)[[2, 0, 1]]
    v1 = ts.procrustes_coordinate_descent([P @ H @ P.T for H in Hs], ed, restarts=RESTARTS, sweeps=SWEEPS)[0]
    v2 = ts.procrustes_coordinate_descent([Hs[0], P @ Hs[1] @ P.T, Hs[2]], ed, restarts=RESTARTS, sweeps=SWEEPS)[0]
    sc = scale(Hs, ed)
    dsim, dsingle = max(dsim, abs(v1 - v0) / sc), max(dsingle, abs(v2 - v0) / sc)
check("L2 simultaneous relabel invariance (5 random diag triples)", dsim <= REL_TOL, f"max |dmin|/scale {dsim:.2e}")
print(f"  observation: single-sector relabel changes min by up to {dsingle:.3e} of scale (non-covariance, operator-system.md:85)")
if FAILS:
    print("GATES FAILED:", FAILS)
    sys.exit(1)

# ---------------------------------------------------------------- scan
print("\nSCAN  all labellings (sector 0 in generation order), H = diag(m^2) primary and diag(m) secondary")
results = []
for power in (2, 1):
    for lab, names, ed in cases:
        nu_opts = ["nuNO", "nuIO"] if "nu" in names else [None]
        for nuo in nu_opts:
            nm = [(nuo if x == "nu" else x) for x in names]
            nfr, maxex, nres_mix, maxmix = 0, 0.0, 0, 0.0
            rows = []
            for labs in itertools.product(PERMS, repeat=len(nm) - 1):
                labels = [PERMS[0]] + list(labs)
                Hs = build(nm, labels, power)
                v, Rs = ts.procrustes_coordinate_descent(Hs, ed, restarts=RESTARTS, sweeps=SWEEPS)
                sc = scale(Hs, ed)
                ex = (v - sum_B(Hs, ed)) / sc
                fr = ex > REL_TOL
                nfr += fr
                maxex = max(maxex, ex)
                # resolved mixing in the generation basis, every edge
                edge_mix = 0.0
                for (i, j) in ed:
                    # an edge angle is resolved only if BOTH frames are (run 1 tested R_j only)
                    if min(resolution(Rs, Hs, ed, i, sc), resolution(Rs, Hs, ed, j, sc)) >= UNRES:
                        edge_mix = max(edge_mix, perm_distance(std(Rs[i].T @ Rs[j], labels[i], labels[j])))
                if edge_mix > 1e-6:
                    nres_mix += 1
                maxmix = max(maxmix, edge_mix)
                rec = {"power": power, "case": lab, "sectors": "/".join(nm), "labels": labels, "excess": ex,
                       "frustrated": fr, "edge_mix": edge_mix}
                if "e" in nm and nuo in nm:
                    ie, inu = nm.index("e"), nm.index(nuo)
                    U = std(Rs[ie].T @ Rs[inu], labels[ie], labels[inu])
                    ang = pdg_angles(U)
                    res = min(resolution(Rs, Hs, ed, inu, sc), resolution(Rs, Hs, ed, ie, sc))
                    hit = [b[0] for b in boxes[nuo[2:]] if all(lo <= a <= hi for a, (lo, hi) in zip(ang, b[1]))]
                    rec.update(pmns=ang, pmns_res=res, hit=hit)
                if "u" in nm and "d" in nm:
                    iu, idd = nm.index("u"), nm.index("d")
                    rec["ckm"] = pdg_angles(std(Rs[iu].T @ Rs[idd], labels[iu], labels[idd]))
                    rec["ckm_res"] = min(resolution(Rs, Hs, ed, idd, sc), resolution(Rs, Hs, ed, iu, sc))
                results.append(rec)
                rows.append(rec)
            nlab = len(rows)
            print(f"\n  H=m^{power} {lab:16s} {'/'.join(nm):18s} edges {ed}: {nlab} labellings, "
                  f"frustrated {nfr}, max (min-sumB)/scale {maxex:+.3e}, labellings with a resolved mixing angle {nres_mix}, "
                  f"largest resolved angle from a signed permutation {maxmix:.4f} deg")
            for r in rows:
                if r["frustrated"] or r["edge_mix"] > 1e-6:
                    s = f"    labels {[''.join(map(str, l)) for l in r['labels']]} excess {r['excess']:+.3e} resolved-mix {r['edge_mix']:.4f} deg"
                    if "pmns" in r:
                        s += f" | PMNS ({r['pmns'][0]:.3f}, {r['pmns'][1]:.3f}, {r['pmns'][2]:.3f}) res {r['pmns_res']:.1e} hit {r['hit']}"
                    if "ckm" in r:
                        s += f" | CKM ({r['ckm'][0]:.3f}, {r['ckm'][1]:.3f}, {r['ckm'][2]:.3f}) res {r['ckm_res']:.1e}"
                    print(s)

# convergence spot-check: rerun the 10 most frustrated labellings with 40 x 2000
print("\nCONVERGENCE spot-check: 10 most frustrated labellings rerun at 40 restarts x 2000 sweeps")
top = sorted(results, key=lambda r: -r["excess"])[:10]
dmax = 0.0
for r in top:
    nm = r["sectors"].split("/")
    ed = [c[2] for c in cases if c[0] == r["case"] and len(c[1]) == len(nm)][0]
    Hs = build(nm, r["labels"], r["power"])
    v = ts.procrustes_coordinate_descent(Hs, ed, restarts=40, sweeps=2000)[0]
    ex2 = (v - sum_B(Hs, ed)) / scale(Hs, ed)
    dmax = max(dmax, r["excess"] - ex2)
    print(f"  m^{r['power']} {r['case']} {r['sectors']} labels {[''.join(map(str, l)) for l in r['labels']]}: "
          f"excess {r['excess']:+.6e} -> {ex2:+.6e}")
print(f"  largest decrease in excess at the larger budget: {dmax:.3e} (of scale)")

# summary
print("\nSUMMARY")
pm = [r for r in results if "pmns" in r]
pm_res = [r for r in pm if r["pmns_res"] >= UNRES]
hits = [r for r in pm if r["hit"]]
hits_res = [r for r in pm_res if r["hit"]]
print(f"  labellings scanned: {len(results)}; frustrated: {sum(r['frustrated'] for r in results)}; "
      f"with a resolved mixing angle (generation basis, any edge): {sum(r['edge_mix'] > 1e-6 for r in results)}")
print(f"  PMNS-bearing configurations (trial factor T): {len(pm)}; PMNS resolved (pi/4 rotation of R_nu costs >= "
      f"{UNRES:.0e} of scale): {len(pm_res)}; max PMNS resolution {max(r['pmns_res'] for r in pm):.3e}")
print(f"  NuFIT 6.0 3-sigma hits (ordering-matched rows): all {len(hits)} / {len(pm)}; resolved {len(hits_res)} / {len(pm)}")
for r in hits:
    print(f"    hit: m^{r['power']} {r['case']} {r['sectors']} labels {[''.join(map(str, l)) for l in r['labels']]} "
          f"PMNS {tuple(round(a, 3) for a in r['pmns'])} res {r['pmns_res']:.1e} {r['hit']}")
print("\nGATES: ALL PASS" if not FAILS else f"\nGATES FAILED: {FAILS}")

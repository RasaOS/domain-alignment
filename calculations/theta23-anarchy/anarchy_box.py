"""
theta23-anarchy (R2-D9): the pre-registered 3-sigma-box p_H per NuFIT 6.0 variant (item #54).

Statistic: dGM12 (arXiv:1204.1249) Eqs 4-5, P3KS(eps3), eps3 = 2 s12^2 * 2 min(s23^2, c23^2) * 2 (1 - c13^4), loaded by
ast from anarchy_gate.py (gated there). Box: independent 3 sigma ranges of sin^2 th12, sin^2 th13 (as printed) and th23
(degrees) from NuFIT 6.0 Table 1 (data/nufit6/nufit6_ranges.csv; PROVENANCE.md), as dGM12 Fig 1 did.
eps3 is increasing in s12^2 (< 1/2) and in s13^2 (c13^4 > 1/2), and its th23 factor is largest at 45 deg (inside every
window) and smallest at the window edge farthest from 45, so
  min p_H at (s12^2 lo, s13^2 lo, th23 edge farthest from 45),  max p_H at (s12^2 hi, s13^2 hi, th23 = 45).
Checked by a dense scan of the box. Cross-check: the same box from the theta12/theta13 degree columns.
Plus the best fits from the csv (s12^2, s13^2 as printed) vs the earlier p_H (theta table, degrees), information.
"""
import ast, csv, hashlib, math, sys
from pathlib import Path
import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "nufit6"
D = math.pi / 180
FAIL = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [info] {name}: {detail}")


tree = ast.parse((HERE / "anarchy_gate.py").read_text())
ns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("P3", "eps3_dgm12")],
                        type_ignores=[]), "gate", "exec"), ns)
P3, eps3 = ns["P3"], ns["eps3_dgm12"]

print("# D9 3-sigma-box p_H on NuFIT 6.0 Table 1 ranges (dGM12 statistic)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

print("\nGATE  data integrity and statistic")
bad = 0
for line in (DATA / "SHA256SUMS.txt").read_text().splitlines():
    h, fn = line.split()
    bad += hashlib.sha256((DATA / fn).read_bytes()).hexdigest() != h
check("nufit6 files match SHA256SUMS.txt", bad == 0, f"{bad} mismatches")
check("statistic reproduces dGM12 Eq 2 central (44%)", round(100 * P3(eps3(0.312, 0.52, 0.023))) == 44, f"{P3(eps3(0.312, 0.52, 0.023)):.4f}")
rows = [r for r in csv.DictReader(l for l in (DATA / "nufit6_ranges.csv").read_text().splitlines() if not l.startswith("#"))]
check("four variant rows", len(rows) == 4, ", ".join(f"{r['variant']} {r['ordering']}" for r in rows))
cen = {(r["variant"], r["ordering"]): r for r in csv.DictReader(l for l in (DATA / "nufit6_central.csv").read_text().splitlines() if not l.startswith("#"))}
check("central values in ranges.csv match central.csv (theta12, theta13, theta23)",
      all(float(cen[(r["variant"], r["ordering"])][k]) == float(r[f"{k}_bfp"]) for r in rows for k in ("theta12", "theta13", "theta23")), "")


def f(x):
    return float(x.split()[0])


def tfac(t):
    s = math.sin(t * D)**2
    return min(s, 1 - s)


print("\nBOX  p_H over the independent 3 sigma box, per variant")
pmin_all = []
for r in rows:
    lab = f"{r['variant'].split()[0]} {r['ordering']}"
    s12 = (f(r["s12sq_3s_lo"]), f(r["s12sq_3s_hi"])); s13 = (f(r["s13sq_3s_lo"]), f(r["s13sq_3s_hi"]))
    t23 = (f(r["theta23_3s_lo"]), f(r["theta23_3s_hi"]))
    check(f"{lab}: 45 deg inside the theta23 window, s12^2 < 1/2, c13^4 > 1/2 (monotonicity premises)",
          t23[0] < 45 < t23[1] and s12[1] < 0.5 and (1 - s13[1])**2 > 0.5, f"theta23 [{t23[0]}, {t23[1]}]")
    tfar = min(t23, key=tfac)
    pmin = P3(eps3(s12[0], math.sin(tfar * D)**2, s13[0]))
    pmax = P3(eps3(s12[1], 0.5, s13[1]))
    # dense scan
    A, B, C = np.meshgrid(np.linspace(*s12, 41), np.linspace(*s13, 41), np.linspace(*t23, 401), indexing="ij")
    E = (2 * A) * (2 * np.minimum(np.sin(C * D)**2, np.cos(C * D)**2)) * (2 * (1 - (1 - B)**2))
    Ps = P3(E)
    check(f"{lab}: corner min/max = dense-scan min/max", abs(Ps.min() - pmin) < 1e-12 and Ps.max() <= pmax + 1e-12 and pmax - Ps.max() < 1e-4,
          f"scan {Ps.min():.6f} / {Ps.max():.6f}")
    # cross-check with the degree columns
    t12 = (f(r["theta12_3s_lo"]), f(r["theta12_3s_hi"])); t13 = (f(r["theta13_3s_lo"]), f(r["theta13_3s_hi"]))
    pmin_d = P3(eps3(math.sin(t12[0] * D)**2, math.sin(tfar * D)**2, math.sin(t13[0] * D)**2))
    pmax_d = P3(eps3(math.sin(t12[1] * D)**2, 0.5, math.sin(t13[1] * D)**2))
    pbf = P3(eps3(f(r["s12sq_bfp"]), math.sin(f(r["theta23_bfp"]) * D)**2, f(r["s13sq_bfp"])))
    pbf_deg = P3(eps3(math.sin(f(r["theta12_bfp"]) * D)**2, math.sin(f(r["theta23_bfp"]) * D)**2, math.sin(f(r["theta13_bfp"]) * D)**2))
    word = "disfavoured" if pmin < 0.05 else "not disfavoured"
    print(f"  {lab}: s12^2 [{s12[0]}, {s12[1]}], s13^2 [{s13[0]}, {s13[1]}], theta23 [{t23[0]}, {t23[1]}] (far edge {tfar}):"
          f" p_H box = [{pmin:.4f}, {pmax:.4f}]  -> Haar is {word} on the dGM statistic anywhere in the box (min p = {pmin:.3f})")
    info(f"{lab} degree-column cross-check", f"box [{pmin_d:.4f}, {pmax_d:.4f}]")
    info(f"{lab} best fit", f"sin^2 columns p_H = {pbf:.4f}; degree columns p_H = {pbf_deg:.4f} (scored capture used degrees)")
    pmin_all.append(pmin)
info("lowest box p_H over the four variants", f"{min(pmin_all):.4f}; N_trials = 1")

print(f"\nSUMMARY: {'ALL CHECKS PASS' if not FAIL else 'FAILED: ' + '; '.join(FAIL)}")
sys.exit(1 if FAIL else 0)

#!/usr/bin/env python3
"""
theta23-fourth-direction - eta in 3+1 (item #50).  N = (1 - eta/2) U_unit with eta Hermitian is the polar decomposition of the active block:
1 - eta/2 = (N N^dag)^{1/2}.  With N N^dag = 1 - |u4><u4| (gate (ii)) this gives
eta = 2 (1 - sqrt(1 - |u4|^2)) |u4hat><u4hat|  (rank one along u4), and P_E eta P_E = c P_E |u4hat><u4hat| P_E: the same E-frame as Q_act.
Checks: (1) matrix square root of N N^dag vs the closed form; (2) eta from the closed form reproduces N N^dag; (3) rank one;
(4) E-frame of P_E eta P_E equals that of P_E u4 u4^T P_E (real case, 4 NuFIT variants x 2 delta).  Context: no cycle projector.
Reuses U4 from fourth_direction_gate.py and NUFIT (AST load).  Deterministic.  Exit 0 iff all checks pass.
"""
import ast, math, sys
from pathlib import Path
import numpy as np, scipy
from scipy.linalg import sqrtm

HERE = Path(__file__).resolve().parent


def load(path, fn, an):
    tree = ast.parse(Path(path).read_text()); ns = {"np": np, "math": math}
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in fn]
    keep += [n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in an for t in n.targets)]
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(path), "exec"), ns); return ns


U4 = load(HERE / "fourth_direction_gate.py", ("R", "U4"), ())["U4"]
NUFIT = load(HERE.parent / "theta23-harmonic-label" / "t3_question.py", (), ("NUFIT",))["NUFIT"]
rng = np.random.default_rng(20261023); D = math.pi / 180; FAIL = []


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


print("# eta in 3+1: rank one along u4")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
e1 = e2 = e3 = 0.0; e4 = 0.0; mx = 0.0
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0.0, 180.0):
        for _ in range(500):
            a = rng.uniform(-.35, .35, 3)
            U = U4(t12 * D, t13 * D, t23 * D, a[0], a[1], a[2], dd * D, 0.0, 0.0)
            N = U[:3, :3]; u4 = U[:3, 3]; n2 = float(np.vdot(u4, u4).real); uh = u4 / math.sqrt(n2)
            NN = N @ N.conj().T
            S = sqrtm(NN)                                                    # (N N^dag)^{1/2} = 1 - eta/2
            eta_num = 2 * (np.eye(3) - S)
            eta_cf = 2 * (1 - math.sqrt(1 - n2)) * np.outer(uh, uh.conj())
            e1 = max(e1, np.abs(eta_num - eta_cf).max())
            Scf = np.eye(3) - eta_cf / 2
            e2 = max(e2, np.abs(Scf @ Scf.conj().T - NN).max())
            sv = np.linalg.svd(eta_cf, compute_uv=False); e3 = max(e3, sv[1] / sv[0])
            mx = max(mx, np.abs(eta_cf - np.outer(u4, u4.conj())).max() / n2)
            # E-frame: columns 2,3 of N span E_act; compression coordinates in the (n2, n3) basis
            En = N[:, 1:3]; Pn = En @ np.linalg.inv(En.conj().T @ En) @ En.conj().T
            Q = Pn @ np.outer(u4, u4.conj()) @ Pn; H = Pn @ eta_cf @ Pn
            c = np.vdot(Q.ravel(), H.ravel()) / np.vdot(Q.ravel(), Q.ravel())
            e4 = max(e4, np.abs(H - c * Q).max() / np.abs(H).max())
check("(N N^dag)^{1/2} = 1 - eta_cf/2, eta_cf = 2(1 - sqrt(1-|u4|^2)) |u4hat><u4hat| (scipy sqrtm)", e1 < 1e-12, f"4000 draws, max {e1:.1e}")
check("eta_cf reproduces N N^dag", e2 < 1e-12, f"max {e2:.1e}")
check("eta_cf is rank one (sigma2/sigma1)", e3 < 1e-12, f"max {e3:.1e}")
check("P_E eta P_E is proportional to Q_act's compression P_E u4 u4^dag P_E (same E-frame)", e4 < 1e-12, f"max relative {e4:.1e}")
print(f"  [INFO] eta_cf vs |u4><u4| (leading order): max relative difference over draws {mx:.2e} (second order in |u4|^2)")
print("\n" + "=" * 78)
if FAIL:
    print("FAILED:", FAIL); sys.exit(1)
print("RUN COMPLETE (validation passed).")

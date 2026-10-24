#!/usr/bin/env python3
"""
theta23-sum-rules - D7 record edits (item #52, adversary-4 challenge items 1-3).
(1) the registered p x N flags vs the curve-control yardstick; (3) family-wise recount with orderings, two lines, R2-wide N;
(2) line (a) TM1/TM2 recomputed on the NuFIT central sin^2 theta12 (relayed theta12 = 33.68 deg; NuFIT sigma NOT in hand:
the Valencia 1D sigma is used for pulls).  Inputs: the committed Valencia capture run-2026-10-23-d7-scored.txt (parsed, p at its printed
4 decimals) and the NUFIT table of theta23-harmonic-label.  Context: no cycle projector.  Exit 0 iff the checks pass.
"""
import ast, math, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
D = math.pi / 180
FAIL = []


def check(n, ok, d=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {n}: {d}")
    if not ok: FAIL.append(n)


cap = (HERE / "run-2026-10-23-d7-scored.txt").read_text()
print("# D7 recount; every Valencia-derived number is 'Valencia 2020 2D chi^2, not NuFIT 6.0'; the NuFIT line (a) uses the relayed central only")

# ---- parse verdict table
rows = {}
for l in cap.splitlines():
    m = re.match(r"\s+\((a|b)\) \S+\s+(\S.*?)\s+NO: S=\s*(\S+) p=(\S+) .*IO: S=\s*(\S+) p=(\S+) ", l)
    if m:
        rows[(m.group(1), m.group(2).strip())] = {"NO": (float(m.group(3)), float(m.group(4))), "IO": (float(m.group(5)), float(m.group(6)))}
ctrl = {}
for l in cap.splitlines():
    m = re.match(r"\s+(NO|IO) (TM1|TM2): rule K = (\S+), S = (\S+);.*fraction (?:of K )?with S <= S_rule = (\S+);", l)
    if m: ctrl[(m.group(1), m.group(2))] = float(m.group(5))
check("parsed 12 verdict rows (8 on line b, 4 on line a) and 4 control fractions", len(rows) == 12 and len(ctrl) == 4, f"{len(rows)} rows, {len(ctrl)} controls")
check("parsed rows reproduce the captured p of TM2 NO (0.0038) and TM1 IO (0.0001)", rows[("b", "TM2")]["NO"][1] == 0.0038 and rows[("b", "TM1")]["IO"][1] == 0.0001, "")

N0, NR2 = 10, 27
print(f"\nTABLE 1  line (b) theta23(delta): registered p, multiplicities, curve control   (N_trials = {N0}; orderings x2; R2-wide N = {NR2} is the adversary's assumed count, the lead's call)")
print(f"  {'rule':11s} {'ord':3s} {'S':>6s} {'p':>7s} {'p*10':>6s} {'p*10*2(ord)':>12s} {'p*27':>6s} {'p*27*2':>7s}  curve-control fraction")
surv_ord, surv_r2 = [], []
for r in ("TM1", "TM2", "TM^2", "TM^3", "Petcov TBM", "Petcov GRA", "Petcov GRB", "Petcov HG"):
    for o in ("NO", "IO"):
        S, p = rows[("b", r)][o]
        a, b_, c, d_ = p * N0, p * N0 * 2, p * NR2, p * NR2 * 2
        cc = ctrl.get((o, r))
        print(f"  {r:11s} {o:3s} {S:6.2f} {p:7.4f} {a:6.3f} {b_:12.3f} {c:6.3f} {d_:7.3f}  " + (f"{cc:.3f} (p*10 on this yardstick = {cc*N0:.2f})" if cc is not None else "n/a (no continuous K)"))
        if a < .05: surv_ord.append((r, o, b_ < .05, c < .05, d_ < .05))
print("  cells with the registered flag p*10 < 0.05; then: survives x2 orderings / survives x27 / survives x27 x2 (p < 0.05 after the factor):")
for r, o, s2, s27, s54 in surv_ord:
    print(f"    {r} {o}: {s2} / {s27} / {s54}")
print("  curve-control yardstick (TM1/TM2 only): a rule is special only if the control fraction x 10 < 0.05, i.e. fraction < 0.005.")
print("  fractions: " + ", ".join(f"{k[1]} {k[0]} {v:.3f}" for k, v in ctrl.items()) + "; none is < 0.005, so no TM rule is special on the control.")
check("no TM1/TM2 cell has a control fraction < 0.005", all(v >= 0.005 for v in ctrl.values()), f"min {min(ctrl.values()):.3f}")

# ---- line (a) NuFIT central
tree = ast.parse((HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text())
ns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "NUFIT" for t in n.targets)], type_ignores=[]), "t3", "exec"), ns)
NUFIT = ns["NUFIT"]


def tm1(x): return (1 - 3 * x) / (3 * (1 - x))
def tm2(x): return 1 / (3 * (1 - x))


print("\nTABLE 2  line (a) theta12(theta13), registered 1D form p12 = fraction of flat sin^2 theta12 at least as close = min(1,d+dist)-max(0,d-dist)")
def p12(d, rule): dist = abs(rule - d); return min(1.0, d + dist) - max(0.0, d - dist)
# validation: reproduce the Valencia captured numbers
vb = 0.318
x13V = {"NO": 0.022, "IO": 0.02225}
for o in ("NO", "IO"):
    got = p12(vb, tm1(x13V[o])); cap_p = rows[("a", "TM1")][o][1]
    check(f"function reproduces captured Valencia line (a) TM1 {o} p", abs(got - cap_p) < 6e-5, f"{got:.5f} vs {cap_p}")
    got = p12(vb, tm2(x13V[o])); cap_p = rows[("a", "TM2")][o][1]
    check(f"function reproduces captured Valencia line (a) TM2 {o} p", abs(got - cap_p) < 6e-5, f"{got:.5f} vs {cap_p}")
sig_lo, sig_hi = 0.0162, 0.0164      # Valencia 1D 1-sigma (capture); NuFIT sigma awaited
for lab, od, t12d, t13d, *_ in NUFIT:
    d = math.sin(t12d * D)**2; x = math.sin(t13d * D)**2
    for nm, f in (("TM1", tm1), ("TM2", tm2)):
        rl = f(x); p = p12(d, rl); pull = (rl - d) / (sig_hi if rl > d else sig_lo)
        print(f"  NuFIT central {lab}: sin^2 th12 = {d:.4f} (th12 {t12d}), sin^2 th13 = {x:.5f}; {nm} rule {rl:.4f}; pull {pull:+.2f} sigma (Valencia sigma, NuFIT sigma awaited); p12 = {p:.4f}; x10 = {p*10:.3f}; x20 (orderings) = {p*20:.3f}")
check("NuFIT-central TM1 line (a) p x 10 >= 0.05 for all four variants (the Valencia flag does not survive)", all(p12(math.sin(t[2] * D)**2, tm1(math.sin(t[3] * D)**2)) * 10 >= .05 for t in NUFIT), "")
print("\nNOT shown: NuFIT sigma(sin^2 th12); the NuFIT 2D line (b) score; the multiplicity N = 27 is the adversary's assumption, not a count from the lead.")
print("=" * 70); print("ALL CHECKS PASS" if not FAIL else f"FAILED {FAIL}"); sys.exit(1 if FAIL else 0)

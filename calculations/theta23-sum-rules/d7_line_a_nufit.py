#!/usr/bin/env python3
"""
theta23-sum-rules - item #55: D7 line (a) theta12(theta13) rerun on NuFIT 6.0 sigma (not Valencia sigma).
QUESTION (written before the run): with NuFIT 6.0 Table 1 sin^2 theta12 (+-1 sigma, 3 sigma) and sin^2 theta13 (+-1 sigma) as printed,
per variant (IC19 w/o SK-atm, IC24 with SK-atm; NO, IO), do the TM1 and TM2 rules sin^2 th12 = (1-3x)/(3(1-x)) and 1/(3(1-x)),
x = sin^2 th13, and the two QLC orders, agree with the measured theta12 once theta13 is propagated, and does any survive the stated
multiplicity N = 27 x 2 as 'special'?
GROUND TRUTH: (G1) rule formulas = |U_e1|^2 = 2/3 (TM1), |U_e2|^2 = 1/3 (TM2) built from U_TBM * rotation matrices, 1e-12;
(G2) the registered p function reproduces the captured Valencia line (a) p of run-2026-10-23-d7-scored.txt at the printed 4 decimals;
(G3) QLC exact matrices reproduce the captured Valencia-run ranges over g; (G4) area routine reproduces pi r^2; (G5) data checks.
REFUTATION: the item-#52 claim 'line (a) TM1 is not special at NuFIT' is refuted if any variant has TM1 p12 x 54 < 0.05;
TM2 expected beyond +2 sigma (refuted if its total pull < 2 in any variant).
Context: no cycle projector; the rules are the TM1/TM2 column conditions (|U_e1|^2 or |U_e2|^2 fixed), the data are NuFIT 6.0 transcribed values.
Exit 0 iff the checks pass.
"""
import csv, hashlib, math, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
DD = HERE / "data" / "nufit6"
FAIL = []


def check(n, ok, d=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {n}: {d}")
    if not ok: FAIL.append(n)


# ---------------------------------------------------------------- data (sha-verified)
for l in (DD / "SHA256SUMS.txt").read_text().splitlines():
    h, f = l.split(); check(f"sha256 {f}", hashlib.sha256((DD / f).read_bytes()).hexdigest() == h)
rows = [l for l in (DD / "nufit6_ranges.csv").read_text().splitlines() if not l.startswith("#")]
V = {}
for r in csv.DictReader(rows):
    V[(r["variant"], r["ordering"])] = r
central = {(r["variant"], r["ordering"]): r for r in csv.DictReader(l for l in (DD / "nufit6_central.csv").read_text().splitlines() if not l.startswith("#"))}


def fl(s): return float(s.replace("+", ""))


def nufit(v, o):
    r = V[(v, o)]
    return dict(d=fl(r["s12sq_bfp"]), dp=fl(r["s12sq_p1s"]), dm=-fl(r["s12sq_m1s"]), d3=(fl(r["s12sq_3s_lo"]), fl(r["s12sq_3s_hi"])),
                x=fl(r["s13sq_bfp"]), xp=fl(r["s13sq_p1s"]), xm=-fl(r["s13sq_m1s"]), x3=(fl(r["s13sq_3s_lo"]), fl(r["s13sq_3s_hi"])),
                t12=fl(r["theta12_bfp"]), t13=fl(r["theta13_bfp"]))


KEYS = list(V)
NF = {k: nufit(*k) for k in KEYS}


def tm1(x): return (1 - 3 * x) / (3 * (1 - x))
def tm2(x): return 1 / (3 * (1 - x))
RULES = {"TM1": tm1, "TM2": tm2}


def p12(d, rule):
    dist = abs(rule - d); return min(1.0, d + dist) - max(0.0, d - dist)


# ---------------------------------------------------------------- G1: rule formulas from matrices
def Rm(i, j, th, ph=0.0):
    M = np.eye(3, dtype=complex); c, s = math.cos(th), math.sin(th)
    M[i, i] = c; M[j, j] = c; M[i, j] = s * np.exp(-1j * ph); M[j, i] = -s * np.exp(1j * ph); return M


print("# GROUND TRUTH")
rng = np.random.default_rng(20261023)
UTBM = Rm(1, 2, math.pi / 4) @ Rm(0, 1, math.asin(math.sqrt(1 / 3)))
mx = 0.0
for _ in range(400):
    th, ps = rng.uniform(0, math.pi / 2), rng.uniform(0, 2 * math.pi)
    for nm, f, col in (("TM1", tm1, 0), ("TM2", tm2, 1)):
        U = UTBM @ (Rm(1, 2, th, ps) if nm == "TM1" else Rm(0, 2, th, ps))
        a2 = np.abs(U)**2; x = a2[0, 2]
        # column fixed: |U_e1|^2 = 2/3 (TM1)/ |U_e2|^2 = 1/3 (TM2); s12^2 = |U_e2|^2/(1-x)
        mx = max(mx, abs(a2[0, 1] / (1 - x) - f(x)))
check("G1 TM1/TM2 closed forms = s12^2 from U_TBM*rotation (400 random (theta,psi)) to 1e-12", mx < 1e-12, f"max dev {mx:.1e}")

cap = (HERE / "run-2026-10-23-d7-scored.txt").read_text()
capA = {}
for l in cap.splitlines():
    m = re.match(r"\s+\(a\) theta12\(theta13\)\s+(TM1|TM2)\s+NO: S=\s*\S+ p=(\S+) .*IO: S=\s*\S+ p=(\S+) ", l)
    if m: capA[m.group(1)] = {"NO": float(m.group(2)), "IO": float(m.group(3))}
check("G2 parsed 4 captured Valencia line (a) p values", len(capA) == 2, str(capA))
vb = 0.318; xV = {"NO": 0.022, "IO": 0.02225}
for r, f in RULES.items():
    for o in ("NO", "IO"):
        got = p12(vb, f(xV[o])); check(f"G2 registered p12 reproduces captured Valencia {r} {o}", abs(got - capA[r][o]) < 6e-5, f"{got:.5f} vs {capA[r][o]}")

# QLC exact matrices (same construction as sum_rules_d7_scored.py D8 PART; PDG 2024 CKM)
s12c, s13c, s23c, dc_ = 0.22501, 0.003732, 0.04183, 1.147
CK = Rm(1, 2, math.asin(s23c)) @ Rm(0, 2, math.asin(s13c), dc_) @ Rm(0, 1, math.asin(s12c))
gg = np.linspace(0, 2 * math.pi, 721)
QLC = {}
for order in (1, 2):
    pts = []
    for g in gg:
        Gm = np.diag([1, 1, np.exp(1j * g)])
        U = CK.conj().T @ Gm @ Rm(1, 2, math.pi / 4) @ Rm(0, 1, math.pi / 4) if order == 1 else Rm(1, 2, math.pi / 4) @ Gm @ Rm(0, 1, math.pi / 4) @ CK.conj().T
        a2 = np.abs(U)**2; x13 = a2[0, 2]; pts.append((a2[0, 1] / (1 - x13), x13))   # (s12^2, s13^2)
    QLC[order] = np.array(pts)
P1, P2 = QLC[1], QLC[2]
check("G3 QLC order 1 range over g reproduces captured s13^2 [0.02339, 0.02725], s12^2 [0.3353, 0.3468]",
      abs(P1[:, 1].min() - .02339) < 6e-6 and abs(P1[:, 1].max() - .02725) < 6e-6 and abs(P1[:, 0].min() - .3353) < 6e-5 and abs(P1[:, 0].max() - .3468) < 6e-5,
      f"s13^2 [{P1[:,1].min():.5f}, {P1[:,1].max():.5f}] s12^2 [{P1[:,0].min():.4f}, {P1[:,0].max():.4f}]")
check("G3 QLC order 2 reproduces captured s13^2 0.00056, s12^2 0.2804", abs(P2[:, 1].mean() - .00056) < 6e-6 and abs(P2[:, 0].mean() - .2804) < 6e-5,
      f"{P2[:,1].mean():.5f}, {P2[:,0].mean():.4f}")


def area_gauss(d, sdm, sdp, x, sxm, sxp, S, n=3001, haar=True):
    """Haar-plane area fraction of {chi2_G <= S}: s12^2 flat on [0,1], s13^2 weight 2(1-x); chi2_G = sum of squared pulls, asymmetric sigmas."""
    wd = math.sqrt(S) * max(sdm, sdp); wx = math.sqrt(S) * max(sxm, sxp)
    ya = np.linspace(max(0, d - wd), min(1, d + wd), n); xa = np.linspace(max(0, x - wx), min(1, x + wx), n)
    Y, X = np.meshgrid(ya, xa, indexing="ij")
    c = ((Y - d) / np.where(Y > d, sdp, sdm))**2 + ((X - x) / np.where(X > x, sxp, sxm))**2
    w = 2 * (1 - X) if haar else 1.0
    return float(np.mean(w * (c <= S)) * (ya[-1] - ya[0]) * (xa[-1] - xa[0]))


a = area_gauss(0.3, 0.05, 0.05, 0.3, 0.05, 0.05, 1.0, haar=False)
check("G4 area routine: unit-sigma circle (flat weight) = pi r^2", abs(a - math.pi * 0.05**2) / (math.pi * 0.05**2) < 2e-3, f"{a:.6f} vs {math.pi*0.05**2:.6f}")
ok = True
for k in KEYS:
    n = NF[k]; c = central[k]
    ok &= abs(n["d"] - math.sin(math.radians(n["t12"]))**2) < 6e-4 and abs(n["x"] - math.sin(math.radians(n["t13"]))**2) < 2e-4 and abs(n["t12"] - float(c["theta12"])) < 1e-9 and abs(n["t13"] - float(c["theta13"])) < 1e-9
check("G5 printed sin^2 columns agree with sin^2 of the central angles (6e-4/2e-4, rounding) and ranges=central angles", ok, "all 4 variants")

# ---------------------------------------------------------------- scoring
N27, N54 = 27, 54
print("\n# SCORE  line (a), NuFIT 6.0 sigma as printed (Table 1, arXiv:2410.05380v2; transcribed, not nu-fit.org downloads); theta13 propagated")
print("# pull_s12 = (rule - d)/sigma12 on the side toward the rule; pull_tot adds the theta13-propagated rule half-width in quadrature (independent Gaussians; NuFIT s12-s13 correlation not in hand)")
summary = []
for k in KEYS:
    n = NF[k]; v, o = k
    print(f"\n--- {v} {o}: sin^2 th12 = {n['d']} (+{n['dp']}/-{n['dm']}; 3s [{n['d3'][0]}, {n['d3'][1]}]), sin^2 th13 = {n['x']} (+{n['xp']}/-{n['xm']}; 3s [{n['x3'][0]}, {n['x3'][1]}])")
    for r, f in RULES.items():
        rb = f(n["x"]); r1 = sorted([f(n["x"] - n["xm"]), f(n["x"] + n["xp"])]); r3 = sorted([f(n["x3"][0]), f(n["x3"][1])])
        sig_s = n["dp"] if rb > n["d"] else n["dm"]; shw = (r1[1] - r1[0]) / 2
        pull_s = (rb - n["d"]) / sig_s; pull_t = (rb - n["d"]) / math.hypot(sig_s, shw)
        p = p12(n["d"], rb); pr = sorted([p12(n["d"], r1[0]), p12(n["d"], r1[1])])
        in3 = n["d3"][0] <= rb <= n["d3"][1]; in3b = r3[0] >= n["d3"][0] and r3[1] <= n["d3"][1]
        print(f"   {r}: rule at bfp th13 = {rb:.4f} (th13 +-1s: [{r1[0]:.4f}, {r1[1]:.4f}], half-width {shw:.4f}; th13 3s: [{r3[0]:.4f}, {r3[1]:.4f}]); pull (s12 only) {pull_s:+.2f}; pull (th13 propagated) {pull_t:+.2f}; "
              f"inside s12 3s at bfp {in3}, whole th13-3s band inside s12 3s {in3b}")
        print(f"        registered p12 = {p:.4f} (th13 +-1s: [{pr[0]:.4f}, {pr[1]:.4f}]); x10 = {min(1, p*10):.3f}; x27 = {min(1, p*N27):.3f}; x54 (27x2) = {min(1, p*N54):.3f}; x54 over th13 +-1s: [{min(1, pr[0]*N54):.3f}, {min(1, pr[1]*N54):.3f}]")
        summary.append((v, o, r, rb, pull_s, pull_t, p, pr))

print("\n# QLC (no theta13 input: scored as a 2D point (s12^2, s13^2) with independent NuFIT 1-sigma Gaussians, minimum over the phase g; this is NOT the Valencia 2D chi^2)")
qsum = []
for order in (1, 2):
    P = QLC[order]
    print(f"  order {order}: over g, s12^2 in [{P[:,0].min():.4f}, {P[:,0].max():.4f}], s13^2 in [{P[:,1].min():.5f}, {P[:,1].max():.5f}]")
    for k in KEYS:
        n = NF[k]; v, o = k
        c = ((P[:, 0] - n["d"]) / np.where(P[:, 0] > n["d"], n["dp"], n["dm"]))**2 + ((P[:, 1] - n["x"]) / np.where(P[:, 1] > n["x"], n["xp"], n["xm"]))**2
        i = int(np.argmin(c)); S = float(c[i])
        pA = area_gauss(n["d"], n["dm"], n["dp"], n["x"], n["xm"], n["xp"], max(S, 1e-9))
        print(f"    {v} {o}: min chi2_G = {S:.2f} (2 dof) at g = {gg[i]:.3f} (s12^2 {P[i,0]:.4f}, s13^2 {P[i,1]:.5f}); pulls {(P[i,0]-n['d'])/(n['dp'] if P[i,0]>n['d'] else n['dm']):+.2f} / {(P[i,1]-n['x'])/(n['xp'] if P[i,1]>n['x'] else n['xm']):+.2f}; "
              f"Haar-plane area p = {pA:.5f}; x27 = {min(1, pA*N27):.3f}; x54 = {min(1, pA*N54):.3f}")
        qsum.append((order, v, o, S, pA))

print("\n# VERDICT TESTS (pre-registered)")
tm1p = [s for s in summary if s[2] == "TM1"]; tm2p = [s for s in summary if s[2] == "TM2"]
check("T1 TM1: no variant has p12 x 54 < 0.05 (item-#52 'not special' stands)", all(s[6] * N54 >= 0.05 for s in tm1p), "p12 " + ", ".join(f"{s[6]:.4f}" for s in tm1p) + f"; x54 min {min(s[6] for s in tm1p)*N54:.3f}")
check("T2 TM2: total pull >= 2 sigma in every variant", all(abs(s[5]) >= 2 for s in tm2p), "pulls " + ", ".join(f"{s[5]:+.2f}" for s in tm2p))
print(f"  INFO QLC p x 54 < 0.05: " + "; ".join(f"order{q[0]} {q[1]} {q[2]} {min(1,q[4]*N54):.3f}" for q in qsum))
print("=" * 70); print("ALL CHECKS PASS" if not FAIL else f"FAILED {FAIL}"); sys.exit(1 if FAIL else 0)

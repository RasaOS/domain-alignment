#!/usr/bin/env python3
"""
dimension-scale-flow: how does the spectral dimension d_s(σ) flow with the
diffusion scale σ on the canon structures, and do its plateaus follow ω(N)
or the prime exponents?

Observable (zero mode KEPT, so d_s -> 0 at both ends of a finite graph):
    P(σ)   = (1/V) Σ_k exp(-λ_k σ)
    d_s(σ) = -2 dlnP/dlnσ = 2σ <λ>_σ      (exact derivative, no finite differences)

Reuse: the graph builders and the window estimator `spectral_dim` are loaded
from calculations/spectral-dimension/spectral_dimension.py (function and
import definitions only; that script's prints are not executed).

Contexts (projector rule): no selection projector is applied anywhere here.
Each ℤ_N is its own cycle context (N named per row); each divisor lattice is
the divisor poset of the named N. 360 appears only as one named N among others.
"""
import ast
import os
from math import log
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, os.pardir, "spectral-dimension", "spectral_dimension.py")


def load_defs(path):
    """exec only the import + def statements of a script (reuse without copying)."""
    tree = ast.parse(open(path).read())
    keep = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
    ns = {}
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    return ns


SD = load_defs(SRC)
laplacian_eigs, spectral_dim = SD["laplacian_eigs"], SD["spectral_dim"]
ring, torus, factorize = SD["ring"], SD["torus"], SD["factorize"]

SIG = np.geomspace(1e-3, 1e10, 3000)
LNS = np.log(SIG)


# ---------- the flow ----------
def _chunks(sig, ev, k=2_000_000):
    step = max(1, k // max(1, len(ev)))
    for i in range(0, len(sig), step):
        yield sig[i:i + step]


def logP(ev, sig=SIG):
    """ln P(σ), zero mode kept; stable log-sum-exp."""
    ev = np.asarray(ev, float); out = []
    for s in _chunks(sig, ev):
        x = -np.outer(s, ev); m = x.max(1, keepdims=True)
        out.append(m[:, 0] + np.log(np.exp(x - m).sum(1)))
    return np.concatenate(out) - log(len(ev))


def ds_flow(ev, sig=SIG):
    """d_s(σ) = 2σ<λ>_σ with Boltzmann-like weights exp(-λσ)."""
    ev = np.asarray(ev, float); out = []
    for s in _chunks(sig, ev):
        x = -np.outer(s, ev); w = np.exp(x - x.max(1, keepdims=True))
        out.append(2 * s * (w @ ev) / w.sum(1))
    return np.concatenate(out)


def summarize(ds, tol=0.05):
    i = int(np.argmax(ds)); pk = ds[i]
    near = np.where(ds >= (1 - tol) * pk)[0]
    return pk, SIG[i], SIG[near[0]], SIG[near[-1]]


def fall_through(ds, level):
    """first σ after the peak where d_s drops below `level` (log-interpolated)."""
    i0 = int(np.argmax(ds))
    for j in range(i0, len(ds) - 1):
        if ds[j] >= level > ds[j + 1]:
            t = (ds[j] - level) / (ds[j] - ds[j + 1])
            return float(np.exp(LNS[j] + t * (LNS[j + 1] - LNS[j])))
    return float("nan")


# ---------- analytic spectra ----------
def ring_spec(n):
    return 2 - 2 * np.cos(2 * np.pi * np.arange(n) / n)


def path_spec(n):
    return 2 - 2 * np.cos(np.pi * np.arange(n) / n)


def ds_product(specs):
    """product graph: d_s adds (from P_{G×H} = P_G P_H)."""
    return sum(ds_flow(s) for s in specs)


# ---------- graphs not in the reused script ----------
def divisor_hasse(n):
    """Hasse graph built straight from the divisors: edge d -- d·p for prime p."""
    D = [d for d in range(1, n + 1) if n % d == 0]
    idx = {d: i for i, d in enumerate(D)}
    A = np.zeros((len(D), len(D)))
    for d in D:
        for p in factorize(n):
            if n % (d * p) == 0:
                A[idx[d], idx[d * p]] = A[idx[d * p], idx[d]] = 1
    return A


def sierpinski(level):
    edges = {((0, 0), (1, 0)), ((0, 0), (0, 1)), ((1, 0), (0, 1))}
    for k in range(1, level + 1):
        s = 2 ** (k - 1)
        edges = {((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy))
                 for (a, b) in edges for (dx, dy) in ((0, 0), (s, 0), (0, s))}
    V = sorted({v for e in edges for v in e}); idx = {v: i for i, v in enumerate(V)}
    A = np.zeros((len(V), len(V)))
    for a, b in edges:
        A[idx[a], idx[b]] = A[idx[b], idx[a]] = 1
    return A


def fstr(n):
    return "·".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in factorize(n).items())


gates = {}
print("=" * 76); print(" GATES (ground truth before any novel number)"); print("=" * 76)

# G1 reuse check
r1 = spectral_dim(laplacian_eigs(ring(360)))[0]
r4 = spectral_dim(laplacian_eigs(torus((5, 5, 5, 4))))[0]
gates["G1"] = abs(r1 - 1.08) < 0.005 and abs(r4 - 4.02) < 0.005
print(f" G1 reused spectral_dim: ring360 = {r1:.4f} (capture 1.08), 4-torus = {r4:.4f} (capture 4.02)"
      f"  -> {'PASS' if gates['G1'] else 'FAIL'}")

# G2 ring vs Bessel closed form; and analytic ring spectrum == eigensolve
N = 4000
sg = SIG[SIG <= N * N / 400]
num = np.exp(logP(ring_spec(N), sg))
# np.i0 overflows for large args; use the scaled form exp(-2σ)I0(2σ) via a stable series/asymptotic
def ei0(x):
    x = np.asarray(x, float); out = np.empty_like(x)
    small = x < 500
    out[small] = np.exp(-x[small]) * np.i0(x[small])
    xb = x[~small]
    # asymptotic e^{-x} I0(x) = 1/sqrt(2πx) (1 + 1/(8x) + 9/(2(8x)^2) + 225/(6(8x)^3) + ...)
    t = 1 / (8 * xb)
    out[~small] = (1 + t + 9 / 2 * t**2 + 225 / 6 * t**3 + 11025 / 24 * t**4) / np.sqrt(2 * np.pi * xb)
    return out
exact = ei0(2 * sg)
rel = float(np.max(np.abs(num / exact - 1)))
ev360 = laplacian_eigs(ring(360)); spec_err = float(np.max(np.abs(np.sort(ev360) - np.sort(ring_spec(360)))))
gates["G2"] = rel < 1e-6 and spec_err < 1e-10
print(f" G2 ring4000 vs e^(-2σ)I0(2σ), σ <= N²/400: max rel err = {rel:.2e}; "
      f"ring360 eigensolve vs 2-2cos: {spec_err:.1e}  -> {'PASS' if gates['G2'] else 'FAIL'}")

# G3 product theorem
evT = laplacian_eigs(torus((20, 18)))
lp_t = logP(evT); lp_p = logP(ring_spec(20)) + logP(ring_spec(18))
e3 = float(np.max(np.abs(lp_t - lp_p)))
d3 = float(np.max(np.abs(ds_flow(evT) - ds_product([ring_spec(20), ring_spec(18)]))))
gates["G3"] = e3 < 1e-10 and d3 < 1e-8
print(f" G3 torus20x18: max|lnP - (lnP20+lnP18)| = {e3:.1e}, max|d_s - (d_s20+d_s18)| = {d3:.1e}"
      f"  -> {'PASS' if gates['G3'] else 'FAIL'}")

# G4 integer plateaus
g4 = []
for name, specs, d in [("ring 20000", [ring_spec(20000)], 1),
                       ("2-torus 2000²", [ring_spec(2000)] * 2, 2),
                       ("3-torus 2000³", [ring_spec(2000)] * 3, 3)]:
    pk, _, a, b = summarize(ds_product(specs), tol=0.02)
    g4.append(abs(pk - d) < 0.05)
    print(f" G4 {name:14s}: peak d_s = {pk:.4f} (expect {d}); within 2% of peak for σ in [{a:.3g}, {b:.3g}]")
gates["G4"] = all(g4); print(f"    -> {'PASS' if gates['G4'] else 'FAIL'}")

# G5 hypercube closed form (30030 = 2·3·5·7·11·13)
evH = laplacian_eigs(divisor_hasse(30030))
lpH = logP(evH); lpc = 6 * np.log((1 + np.exp(-2 * SIG)) / 2)
e5 = float(np.max(np.abs(lpH - lpc)))
gates["G5"] = e5 < 1e-10
print(f" G5 Hasse(30030) = Q6: max|lnP - 6 ln((1+e^(-2σ))/2)| = {e5:.1e}  -> {'PASS' if gates['G5'] else 'FAIL'}")

# G6 Sierpinski gasket: slope over exactly four log-periods (period ln 5 in σ)
Ag = sierpinski(7); evG = laplacian_eigs(Ag)
dsg_exact = 2 * log(3) / log(5)
res6 = []
for s0 in (2.0, 5.0, 10.0):
    s = np.array([s0, s0 * 5**4])
    lp = logP(evG, s)
    res6.append(-2 * (lp[1] - lp[0]) / (4 * log(5)))
gates["G6"] = abs(res6[1] - dsg_exact) < 0.05
print(f" G6 Sierpinski level 7 (V={Ag.shape[0]}): 4-period slope d_s from σ0=2,5,10: "
      + ", ".join(f"{v:.4f}" for v in res6) + f"; exact 2ln3/ln5 = {dsg_exact:.4f}"
      f"  -> {'PASS' if gates['G6'] else 'FAIL'} (gate on σ0=5)")

# G7 divisor Hasse graph == grid ∏ P_{a+1} spectrum
g7 = []
for n in (64, 360, 2520, 30030):
    ev = np.sort(laplacian_eigs(divisor_hasse(n)))
    exps = list(factorize(n).values())
    an = np.sort(np.array([sum(c) for c in product(*[path_spec(a + 1) for a in exps])]))
    err = float(np.max(np.abs(ev - an))); g7.append(err < 1e-10)
    print(f" G7 Hasse({n} = {fstr(n)}) vs ∏P_(a+1) {tuple(a + 1 for a in exps)}: max eig diff = {err:.1e}")
gates["G7"] = all(g7); print(f"    -> {'PASS' if gates['G7'] else 'FAIL'}")

allpass = all(gates.values())
print(f"\n ALL GATES: {'PASS' if allpass else 'FAIL ' + str([k for k, v in gates.items() if not v])}")
if not allpass:
    print(" stopping: no novel numbers are read until every gate passes."); raise SystemExit(1)

# ---------------------------------------------------------------- P1
print(); print("=" * 76); print(" P1  ℤ_N cycle graphs (each N its own cycle context)"); print("=" * 76)
print(f" {'N':>6} {'factorization':>16} {'peak d_s':>9} {'σ_peak':>11} {'σ_peak/N²':>10} {'2%-plateau σ range':>24}")
for n in (12, 60, 359, 360, 361, 2520, 30030):
    pk, sp, a, b = summarize(ds_flow(ring_spec(n)), tol=0.02)
    print(f" {n:>6} {fstr(n):>16} {pk:9.4f} {sp:11.4g} {sp / n**2:10.4g}   [{a:.3g}, {b:.3g}]")
d359, d360, d361 = (ds_flow(ring_spec(n)) for n in (359, 360, 361))
print(f" arithmetic test: max|d_360 - (d_359+d_361)/2| = {np.max(np.abs(d360 - (d359 + d361) / 2)):.2e}"
      f"   vs   max|d_359 - d_361| = {np.max(np.abs(d359 - d361)):.2e}")
print("   (if the factorization of N mattered, highly composite 360 would stand out from its")
print("    neighbours 359 (prime) and 361 = 19²; a smooth-in-N curve gives a 2nd-difference")
print("    much smaller than the 1st-difference)")

# ---------------------------------------------------------------- P2
print(); print("=" * 76); print(" P2  divisor-lattice Hasse graphs of N (grid ∏ P_(a_i+1), by G7)"); print("=" * 76)
cases = [("64", {2: 6}), ("360", {2: 3, 3: 2, 5: 1}), ("2520", {2: 3, 3: 2, 5: 1, 7: 1}),
         ("30030", {p: 1 for p in (2, 3, 5, 7, 11, 13)}),
         ("6", {2: 1, 3: 1}), ("72", {2: 3, 3: 2}),
         ("2^10·3^10", {2: 10, 3: 10}), ("2^40·3^40", {2: 40, 3: 40}),
         ("2^200·3^200", {2: 200, 3: 200}), ("2^40·3", {2: 40, 3: 1}),
         ("2^200·3", {2: 200, 3: 1}), ("2^20·3^20·5^20", {2: 20, 3: 20, 5: 20}),
         ("2^200·3^200·5^200", {2: 200, 3: 200, 5: 200}), ("2^200·3^200·5^2", {2: 200, 3: 200, 5: 2}),
         ("2^6·3^6·5^6·7^6", {2: 6, 3: 6, 5: 6, 7: 6})]
print(f" {'N':>18} {'ω':>2} {'extents a_i+1':>18} {'peak d_s':>9} {'σ_peak':>10} {'5%-plateau σ range':>22}")
p2 = {}
for name, f in cases:
    exps = list(f.values())
    ds = ds_product([path_spec(a + 1) for a in exps])
    pk, sp, a, b = summarize(ds); p2[name] = (len(exps), pk)
    print(f" {name:>18} {len(exps):>2} {str(tuple(a + 1 for a in exps)):>18} {pk:9.4f} {sp:10.4g}   [{a:.3g}, {b:.3g}]")
x = np.linspace(1e-3, 5, 200001); c = float(np.max(2 * x / (1 + np.exp(2 * x))))
print(f" closed form for Q_n (all exponents 1): peak d_s = n · max_x 2x/(1+e^(2x)) = n · {c:.4f}")
print(f"   n = 6 (30030): {6 * c:.4f}  (compare row above)")

# flow profile for two ω=2 cases and one ω=3 case
print("\n flow d_s(σ) at selected σ (shows plateaus/crossovers):")
probe = [0.1, 1, 10, 100, 1e3, 1e4, 1e5, 1e6]
print(f" {'N':>18} " + " ".join(f"{s:>7.0e}" for s in probe))
for name, f in cases:
    if name not in ("360", "30030", "2^200·3^200", "2^200·3", "2^200·3^200·5^2", "2^200·3^200·5^200"):
        continue
    ds = ds_product([path_spec(a + 1) for a in f.values()])
    print(f" {name:>18} " + " ".join(f"{np.interp(np.log(s), LNS, ds):7.3f}" for s in probe))

# ---------------------------------------------------------------- P3
print(); print("=" * 76); print(" P3  products ℤ_a × ℤ_b, a ≫ b (2D -> 1D -> 0 crossover)"); print("=" * 76)
a = 20000
bs = [20, 40, 80, 160, 320]
print(f" a = {a}")
print(f" {'b':>5} {'peak d_s':>9} {'σ_x (d_s=1.5)':>14} {'σ_x/b²':>8} {'d_s at √(b²·a²)':>16} {'σ (d_s=0.5)':>12} {'/a²':>8}")
sx = []
for b in bs:
    ds = ds_product([ring_spec(a), ring_spec(b)])
    pk = float(ds.max()); s15 = fall_through(ds, 1.5); s05 = fall_through(ds, 0.5); sx.append(s15)
    mid = float(np.interp(np.log(a * b), LNS, ds))
    print(f" {b:>5} {pk:9.4f} {s15:14.5g} {s15 / b**2:8.4f} {mid:16.4f} {s05:12.5g} {s05 / a**2:8.4f}")
slope = float(np.polyfit(np.log(bs), np.log(sx), 1)[0])
print(f" fitted slope d ln σ_x / d ln b = {slope:.4f}  (predicted 2; refuted outside [1.9, 2.1])")
ds = ds_product([ring_spec(360), ring_spec(12)])
print(f" named instance ℤ_360 × ℤ_12: peak d_s = {ds.max():.4f}, σ_x(1.5) = {fall_through(ds, 1.5):.4g}, "
      f"σ(0.5) = {fall_through(ds, 0.5):.4g}")
print("done.")

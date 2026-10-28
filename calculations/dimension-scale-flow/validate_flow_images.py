#!/usr/bin/env python3
"""Validator for dimension-scale-flow (crew item #6): an independent route.

The calculator's script sums e^{-lambda sigma} over Laplacian eigenvalues
(analytic cosine spectra). This script uses no eigenvalues for the results.
It builds the return probability from the infinite-chain heat kernel by the
method of images:

  chain kernel   K(z, s) = e^{-2s} I_z(2s)             (I_z modified Bessel)
                 dK/ds   = e^{-2s} [I_{z-1} + I_{z+1} - 2 I_z](2s)
  ring Z_n       P(s) = sum_j K(j n, s)                 (images under x -> x + n)
  path P_n       P(s) = sum_j K(2 n j, s) + (1 - e^{-4s}) / (2 n)
                 (path = chain folded by x -> -1-x and x -> x + 2n; the reflected
                  images x + y + 1 + 2nj run over every odd integer once, and
                  sum_{z odd} K(z) = (1 - e^{-4s})/2 from sum_z (-1)^z I_z(x) = e^{-x})
  product        P_{GxH} = P_G P_H, so d_s adds over factors
  flow           d_s(s) = -2 s P'(s) / P(s)

Gates compare the image route to direct dense eigensolves of graphs built from
adjacency (not from the cosine formula). Gate W2 tolerance is 1e-4
over the full grid (the record quotes d_s to 4 decimals): the first execution
used 1e-8 and failed for ring 2000 (residue grows ~ linearly in sigma, from
cancellation in I_{z-1} + I_{z+1} - 2 I_z), so the run prints the roundoff slope
max|Δd_s|/σ and a bound at each read point. The plateau metric and the 1.5 / 0.5
fall-through levels are re-implemented from the record's text (README,
"Gate amendment after run a"), on the same sigma grid density.
"""
import sys
import math
import numpy as np
from scipy.special import ive

SIG = np.geomspace(1e-3, 1e10, 3000)     # same grid as the record states (3000 pts, 1e-3..1e10)
SIG_MAX = 5e8   # scipy ive(v, x) returns nan for x = 2σ above ~1.07e9 (found on the second execution);
                # every number read here (plateaus, σ(0.5), σ_x) lies below 1e8


def K(z, s):
    return ive(np.abs(z)[:, None], 2 * s[None, :])


def dK(z, s):
    z = np.abs(z)[:, None]; x = 2 * s[None, :]
    return ive(np.abs(z - 1), x) + ive(z + 1, x) - 2 * ive(z, x)


def images(period, s):
    J = int(math.ceil(12 * math.sqrt(s.max()) / period)) + 1
    return np.arange(-J, J + 1) * period


def ring(n, s):
    z = images(n, s)
    return K(z, s).sum(0), dK(z, s).sum(0)


def path(n, s):
    z = images(2 * n, s)
    P = K(z, s).sum(0) + (1 - np.exp(-4 * s)) / (2 * n)
    dP = dK(z, s).sum(0) + 2 * np.exp(-4 * s) / n
    return P, dP


def flow(factors, s):
    """factors: list of ('ring'|'path', n). returns d_s(s) by additivity."""
    ds = np.zeros_like(s)
    for kind, n in factors:
        P, dP = (ring if kind == "ring" else path)(n, s)
        ds += -2 * s * dP / P
    return ds


def grid_for(factors):
    L = max((n if k == "ring" else 2 * n) for k, n in factors)
    return SIG[SIG <= min(10.0 * L * L, SIG_MAX)]


def plateaus(s, ds, gmax=0.05, floor=0.2):
    g = np.abs(np.gradient(ds, np.log(s))); i0 = int(np.argmax(ds)); out = []
    for j in range(i0 + 1, len(ds) - 1):
        if ds[j] > floor and g[j] < gmax and g[j] <= g[j - 1] and g[j] < g[j + 1]:
            out.append((float(s[j]), float(ds[j])))
    return out


def pstr(pl):
    return "; ".join(f"{d:.4f} @σ={x:.3g}" for x, d in pl) if pl else "none"


def fall(s, ds, level):
    i0 = int(np.argmax(ds)); ln = np.log(s)
    for j in range(i0, len(ds) - 1):
        if ds[j] >= level > ds[j + 1]:
            t = (ds[j] - level) / (ds[j] - ds[j + 1])
            return float(np.exp(ln[j] + t * (ln[j + 1] - ln[j])))
    return float("nan")


# ---------- direct eigensolve ground truth (adjacency-built graphs) ----------
def lap_from_edges(V, edges):
    L = np.zeros((V, V))
    for a, b in edges:
        L[a, b] -= 1; L[b, a] -= 1; L[a, a] += 1; L[b, b] += 1
    return L


def ds_eig(ev, s):
    w = np.exp(-np.outer(s, ev))
    return 2 * s * (w @ ev) / w.sum(1)


def hasse(N):
    divs = [d for d in range(1, N + 1) if N % d == 0]; ix = {d: i for i, d in enumerate(divs)}
    ps = [p for p in range(2, N + 1) if N % p == 0 and all(p % r for r in range(2, int(p ** .5) + 1))]
    edges = [(ix[d], ix[d * p]) for d in divs for p in ps if N % (d * p) == 0]
    return len(divs), edges


def factor_extents(f):
    return [("path", a + 1) for a in f]


def main():
    print("=" * 76); print(" GATES (image route vs direct eigensolve / closed form)"); print("=" * 76)
    ok = True
    # W1 infinite chain: d_s = 4s(1 - I1/I0)  vs ring 20000 at s <= 1e4 (images negligible)
    s = SIG[SIG <= 1e4]
    chain = 4 * s * (1 - ive(1, 2 * s) / ive(0, 2 * s))
    e = np.max(np.abs(flow([("ring", 20000)], s) - chain))
    print(f" W1 ring20000 (images) vs chain closed form 4σ(1-I1/I0), σ<=1e4: max|Δd_s| = {e:.2e}"); ok &= e < 1e-8
    # W2 rings and paths vs eigvalsh of adjacency-built Laplacians
    RO = []
    for n in [12, 60, 361, 2000]:
        ev = np.linalg.eigvalsh(lap_from_edges(n, [(i, (i + 1) % n) for i in range(n)]))
        s = grid_for([("ring", n)]); a = flow([("ring", n)], s); r = np.abs(a - ds_eig(ev, s))
        j = int(np.argmax(r)); RO.append(np.max(r / s))
        print(f" W2 ring {n:5d}: max|Δd_s| over σ<=10n² = {r.max():.2e} at σ/n²={s[j]/n**2:.2f} (d_s there {a[j]:.1e});"
              f" max|Δd_s|/σ = {RO[-1]:.1e}"); ok &= r.max() < 1e-4
    for n in [2, 3, 7, 201]:
        ev = np.linalg.eigvalsh(lap_from_edges(n, [(i, i + 1) for i in range(n - 1)]))
        s = grid_for([("path", n)]); a = flow([("path", n)], s); r = np.abs(a - ds_eig(ev, s))
        j = int(np.argmax(r)); RO.append(np.max(r / s))
        print(f" W2 path {n:5d}: max|Δd_s| over σ<=10(2n)² = {r.max():.2e} at σ/(2n)²={s[j]/(4*n*n):.2f} (d_s there {a[j]:.1e});"
              f" max|Δd_s|/σ = {RO[-1]:.1e}"); ok &= r.max() < 1e-4
    ro = max(RO)
    print(f" W2 roundoff model for the image route: |Δd_s| <= {ro:.1e} * σ (cancellation in I_(z-1)+I_(z+1)-2I_z)")
    # W3 divisor Hasse graphs built from divisors vs product of path images
    for N, f in [(360, (3, 2, 1)), (2520, (3, 2, 1, 1)), (30030, (1,) * 6)]:
        V, E = hasse(N); ev = np.linalg.eigvalsh(lap_from_edges(V, E))
        s = SIG[SIG <= 1e3]
        e = np.max(np.abs(flow(factor_extents(f), s) - ds_eig(ev, s)))
        print(f" W3 Hasse({N}) eigensolve vs ∏ path images: max|Δd_s| = {e:.2e}"); ok &= e < 1e-8
    # W4 hypercube closed form P = ((1+e^{-2s})/2)^6 -> d_s = 6 * 4s e^{-2s} / (1 + e^{-2s})
    s = SIG[SIG <= 1e3]
    q6 = 6 * 4 * s * np.exp(-2 * s) / (1 + np.exp(-2 * s))
    e = np.max(np.abs(flow(factor_extents((1,) * 6), s) - q6))
    print(f" W4 Q6 closed form vs 6 path(2) images: max|Δd_s| = {e:.2e}"); ok &= e < 1e-8
    print(" ALL GATES:", "PASS" if ok else "FAIL")
    globals()["RO_MAX"] = ro
    if not ok:
        return 1

    print("\n" + "=" * 76); print(" P1  Z_N cycles"); print("=" * 76)
    print(f" {'N':>6} {'UV bump':>8} {'σ(d_s=0.5)':>11} {'/N²':>7}  plateau(s)")
    ro = globals()["RO_MAX"]
    curves = {}
    for N in [12, 60, 359, 360, 361, 2520, 30030]:
        s = grid_for([("ring", N)]); ds = flow([("ring", N)], s); curves[N] = (s, ds)
        x = fall(s, ds, 0.5)
        pl = plateaus(s, ds)
        print(f" {N:6d} {ds.max():8.4f} {x:11.4g} {x / N**2:7.4f}  {pstr(pl):<22} roundoff bound at σ(0.5): {ro * x:.1e}")
    s = SIG[SIG <= 10 * 359 ** 2]
    d = {N: flow([("ring", N)], s) for N in (359, 360, 361)}
    print(f" arithmetic test: max|d_360-(d_359+d_361)/2| = {np.max(np.abs(d[360]-(d[359]+d[361])/2)):.3g}"
          f"  vs  max|d_359-d_361| = {np.max(np.abs(d[359]-d[361])):.3g}")

    print("\n" + "=" * 76); print(" P2  divisor lattices = ∏ path(a_i+1)"); print("=" * 76)
    rows = [("360", (3, 2, 1)), ("2520", (3, 2, 1, 1)), ("30030", (1,) * 6), ("2^200·3^200", (200, 200)),
            ("2^200·3", (200, 1)), ("2^200·3^200·5^2", (200, 200, 2)), ("2^200·3^200·5^200", (200, 200, 200))]
    probe = np.array([0.1, 1.0, 10.0, 100.0, 1e3, 1e4])
    print(f" {'N':>18} {'ω':>2} {'UV bump':>8}  plateau(s)   | d_s at σ = " + " ".join(f"{p:.0e}" for p in probe))
    for name, f in rows:
        fac = factor_extents(f); s = grid_for(fac); ds = flow(fac, s)
        dp = flow(fac, probe)
        print(f" {name:>18} {len(f):2d} {ds.max():8.4f}  {pstr(plateaus(s, ds)):<22} | " + " ".join(f"{v:.3f}" for v in dp))

    print("\n" + "=" * 76); print(" P3  Z_20000 x Z_b crossover"); print("=" * 76)
    a = 20000; bs = [20, 40, 80, 160, 320]; xs = []
    for b in bs:
        fac = [("ring", a), ("ring", b)]; s = grid_for(fac); ds = flow(fac, s)
        x = fall(s, ds, 1.5); y = fall(s, ds, 0.5); xs.append(x)
        print(f" b={b:4d}: σ_x(1.5) = {x:9.5g}  σ_x/b² = {x / b**2:.4f}  σ(0.5)/a² = {y / a**2:.4f}  plateaus {pstr(plateaus(s, ds))}")
    slope = np.polyfit(np.log(bs), np.log(xs), 1)[0]
    print(f" fitted slope d ln σ_x / d ln b = {slope:.4f}")
    fac = [("ring", 360), ("ring", 12)]; s = grid_for(fac); ds = flow(fac, s)
    print(f" Z_360 x Z_12: σ_x(1.5) = {fall(s, ds, 1.5):.4g}, σ(0.5) = {fall(s, ds, 0.5):.4g}, plateau(s) {pstr(plateaus(s, ds))}")
    print("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

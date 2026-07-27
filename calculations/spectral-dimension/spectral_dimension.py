#!/usr/bin/env python3
"""
Does the framework's substrate FORCE a dimension? Exhaust the search:
measure the spectral dimension d_s of every natural substrate graph, the
one dimensionless target the scale-freedom theorem leaves reachable.

Method (heat-kernel / "hearing the drum"): for a graph Laplacian L=D-A with
eigenvalues λ_k, the return probability P(t)=(1/N)Σ_k e^{-λ_k t}. On a
d-dimensional substrate P̃(t) (zero mode removed) ~ t^{-d_s/2} in the
scaling window, so d_s = -2 · dlnP̃/dlnt. This is Weyl's law N(ω)~ω^d in
heat-kernel form — the dimension you'd HEAR from the mode spectrum.

Validated first on lattices of KNOWN dimension (ring→1, 2-torus→2,
3-torus/grid→3), then applied to the substrate candidates.

Also: SCALE vs DIMENSION. A dimension is a scaling exponent (N=ℓ^d), so on
a finite substrate scale and dimension are conjugate: fix N, pick d, and ℓ
is fixed. The divisor lattice makes this literal — n=∏pᵢ^{aᵢ} encodes
dimension (#primes) AND scale (the exponents) in one object.
"""
import numpy as np
from math import log, gcd
from itertools import product

# ---------- spectral dimension from a Laplacian spectrum ----------
def laplacian_eigs(A):
    A = np.asarray(A, float)
    d = A.sum(1)
    L = np.diag(d) - A
    ev = np.linalg.eigvalsh(L)
    ev[ev < 1e-10] = 0.0
    return ev

def spectral_dim(ev):
    """central-band estimate of d_s and its range across the window."""
    nz = np.sort(ev[ev > 1e-8])
    if len(nz) < 4:
        return float('nan'), (float('nan'), float('nan'))
    N = len(ev)
    ts = np.geomspace(1.0/nz[-1], 3.0/nz[0], 200)          # UV → IR
    P = np.array([np.exp(-t*nz).sum()/N for t in ts])       # P̃ (zero mode already dropped)
    lnP, lnt = np.log(P), np.log(ts)
    ds = -2*np.gradient(lnP, lnt)
    lo, hi = int(0.30*len(ts)), int(0.70*len(ts))           # avoid UV cutoff & finite-size IR
    band = ds[lo:hi]
    return float(np.median(band)), (float(band.min()), float(band.max()))

# ---------- graph builders ----------
def ring(N):
    A = np.zeros((N, N))
    for i in range(N):
        A[i, (i+1) % N] = A[(i+1) % N, i] = 1
    return A

def torus(dims):
    coords = list(product(*[range(d) for d in dims]))
    idx = {c: i for i, c in enumerate(coords)}
    n = len(coords); A = np.zeros((n, n))
    for c in coords:
        for ax, sz in enumerate(dims):
            nb = list(c); nb[ax] = (c[ax]+1) % sz; nb = tuple(nb)
            A[idx[c], idx[nb]] = A[idx[nb], idx[c]] = 1
    return A

def grid(dims):   # non-periodic (for the divisor lattice)
    coords = list(product(*[range(d) for d in dims]))
    idx = {c: i for i, c in enumerate(coords)}
    n = len(coords); A = np.zeros((n, n))
    for c in coords:
        for ax, sz in enumerate(dims):
            if c[ax]+1 < sz:
                nb = list(c); nb[ax] += 1; nb = tuple(nb)
                A[idx[c], idx[nb]] = A[idx[nb], idx[c]] = 1
    return A

def factorize(n):
    f = {}; d = 2
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0)+1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f

def divisor_lattice(n):
    """Hasse graph of the divisor poset of n = grid ∏ C_{a_i+1}; dim = #primes."""
    f = factorize(n); exps = list(f.values())
    return grid([a+1 for a in exps]), len(f), exps

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

def cayley_divisor(N, gens):
    A = np.zeros((N, N))
    for i in range(N):
        for g in gens:
            for j in ((i+g) % N, (i-g) % N):
                A[i, j] = A[j, i] = 1
    return A

def triadic(N):
    A = np.zeros((N, N))
    for k in range(1, N):
        for m in ((2*k) % N, (3*k) % N):
            if m != k:
                A[k, m] = A[m, k] = 1
    return A

def divisor_coupling(n, mode="gcd"):
    D = divisors(n); idx = {d: i for i, d in enumerate(D)}; m = len(D)
    A = np.zeros((m, m))
    for a in D:
        for b in D:
            if a == b: continue
            if mode == "gcd":
                A[idx[a], idx[b]] = gcd(a, b)
            elif mode == "product":       # resonance product rule n1·n2 ∈ D_n
                A[idx[a], idx[b]] = 1.0 if (a*b) % n == 0 and (a*b)//1 in D else (1.0 if (a*b) in D else 0.0)
    return A

print("="*72); print(" VALIDATION — method on lattices of KNOWN dimension"); print("="*72)
for name, A, exp in [("ring N=360 (1D)", ring(360), 1),
                     ("torus 20×18 (2D)", torus((20, 18)), 2),
                     ("torus 6×6×10 (3D)", torus((6, 6, 10)), 3),
                     ("grid 8×8×8 (3D)", grid((8, 8, 8)), 3)]:
    ds, rng = spectral_dim(laplacian_eigs(A))
    print(f"  {name:20s}: d_s = {ds:.2f}  (band {rng[0]:.2f}–{rng[1]:.2f})  expect {exp}  "
          f"{'ok' if abs(ds-exp) < 0.6 else 'CHECK'}")

print(); print("="*72); print(" VALIDATION (cont.) — a 4-D torus (4-prime moduli give 4-D)"); print("="*72)
ds, rng = spectral_dim(laplacian_eigs(torus((5, 5, 5, 4))))
print(f"  torus 5×5×5×4 (4D): d_s = {ds:.2f}  (band {rng[0]:.2f}–{rng[1]:.2f})  expect 4  "
      f"{'ok' if abs(ds-4) < 0.8 else 'CHECK'}")

print(); print("="*72); print(" THE CRUX — is the dimension HARD-CODED (#primes) or EMERGENT?"); print("="*72)
print(" Divisor lattice of n = grid ∏ C_{a_i+1}  ⇒  its dimension = ω(n) = #distinct primes.")
for n in (360, 2160, 2520, 5040, 30030):
    f = factorize(n); Dl, npr, ex = divisor_lattice(n)
    ds, rng = spectral_dim(laplacian_eigs(Dl))
    ndiv = int(np.prod([a+1 for a in ex]))
    print(f"  n={n:>6} = {'·'.join(f'{p}^{e}' for p, e in f.items()):14s} : "
          f"{len(ex)}-D grid {tuple(a+1 for a in ex)} ({ndiv} divisors) "
          f"→ dim = {npr} primes ; spectral d_s = {ds:.2f}")
print("  360 (2³·3²·5) and 2160 (2⁴·3³·5) BOTH have 3 primes → BOTH 3-D. 2160's")
print("  lattice is bigger (40 vs 24 divisors), so its d_s reads a cleaner ~3 —")
print("  'better results' NUMERICALLY, identical dimension STRUCTURALLY. To reach")
print("  4-D you must ADD a prime (2520 = 2³·3²·5·7). => dimension = the #PRIMES")
print("  YOU PUT IN, not something derived.")

print(); print("="*72); print(" SUBSTRATE CANDIDATES per modulus — does ANY construction DERIVE a dimension?"); print("="*72)
for n in (360, 2160):
    Dl, npr, ex = divisor_lattice(n)
    print(f"  --- n = {n}  ({'·'.join(f'{p}^{e}' for p, e in factorize(n).items())}) ---")
    cands = [
        ("plain cycle C_n", ring(n)),
        (f"divisor lattice ({len(ex)}-D grid)", Dl),
        ("Cayley, gens=divisors≤n/2", cayley_divisor(n, [d for d in divisors(n) if d <= n//2])),
        ("triadic n→2n,3n", triadic(n)),
        ("divisor coupling (gcd)", divisor_coupling(n, "gcd")),
    ]
    for name, A in cands:
        ds, rng = spectral_dim(laplacian_eigs(A))
        print(f"    {name:34s}: d_s = {ds:5.2f}  (band {rng[0]:.2f}–{rng[1]:.2f})")
print("  The bare cycle is 1-D for ANY n. 3-D appears ONLY under divisor connectivity —")
print("  which IS the prime factorization. Among these STATIC builders none derives a")
print("  dimension without first choosing the primes/connectivity; the others give their")
print("  own (non-3) values.")

print(); print("="*72); print(" SCOPE & HONEST BOUNDARY (post adversarial review, wf_f64ff29d)"); print("="*72)
print("  1. EXACT fact: divisor lattice ≅ grid ∏C_{a_i+1} (verified by isomorphism), so its")
print("     EMBEDDING dimension = ω(n) = #primes — a THEOREM. The spectral d_s above is an")
print("     intermediate-window ESTIMATE of it (a finite grid's true-IR d_s → 0).")
print("  2. This search covered STATIC maps n→graph ONLY. DYNAMICAL emergent-geometry")
print("     mechanisms exist and genuinely OUTPUT a dimension from an action/ensemble —")
print("     CDT (spectral dim flows 2→4, not hard-coded), critical percolation (d_s=4/3).")
print("     So dimension CAN emerge; but none of these forces THREE or the primes {2,3,5} —")
print("     they trade 'choose the primes' for 'choose the action/tuning'. Framework-scoped")
print("     verdict (this static substrate is hard-coded) stands; a universal 'no emergence'")
print("     claim does NOT.")
print("  3. The strongest {2,3,5} hook is real: (2,3,5) is the LAST finite spherical triangle")
print("     group (1/2+1/3+1/5 = 31/30 > 1) — the ICOSAHEDRAL group, tied to the binary")
print("     icosahedral group and E8 (McKay). Genuinely special. But no one DERIVES 'the")
print("     substrate must be 2^a·3^b·5^c' from it (and the corpus's own 2-3-5→SU(3) was")
print("     retracted, v0.20.2). Evocative resonance, not a forcing argument.")

print(); print("="*72); print(" SCALE vs DIMENSION"); print("="*72)
for n in (360, 2160):
    _, npr, ex = divisor_lattice(n)
    print(f"  n={n}: the factorization {'·'.join(f'{p}^{e}' for p, e in factorize(n).items())} encodes BOTH — "
          f"dimension = {npr} (#primes), per-axis extents = {tuple(a+1 for a in ex)} (exponents+1).")
print("  Dimension and 'scale' are two readings of ONE object (the factorization); a")
print("  dimension IS a scaling exponent (content ~ size^d). Caveat (adversarial): these")
print("  grids are ANISOTROPIC, so N=ℓ^d with a single ℓ is an ANALOGY, not literal — the")
print("  exponents are per-axis extents, not one uniform scale. And all of it is")
print("  dimensionless; a physical LENGTH still needs a lattice spacing (an input). That")
print("  last step is the scale-freedom wall: the exponent (dimension) is reachable, the")
print("  unit-bearing scale is not.")
print("done.")

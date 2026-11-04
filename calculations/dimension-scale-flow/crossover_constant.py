"""dimension-scale-flow: closed form of the crossover constant 0.0796 (crew item #9, adversary obj 6).

Run c reports that d_s(σ) on ℤ_N falls through 0.5 at σ ≈ 0.0796·N², and that the
2→1 crossover of ℤ_a × ℤ_b (d_s through 1.5) sits at σ ≈ 0.0796·b². This script
computes that constant from the criterion, not from a graph:

  ring, late time, two-mode limit: P ≈ (1/N)(1 + 2e^{-x}), x = λ₁σ
      d_s = 4x e^{-x} / (1 + 2e^{-x});  d_s(x*) = 1/2  →  σ/N² → x*/(4π²)
  ring, continuum limit, all modes: y = 4π²σ/N²
      d_s(y) = 2y Σ k² e^{-k²y} / Σ e^{-k²y}  (k over ℤ);  d_s(y*) = 1/2  →  σ/N² = y*/(4π²)

Ground truth: the exact discrete-ring crossing (eigenvalues 2 − 2cos(2πk/N)) must
reproduce run c's printed σ(0.5)/N² = 0.0814 (N=12), 0.0797 (N=60), 0.0796 (N=360),
and approach y*/(4π²) as N grows. Then the threshold scan shows the constant is
set by the chosen threshold (a criterion constant), and the gap to 1/(4π) is printed.
A trial run (uncaptured) found y* = π to 10 digits; the duality check d_s(y) + d_s(π²/y) = 1
(Jacobi theta / Poisson summation) was added before this capture to test why.
"""
import sys
import numpy as np
import scipy
from scipy.optimize import brentq

K = np.arange(-60, 61)


def ds_two_mode(x):
    return 4 * x * np.exp(-x) / (1 + 2 * np.exp(-x))


def ds_continuum(y):
    w = np.exp(-K**2 * y)
    return 2 * y * np.sum(K**2 * w) / np.sum(w)


def ds_ring(n, s):
    lam = 2 - 2 * np.cos(2 * np.pi * np.arange(n) / n)
    w = np.exp(-lam * s)
    return 2 * s * np.sum(lam * w) / np.sum(w)


def late_crossing(f, thr, lo, hi):
    """Root of f = thr on the falling (late) side, bracketed in [lo, hi]."""
    return brentq(lambda t: f(t) - thr, lo, hi, xtol=1e-15, rtol=1e-15, maxiter=500)


print("=" * 76)
print(f" python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
print("=" * 76)

# Two-mode and continuum roots at the record's threshold 1/2.
xs = late_crossing(ds_two_mode, 0.5, 1.5, 20.0)
ys = late_crossing(ds_continuum, 0.5, 1.5, 20.0)
print(f" two-mode root   x* = {xs:.10f}   (π = {np.pi:.10f}; x* − π = {xs - np.pi:.3e})")
print(f" two-mode check  d_s(π) = {ds_two_mode(np.pi):.6f}")
print(f" continuum root  y* = {ys:.10f}   (y* − x* = {ys - xs:.3e}; k=±2 modes e^(-4y*) = {np.exp(-4*ys):.2e})")
print(f" x*/(4π²) = {xs/(4*np.pi**2):.8f}")
print(f" y*/(4π²) = {ys/(4*np.pi**2):.8f}")
print(f" 1/(4π)   = {1/(4*np.pi):.8f}   (y*/(4π²) − 1/(4π) = {ys/(4*np.pi**2) - 1/(4*np.pi):.3e})")
print(f" y* − π = {ys - np.pi:.3e}")
print()

# Jacobi theta self-duality (Poisson summation): θ(y) = √(π/y) θ(π²/y), θ(y) = Σ_k e^{-k²y},
# implies d_s(y) + d_s(π²/y) = 1 for all y, so the self-dual point y = π has d_s = 1/2 exactly.
print(" duality check: d_s(y) + d_s(π²/y) − 1 on the continuum ring")
yy = np.geomspace(0.05, 200.0, 41)
dev = np.array([ds_continuum(y) + ds_continuum(np.pi**2 / y) - 1 for y in yy])
print(f"   y in [0.05, 200], 41 points: max|dev| = {np.max(np.abs(dev)):.3e}")
print(f"   d_s(π) − 1/2 = {ds_continuum(np.pi) - 0.5:.3e}")
print()

# Ground truth: exact discrete-ring crossings vs run c.
print(" GATE: exact ring crossing σ(d_s=0.5)/N² vs run-c capture")
runc = {12: 0.0814, 60: 0.0797, 360: 0.0796}
ok = True
for n in [12, 60, 360, 2520, 30030, 200000]:
    s = late_crossing(lambda t: ds_ring(n, t), 0.5, 0.02 * n**2 + 1, 0.5 * n**2)
    r = s / n**2
    tag = ""
    if n in runc:
        good = round(r, 4) == runc[n]
        ok &= good
        tag = f"  run c {runc[n]:.4f} -> {'MATCH' if good else 'MISMATCH'}"
    print(f"   N = {n:>6}: {r:.8f}   (minus y*/(4π²): {r - ys/(4*np.pi**2):+.3e}){tag}")
print(f"   -> {'PASS' if ok else 'FAIL'}")
print()

# The 2→1 crossover of ℤ_a × ℤ_b: d_s = d_a + d_b; on the long axis's plateau d_a ≈ 1,
# so d_s = 1.5 ⇔ d_b ≈ 0.5: the same equation, hence the same constant.
print(" ℤ_20000 × ℤ_b: σ(d_s=1.5)/b² from the exact product (d_a + d_b), vs the 0.5 crossing of ℤ_b alone")
for b in [20, 80, 320]:
    sx = late_crossing(lambda t: ds_ring(20000, t) + ds_ring(b, t), 1.5, 0.02 * b**2 + 1, 0.5 * b**2)
    s0 = late_crossing(lambda t: ds_ring(b, t), 0.5, 0.02 * b**2 + 1, 0.5 * b**2)
    print(f"   b = {b:>4}: product {sx/b**2:.6f}   ring-b alone {s0/b**2:.6f}")
print()

# Threshold scan: the constant is whatever the threshold makes it.
print(" threshold scan (continuum ring): σ(d_s = θ)/N² on the late side")
for thr in [0.1, 0.25, 0.5, 0.75, 0.9]:
    y = late_crossing(ds_continuum, thr, 1.0, 40.0)
    print(f"   θ = {thr:.2f}: y = {y:.6f}   σ/N² = {y/(4*np.pi**2):.6f}")

#!/usr/bin/env python3
"""
multiplicity-amplitude: does 'amplitude = multiplicity of the allowed harmonic'
supply the missing engine?

The amplitude problem: the selection rule gives a SPACE (which harmonics divide
the cycle) but no amplitudes on it. One framework-native candidate for the
amplitude: the MULTIPLICITY of each allowed harmonic. In the cyclic group Z_N,
the number of modes of period exactly d (d | N) is Euler's totient phi(d), and
sum_{d|N} phi(d) = N. So each allowed harmonic d carries a natural weight phi(d).

Hypothesis H1: amplitude(d) proportional to phi(d) (or another simple per-mode
weight). Test it against the one thing amplitudes must reproduce -- the observed
fermion spectrum -- with ZERO tuned parameters, and null-test the fishing.

Pure python + numpy. Deterministic. No network.
"""
import sys
import numpy as np
from math import gcd


def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0)


def euler_phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def span_decades(vals):
    v = np.array([x for x in vals if x > 0], float)
    return float(np.log10(v.max() / v.min()))


print("=" * 74)
print("env:", sys.version.split()[0], "| numpy", np.__version__)
print("=" * 74)

# ---- the divisor lattice of the founding cycle N = 360 --------------------
N = 360
divs = divisors(N)
phi = {d: euler_phi(d) for d in divs}
assert sum(phi.values()) == N, "sum phi(d) over d|N must equal N"
print(f"N = {N}: {len(divs)} allowed harmonics (divisors)")
print(f"  divisors : {divs}")
print(f"  phi(d)   : {[phi[d] for d in divs]}   (sum = {sum(phi.values())} = N ok)")

# ---- ground truth: the fermion mass hierarchy (dimensionless span) --------
# charged fermion masses in MeV (PDG, order-of-magnitude; ratios are what matter)
masses = {'e': 0.511, 'mu': 105.66, 'tau': 1776.9,
          'u': 2.2, 'd': 4.7, 's': 95.0, 'c': 1275.0, 'b': 4180.0, 't': 172760.0}
mass_span = span_decades(list(masses.values()))
lepton_span = span_decades([masses['e'], masses['mu'], masses['tau']])
print(f"\nGROUND TRUTH span (dimensionless):")
print(f"  all 9 charged fermions : {mass_span:.2f} decades")
print(f"  charged leptons e,mu,tau: {lepton_span:.2f} decades")

# ---- pre-registered per-mode weight laws (the honest short list) ----------
laws = {
    'phi(d)  [multiplicity, H1]': [phi[d] for d in divs],
    'd       [harmonic number]': [d for d in divs],
    '1/d     [wavelength]': [1.0 / d for d in divs],
    'phi(d)/d[primitive density]': [phi[d] / d for d in divs],
    'd/phi(d)': [d / phi[d] for d in divs],
    'sigma(d)[sum of divisors]': [sum(divisors(d)) for d in divs],
    'tau(d)  [num divisors]': [len(divisors(d)) for d in divs],
}
print(f"\nPRE-REGISTERED per-mode weight laws -- span each can produce:")
best = 0.0
for name, vals in laws.items():
    s = span_decades(vals)
    best = max(best, s)
    flag = "reaches hierarchy" if s >= mass_span else "TOO COMPRESSED"
    print(f"  {name:30s} span = {s:4.2f} decades   [{flag}]")

# ---- the structural argument: why no per-mode weight on divisors of N can do it
print(f"\nSTRUCTURAL BOUND:")
print(f"  Any weight that is a function of d (or phi(d)) is bounded by d <= N = {N}.")
print(f"  So the max achievable span is log10(N) = {np.log10(N):.2f} decades")
print(f"  (divisors run 1..{N}). The fermion hierarchy needs {mass_span:.2f} decades.")
need_N = 10 ** mass_span
print(f"  To reach it with a per-mode weight you'd need N >= 10^{mass_span:.2f} ~= {need_N:.0e},")
print(f"  which destroys the '24 divisors = structure' picture. Multiplicity gives")
print(f"  NO exponentiation; the hierarchy is exponential. Door does not open here.")

# ---- null / look-elsewhere on the compressed observable (mixing angles) ---
# mixing angles are O(1) (span < 1 decade), so ratios of small weights hit them
# by chance. Quantify: fraction of random weight-pairs whose ratio lands near a
# measured angle ratio, vs the phi-based ratios.
print(f"\nLOOK-ELSEWHERE (the only regime multiplicity could plausibly touch --")
print(f"  O(1) mixing angles, span < 1 decade -- where near-hits are cheap):")
angles = {'th12': 33.4, 'th23': 49.0, 'th13': 8.6}  # degrees, ~NuFIT
target = angles['th12'] / angles['th23']            # ~0.68, an O(1) ratio
phi_vals = np.array([phi[d] for d in divs], float)
ratios = []
for i in range(len(phi_vals)):
    for j in range(len(phi_vals)):
        if i != j and phi_vals[j] > 0:
            ratios.append(phi_vals[i] / phi_vals[j])
ratios = np.array(ratios)
within5 = np.mean(np.abs(ratios / target - 1) < 0.05)
print(f"  target th12/th23 = {target:.3f}; {100*within5:.1f}% of phi(d)/phi(d') ratios")
print(f"  land within 5% of it -- i.e. a 'match' is expected by chance. Not evidence.")

print("\n" + "=" * 74)
print("VERDICT: multiplicity(phi(d)) is a SYMMETRIC, compressed weight. It cannot")
print("produce the exponential fermion hierarchy (structural bound), and any O(1)")
print("angle 'match' is look-elsewhere. The amplitude is NOT the multiplicity.")
print("The compression is the tell: a symmetric selection-weight gives a symmetric")
print("(flat) spectrum. The real amplitudes are ASYMMETRIC -> the mirror side.")
print("=" * 74)

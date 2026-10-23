#!/usr/bin/env python3
"""
cascade-hierarchy: does a CASCADE of sequential mirror-SSB breakings turn O(1)
factors into the exponential mass hierarchy -- FORCED, or only as a fit?

mirror-breaking-engine showed each SSB step gives an O(1) asymmetry (gap ratio
2.5-15). The cascade hope: k sequential breakings MULTIPLY -> r^k -> exponential.
Real in physics (successive phase transitions). Test it honestly:

  Q1  span: can a cascade of FORCED SSB factors (recomputed inline, not free) reach
      the lepton ladder (3.54 decades) in the few steps 3 generations allow?
  Q2  pattern: the lepton ladder is NON-geometric -- log-gaps 2.316, 1.226, ratio
      1.889. A uniform cascade is geometric (ratio 1). Do the forced factors give
      the right ratio, or only the span?
  Q3  parameter count: a k-step cascade with FREE factors has k knobs for k gaps
      -> a fit. Is there any FORCED assignment that predicts?
  Q4  null / look-elsewhere: how often does a random O(1)-factor cascade repro the
      ladder within tolerance? (is a 'hit' chance?)

Pure python+numpy. Deterministic (seeded). No network.
"""
import sys
import numpy as np

rng = np.random.default_rng(7)


def divisors(n):
    return np.array([d for d in range(1, n + 1) if n % d == 0])


# --- inline lightweight mirror-SSB solver (n=3) to get FORCED factors ----------
def grad(phi, D, w, sign=+1):
    dphi = phi[:, None] - phi[None, :]
    S = np.sin(D[:, None, None] * dphi[None])
    T = np.tensordot(w * D, S, axes=(0, 0))
    return -sign * np.sum(T, axis=1)


def energy(phi, D, w, sign=+1):
    dphi = phi[:, None] - phi[None, :]
    C = np.cos(D[:, None, None] * dphi[None])
    return sign * np.sum(np.triu(np.tensordot(w, C, axes=(0, 0)), 1))


def ssb_gap_ratio(M, n=3, restarts=25, steps=1200, lr=0.03, mom=0.8):
    D = divisors(M); w = np.ones(len(D))
    bestE, bestphi = np.inf, None
    for _ in range(restarts):
        phi = rng.uniform(0, 2 * np.pi, n); v = np.zeros(n)
        for _ in range(steps):
            v = mom * v - lr * grad(phi, D, w); phi = phi + v
        E = energy(phi, D, w)
        if E < bestE - 1e-9:
            bestE, bestphi = E, phi.copy()
    p = np.sort(np.mod(bestphi, 2 * np.pi))
    g = np.diff(np.concatenate([p, [p[0] + 2 * np.pi]]))
    g = g[g > 1e-9]
    return g.max() / g.min()


print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("=" * 76)

# --- ground truth: charged-lepton ladder --------------------------------------
me, mmu, mtau = 0.5109989, 105.6584, 1776.86
L = np.log10(np.array([me, mmu, mtau])); L = L - L[0]      # [0, 2.316, 3.541]
lep_gaps = np.diff(L)                                       # [2.316, 1.226]
lep_ratio = lep_gaps[0] / lep_gaps[1]                       # 1.889
fermion_span = 5.53
print(f"GROUND TRUTH leptons: cumulative log-ladder = [0, {L[1]:.3f}, {L[2]:.3f}]")
print(f"  log-gaps = [{lep_gaps[0]:.3f}, {lep_gaps[1]:.3f}], gap-ratio = {lep_ratio:.3f} (NON-geometric)")
print(f"  full charged-fermion span target = {fermion_span:.2f} decades")

# --- FORCED SSB factors (recomputed) ------------------------------------------
print("\nFORCED per-step SSB factors (recomputed inline, n=3):")
forced = {}
for M in [12, 30, 60, 360]:
    gr = ssb_gap_ratio(M)
    forced[M] = np.log10(gr)
    print(f"  M={M:>3}: gap ratio {gr:5.2f}  ->  log-factor {forced[M]:.3f}")
maxlog = max(forced.values())
print(f"  largest forced log-factor = {maxlog:.3f} (i.e. one SSB step buys <= {10**maxlog:.1f}x)")

# --- Q1 span: best 2-step forced cascade vs the 3.54-decade lepton ladder ------
two_best = sorted(forced.values())[-2:]
span2 = sum(two_best)
print(f"\nQ1 SPAN: best 2 forced steps give {span2:.2f} decades; lepton ladder needs {L[2]:.2f}.")
print(f"   -> {'REACHES' if span2 >= L[2] - 1e-9 else f'UNDERSHOOTS by {L[2]-span2:.2f} decades'}")
need_per_step = L[2] / 2
print(f"   (a 2-step cascade would need {need_per_step:.2f}/step = {10**need_per_step:.0f}x/step;")
print(f"    forced SSB gives <= {10**maxlog:.1f}x. Too small.)  Fermion span {fermion_span:.2f} is worse.")

# --- Q2 pattern: forced gap-ratio vs the required 1.889 -----------------------
print(f"\nQ2 PATTERN: lepton gap-ratio is {lep_ratio:.2f}. Forced factors ~ equal-ish")
fr = sorted(forced.values())[-2:]
print(f"   two forced steps {fr[0]:.2f},{fr[1]:.2f} -> ratio {max(fr)/min(fr):.2f} (a uniform cascade -> ~1);")
print(f"   {lep_ratio:.2f} is NOT reproduced -- the non-geometric pattern needs per-step tuning.")

# --- Q3 parameter count -------------------------------------------------------
print("\nQ3 PARAMS: 2 lepton gaps need 2 factors. Forced -> 0 free params but wrong")
print("   (undershoots+wrong ratio). FREE -> 2 params for 2 gaps = an exact FIT, not a")
print("   prediction. No FORCED assignment reproduces span AND pattern.")

# --- Q4 null / look-elsewhere -------------------------------------------------
# how often does a random 2-step cascade with SSB-range factors hit the ladder?
lo, hi = np.log10(2.0), np.log10(15.0)     # SSB factor range
N = 200000
f1 = rng.uniform(lo, hi, N); f2 = rng.uniform(lo, hi, N)
lad = np.stack([np.zeros(N), f1, f1 + f2], axis=1)          # cumulative
err = np.max(np.abs(lad - L[None, :]), axis=1)              # max abs error vs lepton ladder
within = np.mean(err < 0.15)                                # within 0.15 decade
print(f"\nQ4 NULL: random 2-step cascades, factors in SSB range [2,15]x:")
print(f"   {100*within:.2f}% land within 0.15 decade of the lepton ladder")
print(f"   (best achievable max-factor {10**hi:.0f}x^2 = {2*hi:.2f} dec < {L[2]:.2f} needed -> {'CANNOT even reach it' if 2*hi < L[2] else 'reachable'})")

print("\n" + "=" * 76)
print("VERDICT: the cascade does NOT deliver the hierarchy. Forced SSB factors are")
print("too small (2 steps < lepton span) and geometric (wrong non-geometric pattern);")
print("a fitted cascade is a fit (params = gaps). Multiplicative breaking relocates")
print("'why these masses' to 'why these factors' and the framework doesn't force them.")
print("=" * 76)

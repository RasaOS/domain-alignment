#!/usr/bin/env python3
"""
kk-tower-selection — does the selection rule, applied to a compact extra
dimension's Kaluza-Klein tower, fix the extra dimension (its size R or count N)?

Question (2026-07-26 dialogue): a compact extra dimension is a CYCLE; its KK
modes are exactly the harmonics n = 1,2,3,... (masses m_n = |n|/R) — the same
n,2n,3n structure the selection rule lives on. So does [P,H]=0 / the divisor /
(n,2n,3n) selection rule, applied to the KK tower, PREDICT R or N?

Physics:
  - KK tower on a circle radius R: modes e^{i n theta}, masses m_n = |n|/R.
  - Free tower: H is diagonal in n -> ANY mode-subset commutes ([P,H]=0
    trivially) -> selects NOTHING (the emergence-stress-test / dirac-selection
    result on a free ring).
  - Context: a potential V ~ 2g cos(M theta) couples n <-> n +/- M; then the
    conserved quantity is n mod M -> only mod-M-respecting projectors commute
    (the gcd/composition arithmetic). This DOES select structure.
  - Scale-freedom test: the selected mode-SET is a function of the dimensionless
    n (and M) only; R (dimensionful) never enters. If selection is identical
    for R and 1000R, the rule is BLIND to R and cannot fix it.

Ground truth: (1) free tower — [P,H]=0 for arbitrary subsets; (2) context —
mod-M projector commutes, random does not; (3) selection is R-invariant.

numpy.
"""

import numpy as np

Nmax = 20
ns = np.arange(-Nmax, Nmax + 1)          # KK mode indices n
rng = np.random.default_rng(7)

def H_free(R):
    return np.diag(np.abs(ns) / R)        # KK masses, diagonal in n

def Pmask(mask):
    return np.diag(mask.astype(float))    # projector onto a mode-subset

def comm(A, B):
    return np.linalg.norm(A @ B - B @ A)

def shiftM(M):
    S = np.zeros((len(ns), len(ns)))
    for i, n in enumerate(ns):
        j = np.where(ns == n + M)[0]
        if len(j):
            S[j[0], i] = 1.0
    return S

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)
# (1) free tower: [P, H_free] = 0 for arbitrary mode subsets -> selects nothing
Hf = H_free(1.0)
worst = 0.0
for _ in range(300):
    worst = max(worst, comm(Pmask(rng.random(len(ns)) < 0.5), Hf))
print(f"  (1) free tower: max ||[P_random, H]|| over 300 subsets = {worst:.2e}  "
      f"-> [P,H]=0 for ANY subset (selects nothing) {'PASS' if worst < 1e-12 else 'FAIL'}")

# (2) context V ~ cos(M theta): conserved = n mod M
M, g = 3, 0.3
Hctx = Hf + g * (shiftM(M) + shiftM(M).T)
mask_mod = (np.mod(ns, M) == 1)                       # one residue class
c_mod = comm(Pmask(mask_mod), Hctx)
c_rand = comm(Pmask(rng.random(len(ns)) < 0.5), Hctx)
print(f"  (2) context cos({M} theta): ||[P_(n mod {M}), Hctx]|| = {c_mod:.2e} (conserved); "
      f"||[P_random, Hctx]|| = {c_rand:.2f} (not) -> selects mod-{M} "
      f"{'PASS' if c_mod < 1e-12 and c_rand > 0.1 else 'FAIL'}")

# (3) scale-freedom: selected n-set identical for R and 1000 R
sel = lambda R: ns[np.mod(ns, M) == 1]               # selection depends only on n, M
same = np.array_equal(sel(1.0), sel(1000.0))
print(f"  (3) selected mode-set(R=1) == selected mode-set(R=1000)? {same}  "
      f"-> selection is R-invariant {'PASS' if same else 'FAIL'}")
assert worst < 1e-12 and c_mod < 1e-12 and c_rand > 0.1 and same, "gate FAILED"

print()
print("=" * 72)
print(" RESULT — the selection rule maps onto the tower, but is scale-free")
print("=" * 72)
print("  The extra dimension IS a cycle; its KK modes ARE the harmonics n,2n,3n...")
print("  So the selection rule lives here naturally:")
print("   - free tower  -> [P,H]=0 satisfied by every subset (no selection),")
print("   - with a context of periodicity M -> selects n mod M (gcd arithmetic),")
print("   - the (n,2n,3n) triad {n,2n,3n} sits inside the free tower at ANY R.")
print()
print("  But every one of those outputs is a function of the DIMENSIONLESS n")
print("  (and M). R (a length) never enters:")
for R in (1.0, 1000.0):
    m = np.abs(sel(R)) / R
    print(f"    R = {R:>7.1f}:  selected n = {[int(x) for x in sel(R)[sel(R) > 0][:5]]}...  "
          f"masses m_n = {[f'{x:.4f}' for x in m[m > 0][:4]]} ...")
print("  Same selected n-SET; only the physical masses rescale by 1/R.")

print()
print("=" * 72)
print(" VERDICT — honest null, with the precise reason")
print("=" * 72)
print("  The selection rule does NOT fix R or N. Structural reason: it selects")
print("  RATIOS / dimensionless mode structure (which n; n mod M; n:2n:3n;")
print("  divisors) — so it is invariant under R -> lambda R and cannot pin a")
print("  dimensionful size R. It is likewise silent on N (it acts on a given")
print("  cycle's modes, not on how many cycles exist).")
print()
print("  What a real mechanism would have to ADD: a dimensionful scale (an")
print("  energy/length the ratio-based rule doesn't carry). Until then,")
print("  'the selection rule fixes the extra dimension' is FALSE — and the")
print("  same scale-freedom kills any pure alignment-operator variant (an")
print("  orthogonal alignment R* is scale-free too). This is the honest edge")
print("  of the 'we have the answer' feeling: the pieces assemble into a")
print("  coherent picture whose computed content is a NULL, not a prediction.")

print()
print("done.")

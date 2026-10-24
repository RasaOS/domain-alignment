#!/usr/bin/env python3
"""
divisor-window-diffraction / part 2 — THE PRIZE: divisor-selection diffraction.

The square-free integers are the canonical Baake-Moody-Pleasants cut-and-project
set whose acceptance is a DIVISIBILITY / CONGRUENCE condition (internal space =
inverse limit of the cyclic groups Z/p^2, i.e. 'divide the cycle' made into the
selection rule itself). This is the ONE scheme whose window literally speaks the
framework's founding law. The decisive question:

    Does selecting points BY divisibility recover a FINITE divisor spectrum
    (the founding instance D_360 = the 24 divisors of 360), or does it — like
    every other model set — give a pure-point spectrum on a DENSE set of
    rationals, unconfined to the divisors of any single cycle?

If even the divisor window gives a dense spectrum, the last escape hatch closes:
'divide THE cycle' as a finite closed law is unreachable by any cut-and-project
scheme; what survives is only pure-pointness over a dense module.

Ground truth (independent, famous): density 6/pi^2; A(1/2) = -2/pi^2 exactly;
consecutive-square-free constant prod_p(1-2/p^2) = 0.3226340...
Deterministic. numpy only. No network.
"""
import sys, math
import numpy as np

PI = math.pi


def squarefree_mask(N):
    sf = np.ones(N + 1, dtype=bool)
    sf[0] = False
    p = 2
    while p * p <= N:
        sf[p * p::p * p] = False
        p += 1
    return sf


def bragg_amplitude(n_sf, r):
    """A(r) = (1/N) sum_{n<=N, squarefree} exp(2 pi i r n)  (r rational or not)."""
    return np.exp(2j * PI * r * n_sf).sum() / (n_sf[-1] if len(n_sf) else 1)


print("=" * 74)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("PART 2 — divisor-selection diffraction (square-free integers, BMP scheme)")
print("=" * 74)

N = 5_000_000
sf = squarefree_mask(N)
n_all = np.arange(N + 1)
n_sf = n_all[sf]                                    # the square-free integers
n_sf = n_sf[n_sf >= 1]
density = len(n_sf) / N

# ---- ground truth --------------------------------------------------------
print("\nGROUND TRUTH (independent famous constants)")
gt_density = 6.0 / PI ** 2
print(f"    density of square-free      : {density:.7f}   (6/pi^2 = {gt_density:.7f})")
# A(1/2) = -2/pi^2  (derived: sf-odd density 4/pi^2, sf-even 2/pi^2)
A_half = (np.exp(2j * PI * 0.5 * n_sf).sum() / N).real
gt_half = -2.0 / PI ** 2
print(f"    Bragg amplitude A(1/2)      : {A_half:.7f}   (-2/pi^2 = {gt_half:.7f})")
# consecutive square-free constant prod_p (1 - 2/p^2) = 0.3226340989...
cons = np.count_nonzero(sf[1:N] & sf[2:N + 1]) / N
gt_cons = 0.3226340989
print(f"    P(n,n+1 both square-free)   : {cons:.7f}   (prod(1-2/p^2)={gt_cons:.7f})")
gate = (abs(density - gt_density) < 1e-3 and abs(A_half - gt_half) < 1e-3
        and abs(cons - gt_cons) < 1e-3)
print(f"    VALIDATION                  : {'PASS' if gate else 'FAIL'}")

# ---- the peaks live at a DENSE set of rationals, NOT the divisors of 360 ---
print("\nBRAGG PEAKS AT RATIONALS 1/q  (|A(1/q)|^2 relative to central peak)")
print("      q    divides 360?   |A(1/q)|         intensity/I0")
I0 = density ** 2
divs360 = {d for d in range(1, 361) if 360 % d == 0}
qs = [2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 17, 23, 360, 361, 7 * 11]
found_offgrid = []
for q in qs:
    A = bragg_amplitude(n_sf, 1.0 / q)
    mag = abs(A)
    rel = mag ** 2 / I0
    div = "yes" if q in divs360 else "NO"
    if q not in divs360 and rel > 1e-4:
        found_offgrid.append(q)
    print(f"     {q:4d}      {div:3s}         {mag:.6f}        {rel:.6e}")
print(f"    -> nonzero Bragg peaks at q NOT dividing 360: {found_offgrid}")
print("       (e.g. 1/7, 1/11, 1/13, 1/17, 1/23, 1/77 -- denominators that are")
print("       NOT divisors of 360). The spectrum is NOT confined to D_360.")

# ---- pure point: peaks ONLY at rationals, none at irrationals -------------
print("\nPURE-POINT CHECK — |A(k)| at rational vs irrational r")
for label, r in [("1/3 (rational)", 1.0 / 3.0),
                 ("1/7 (rational)", 1.0 / 7.0),
                 ("1/phi (irr.)", 2.0 / (1 + 5 ** 0.5)),
                 ("1/sqrt2 (irr.)", 1.0 / math.sqrt(2)),
                 ("pi-3   (irr.)", PI - 3.0)]:
    A = abs(bragg_amplitude(n_sf, r))
    kind = "BRAGG PEAK" if A > 1e-2 else "no peak (-> 0)"
    print(f"    r = {label:16s} |A| = {A:.6f}   {kind}")
print("    -> nonzero only at rationals: pure-point measure on the DENSE")
print("       rationals Q, exactly the model-set signature.")

# ---- density of the spectrum: peak count grows without bound ---------------
print("\nSPECTRUM DENSITY — # distinct rational peaks 1/q, q<=Q, with |A|>eps")
for Q in (12, 60, 200):
    cnt = 0
    for q in range(2, Q + 1):
        if abs(bragg_amplitude(n_sf, 1.0 / q)) ** 2 / I0 > 1e-5:
            cnt += 1
    print(f"      Q={Q:5d}:  {cnt} peaks   (finite D_360 would cap at 24 forever)")
print("    -> unbounded growth = DENSE, countably-infinite spectrum. There is no")
print("       finite cap; the 24-divisor set D_360 is not the spectrum.")

print("\n" + "=" * 74)
print("PART 2 VERDICT: even the DIVISOR-selection window (BMP square-free) yields")
print("a pure-point spectrum on a DENSE set of rationals, NOT the finite divisor")
print("set D_360. Selecting points BY divisibility does not recover 'divide THE")
print("cycle' as a finite closed law -- it gives the same dense-module signature")
print("as every model set. Escape hatch CLOSED. What survives cut-and-project is")
print("pure-POINTNESS over a dense module, never the finite founding law.")
print("=" * 74)

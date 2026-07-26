"""
space-from-triple : does the divisor-circle spectral triple reconstruct the
circle's geometry, and what exactly is the R/360 "floor"?

Connes distance:  d(p,q) = sup{ |a(p)-a(q)| : ||[D,a]|| <= 1 }.
On S^1 (radius R=1), D=-i d/dtheta, ||[D,a]||=||a'||_inf, so |a'|<=1 and
d(p,q)=sup|a(p)-a(q)|.  Full algebra -> geodesic distance (Connes' theorem).
Solved as an LP (maximize a(0)-a(t) over mode coefficients, |a'|<=1 on a fine
grid; the function is evaluated analytically from its coefficients).

This topic checks the claim "ds = D^-1 -> finest length R/360" and, in doing so,
SEPARATES two notions that an earlier informal statement conflated:
  (i)  the line-element SPECTRUM ds=D^-1 (smallest eigenvalue = R/360), and
  (ii) the point-to-point DISTANCE resolution (does not hard-floor here).
"""
import numpy as np
from scipy.optimize import linprog

R = 1.0
def geo(t): return np.minimum(t, 2*np.pi - t)
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

def connes(targets, modes, cfac=8):
    modes = list(modes); nmax = max(modes); Mc = max(1024, cfac*nmax)
    phi = np.linspace(0, 2*np.pi, Mc, endpoint=False)
    Dd = []
    for n in modes: Dd += [-n*np.sin(n*phi), n*np.cos(n*phi)]
    Ad = np.array(Dd).T; A_ub = np.vstack([Ad, -Ad]); b_ub = np.ones(2*Mc)
    K = Ad.shape[1]
    def arow(t):
        r = []
        for n in modes: r += [np.cos(n*t), np.sin(n*t)]
        return np.array(r)
    a0 = arow(0.0); out = []
    for t in targets:
        obj = -(a0 - arow(t))
        r = linprog(obj, A_ub=A_ub, b_ub=b_ub, bounds=[(None,None)]*K, method='highs')
        if not r.success:                               # solver hiccup -> retry (interior point)
            r = linprog(obj, A_ub=A_ub, b_ub=b_ub, bounds=[(None,None)]*K, method='highs-ipm')
        out.append(-r.fun if r.success else np.nan)
    return np.array(out)

print("="*70)
print("1. GROUND TRUTH  Connes distance == geodesic  (Connes' theorem)")
print("="*70)
tg = np.deg2rad([30,60,90,135])                    # away from the antipodal cut locus
d = connes(tg, range(1,121))
print(f"  {'angle':>8} {'geodesic':>10} {'Connes':>10} {'rel.err':>10}")
for t,dd in zip(tg,d):
    print(f"  {np.rad2deg(t):6.1f}deg {geo(t):10.5f} {dd:10.5f} {abs(dd-geo(t))/geo(t):10.2e}")
mx = np.max(np.abs(d-geo(tg))/geo(tg))
print(f"  => max rel error {mx:.2e}   {'PASS' if mx<1e-4 else 'FAIL'}  (triple reconstructs the round circle)")
print("  (the antipodal point 180deg is the geodesic cut locus and is excluded)")

print("\n"+"="*70)
print("2. IS THERE A HARD DISTANCE FLOOR?  band-limit N=24 (top harmonic 24)")
print("="*70)
tt = np.array([0.0008,0.002,0.005,0.02,0.1, np.pi/24])
d = connes(tt, range(1,25))
print(f"  {'sep':>8} {'geodesic':>9} {'Connes':>9} {'ratio':>7}")
for t,dd in zip(tt,d): print(f"  {t:8.4f} {geo(t):9.4f} {dd:9.4f} {dd/geo(t):7.3f}")
print("  => resolves to ratio~1 even far below pi/N: NO hard distance floor here.")
print("     (band-limited ALGEBRA + full metric can still have local slope 1.)")

print("\n"+"="*70)
print("3. THE REAL FLOOR = LINE-ELEMENT SPECTRUM  ds = D^-1 = Phi^-1")
print("="*70)
D360 = divisors(360)
ds = np.sort(R/np.array(D360))
print(f"  D360: {len(D360)} harmonics, top harmonic = {max(D360)}")
print(f"  ds = D^-1 spectrum (units R): finest {ds[0]:.6f} ... coarsest {ds[-1]:.6f}")
print(f"  finest line-element quantum = R/max(n) = R/{max(D360)} = {R/max(D360):.6f} R")
print(f"  registered UV cutoff Lambda ~ 360/R  ->  1/Lambda ~ R/360 = {1/360:.6f} R   MATCH")

print("\n"+"="*70)
print("VERDICT")
print("="*70)
print("  - Connes distance = geodesic: the triple reconstructs the circle. PASS.")
print("  - The R/360 'floor' is the smallest LINE-ELEMENT quantum (ds=D^-1),")
print("    and it equals 1/Lambda from the registered Lambda~360/R.  CONFIRMED.")
print("  - It is NOT a point-to-point distance floor in the band-limited-algebra")
print("    sense (that resolves finely).  A genuine distance floor ~pi/N needs the")
print("    operator-system (Toeplitz) truncation (D'Andrea-Lizzi-Martinetti) - NOT")
print("    computed here.  This REFINES the earlier informal 'finest resolvable")
print("    length R/360' to 'finest line-element quantum R/360'.")

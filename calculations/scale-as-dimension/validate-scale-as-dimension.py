"""Validator's independent reproduction of DM-12 (scale-as-dimension) by closed forms, not by the calculator's numerics.
(i) AdS footprint: FWHM = 2 z0 sqrt(2^(1/d) - 1) and integral pi^(d/2) Gamma(d/2)/Gamma(d) (analytic), compared to the
record's table values. (ii-a) ADD N=1: D_eff = 2 + 2 u / sinh(2u) with u = pi r/L from V = coth(u). (ii-b) ADD radius
with hbar c = 1.973269804e-16 GeV m (not the record's constants). (ii-c) RS2: the continuum density has the closed form
rho(m) = 2/(pi^2 m l (J1(ml)^2 + Y1(ml)^2)) (from the Bessel solution with brane BC and unit-amplitude continuum
normalisation, using J2 Y1 - J1 Y2 = 2/(pi x)); V/V_N = 1 + (4/3) int rho e^{-m r} dm integrated by scipy.quad, compared
with the record's mode-computed values; l_max from brentq on the scaling variable r/l. (ii-d) RS1: J1 zeros from
scipy.special.jn_zeros, range = hbar c / m_n.
Run: python3 calculations/scale-as-dimension/validate-scale-as-dimension.py"""
import platform
import numpy as np, scipy
from scipy.special import gamma, jv, yv, jn_zeros
from scipy.integrate import quad
from scipy.optimize import brentq
print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
print("## (i) AdS footprint, closed form  (record: FWHM/z0 2.000000 / 1.287189 / 1.019649; integral 3.14159265 / 3.14159265 / 2.46740110)")
for d in (1, 2, 3):
    print(f"  d={d}: FWHM/z0 = {2*np.sqrt(2**(1/d)-1):.6f}; integral = {np.pi**(d/2)*gamma(d/2)/gamma(d):.8f}; width exponent in z0 = 1 exactly (FWHM is z0 times a d-only constant)")
print("\n## (ii-a) ADD N=1, V/V_N = coth(u), u = pi r/L; D_eff = 3 + 2u/sinh(2u)   (record: V 3.28714, 1.00374; D_eff 3.937112, 3.023467, 3.585915, 3.999342)")
for x in (0.01, 0.03, 0.1, 0.3, 1, 3):
    u = np.pi*x; print(f"  r/L={x:>5}: V/V_N = {1/np.tanh(u):.5f}  D_eff = {3+2*u/np.sinh(2*u):.6f}")
print("\n## (ii-b) ADD sizes R = (1/M*)(M_Pl/M*)^(2/N), M_Pl = 1.2209e19 GeV, hbar c = 1.973269804e-16 GeV m   (record: N=1 2.9413e13 m, N=2 2.4092e-3 m, N=3 1.0463e-8 m; N=2 M* = 6.807 TeV for 52 um)")
hc = 1.973269804e-16; MPl = 1.2209e19; AU = 1.495978707e11
R = lambda Ms, N: hc/Ms*(MPl/Ms)**(2/N)
for N in (1, 2, 3):
    print(f"  N={N}: R = {R(1000, N):.4e} m ({R(1000,N)/52e-6:.3e} x 52 um){'  = %.1f AU' % (R(1000,N)/AU) if N == 1 else ''}")
Ms2 = brentq(lambda m: np.log(R(m, 2)/52e-6), 1e2, 1e6)
print(f"  N=2: M* for R = 52 um: {Ms2/1e3:.4f} TeV")
print("\n## (ii-c) RS2 via closed-form rho(m) = 2/(pi^2 m l (J1^2+Y1^2)), l = 1; V/V_N = 1 + (4/3) int rho e^{-m r} dm")
rho = lambda m: 2/(np.pi**2*m*(jv(1, m)**2+yv(1, m)**2))
print(f"  small m: rho/(m/2) at m=1e-3: {rho(1e-3)/(5e-4):.6f}; 1e-2: {rho(1e-2)/5e-3:.6f}; 0.1: {rho(0.1)/0.05:.6f}; 1: {rho(1.0)/0.5:.6f}   (record 0.999992, 0.999478, 0.971427, 0.504124)")
def V(r):
    f = lambda m: rho(m)*np.exp(-m*r)
    return 1+4/3*(quad(f, 0, 1, limit=400, epsabs=0, epsrel=1e-12)[0]+quad(f, 1, np.inf, limit=800, epsabs=0, epsrel=1e-10)[0])
print("  r/l     V/V_N        D_eff       (V-1)/(2/(3 r^2))     record V/V_N")
rec = {0.05: 9.1835271, 0.2: 2.8620932, 1: 1.2605803, 3: 1.050608, 10: 1.0060744, 30: 1.0007275, 100: 1.0000665}
for r in rec:
    h = 1e-4*r; Dv = 3-(np.log(V(r*(1+1e-4)))-np.log(V(r*(1-1e-4))))/(np.log(1+1e-4)-np.log(1-1e-4))
    print(f"  {r:>5}  {V(r):.7f}  {Dv:.4f}   {(V(r)-1)/(2/(3*r*r)):.5f}   {rec[r]}")
print("  RS2 l_max at 52 um for delta = V/V_N - 1 = thr (record: 150.988, 26.725, 6.805 um):")
for thr in (1, 0.1, 0.01):
    x = brentq(lambda lr: V(1/lr)-1-thr, 1e-4*0+1e-3, 1e2) if False else None
    rl = brentq(lambda rr: V(rr)-1-thr, 0.05, 50)      # r/l at which delta = thr
    print(f"   thr {thr}: r/l = {rl:.5f} -> l = {52/rl:.3f} um")
print("\n## (ii-d) RS1 KK tower, x_n = zeros of J1 (record: 3.8317, 7.0156; range 7.418e-20 m, 4.052e-20, 2.794e-20 for m_1 = 2660 GeV; 1.973e-19 for 1000 GeV)")
xz = jn_zeros(1, 3); print("  J1 zeros:", np.round(xz, 4))
for m1 in (2660, 1000):
    for n in range(3):
        mn = xz[n]/xz[0]*m1
        print(f"  m_1 = {m1}: n={n+1}: m_n = {mn:.1f} GeV, range = {hc/mn:.3e} m, log10 exp(-m_n 52um) = {-mn*52e-6/hc/np.log(10):.4e}")

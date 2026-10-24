#!/usr/bin/env python3
"""
Re-derive Wheeler's precession relation (ledger D2): ω = γeH  ->  ω = γB.

Wheeler writes the Larmor relation as ω = γeH (an extra charge e, and the
H-field). The correct law, derived from the torque on a magnetic moment,
is ω = γB, where the gyromagnetic ratio γ = g·(q/2m) ALREADY contains the
charge, and the driving field is B (Tesla), not H (A/m).

Tests:
  1. Derive ω = γB by integrating dL/dt = μ×B = γ L×B and measuring the
     precession rate (should equal γ|B|).
  2. Compute γ_p/2π = g_p·e/(4π m_p) and check it reproduces the measured
     42.5775 MHz/T.
  3. Wheeler's ω = γeH: (a) γ already contains e, so ×e double-counts charge
     (dimensionally wrong); (b) H (A/m) is not B (T) — off by μ0 in vacuum.
"""
import math
CODATA_gamma = 42.577478518e6      # Hz/T (proton γ/2π)
g_p = 5.5856946893; e = 1.602176634e-19; m_p = 1.67262192369e-27
mu0 = 1.25663706212e-6
def approx(a,b,tol=1e-3): return abs(a-b)<=tol*max(1.0,abs(b))

# ---- gyromagnetic ratio (angular), from constants; γ already has charge ----
gamma = g_p*e/(2*m_p)              # rad·s^-1·T^-1  (= g_p·(e/2m_p))
gamma_2pi = gamma/(2*math.pi)      # Hz/T
print("="*68); print(" γ from constants — the charge is ALREADY inside γ"); print("="*68)
print(f"  γ = g_p·e/(2m_p) = {gamma:.6e} rad/s/T")
print(f"  γ/2π = {gamma_2pi:.6e} Hz/T = {gamma_2pi/1e6:.4f} MHz/T   "
      f"(CODATA 42.5775) {'ok' if approx(gamma_2pi, CODATA_gamma,1e-3) else 'FAIL'}")

# ---- TEST 1: derive ω=γB by integrating dL/dt = γ L×B (RK4) ----
print(); print("="*68); print(" TEST 1 — integrate dL/dt = μ×B = γ L×B  ->  precession at γB"); print("="*68)
B = (0.0, 0.0, 1.0)               # 1 T along z
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def deriv(L):
    c = cross(L, B); return (gamma*c[0], gamma*c[1], gamma*c[2])
def rk4(L, dt):
    k1=deriv(L); L2=tuple(L[i]+0.5*dt*k1[i] for i in range(3))
    k2=deriv(L2); L3=tuple(L[i]+0.5*dt*k2[i] for i in range(3))
    k3=deriv(L3); L4=tuple(L[i]+dt*k3[i] for i in range(3))
    k4=deriv(L4); return tuple(L[i]+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(3))
L = (math.sin(math.radians(30)), 0.0, math.cos(math.radians(30)))   # tipped 30° from z
omega_pred = gamma*abs(B[2])                                         # predicted γB
T = 2*math.pi/omega_pred; N = 20000; dt = T/N                        # one predicted period
Lmag0 = math.sqrt(sum(x*x for x in L))
for _ in range(N): L = rk4(L, dt)
Lmag1 = math.sqrt(sum(x*x for x in L))
# after one predicted period the transverse part should return -> measure phase closure
phi_end = math.atan2(L[1], L[0])                                     # ~ 0 (mod 2π) if ω matched
print(f"  γB (predicted precession)   = {omega_pred:.6e} rad/s")
print(f"  |L| conserved?  {Lmag0:.8f} -> {Lmag1:.8f}   {'ok' if approx(Lmag1,Lmag0,1e-6) else 'FAIL'}")
print(f"  after one predicted period 2π/γB, transverse phase = {phi_end:+.2e} rad "
      f"(≈0 ⇒ rate = γB)  {'ok' if abs(phi_end)<1e-2 else 'FAIL'}")
print("  -> the precession rate IS γB (no extra e, driven by B). Standard Larmor.")

# ---- TEST 2/3: Wheeler's ω=γeH errors ----
print(); print("="*68); print(" Wheeler's ω = γeH — two errors"); print("="*68)
print("  (a) EXTRA CHARGE: γ = g_p·(e/2m_p) already contains e, so γ·e·H")
print("      multiplies charge twice — dimensionally [MHz/T]·[C] ≠ frequency (see D2).")
print(f"  (b) H vs B: in vacuum B = μ0·H (μ0={mu0:.4e}); ω=γH would be off by μ0")
print(f"      and carry the wrong units (A/m vs T). Correct: ω = γB.")

gate = approx(gamma_2pi, CODATA_gamma,1e-3) and approx(Lmag1,Lmag0,1e-6) and abs(phi_end)<1e-2
assert gate, "gate failed"
print(); print("="*68); print(" VERDICT"); print("="*68)
print("  The correct Larmor law is ω = γB, derived here from dL/dt = μ×B: with")
print(f"  γ = g_p·e/2m_p it gives {gamma_2pi/1e6:.4f} MHz/T, matching the measured")
print("  42.5775 MHz/T, and the integration precesses at exactly γB. Wheeler's")
print("  ω = γeH double-counts the charge (γ already holds e) and swaps B for H —")
print("  right phenomenon (Larmor precession is real), wrong formula.")
print("done.")

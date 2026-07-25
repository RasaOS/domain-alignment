#!/usr/bin/env python3
"""
loss-vs-proper-time — the CONTEXTUAL (weak) reading of dtau ∝ dL.

Question: with L = context-dependent ENERGY LOSS (not thermodynamic
entropy), does energy loss accumulate in proportion to proper time in a
dissipative context — and does the lossless/coherent limit evade it?

Companion to the NEGATIVE result clock-entropy-bound (which ruled out the
FUNDAMENTAL dtau∝dL). Here we test the weak, contextual claim, and are
explicit that it is weak.

Model: a driven damped harmonic oscillator (unit mass),
    x'' + 2 gamma x' + omega0^2 x = F0 cos(omega_d t).
Its internal cycle count N = f * t is a mechanical clock -- an ANALOGY to
the Compton clock (proper-time-as-action), where proper time is
PROPORTIONAL to cycle count, tau = N/f. NB omega0 here is a mechanical
frequency, not mc^2/hbar, so the "proper time" link is by analogy, not
identity. Track cumulative dissipated energy L(t) = integral 2 gamma v^2 dt.

Q-factor physics (the ground truth): a resonator loses energy per cycle
    dL/dN = 2 pi E / Q,     Q = omega0 / (2 gamma),
so L is LINEAR in the cycle count N (∝ proper time), with a
CONTEXT-DEPENDENT slope 2 pi E/Q. In the lossless limit (Q -> inf,
gamma -> 0) the slope -> 0: the oscillator still cycles (ages) but loses
nothing. That boundary separates the contextual claim (true) from the
fundamental one (false).

Ground truth: (1) steady-state amplitude A = F0/(2 gamma omega0) at
resonance; (2) energy balance <P_drive> = <P_diss>; (3) measured
loss-per-cycle = 2 pi <E>/Q (the Q-factor relation).

numpy.
"""

import numpy as np

omega0, omegad, gamma, F0 = 1.0, 1.0, 0.05, 1.0     # resonance; Q = 10
dt, T_total = 0.005, 800.0
Q = omega0 / (2.0 * gamma)


def integrate(gamma_, F0_, x0=0.0, v0=0.0):
    """RK4 the driven damped oscillator; return t, x, v, cumulative loss L."""
    n = int(T_total / dt)
    t = np.arange(n) * dt
    x = np.empty(n); v = np.empty(n); L = np.empty(n)
    xi, vi, Li = x0, v0, 0.0

    def acc(xx, vv, tt):
        return -2.0 * gamma_ * vv - omega0**2 * xx + F0_ * np.cos(omegad * tt)

    for i in range(n):
        x[i], v[i], L[i] = xi, vi, Li
        Li += 2.0 * gamma_ * vi * vi * dt            # dissipated energy so far
        k1x, k1v = vi, acc(xi, vi, t[i])
        k2x, k2v = vi + 0.5*dt*k1v, acc(xi+0.5*dt*k1x, vi+0.5*dt*k1v, t[i]+0.5*dt)
        k3x, k3v = vi + 0.5*dt*k2v, acc(xi+0.5*dt*k2x, vi+0.5*dt*k2v, t[i]+0.5*dt)
        k4x, k4v = vi + dt*k3v,     acc(xi+dt*k3x,     vi+dt*k3v,     t[i]+dt)
        xi += dt/6.0*(k1x + 2*k2x + 2*k3x + k4x)
        vi += dt/6.0*(k1v + 2*k2v + 2*k3v + k4v)
    return t, x, v, L


print("=" * 72)
print(" GROUND TRUTH — driven damped oscillator (resonance, Q = %.0f)" % Q)
print("=" * 72)
t, x, v, L = integrate(gamma, F0)
E = 0.5 * v**2 + 0.5 * omega0**2 * x**2
ss = t > 400.0                                        # steady-state window
A_meas = np.sqrt(2.0 * E[ss].mean() / omega0**2)      # from <E> = 1/2 A^2 omega0^2
A_ana = F0 / (2.0 * gamma * omega0)
print(f"  (1) steady-state amplitude: measured {A_meas:.4f} vs analytic "
      f"{A_ana:.4f}  (rel {abs(A_meas-A_ana)/A_ana:.2e})")

# energy balance: <P_drive> vs <P_diss> in steady state
P_drive = (F0 * np.cos(omegad * t) * v)
P_diss = 2.0 * gamma * v**2
print(f"  (2) energy balance: <P_drive>={P_drive[ss].mean():.4f} vs "
      f"<P_diss>={P_diss[ss].mean():.4f}  "
      f"(rel {abs(P_drive[ss].mean()-P_diss[ss].mean())/P_diss[ss].mean():.2e})")

# loss per cycle (measured) vs Q-factor relation 2 pi <E>/Q
N = omega0 * t / (2.0 * np.pi)                         # cycle count (proper-time proxy)
i1, i2 = np.searchsorted(t, 450.0), np.searchsorted(t, 780.0)
lpc_meas = (L[i2] - L[i1]) / (N[i2] - N[i1])
lpc_ana = 2.0 * np.pi * E[ss].mean() / Q
print(f"  (3) loss per cycle: measured {lpc_meas:.4f} vs Q-relation "
      f"2*pi*<E>/Q = {lpc_ana:.4f}  (rel {abs(lpc_meas-lpc_ana)/lpc_ana:.2e})")

# linearity of L vs N in steady window
Ns, Ls = N[i1:i2], L[i1:i2]
slope, intercept = np.polyfit(Ns, Ls, 1)
resid = Ls - (slope * Ns + intercept)
R2 = 1.0 - np.var(resid) / np.var(Ls)
print(f"  (4) L(N) linear in steady window: slope={slope:.4f}, R^2={R2:.8f}")

gate = (abs(A_meas-A_ana)/A_ana < 0.02 and
        abs(P_drive[ss].mean()-P_diss[ss].mean())/P_diss[ss].mean() < 0.05 and
        abs(lpc_meas-lpc_ana)/lpc_ana < 0.02 and R2 > 0.9999)
print(f"\n  ground-truth gate: {'PASS' if gate else 'FAIL'}")
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT — loss is LINEAR in the internal cycle count (∝ proper time)")
print("=" * 72)
print(f"  dL/dN = {slope:.3f} per cycle  (= 2*pi*<E>/Q, context-dependent);")
print(f"  proper time = N/f, so dL = (2*pi*E/Q) * f * dtau  ∝  dtau.")
print(f"  The slope is set by the CONTEXT (Q, drive), not universal.")

print()
print("=" * 72)
print(" THE BOUNDARY — lossless & undriven limits")
print("=" * 72)
# lossless: gamma = 0, F0 = 0 -> undamped FREE (undriven) oscillator; loss identically 0
_, x0v, v0v, L0 = integrate(0.0, 0.0, x0=1.0, v0=0.0)  # free undamped oscillator
N_free = omega0 * t / (2*np.pi)
print(f"  lossless free oscillator (gamma=0): cumulative loss L = "
      f"{L0[-1]:.2e} (identically 0), yet it completed "
      f"{N_free[-1]:.1f} cycles -> AGES with ZERO loss.")
print("  => the fundamental dtau∝dL FAILS here (this is the free-electron")
print("     counterexample in oscillator form).")
# undriven transient: energy decays, loss SATURATES (not linear)
_, xu, vu, Lu = integrate(gamma, 0.0, x0=1.0, v0=0.0)
Eu = 0.5*vu**2 + 0.5*omega0**2*xu**2
print(f"  undriven damped (no drive): stored E decays {Eu[0]:.3f} -> "
      f"{Eu[-1]:.2e}; cumulative loss SATURATES at {Lu[-1]:.4f} ~ E0={0.5:.3f}")
print("  => 'loss ∝ proper time' is the DRIVEN STEADY STATE only; transients")
print("     saturate. The proportionality is contextual, not general.")

print()
print("=" * 72)
print(" INTERPRETATION (honest, and deliberately weak)")
print("=" * 72)
print("  With L = context energy loss, dtau ∝ dL holds ONLY contextually:")
print("  a driven dissipative resonator loses 2*pi*E/Q per internal cycle, so")
print("  cumulative loss is linear in cycle count (∝ proper time), slope set")
print("  by the context (Q). This is Q-factor bookkeeping -- true but weak.")
print("  It does NOT resurrect the fundamental claim: the lossless limit")
print("  (Q->inf) ages with zero loss, and proper time itself stays reversible")
print("  (dtau ∝ dS_action). It honors the 'every real cycle bleeds a little'")
print("  intuition without deriving time from loss.")
print()
print("  NOT shown: that PROPER time specifically (vs elapsed lab time) does")
print("  any work here -- non-relativistically they coincide; the content is")
print("  'dissipation accrues per cycle', linked to proper time only via the")
print("  Compton-clock identity (proper time = cycle count).")

print()
print("done.")

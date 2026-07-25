#!/usr/bin/env python3
"""
proper-time-as-action — is proper time the accumulated action / internal
quantum phase?  The rigorous anchor (and the honest limit) of  dtau ∝ dL.

Question: The conversation proposed dtau ∝ dL — "each tick of proper time
is one increment of the Loss operator." How much of that is rigorous?

Physics (standard):
  - Free relativistic particle action:  S = - m c^2 * integral dtau = - m c^2 * tau.
    So |S| = m c^2 * tau  ->  proper time IS the action, up to the constant m c^2.
  - Quantum phase:  amplitude ~ exp(i S / hbar) = exp(-i m c^2 tau / hbar).
    Phase advances at omega_C = m c^2 / hbar per unit proper time; the number
    of internal (Compton) cycles over proper time tau is  N = m c^2 tau / h = f_C tau.
  - Photon limit: null worldline, dtau = 0  ->  S = 0, N = 0 (zero "loss").
  - de Broglie: the moving internal clock IS the matter wave, lambda_dB = h / p.

Ground truth:
  (1) S = - m c^2 tau recovers the Newtonian free action in the c->inf limit:
      S = -m c^2 T + integral (1/2) m v^2 dt.
  (2) de Broglie wavelength of a 100 eV electron ~ 1.226e-10 m (known).

Stdlib only. CODATA-2018 constants.
"""

import math

c    = 299_792_458.0
h    = 6.626_070_15e-34
hbar = h / (2.0 * math.pi)
eV   = 1.602_176_634e-19
me   = 9.109_383_7015e-31          # electron mass, kg (CODATA 2018)
me_c2 = me * c * c

print("=" * 72)
print(" GROUND TRUTH (1) — free action recovers Newtonian action as c->inf")
print("=" * 72)
# constant-velocity worldline, duration T (coord time); tau = T/gamma
T = 1.0
print(f"  {'v/c':>8s} {'S_exact = -mc^2 T/gamma':>24s} {'-mc^2 T + (1/2)mv^2 T':>24s} {'rel.err on dynamical part':>26s}")
maxrel = 0.0
for beta in (0.3, 0.1, 0.03, 0.01, 0.003):
    v = beta * c
    gamma = 1.0 / math.sqrt(1.0 - beta * beta)
    S_exact = -me_c2 * T / gamma
    S_newton = -me_c2 * T + 0.5 * me * v * v * T          # low-v expansion
    # compare the DYNAMICAL parts (strip the common -mc^2 T rest term)
    dyn_exact = S_exact + me_c2 * T
    dyn_newton = 0.5 * me * v * v * T
    rel = abs(dyn_exact - dyn_newton) / abs(dyn_newton)
    maxrel = max(maxrel, rel) if beta == 0.3 else maxrel   # worst at largest beta
    print(f"  {beta:8.3f} {S_exact:24.6e} {S_newton:24.6e} {rel:26.2e}")
gate1 = maxrel < 1e-1 and rel < 1e-5   # convergence: error shrinks with beta
print(f"\n  dynamical part -> (1/2)mv^2 T as beta->0 (error falls as beta^2): "
      f"{'PASS' if gate1 else 'FAIL'}")

print()
print("=" * 72)
print(" GROUND TRUTH (2) — de Broglie wavelength of a 100 eV electron")
print("=" * 72)
E_kin = 100.0 * eV
p = math.sqrt(2 * me * E_kin)         # non-relativistic (100 eV << 511 keV)
lam_dB = h / p
known = 1.226e-10
rel2 = abs(lam_dB - known) / known
print(f"  lambda_dB = h/p = {lam_dB:.4e} m  | known ~ {known:.3e} m | rel.err = {rel2:.2e}"
      f"  ({'PASS' if rel2 < 2e-3 else 'FAIL'})")
assert gate1 and rel2 < 2e-3, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT — proper time = action / (m c^2) = internal phase / omega_C")
print("=" * 72)
omega_C = me_c2 / hbar
f_C = me_c2 / h
print(f"  electron:  omega_C = m c^2 / hbar = {omega_C:.5e} rad/s")
print(f"             f_C     = m c^2 / h    = {f_C:.5e} Hz")
print()
print(f"  {'proper time tau':>16s} {'|S| = m c^2 tau [J s]':>22s} {'internal cycles N = f_C tau':>28s}")
for tau, label in [(1e-9, '1 ns'), (1.0, '1 s'), (3.15576e7, '1 yr')]:
    S = me_c2 * tau
    N = f_C * tau
    print(f"  {label:>16s} {S:22.5e} {N:28.5e}")

print()
print("  photon limit: null worldline -> dtau = 0 -> S = 0 -> N = 0 "
      "(zero phase, zero 'loss').")

print()
print("=" * 72)
print(" de BROGLIE — the moving internal clock IS the matter wave")
print("=" * 72)
print(f"  {'v/c':>6s} {'lambda_dB=h/p [m]':>18s} {'phase vel c^2/v [m/s]':>22s} {'group vel [m/s]':>16s}")
for beta in (0.01, 0.1, 0.5):
    v = beta * c
    gamma = 1.0 / math.sqrt(1 - beta * beta)
    p_rel = gamma * me * v
    lam = h / p_rel
    print(f"  {beta:6.2f} {lam:18.5e} {c*c/v:22.5e} {v:16.5e}")
print("  (phase velocity c^2/v > c, group velocity = v < c: standard de Broglie.)")

print()
print("done.")

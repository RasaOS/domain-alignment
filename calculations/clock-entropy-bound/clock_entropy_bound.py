#!/usr/bin/env python3
"""
clock-entropy-bound — does counting proper time necessarily cost entropy?
NEGATIVE RESULT: it does NOT. The thermodynamics-of-clocks candidate does
NOT close dtau ∝ dL. (Corrected after adversarial verification, 2026-07-24.)

Question: proper-time-as-action showed dtau = free-particle action/phase
(REVERSIBLE). The open half of dtau ∝ dL was the L = entropy/LOSS
identification. Candidate justification tested here: "realizing a clock
that counts proper time necessarily costs entropy," via the thermodynamic
uncertainty relation (TUR). Does that candidate work?

Answer (this calc): NO. The TUR math is correct, but it bounds the wrong
quantity, and a coherent clock evades it entirely:

  1. The TUR floors entropy per unit of clock PRECISION (v^2/D, an SNR^2),
     NOT per unit of elapsed proper time. Entropy per ELAPSED tick is
     sigma/v = ln r, which -> 0 as r -> 1. Counting proper time carries
     NO entropy floor; only *precise* counting does.
  2. The TUR (Barato-Seifert) is a theorem for classical, Markov,
     steady-state DISSIPATIVE currents. The framework's own Compton phase
     clock e^{-i m c^2 tau/hbar} is a coherent UNITARY oscillator — zero
     entropy, no separate irreversible readout, not a Markov process — so
     the TUR does not apply and the "floor" is zero for it. A concrete
     clock counting proper time at zero dissipation.

So "counting time requires loss" was smuggled in by MODEL CHOICE (a
dissipative Poisson hopper), not derived. dtau ∝ dL is NOT justified by
clock thermodynamics; the entropy half of dtau ∝ dL remains OPEN.

Model (retained, and CORRECT as far as it goes): a continuous-time biased
Poisson hopper, k+ = r, k- = 1. Standard steady-state rates (per time):
    entropy production   sigma = (r-1) ln r
    drift (ticks)        v     = r - 1
    variance            D     = r + 1
    precision           acc   = v^2 / D
TUR (theorem for THIS model class):  Sigma*Var/mean^2 = (r+1)ln r/(r-1) >= 2.
Entropy per elapsed tick = sigma/v = ln r  (-> 0 at r->1: no floor).

Ground truth: Monte Carlo (Poisson) reproduces analytic mean/var/entropy;
the TUR bound Q >= 2 holds for this model class and saturates at r -> 1.

numpy (seeded, reproducible).
"""

import numpy as np

rng = np.random.default_rng(2718)          # fixed seed -> reproducible


def analytic(r):
    """k+ = r, k- = 1 (per unit time)."""
    v = r - 1.0                             # drift (ticks/time)
    D = r + 1.0                             # variance rate
    sigma = (r - 1.0) * np.log(r)           # entropy prod rate (k_B units)
    acc = v * v / D                         # precision rate
    Q = sigma * D / (v * v)                 # TUR ratio = (r+1)ln r/(r-1)
    return v, D, sigma, acc, Q


print("=" * 72)
print(" GROUND TRUTH (1) — Monte Carlo (Poisson) vs analytic")
print("=" * 72)
r = 3.0
kplus, kminus, T, n_traj = r, 1.0, 500.0, 200000
Np = rng.poisson(kplus * T, n_traj)          # forward hops ~ Poisson(k+ T)
Nm = rng.poisson(kminus * T, n_traj)         # backward hops ~ Poisson(k- T)
X = Np - Nm                                  # net ticks
lnr = np.log(kplus / kminus)
Sigma_traj = X * lnr                         # entropy = (N+ - N-) ln(k+/k-)

v_mc = X.mean() / T
D_mc = X.var() / T
sig_mc = Sigma_traj.mean() / T
Q_mc = Sigma_traj.mean() * X.var() / (X.mean() ** 2)
v_a, D_a, sig_a, acc_a, Q_a = analytic(r)

rows = [("drift v", v_mc, v_a), ("variance D", D_mc, D_a),
        ("entropy sigma", sig_mc, sig_a), ("TUR ratio Q", Q_mc, Q_a)]
maxrel = 0.0
print(f"  r = k+/k- = {r}, {n_traj} trajectories, T = {T}")
print(f"  {'quantity':>14s} {'Monte Carlo':>14s} {'analytic':>14s} {'rel.err':>10s}")
for name, mc, an in rows:
    rel = abs(mc - an) / abs(an)
    maxrel = max(maxrel, rel)
    print(f"  {name:>14s} {mc:14.5f} {an:14.5f} {rel:10.2e}")
gate1 = maxrel < 0.02
print(f"  max rel.err = {maxrel:.2e}  ({'PASS' if gate1 else 'FAIL'}; < 2e-2 statistical)")

print()
print("=" * 72)
print(" GROUND TRUTH (2) — TUR bound Q >= 2 for THIS model class (analytic)")
print("=" * 72)
rs = np.concatenate([np.linspace(1.0001, 50.0, 500), [1.000001]])
Qs = np.array([analytic(rr)[4] for rr in rs])
print(f"  min Q over r in (1, 50] = {Qs.min():.6f}  (bound is 2)")
print(f"  Q at r=1.000001 (near equilibrium) = {analytic(1.000001)[4]:.6f}  -> saturates 2")
gate2 = Qs.min() >= 2.0 - 1e-9
print(f"  Q >= 2 everywhere?  {'PASS' if gate2 else 'FAIL'}")
print("  (NB: 'universal' only WITHIN continuous-time Markov jump processes.")
print("   The discrete-time walk gives Q=1.78<2; coherent/unitary clocks")
print("   give Q undefined / floor = 0. The floor is model-class-specific.)")
assert gate1 and gate2, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT — the TUR floors PRECISION, not elapsed proper time")
print("=" * 72)
print(f"  {'r=k+/k-':>8s} {'drift v':>9s} {'entropy/time':>13s} {'entropy/TICK':>13s} {'precision':>11s} {'Q':>9s}")
print(f"  {'':>8s} {'(ticks)':>9s} {'(sigma)':>13s} {'(sigma/v=ln r)':>13s} {'(v^2/D)':>11s} {'':>9s}")
for rr in (1.0, 1.5, 3.0, 10.0, 50.0):
    if rr == 1.0:
        print(f"  {rr:8.2f} {0.0:9.4f} {0.0:13.4f} {0.0:13.4f} {0.0:11.4f} {'2 (limit)':>9s}")
        continue
    v, D, sig, acc, Q = analytic(rr)
    print(f"  {rr:8.2f} {v:9.4f} {sig:13.4f} {np.log(rr):13.4f} {acc:11.4f} {Q:9.4f}")

print()
print("  KEY: entropy per ELAPSED tick = sigma/v = ln r  ->  0 as r -> 1.")
print("  There is NO positive entropy floor per unit of proper time counted.")
print("  The TUR's >= 2 k_B floor is per unit of PRECISION (v^2/D), a squared")
print("  signal-to-noise -- resolution of time, not amount of time.")

print()
print("=" * 72)
print(" WHY THIS DOES NOT CLOSE dtau ∝ dL (the honest negative result)")
print("=" * 72)
print("  - Proper time itself is REVERSIBLE (the Compton phase clock,")
print("    proper-time-as-action): dtau ∝ dS_action exactly, zero entropy.")
print("  - Counting proper time per se has NO entropy floor: entropy/tick")
print("    = ln r is unbounded below (-> 0 at the reversible limit where the")
print("    framework's proper time lives). Only PRECISE counting is floored,")
print("    and precision is not proper time.")
print("  - COUNTEREXAMPLE from the framework's own physics: the Compton")
print("    phase clock e^{-i m c^2 tau/hbar} is coherent & unitary -- its")
print("    phase IS its reading, zero entropy, not a Markov process, so the")
print("    TUR does not apply. A real clock counting proper time at zero")
print("    dissipation. 'Realizing a clock requires loss' is FALSE.")
print("  - What was smuggled in: choosing a dissipative Poisson hopper (and")
print("    discarding the discrete walk that violated the bound) BUILT IN the")
print("    conclusion. Circular.")
print()
print("  WHAT SURVIVES (narrow, true, and does no work for dtau ∝ dL):")
print("    IF a clock is realized as a classical dissipative Markov process,")
print("    its PRECISION costs >= 2 k_B per unit SNR^2. That is a real")
print("    fact about one realization class; it neither bounds proper time")
print("    nor identifies the substrate's L with dissipation.")
print()
print("  VERDICT: the thermodynamics-of-clocks candidate FAILS to close")
print("  dtau ∝ dL. The entropy half remains OPEN. (Also: 'dissipated")
print("  entropy' presupposes a bath at temperature T that a fundamental")
print("  substrate does not obviously have.)")

print()
print("done.")

#!/usr/bin/env python3
"""
relativistic-rocket — under constant thrust, is the approach to c
exponential in the traveler's own proper time?

Question: The conversation claimed "the closer you get to c, the more
there's an exponential growth of change." Is that exact, and in what
variable?

Physics (standard relativistic rocket, constant proper acceleration a):
    rapidity  phi   = a*tau / c            (LINEAR in proper time tau)
    velocity  beta  = tanh(phi)
    gamma           = cosh(phi)            (~ (1/2) e^phi  -> EXPONENTIAL in tau)
    coord time t    = (c/a) sinh(phi)
    distance   x    = (c^2/a) (cosh(phi) - 1)
    gap to c   1-beta ~ 2 e^{-2 phi}       (closes exponentially)
    energy     E    = gamma m c^2

So rapidity grows linearly with effort; gamma, energy, dilation, distance
all grow EXPONENTIALLY in proper time. e-folding time at 1 g is c/a ~ 1 yr.

Ground truth:
  (1) low-tau limit is Newtonian:  x -> (1/2) a tau^2,  beta -> a tau / c.
  (2) 4-velocity norm identity:  gamma^2 - (gamma*beta)^2 = 1 at all tau.

Stdlib only.
"""

import math

c = 299_792_458.0
g = 9.806_65                      # standard gravity, m/s^2
YEAR = 3.155_76e7                 # Julian year, s

def state(a, tau):
    phi = a * tau / c
    beta = math.tanh(phi)
    gamma = math.cosh(phi)
    t = (c / a) * math.sinh(phi)
    # cosh(phi)-1 = 2 sinh^2(phi/2): the stable form (no catastrophic
    # cancellation when phi is tiny, e.g. the Newtonian-limit check).
    x = (c * c / a) * 2.0 * math.sinh(phi / 2.0) ** 2
    return phi, beta, gamma, t, x

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)

# (1) Newtonian limit at tiny proper time
a = g
tau_small = 1.0e-3            # 1 ms
phi, beta, gamma, t, x = state(a, tau_small)
x_newton = 0.5 * a * tau_small**2
beta_newton = a * tau_small / c
print(f"  (1) tau=1 ms @ 1g:  x = {x:.6e} m vs Newton (1/2)a t^2 = {x_newton:.6e} m"
      f"  (rel {abs(x-x_newton)/x_newton:.1e})")
print(f"                      beta = {beta:.6e} vs Newton a t/c = {beta_newton:.6e}"
      f"  (rel {abs(beta-beta_newton)/beta_newton:.1e})")
ok1 = abs(x - x_newton)/x_newton < 1e-6 and abs(beta - beta_newton)/beta_newton < 1e-6

# (2) 4-velocity norm identity at large phi
viol = 0.0
for tau in (0.5*YEAR, YEAR, 3*YEAR, 6*YEAR):
    _, beta, gamma, _, _ = state(g, tau)
    viol = max(viol, abs(gamma**2 - (gamma*beta)**2 - 1.0))
print(f"  (2) gamma^2 - (gamma*beta)^2 - 1  max deviation = {viol:.2e}"
      f"  ({'PASS' if viol < 1e-6 else 'FAIL'})")
gate = ok1 and viol < 1e-6
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULTS — constant 1 g, vs the traveler's own proper time")
print("=" * 72)
print(f"  e-folding time of rapidity  c/a = {c/g:.4e} s = {c/g/YEAR:.4f} yr")
print()
print(f"  {'tau [yr]':>9s} {'phi':>7s} {'gamma':>12s} {'v/c':>12s} "
      f"{'1 - v/c':>12s} {'x [ly]':>12s} {'t_home [yr]':>12s}")
for tau_yr in (0.5, 1, 2, 3, 6, 12):
    tau = tau_yr * YEAR
    phi, beta, gamma, t, x = state(g, tau)
    x_ly = x / (c * YEAR)
    print(f"  {tau_yr:9.1f} {phi:7.2f} {gamma:12.4e} {beta:12.8f} "
          f"{1-beta:12.4e} {x_ly:12.4e} {t/YEAR:12.4e}")

print()
print("  Exponential check: gamma vs (1/2) e^phi  (asymptotic form)")
print(f"  {'tau [yr]':>9s} {'gamma':>12s} {'(1/2)e^phi':>12s} {'ratio':>8s}")
for tau_yr in (1, 3, 6, 12):
    tau = tau_yr * YEAR
    phi, _, gamma, _, _ = state(g, tau)
    approx = 0.5 * math.exp(phi)
    print(f"  {tau_yr:9.1f} {gamma:12.4e} {approx:12.4e} {gamma/approx:8.4f}")

print()
print("  Energy cost: to hold 1 g, E = gamma m c^2 grows exponentially in tau.")
print(f"    per kg of payload at tau = 6 yr: E = {state(g,6*YEAR)[2]* (1.0)*c*c:.3e} J"
      f"  (gamma = {state(g,6*YEAR)[2]:.1f})")

print()
print("done.")

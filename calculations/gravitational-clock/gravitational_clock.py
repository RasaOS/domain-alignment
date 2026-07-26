#!/usr/bin/env python3
"""
gravitational-clock — how the "near a black hole, 1 hour = 10 years
outside" scenario actually works, plus the twin/spaceship numbers.

Question: If sitting near a black hole gives 1 hour per 10 outside years,
how deep is that, and can you "fly out quickly" without waiting the 10
years?

Physics (standard):
  - Schwarzschild static-clock dilation:  dtau/dt = sqrt(1 - r_s/r),
    r_s = 2 G M / c^2.  Ratio outside/local = 1/sqrt(1 - r_s/r).
  - Solve 1/sqrt(1 - r_s/r) = R  ->  r_s/r = 1 - 1/R^2, so height above the
    horizon  (r - r_s)/r_s = (1/R^2) / (1 - 1/R^2).
  - Special-relativistic twin: fly proper-distance-in-home-frame D at speed
    beta*c; home time t = D/(beta c); traveler proper time tau = t/gamma.
    Home time is bounded below by D/c (can't beat light); tau is not.

Ground truth:
  (1) weak-field limit sqrt(1 - r_s/r) ~ 1 - G M/(r c^2); Earth-surface
      gravitational dilation ~ 6.95e-10 (known).
  (2) gamma at 0.99995 c ~ 100.

Stdlib only. CODATA/IAU constants.
"""

import math

c   = 299_792_458.0
G   = 6.674_30e-11               # CODATA 2018
Msun = 1.988_41e30              # kg (IAU nominal)
YEAR = 3.155_76e7              # s
HOUR = 3600.0
LY  = c * YEAR                  # light-year, m

def r_s(M):
    return 2.0 * G * M / (c * c)

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)
# (1) Earth-surface gravitational time dilation vs infinity
M_earth = 5.972_2e24
R_earth = 6.371_0e6
exact = 1.0 - math.sqrt(1.0 - r_s(M_earth) / R_earth)
weak  = G * M_earth / (R_earth * c * c)
known = 6.95e-10
print(f"  (1) Earth surface: 1 - sqrt(1-r_s/R) = {exact:.4e};"
      f" weak field GM/Rc^2 = {weak:.4e}; known ~ {known:.2e}")
ok1 = abs(weak - known) / known < 5e-3 and abs(exact - weak) / weak < 1e-6
# (2) gamma at 0.99995 c
beta0 = 0.99995
gamma0 = 1.0 / math.sqrt(1 - beta0 * beta0)
print(f"  (2) gamma(0.99995 c) = {gamma0:.3f}  (expect ~100)"
      f"  ({'PASS' if abs(gamma0-100) < 1 else 'FAIL'})")
gate = ok1 and abs(gamma0 - 100) < 1
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT A — how deep is '1 hour = 10 years'?")
print("=" * 72)
R = (10.0 * YEAR) / (1.0 * HOUR)       # dilation ratio
frac = 1.0 / (R * R)                    # 1 - r_s/r
height_over_rs = frac / (1.0 - frac)    # (r - r_s)/r_s
print(f"  dilation ratio R = 10 yr / 1 hr = {R:.1f}")
print(f"  1 - r_s/r = 1/R^2 = {frac:.4e}")
print(f"  height above horizon: (r - r_s)/r_s = {height_over_rs:.4e}")
print()
print("  Made physical for a few black holes (how many METERS above the horizon):")
print(f"  {'black hole':>22s} {'M [Msun]':>12s} {'r_s [m]':>14s} {'height above horizon':>22s}")
for name, M_solar in [("stellar (10 Msun)", 10),
                      ("Sagittarius A*", 4.297e6),
                      ("M87*", 6.5e9)]:
    rs = r_s(M_solar * Msun)
    dr = rs * height_over_rs
    print(f"  {name:>22s} {M_solar:12.3e} {rs:14.4e} {dr:18.4g} m")

print()
print("=" * 72)
print(" RESULT B — 'fly out quickly': the twin / spaceship numbers")
print("=" * 72)
D_ly = 10.0
D = D_ly * LY
for beta in (0.9, 0.99, 0.99995):
    gamma = 1.0 / math.sqrt(1 - beta * beta)
    t_home = D / (beta * c)              # destination-frame elapsed time
    tau = t_home / gamma                 # traveler proper time
    print(f"  v = {beta:.5f} c:  destination clock = {t_home/YEAR:8.4f} yr"
          f"   |  YOUR clock = {tau/YEAR*365.25:8.2f} days = {tau/YEAR*365.25/7:6.2f} weeks"
          f"   (gamma = {gamma:.2f})")
print(f"  Floor: destination time can never beat D/c = {D/c/YEAR:.2f} yr (can't outrun light).")
print("  So 'quick' means quick for YOU (short proper time); the destination")
print("  calendar still reads years. You skip the years, you don't wait them.")

print()
print("done.")

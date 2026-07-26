#!/usr/bin/env python3
"""
compton-clock — the internal vibration frequency of matter, set by c.

Question: Is a massive particle a standing wave "ticking" at a harmonic
fixed by the speed of light, and what is that frequency for real
particles?

Physics (all standard — de Broglie 1924 internal clock / Dirac
zitterbewegung):

    Rest energy IS an oscillation:   m c^2 = h f_C = hbar * omega_C
        omega_C  = m c^2 / hbar          (Compton angular frequency)
        f_C      = m c^2 / h             (Compton frequency; de Broglie's
                                          internal-clock frequency nu_0)
        lambda_C = h / (m c) = c / f_C   (Compton wavelength)
        xbar_C   = hbar/(m c) = c/omega_C (reduced Compton wavelength)
    Dirac 'zitterbewegung' trembling is at twice the Compton frequency:
        omega_zbw = 2 m c^2 / hbar

Ground truth: the computed lambda_C must reproduce the CODATA-2018
published Compton wavelengths (electron / proton / neutron) before any
downstream number is trusted.

Stdlib only (no numpy/scipy needed). CODATA-2018 constants inlined for
provenance.
"""

import math

# ---- CODATA-2018 constants (SI). "exact" = fixed by the 2019 SI. ----
c    = 299_792_458.0          # m/s      speed of light            (exact)
h    = 6.626_070_15e-34       # J*s      Planck constant           (exact)
hbar = h / (2.0 * math.pi)    # J*s      reduced Planck constant
eV   = 1.602_176_634e-19      # J        elementary charge         (exact)
MeV  = 1.0e6 * eV

# rest energies m c^2 in MeV (CODATA 2018) — cleanest published handle
particles = {
    "electron": 0.510_998_950_00,
    "muon":     105.658_3755,
    "proton":   938.272_088_16,
    "neutron":  939.565_420_52,
}

# CODATA-2018 published Compton wavelengths (m) — the ground-truth gate
codata_lambda_C = {
    "electron": 2.426_310_238_67e-12,
    "proton":   1.321_409_855_39e-15,
    "neutron":  1.319_590_905_81e-15,
}


def clock(mc2_MeV):
    """Return (E[J], f_C[Hz], omega_C[rad/s], lambda_C[m], xbar_C[m])."""
    E    = mc2_MeV * MeV        # rest energy in joules
    f_C  = E / h               # Compton frequency, Hz
    w_C  = E / hbar            # Compton angular frequency, rad/s
    lam  = c / f_C             # Compton wavelength, m  (= h/(m c))
    xbar = c / w_C             # reduced Compton wavelength, m
    return E, f_C, w_C, lam, xbar


print("=" * 72)
print(" GROUND TRUTH — computed lambda_C  vs  CODATA-2018 published")
print("=" * 72)
maxrel = 0.0
for name, lam_pub in codata_lambda_C.items():
    _, _, _, lam, _ = clock(particles[name])
    rel = abs(lam - lam_pub) / lam_pub
    maxrel = max(maxrel, rel)
    print(f"  {name:9s}: computed = {lam:.6e} m | CODATA = {lam_pub:.6e} m"
          f" | rel.err = {rel:.2e}")
gate = maxrel < 1e-7
print(f"\n  max relative error = {maxrel:.2e}  ->  "
      f"{'PASS' if gate else 'FAIL'} (gate < 1e-7)")
assert gate, "ground-truth gate FAILED — downstream numbers not trustworthy"

print()
print("=" * 72)
print(" RESULTS — the internal clock of matter   f_C = m c^2 / h")
print("=" * 72)
print(f"  {'particle':9s} {'m c^2[MeV]':>12s} {'f_C [Hz]':>14s}"
      f" {'omega_C[rad/s]':>16s} {'lambda_C [m]':>15s} {'T_C [s]':>13s}")
for name, mc2 in particles.items():
    E, f_C, w_C, lam, xbar = clock(mc2)
    print(f"  {name:9s} {mc2:12.6f} {f_C:14.5e} {w_C:16.5e}"
          f" {lam:15.5e} {1.0 / f_C:13.5e}")

print()
print("  zitterbewegung (Dirac trembling, 2 m c^2 / hbar):")
for name, mc2 in particles.items():
    _, f_C, w_C, _, _ = clock(mc2)
    print(f"    {name:9s}: f_zbw = {2 * f_C:.5e} Hz    "
          f"omega_zbw = {2 * w_C:.5e} rad/s")

print()
print("=" * 72)
print(" INTERNAL-CLOCK TICK COUNT   (aging = counting Compton cycles)")
print("=" * 72)
year = 365.25 * 24 * 3600.0
for name, mc2 in particles.items():
    _, f_C, _, _, _ = clock(mc2)
    print(f"  {name:9s}: {f_C:.5e} internal cycles per second of proper"
          f" time   ({f_C * year:.5e} per year)")

print()
print("  self-consistency:")
for name, mc2 in particles.items():
    E, f_C, w_C, lam, xbar = clock(mc2)
    print(f"    {name:9s}: f_C*lambda_C = {f_C * lam:.9e} m/s"
          f" (== c = {c:.9e})   lambda_C/(2*pi*xbar) = "
          f"{lam / (2 * math.pi * xbar):.6f} (== 1)")

print()
print("done.")

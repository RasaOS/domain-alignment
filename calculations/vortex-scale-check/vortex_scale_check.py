#!/usr/bin/env python3
"""
vortex-scale-check — if the substrate is a Planck-dense superfluid whose
circulation quantum is set by the Planck mass, what is the quantized-vortex
lattice spacing at solar-system rotation rates? Does that spacing match
planetary spacing (the STRONG "matter pins to discrete vortex cores ->
planetary radii" reading), or only provide a coherent plane (the WEAK
"coherent planar flow pins matter into a plane" reading)?

Context: substrate account of solar-system coplanarity. Two authorial
commitments fix the numbers:
  - PINNING: matter is a gentle topological defect advected/pinned by the
    substrate's vorticity, not identical to a vortex.
  - HYPERDENSITY = PLANCK-DENSE: the substrate rests at Planck density
    rho_P = m_P / l_P^3, i.e. one Planck mass per Planck volume. The natural
    constituent ("substrate atom") is then Planck-mass, and the superfluid
    circulation quantum is kappa = h / m_P.

Physics:
  - A superfluid cannot rotate rigidly (irrotational flow, v = (hbar/m) grad phi).
    It carries angular momentum as an array of quantized vortices, each of
    circulation kappa = h/m. (Feynman)
  - Feynman rule: to mimic solid-body rotation at angular velocity Omega, the
    areal vortex number density is  n_v = 2*Omega / kappa,
    so the inter-vortex spacing is  a_v = 1/sqrt(n_v) = sqrt(kappa / (2*Omega)).
  - Strong reading needs a_v ~ planetary spacing (~1 AU = 1.496e11 m).
  - Weak reading only needs a_v << macroscopic scale, so the array acts as an
    effectively CONTINUOUS coherent plane that pins matter into a plane.

Ground truth (validated before any novel number is quoted):
  1. Planck density rho_P = m_P/l_P^3 vs published ~5.155e96 kg/m^3.
  2. The circulation quantum + Feynman rule reproduced for liquid helium-4:
     kappa_He = h/m(He4) ~ 9.97e-8 m^2/s (measured), and the rotating-bucket
     vortex density n_v = 2*Omega/kappa ~ 2000 /cm^2 at Omega = 1 rad/s
     (standard He-II textbook value).

Robustness: the Planck-mass constituent is one realization of Planck density.
The script also INVERTS the question — demand a_v = 1 AU and ask what
constituent mass/spacing that requires while still holding Planck density —
to show no Planck-dense assignment lands vortices at planetary scale.

Stdlib only. CODATA-2018 constants.
"""

import math

# ---- constants (CODATA 2018) ----
c    = 299_792_458.0                # m/s
h    = 6.626_070_15e-34             # J s
hbar = h / (2.0 * math.pi)
G    = 6.674_30e-11                 # m^3 kg^-1 s^-2 (least precise input)
u    = 1.660_539_066_60e-27         # kg (atomic mass unit)
AU   = 1.495_978_707e11             # m

# ---- Planck units ----
m_P  = math.sqrt(hbar * c / G)      # Planck mass
l_P  = math.sqrt(hbar * G / c**3)   # Planck length
rho_P = m_P / l_P**3                 # Planck density

DAY = 86_400.0
YR  = 3.155_815e7                   # sidereal year (s)


def spacing(kappa, Omega):
    """Feynman vortex lattice spacing a_v = sqrt(kappa / (2 Omega))."""
    n_v = 2.0 * Omega / kappa       # areal density (m^-2)
    return math.sqrt(kappa / (2.0 * Omega)), n_v


print("=" * 74)
print(" GROUND TRUTH 1 — Planck density vs published")
print("=" * 74)
rho_pub = 5.155e96                  # kg/m^3, published Planck density
rel = abs(rho_P - rho_pub) / rho_pub
print(f"  m_P        = {m_P:.6e} kg")
print(f"  l_P        = {l_P:.6e} m")
print(f"  rho_P      = m_P/l_P^3 = {rho_P:.4e} kg/m^3")
print(f"  published  = {rho_pub:.4e} kg/m^3   rel.err = {rel:.2e}")
gate1 = rel < 1e-2                  # limited by G's ~2e-5 precision, cubed
print(f"  -> {'PASS' if gate1 else 'FAIL'} (gate < 1e-2)")

print()
print("=" * 74)
print(" GROUND TRUTH 2 — circulation quantum + Feynman rule for helium-4")
print("=" * 74)
m_He   = 4.002_602 * u
kappa_He = h / m_He
kappa_He_pub = 9.97e-8             # m^2/s, measured He-4 circulation quantum
relk = abs(kappa_He - kappa_He_pub) / kappa_He_pub
a_He, n_He = spacing(kappa_He, 1.0)   # rotating bucket at Omega = 1 rad/s
n_He_cm2 = n_He * 1e-4
print(f"  kappa_He   = h/m(He4) = {kappa_He:.4e} m^2/s")
print(f"  published  = {kappa_He_pub:.4e} m^2/s     rel.err = {relk:.2e}")
print(f"  Feynman n_v at Omega=1 rad/s = {n_He:.3e} /m^2 = {n_He_cm2:.0f} /cm^2")
print(f"           (He-II textbook value ~2000 /cm^2 per rad/s)")
gate2 = relk < 1e-2 and 1500 < n_He_cm2 < 2500
print(f"  -> {'PASS' if gate2 else 'FAIL'} (kappa gate <1e-2; density ~2000/cm^2)")

assert gate1 and gate2, "ground-truth gate FAILED — do not interpret novel numbers"

print()
print("=" * 74)
print(" RESULT — Planck-dense substrate: kappa = h/m_P, vortex spacing")
print("=" * 74)
kappa_sub = h / m_P
print(f"  substrate circulation quantum kappa = h/m_P = {kappa_sub:.4e} m^2/s")
print(f"    (vs helium {kappa_He:.3e}: {kappa_He/kappa_sub:.2e}x smaller)")
print()
cases = [
    ("Sun spin      (25.38 d)", 2.0 * math.pi / (25.38 * DAY)),
    ("Earth orbit   (1 yr)",    2.0 * math.pi / YR),
    ("Jupiter orbit (11.86 yr)",2.0 * math.pi / (11.862 * YR)),
    ("Neptune orbit (164.8 yr)",2.0 * math.pi / (164.8 * YR)),
]
print(f"  {'system (Omega source)':26s} {'Omega [rad/s]':>13s} {'a_v [m]':>12s} {'a_v':>11s}")
print("  " + "-" * 70)
for name, Om in cases:
    a_v, _ = spacing(kappa_sub, Om)
    if a_v < 1e-9:
        pretty = f"{a_v/1e-10:.2f} A"      # angstrom
    else:
        pretty = f"{a_v/1e-9:.2f} nm"
    print(f"  {name:26s} {Om:13.3e} {a_v:12.3e} {pretty:>11s}")

# reference scales for comparison
a_earth, _ = spacing(kappa_sub, 2.0 * math.pi / YR)
print()
print("  scale comparison (Earth-orbit vortex spacing a_v vs the world):")
print(f"    a_v                = {a_earth:.3e} m   (~{a_earth/1e-10:.1f} angstrom)")
print(f"    atomic spacing     ~ 1e-10 m        a_v / atomic  = {a_earth/1e-10:.2f}")
print(f"    planet spacing 1AU = {AU:.3e} m   AU  / a_v     = {AU/a_earth:.2e}")

print()
print("=" * 74)
print(" ROBUSTNESS — can ANY Planck-dense assignment put vortices at 1 AU?")
print("=" * 74)
# Demand a_v = 1 AU at Earth-orbit Omega. Required kappa, hence constituent mass,
# hence constituent spacing s if density is still held at rho_P.
Om = 2.0 * math.pi / YR
kappa_need = 2.0 * Om * AU**2               # from a_v = sqrt(kappa/(2 Omega))
m_need     = h / kappa_need                 # kappa = h/m
s_need     = (m_need / rho_P) ** (1.0 / 3.0)   # rho = m/s^3 at Planck density
print(f"  demand a_v = 1 AU at Earth-orbit Omega = {Om:.3e} rad/s:")
print(f"    required kappa = 2*Omega*AU^2 = {kappa_need:.3e} m^2/s")
print(f"    -> constituent mass m = h/kappa = {m_need:.3e} kg  ({m_need/m_P:.2e} m_P)")
print(f"    -> to hold Planck density, constituent spacing s = (m/rho_P)^(1/3)")
print(f"       s = {s_need:.3e} m   vs Planck length l_P = {l_P:.3e} m")
print(f"       s / l_P = {s_need/l_P:.2e}   (sub-Planck -> UNPHYSICAL)")

print()
print("=" * 74)
print(" VERDICT")
print("=" * 74)
print("  Planck-dense substrate => vortex spacing is angstrom-to-nanometer,")
print(f"  ~{AU/a_earth:.0e}x smaller than planetary spacing.")
print("  STRONG reading (planets pin to discrete vortex cores => planetary")
print("    spacing / Titius-Bode): FAILS by ~20 orders of magnitude, and")
print("    robustly — no Planck-dense assignment reaches AU-scale vortices")
print("    without sub-Planck constituents.")
print("  WEAK reading (coherent planar flow pins matter into a plane): SURVIVES")
print("    — sub-atomic vortex spacing means the array is an effectively")
print("    CONTINUOUS coherent plane at macroscopic scales. Coplanarity yes;")
print("    planetary spacing must come from elsewhere (disk dynamics), not vortex sites.")
print()
print("done.")

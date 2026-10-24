#!/usr/bin/env python3
"""
Wheeler ledger D2: Wheeler writes "magnetic precession is 42.5 degrees,
or MHz/T" — identifying an ANGLE (degrees) with a FREQUENCY-PER-FIELD
(MHz/T) — and gives the Larmor relation as ω = γeH (an extra charge e),
and "precession movement = φ⁻³ = 0.236" (a precession = a pure number).

Test: pure dimensional analysis over SI base dims [kg, m, s, A].
  1. [MHz/T] vs [degree] — can a frequency-per-field equal an angle?
  2. The correct Larmor relation ω = γB is dimensionally consistent;
     ω = γeH carries an extra factor of charge → inconsistent.
  3. "precession = φ⁻³ = 0.236": equating a dimensionful precession
     (or even an angle) to a bare dimensionless number.
"""

# dimension vectors over [kg, m, s, A]
def show(v):
    names = ['kg', 'm', 's', 'A']
    p = [f"{names[i]}^{v[i]}" for i in range(4) if v[i] != 0]
    return "·".join(p) if p else "dimensionless"

def add(a, b): return [a[i] + b[i] for i in range(4)]
def sub(a, b): return [a[i] - b[i] for i in range(4)]

Hz      = [0, 0, -1, 0]                 # s^-1
Tesla   = [1, 0, -2, -1]                # kg·s^-2·A^-1
charge  = [0, 0, 1, 1]                  # C = A·s
angle   = [0, 0, 0, 0]                  # radian/degree = dimensionless
Hz_per_T = sub(Hz, Tesla)               # MHz/T
gamma   = sub(Hz, Tesla)                # γ = ω/B has the same dims as Hz/T

print("=" * 68)
print(" TEST 1 — can 'MHz/T' equal 'degrees'?")
print("=" * 68)
print(f"  [MHz/T]   = {show(Hz_per_T)}")
print(f"  [degree]  = {show(angle)}")
print(f"  equal? {Hz_per_T == angle}  -> {'—' if Hz_per_T==angle else 'NO: a frequency-per-field is not an angle'}")

print()
print("=" * 68)
print(" TEST 2 — Larmor: ω = γB  vs Wheeler's ω = γeH")
print("=" * 68)
omega_correct = add(gamma, Tesla)       # γ·B
omega_wheeler = add(add(gamma, charge), Tesla)  # γ·e·H  (H≈B dims here)
print(f"  ω target (frequency)        : {show(Hz)}")
print(f"  γ·B  -> {show(omega_correct)}   "
      f"[{'consistent' if omega_correct==Hz else 'INCONSISTENT'}]")
print(f"  γ·e·H-> {show(omega_wheeler)}   "
      f"[{'consistent' if omega_wheeler==Hz else 'INCONSISTENT (extra charge e)'}]")

print()
print("=" * 68)
print(" TEST 3 — 'precession movement = φ⁻³ = 0.236'")
print("=" * 68)
print(f"  φ⁻³ = 0.2360 is DIMENSIONLESS ({show(angle)}).")
print(f"  A precession is either a rate ({show(Hz)}) or an angle; equating")
print(f"  it to a bare number is a category error (no units on either side).")

assert Hz_per_T != angle and omega_correct == Hz and omega_wheeler != Hz
print()
print("=" * 68)
print(" VERDICT")
print("=" * 68)
print("  '42.5° = 42.5 MHz/T' is a dimensional category error: MHz/T has")
print(f"  dimensions {show(Hz_per_T)}, a degree is dimensionless — they")
print("  cannot be the same quantity. The real Larmor relation ω=γB is")
print("  dimensionally clean; Wheeler's ω=γeH inserts a spurious charge and")
print("  fails. Numbers that are frequencies, angles, and pure ratios are")
print("  being treated as interchangeable — the root move under the whole")
print("  precession/golden-ratio chapter.")
print("done.")

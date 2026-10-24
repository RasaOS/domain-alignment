#!/usr/bin/env python3
"""
Test Ken Wheeler's atom formula (atom.pdf, p.14, (C)11-2022):

        P = f C^3

    P = proton / hydrogen ("0-hysteresis EMR, maximum capacitance,
        a spherical frequency of T0")
    f = frequency
    C = "Aether induction rate" — which the same document (p.2, p.6)
        repeatedly equates with the SPEED OF LIGHT ("C is the speed
        limit of the Aether's elasticity/density ratio").

Wheeler's own auxiliary statements on the same page (used for the
internal-consistency test):
    (i)   "maximum capacitance C = C^3"          -> C = C^3
    (ii)  "Aether hysteresis is 0 when f = C^3"  -> at matter: f = C^3
    (iii) "Toroidal (spherical) f = P = T0"      -> at matter: f = P
    (iv)  "fC^3 = spherical frequency = P"       -> restates P = fC^3

Tests:
  1. DIMENSIONS with C=c (m/s), f=frequency (1/s): what is fC^3, and does
     it match any candidate meaning of P (mass, energy, frequency)?
  2. CONSISTENCY as "P is a frequency": what must C be dimensionally?
  3. INTERNAL: combine Wheeler's own (i)-(iv) and solve for C.
  4. CHARITABLE numerical reading: natural units (C=c=1) -> P=f; is that a
     real relation, and does it reproduce a hydrogen number?
  5. FALSIFY the literal dimensional form numerically.

Ground truth: CODATA constants reproduced exactly.
"""

# ---------- ground-truth constants (CODATA) ----------
c   = 2.99792458e8          # m/s
h   = 6.62607015e-34        # J*s
eV  = 1.602176634e-19       # J
m_p = 1.67262192369e-27     # kg

Ep   = m_p * c**2                 # proton rest energy (J)
f_Cp = Ep / h                     # proton Compton frequency (Hz)
f_Ryd = 13.6057 * eV / h          # hydrogen ionization -> frequency (Hz)

def approx(a, b, tol=1e-3):
    return abs(a-b) <= tol*abs(b)

print("="*70)
print(" GROUND TRUTH (CODATA)")
print("="*70)
print(f"  proton rest energy m_p c^2 = {Ep:.6e} J = {Ep/eV/1e6:.3f} MeV   "
      f"[{'PASS' if approx(Ep/eV/1e6, 938.272, 1e-4) else 'FAIL'}]")
print(f"  proton Compton frequency   = {f_Cp:.6e} Hz                 "
      f"[{'PASS' if approx(f_Cp, 2.2687e23, 1e-3) else 'FAIL'}]")
print(f"  13.6 eV -> frequency       = {f_Ryd:.6e} Hz (Rydberg freq) "
      f"[{'PASS' if approx(f_Ryd, 3.2898e15, 1e-3) else 'FAIL'}]")

# ---------- Test 1: dimensions of fC^3 with C=c, f=Hz ----------
# dimension vectors over [m, kg, s]
def show(v):
    names=['m','kg','s']; p=[f"{names[i]}^{v[i]}" for i in range(3) if v[i]!=0]
    return "*".join(p) if p else "dimensionless"
freq = [0,0,-1]              # s^-1
speed= [1,0,-1]              # m s^-1
fC3  = [freq[i]+3*speed[i] for i in range(3)]   # f * C^3
mass = [0,1,0]; energy=[2,1,-2]
print()
print("="*70)
print(" TEST 1 — dimensions of  f*C^3  with C=c (speed), f=frequency")
print("="*70)
print(f"  [f]      = {show(freq)}")
print(f"  [C]^3    = {show([3*x for x in speed])}")
print(f"  [f C^3]  = {show(fC3)}")
for name,dim in [('mass',mass),('energy',energy),('frequency',freq)]:
    print(f"    matches P as {name:9s} ({show(dim):>10})? {fC3==dim}")
print("  -> f*C^3 = m^3*s^-4, which is NOT mass, energy, or frequency.")
print("     No consistent unit for P if C=speed-of-light and f=frequency.")

# ---------- Test 2: force P to be a frequency ----------
# [P]=s^-1 and [f]=s^-1  => [C^3] must be dimensionless => C dimensionless
print()
print("="*70)
print(" TEST 2 — require P to be a 'spherical frequency' (Wheeler's words)")
print("="*70)
print("  [P]=s^-1, [f]=s^-1  =>  [C]^3 must be dimensionless  =>  C is a")
print("  PURE NUMBER. So C cannot carry m/s: the formula is only")
print("  dimensionally consistent if C is dimensionless (not the speed of")
print("  light). Wheeler defines C as the speed of light -> contradiction.")

# ---------- Test 3: Wheeler's own equations -> solve C ----------
# (i) C = C^3  -> C(C^2-1)=0 -> C in {0, 1, -1}
# (iii)&(iv): at matter f=P and P=fC^3 -> P=P*C^3 -> C^3=1 -> C=1
print()
print("="*70)
print(" TEST 3 — internal consistency from Wheeler's own statements")
print("="*70)
roots = [x for x in (-1,0,1) if abs(x - x**3) < 1e-12]
print(f"  (i) 'C = C^3'  ->  C in {roots}  (only 0, +/-1 satisfy C=C^3)")
print("  (iii)+(iv) at the matter state: f = P AND P = f*C^3")
print("          ->  P = P*C^3  ->  C^3 = 1  ->  C = 1")
print("  Both routes force  C = 1 (a dimensionless unity), NOT c=3e8 m/s.")
print("  With C=1 the formula collapses to  P = f  : the C^3 is INERT.")

# ---------- Test 4: charitable natural-units reading ----------
# C=c=1 (natural units) => P=f. Read as mass<->frequency: E=h f.
print()
print("="*70)
print(" TEST 4 — charitable reading: natural units (C=c=1)  =>  P = f")
print("="*70)
print("  'P = f' with C set to 1 is the mass<->frequency relation E=h f")
print("  (Compton/de Broglie). The proton AS a frequency is its Compton")
print(f"  frequency:  m_p c^2 / h = {f_Cp:.4e} Hz.")
print("  THIS IS REAL — it is the trapped-light / standing-wave-matter")
print("  picture (compton-clock + trapped-light-mass topics). The kernel")
print("  'matter is light at a frequency limit' is correct; the C^3 in")
print("  P=fC^3 carries no content (forced to 1 by Test 3).")

# ---------- Test 5: numerical falsification of the literal form ----------
print()
print("="*70)
print(" TEST 5 — numerical: take the literal P=fC^3 with C=c, P=proton")
print("="*70)
for label,P in [('proton rest ENERGY (J)', Ep), ('proton mass (kg)', m_p)]:
    f_needed = P / c**3
    print(f"  P = {label:24s}: f = P/C^3 = {f_needed:.3e}  "
          f"[units {'J s^3 m^-3' if 'ENERGY' in label else 'kg s^3 m^-3'} — not Hz]")
print("  The required 'f' is neither a frequency (wrong units) nor any")
print("  natural hydrogen frequency (compare Compton 2.27e23 Hz, Rydberg")
print("  3.29e15 Hz). The literal dimensional form reproduces no real number.")

# gates
assert approx(Ep/eV/1e6,938.272,1e-4) and approx(f_Cp,2.2687e23,1e-3) \
    and approx(f_Ryd,3.2898e15,1e-3) and fC3==[3,0,-4] and roots==[-1,0,1]
print()
print("="*70)
print(" VERDICT")
print("="*70)
print("  P = fC^3 is dimensionally inconsistent (fC^3 = m^3 s^-4, not a")
print("  proton) AND self-collapsing: Wheeler's own conditions ('C=C^3',")
print("  'f=P') force C=1, leaving P=f with C^3 inert. The surviving")
print("  content, P=f, is the REAL mass<->frequency (Compton) relation —")
print("  matter as standing-wave light. Same shape as his gravity formula:")
print("  right kernel, broken equation, one symbol (here C^3) doing no work.")
print("done.")

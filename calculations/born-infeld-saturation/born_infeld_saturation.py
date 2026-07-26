#!/usr/bin/env python3
"""
Audit G — Born-Infeld saturation: does it cap FIELD STRENGTH, AMPLITUDE, or both?

Claim (selection-rule.md §7 / EQUATIONS.md:53):
    L_BI = Lam^4 (1 - sqrt(1 - |D_mu A|^2 / Lam^4)) + V_sat,
    V_sat = mu^4 (1 - exp(-|A|^2 / Astar^2))
    reads-as: "caps field strength at a ceiling Lam, so amplitudes saturate
               instead of diverging."   (rigorous, derived; the black-hole fix)

We separate two DISTINCT claims and test each against standard Born-Infeld:
  (A) field-strength cap: is |D_mu A| bounded by ~Lam^2?           expect YES (std BI)
  (B) amplitude cap:      is |A| (or |a_n|) bounded by the mechanism? expect NO for BI kinetic;
                          amplitude saturation, if any, is V_sat's job.

Nothing is interpreted until standard BI (E_max = b) is reproduced first.
"""

import sympy as sp
import numpy as np

def hr(t=""):
    print("\n" + "=" * 72)
    if t:
        print(t)
        print("=" * 72)

# ----------------------------------------------------------------------
# 0. GROUND TRUTH — standard Born-Infeld electrodynamics (pure electric)
#    L = b^2 (1 - sqrt(1 - E^2/b^2)).  Textbook facts to reproduce:
#      * reality of sqrt forces E <= b  =>  E_max = b   (field strength capped)
#      * displacement D = dL/dE diverges as E->b        (conjugate momentum unbounded)
#      * energy density u(E) = D E - L diverges as E->b (density NOT capped)
#      * but total point-charge self-energy is FINITE    (the real BI virtue)
# ----------------------------------------------------------------------
hr("0. GROUND TRUTH: standard Born-Infeld electrodynamics  L = b^2(1 - sqrt(1-E^2/b^2))")

E, b = sp.symbols('E b', positive=True)
L_std = b**2 * (1 - sp.sqrt(1 - E**2 / b**2))

D_std = sp.diff(L_std, E)                       # electric displacement / conjugate momentum
D_std = sp.simplify(D_std)
u_std = sp.simplify(D_std * E - L_std)          # Hamiltonian (energy) density via Legendre

print("L(E)          =", L_std)
print("D = dL/dE      =", D_std)
print("u = D*E - L    =", sp.simplify(u_std))

# reality bound
print("\nReality of sqrt(1 - E^2/b^2)  =>  E^2 <= b^2  =>  E_max = b   [FIELD STRENGTH CAPPED]")

# Behaviour as E -> b (from below). Evaluate numerically near the ceiling at b=1
# (sympy's one-sided symbolic-sqrt limit mis-signs the branch; the numbers below are
# unambiguous). L stays finite -> b^2=1; D and u blow up POSITIVELY.
L1 = sp.lambdify(E, L_std.subs(b, 1), 'numpy')
D1 = sp.lambdify(E, D_std.subs(b, 1), 'numpy')
u1 = sp.lambdify(E, u_std.subs(b, 1), 'numpy')
for Ei in [0.9, 0.99, 0.9999]:
    print(f"  E={Ei:.4f}b :  L={float(L1(Ei)):8.4f}   D={float(D1(Ei)):12.4f}   u={float(u1(Ei)):12.4f}")
print("lim_(E->b) L   -> b^2 (finite; BOUNDED)   |   D -> +inf, u -> +inf (DIVERGE, not capped)")

# finite self-energy of a point charge: parametrize by the SOURCED quantity D.
# u(D) = b^2(sqrt(1 + D^2/b^2) - 1); with D = q/(4 pi r^2), integral 4pi r^2 u dr converges.
hr("0b. Point-charge self-energy (parametrize by sourced D, Gauss law D=q/4pi r^2)")
Dv = sp.symbols('D', positive=True)
u_of_D = sp.simplify(b**2 * (sp.sqrt(1 + Dv**2 / b**2) - 1))
print("u(D) = b^2(sqrt(1+D^2/b^2) - 1)  =", u_of_D)
print("large-D behaviour:", sp.simplify(sp.series(u_of_D, Dv, sp.oo, 2).removeO()),
      " -> grows ~ b*D (linear), so u ~ 1/r^2 and ∫ r^2 u dr converges: FINITE self-energy")
# numeric confirmation of convergence
bval, q = 1.0, 1.0
r = np.linspace(1e-6, 50.0, 4_000_00)
Dnum = q / (4 * np.pi * r**2)
unum = bval**2 * (np.sqrt(1 + (Dnum / bval)**2) - 1)
Etot = np.trapz(4 * np.pi * r**2 * unum, r) if hasattr(np, "trapz") else np.trapezoid(4*np.pi*r**2*unum, r)
print(f"numeric total self-energy (b=q=1, r in [1e-6,50]) = {Etot:.4f}  (finite; Maxwell would diverge)")

# ----------------------------------------------------------------------
# 1. CORPUS FORM — small-field expansion + normalization
#    L_BI = Lam^4 (1 - sqrt(1 - y/Lam^4)),  y = |D_mu A|^2
# ----------------------------------------------------------------------
hr("1. CORPUS FORM: small-field (small-gradient) expansion of L_BI")

y, Lam = sp.symbols('y Lambda', positive=True)   # y = |D_mu A|^2
L_BI = Lam**4 * (1 - sp.sqrt(1 - y / Lam**4))
ser = sp.series(L_BI, y, 0, 4).removeO()
print("L_BI(y) =", L_BI)
print("series in y (y = |D_mu A|^2):")
print("   ", sp.nsimplify(ser))
lead = sp.simplify(ser.coeff(y, 1))
nlo  = sp.simplify(ser.coeff(y, 2))
print(f"\nleading coefficient of y   = {lead}   -> leading term = (1/2)|D_mu A|^2   [correct sign]")
print(f"next coefficient of y^2    = {nlo}    -> +|D_mu A|^4 / (8 Lam^4)  (BI quartic correction)")
print("NOTE: leading term is (1/2)|D_mu A|^2.  A complex-scalar canonical kinetic is |D_mu A|^2")
print("      (coeff 1, no 1/2); for a REAL field the (1/2) is exactly right.  -> factor-2 nitpick.")

# ----------------------------------------------------------------------
# 2. FIELD-STRENGTH CAP  (claim A) — is |D_mu A| bounded?
# ----------------------------------------------------------------------
hr("2. CLAIM (A): FIELD-STRENGTH / GRADIENT cap")
print("Reality of sqrt(1 - |D_mu A|^2/Lam^4)  =>  |D_mu A|^2 <= Lam^4  =>  |D_mu A| <= Lam^2.")
print("Conjugate momentum  Pi = dL_BI/d(|D_mu A|^2):")
Pi = sp.simplify(sp.diff(L_BI, y))
print("   Pi =", Pi, "  -> diverges as |D_mu A|^2 -> Lam^4  (identical structure to std BI D).")
print("VERDICT (A): the GRADIENT |D_mu A| IS genuinely capped at Lam^2.  TRUE (standard BI).")

# ----------------------------------------------------------------------
# 3. AMPLITUDE CAP  (claim B) — is |A| bounded by the BI kinetic?
# ----------------------------------------------------------------------
hr("3. CLAIM (B): AMPLITUDE cap — does the BI KINETIC bound |A| or |a_n|?")

# The BI kinetic depends ONLY on D_mu A (derivatives). Show A itself does not appear.
Afield = sp.symbols('A', real=True)       # a field VALUE
# L_BI as a function of the derivative only; explicit A-dependence is zero:
print("dL_BI/dA (A appears only through D_mu A, not as a bare field value) =",
      sp.diff(L_BI, Afield), " -> 0.  The BI kinetic has NO bare-A term.")
print()
print("Static, spatially-uniform configuration:  A(x) = A0 = const  =>  D_mu A = 0.")
print("Then L_BI kinetic = Lam^4(1 - sqrt(1-0)) = 0  for EVERY |A0|, however large.")
print("=> The BI kinetic places NO bound on the amplitude |A| (or |a_n|).")
print("VERDICT (B, BI kinetic): amplitude is UNBOUNDED by the Born-Infeld kinetic term.")

# ----------------------------------------------------------------------
# 4. V_sat — the actual amplitude term. Does IT cap |A|?
#    V_sat = mu^4 (1 - exp(-|A|^2/Astar^2))
# ----------------------------------------------------------------------
hr("4. V_sat = mu^4(1 - exp(-|A|^2/Astar^2)) — is THIS a hard amplitude cap?")

a, mu, Astar = sp.symbols('a mu A_* ', positive=True)     # a = |A|
Vsat = mu**4 * (1 - sp.exp(-a**2 / Astar**2))
Vp   = sp.simplify(sp.diff(Vsat, a))                       # restoring force -dV/da (magnitude dV/da)
print("V_sat(a)      =", Vsat)
print("lim_(a->oo) V_sat =", sp.limit(Vsat, a, sp.oo), " (BOUNDED -> mu^4: the ENERGY saturates)")
print("dV_sat/da     =", Vp)
# where is the restoring force maximal, and is it finite?
a_crit = sp.solve(sp.diff(Vp, a), a)
a_star_crit = [s for s in a_crit if s.is_real and s > 0][0]
Fmax = sp.simplify(Vp.subs(a, a_star_crit))
print(f"dV_sat/da is maximised at a = {sp.simplify(a_star_crit)} = A_*/sqrt(2)")
print(f"max restoring force  = {Fmax} = sqrt(2)/e^(1/2) * mu^4/A_*  (FINITE, bounded!)")
print("lim_(a->oo) dV_sat/da =", sp.limit(Vp, a, sp.oo), " (force -> 0: V_sat goes FLAT at large a)")
print()
print("Static uniform EOM with a source/drive J:  dV_sat/da = J.")
print("Because dV_sat/da is bounded by a finite maximum, any J exceeding it has NO")
print("bounded solution: |A| runs away past A_*.  => V_sat is a SOFT, bounded restoring")
print("force, NOT a hard cap.  It does NOT reinstate |a_n| <= 1.")

# numeric illustration: solve dV/da = J for a range of J
hr("4b. Numeric: solve dV_sat/da = J for |A| (mu=1, A_*=1); show the runaway past F_max")
muN, AsN = 1.0, 1.0
Fmax_num = np.sqrt(2) / np.sqrt(np.e) * muN**4 / AsN
print(f"F_max (mu=A_*=1) = {Fmax_num:.4f}")
def dV(a):    # dV/da at mu=A_*=1
    return muN**4 * (2 * a / AsN**2) * np.exp(-a**2 / AsN**2)
for J in [0.2, 0.5, 0.8, Fmax_num * 0.999, 0.90, 1.0]:
    # scan for a solution on the RISING branch (a < A_*/sqrt2)
    aa = np.linspace(1e-4, 6.0, 600000)
    resid = dV(aa) - J
    sign = np.sign(resid)
    roots = aa[:-1][np.diff(sign) != 0]
    tag = "solutions a=" + ", ".join(f"{rr:.3f}" for rr in roots) if roots.size else "NO bounded solution (runaway)"
    print(f"  J={J:.4f}:  {tag}")

# ----------------------------------------------------------------------
# 5. Energy-density claim: "T00 asymptotes to O(Lam^4+mu^4), capped w/o handwaving"
# ----------------------------------------------------------------------
hr("5. Is T00 (energy DENSITY) capped?  T00 = 2 L'(X)|d0 A|^2 - L  for L=L(X), X=|D A|^2")
# Consider a purely time-dependent uniform field: X = |d0 A|^2 = z, L = L_BI(z).
z = sp.symbols('z', positive=True)
L_z = Lam**4 * (1 - sp.sqrt(1 - z / Lam**4))
T00 = sp.simplify(2 * sp.diff(L_z, z) * z - L_z)   # d0A^2 = z here
print("T00(z) =", T00)
# numeric near-ceiling at Lam=1 (unambiguous): L bounded, T00 blows up positively
Lz1  = sp.lambdify(z, L_z.subs(Lam, 1), 'numpy')
T001 = sp.lambdify(z, T00.subs(Lam, 1), 'numpy')
for zi in [0.9, 0.99, 0.9999]:
    print(f"  z={zi:.4f}Lam^4 :  L_BI={float(Lz1(zi)):8.4f}   T00={float(T001(zi)):12.4f}")
print("lim_(z->Lam^4) L_BI -> Lam^4 (BOUNDED)  |  T00 -> +inf (energy DENSITY DIVERGES, not capped)")
print("=> Like std BI: the LAGRANGIAN is bounded by Lam^4, but the energy DENSITY is NOT.")
print("   Finiteness in real BI comes from the SOURCED momentum (finite self-energy),")
print("   not from a literal cap on T00.  'T00 is capped without handwaving' overstates it.")

hr("SUMMARY")
print("""
(A) FIELD-STRENGTH cap:  TRUE.  |D_mu A| <= Lam^2 forced by reality of the sqrt
    (standard Born-Infeld); leading expansion = (1/2)|D_mu A|^2, correct maximal-field
    structure. The BI ceiling caps the GRADIENT.

(B) AMPLITUDE cap:       the BI kinetic does NOT bound |A| or |a_n| (depends only on
    D_mu A; a uniform static field of any amplitude costs zero BI kinetic energy).
    Amplitude behaviour is governed by the SEPARATE V_sat, with its own scales (mu, A_*),
    NOT Lam.  And V_sat only SATURATES THE ENERGY (-> mu^4, flat): its restoring force is
    bounded (max = sqrt(2/e) mu^4/A_*), so it does NOT cap |A| and does NOT reinstate the
    hard |a_n| <= 1 it was introduced to replace.

CONFLATION: the reads-as "caps field strength at a ceiling Lam, so amplitudes saturate"
    fuses two different mechanisms with two different scales. The 'so' is a non-sequitur:
    capping the gradient does not cause amplitude saturation.

Secondary: (i) leading kinetic is (1/2)|D_mu A|^2 vs the §4 complex-scalar |D_mu A|^2
    (factor-2 convention, exact for a real field); (ii) '+V_sat' sign vs the usual -V
    potential convention; (iii) 'T00 capped without handwaving' overstates — the Lagrangian
    is bounded but the energy density is not (finiteness is the sourced-momentum self-energy).

VERDICT: PARTIAL (field strength genuinely capped by BI; 'amplitudes saturate' is V_sat's
    job, a soft/bounded cap, not the BI ceiling -- the two are conflated).
""")

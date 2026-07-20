#!/usr/bin/env python3
"""
Audit B — Law 5 "fixes the gravitational coupling K = 8pi".

Question: Is K = 8*pi genuinely DERIVED by the harmonic construction
(mode counting |D360|=24, the Sigma|a_n|^2 normalization, an internal
consistency / Bianchi condition), or is 8*pi simply the value MATCHED
to General Relativity so the weak-field limit reproduces Newton?

This script anchors the GROUND TRUTH (textbook linearized GR) BEFORE
interpreting the corpus claim:

  Part 1. Compute the linearized Einstein tensor G_tt for the standard
          static weak-field metric and show G_tt -> 2*nabla^2(Phi).
          (This is the coefficient "2" that half of 8*pi comes from.)
  Part 2. Newtonian/Poisson matching: demand the weak-field limit
          reproduce nabla^2(Phi) = 4*pi*G*rho, with a GENERIC coupling
          G_mu_nu = K * T_mu_nu, and SOLVE for K. Show K = 8*pi*G is
          FORCED by the matching (K=8pi in G=c=1 units).
  Part 3. Structural test: does anything in the harmonic tensor
          T^(A)_mu_nu = Sigma_{n in D360} |a_n|^2 h_mu_nu^(n) supply
          8*pi independently? Check whether |D360|=24, the Sigma|a_n|^2
          normalization, or the diagonal-of-R_mu_nu reduction produces
          the number 8*pi. (It does not: T^(A) only changes the SOURCE
          content, never the curvature<->source PROPORTIONALITY.)
  Part 4. Bianchi / conservation gate: G_mu_nu = K*T requires
          nabla^mu T_mu_nu = 0 (contracted Bianchi makes nabla^mu G=0 an
          identity). Is the mode-intensity T^(A) the conserved tensor?

No absolute paths; runnable as-is.
"""
import sympy as sp

print("=" * 70)
print("PART 1 — GROUND TRUTH: linearized Einstein tensor G_tt")
print("=" * 70)

# Coordinates (t, x, y, z); metric signature (-,+,+,+).
t, x, y, z = sp.symbols('t x y z', real=True)
coords = [t, x, y, z]
eps = sp.symbols('epsilon', positive=True)   # bookkeeping small parameter
Phi = sp.Function('Phi')(x, y, z)            # static Newtonian potential

# Standard static weak-field (Newtonian gauge) metric to linear order:
#   ds^2 = -(1+2 Phi) dt^2 + (1-2 Phi)(dx^2+dy^2+dz^2)
# Carry Phi with the small parameter eps so we can drop O(eps^2).
g = sp.diag(-(1 + 2*eps*Phi),
            (1 - 2*eps*Phi),
            (1 - 2*eps*Phi),
            (1 - 2*eps*Phi))
ginv = g.inv()

def lin(expr):
    """Linearize in eps: keep O(eps^1), drop O(eps^2)+."""
    return sp.series(sp.expand(expr), eps, 0, 2).removeO()

# Christoffel symbols  Gamma^a_bc
Gamma = [[[0]*4 for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            s = 0
            for d in range(4):
                s += ginv[a, d]*(sp.diff(g[d, b], coords[c])
                                 + sp.diff(g[d, c], coords[b])
                                 - sp.diff(g[b, c], coords[d]))
            Gamma[a][b][c] = lin(sp.Rational(1, 2)*s)

# Ricci tensor  R_bc = d_a Gamma^a_bc - d_c Gamma^a_ba + Gamma Gamma - Gamma Gamma
Ric = sp.zeros(4, 4)
for b in range(4):
    for c in range(4):
        term = 0
        for a in range(4):
            term += sp.diff(Gamma[a][b][c], coords[a])
            term -= sp.diff(Gamma[a][b][a], coords[c])
            for d in range(4):
                term += Gamma[a][a][d]*Gamma[d][b][c]
                term -= Gamma[a][c][d]*Gamma[d][b][a]
        Ric[b, c] = lin(term)

# Ricci scalar and Einstein tensor
Rs = lin(sum(ginv[i, j]*Ric[i, j] for i in range(4) for j in range(4)))
G = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        G[i, j] = lin(Ric[i, j] - sp.Rational(1, 2)*g[i, j]*Rs)

lap = (sp.Derivative(Phi, (x, 2)) + sp.Derivative(Phi, (y, 2))
       + sp.Derivative(Phi, (z, 2)))
G_tt = sp.simplify(G[0, 0])
print("G_tt (linearized)      =", G_tt)
# express as multiple of nabla^2 Phi
lap_val = sp.simplify(sp.diff(Phi, x, 2) + sp.diff(Phi, y, 2)
                      + sp.diff(Phi, z, 2))
coeff = sp.simplify(G_tt / (eps*lap_val))
print("nabla^2 Phi            =", lap_val)
print("G_tt / (eps * nabla^2 Phi) =", coeff, " -> G_tt = 2*nabla^2 Phi")
assert sp.simplify(coeff - 2) == 0, "expected G_tt = 2 nabla^2 Phi"
print("GROUND-TRUTH CHECK PASSED: G_tt = 2 * nabla^2(Phi).")

print()
print("=" * 70)
print("PART 2 — MATCHING: solve a GENERIC coupling K against Newton")
print("=" * 70)
K, Gnewton, rho = sp.symbols('K G rho', positive=True)
# Field equation, tt-component, generic coupling:  G_tt = K * T_tt,  T_tt = rho
# Ground truth from Part 1:  G_tt = 2 * nabla^2 Phi  (strip eps bookkeeping)
# So:   2 * nabla^2 Phi = K * rho.
# Newtonian target:        nabla^2 Phi = 4*pi*G*rho.
lap_sym = sp.symbols('nabla2Phi', real=True)
eq_field = sp.Eq(2*lap_sym, K*rho)                 # from linearized GR
eq_newton = sp.Eq(lap_sym, 4*sp.pi*Gnewton*rho)    # Poisson (target)
# Substitute Newton into the field equation and solve for K:
Ksol = sp.solve(eq_field.subs(lap_sym, 4*sp.pi*Gnewton*rho), K)[0]
print("linearized GR :  2*nabla^2Phi = K*rho")
print("Newton target :  nabla^2Phi   = 4*pi*G*rho")
print("=> K =", Ksol, "   (in G=c=1 units:  K =", Ksol.subs(Gnewton, 1), ")")
assert sp.simplify(Ksol - 8*sp.pi*Gnewton) == 0
print("MATCHING RESULT: K = 8*pi*G is FORCED by demanding the Newtonian limit.")
print("  The 8*pi = 2 (from linearized G_tt) x 4*pi (from Poisson/Newton).")
print("  NOTHING harmonic entered: only the two GR coefficients.")

print()
print("=" * 70)
print("PART 3 — STRUCTURAL TEST: does the harmonic tensor supply 8*pi?")
print("=" * 70)
# The harmonic tensor T^(A)_mu_nu = Sum_{n in D360} |a_n|^2 h_mu_nu^(n).
# Its tt-component is an energy density: T^(A)_tt = Sum |a_n|^2 h00^(n) = rho_eff.
# Replacing T_tt=rho by T^(A)_tt=rho_eff in Part 2 changes ONLY the source
# label; the proportionality K solves to the SAME 8*pi*G. Show it:
rho_eff = sp.symbols('rho_eff', positive=True)     # = Sum|a_n|^2 h00
Ksol_A = sp.solve(sp.Eq(2*lap_sym, K*rho_eff).subs(
    lap_sym, 4*sp.pi*Gnewton*rho_eff), K)[0]
print("With harmonic source T^(A)_tt = rho_eff = Sum|a_n|^2 h00^(n):")
print("   K =", Ksol_A, " -> identical 8*pi*G, independent of the source's makeup.")

# Divisor count: does |D360| = 24 (or any Sum over 24 modes) generate 8*pi?
D360 = [d for d in range(1, 361) if 360 % d == 0]
print("\n|D360| =", len(D360), "divisors:", D360)
print("Numerically:  8*pi =", float(8*sp.pi))
print("Candidate 'derivations' from mode counting, all MISS 8*pi(=25.13):")
cands = {
    "|D360|": len(D360),
    "2*|D360|": 2*len(D360),
    "|D360|/3": len(D360)/3,
    "sum(D360)/something": sum(D360),
}
for name, val in cands.items():
    print(f"   {name:>22} = {val}")
print("There is NO function of {24, Sigma|a_n|^2, the h^(n) weights} in the")
print("corpus that yields 8*pi. The number is imported from Einstein's eqn.")

print()
print("=" * 70)
print("PART 4 — BIANCHI / CONSERVATION GATE")
print("=" * 70)
print("Contracted Bianchi identity makes nabla^mu G_mu_nu = 0 an IDENTITY,")
print("so G_mu_nu = K*T is consistent ONLY if nabla^mu T_mu_nu = 0.")
print("Corpus status (EQUATIONS.md Reconciliations): the conserved, action-")
print("derived tensor is selection-rule.md sec.6 T_mu_nu; the mode-intensity")
print("T^(A)_mu_nu = Sum|a_n|^2 h^(n) is the DIAGONAL (n=m) reduction of the")
print("hand-authored R_mu_nu and is NOT shown conserved -- the two agree")
print("'only when phases decohere'. So the object Law 5 couples to gravity")
print("is not the one guaranteed to satisfy nabla^mu T=0.")
print()
print("VERDICT: K = 8*pi is MATCHED to GR (Newtonian limit), NOT derived from")
print("the harmonic construction; and the coupled tensor is not the conserved one.")

#!/usr/bin/env python3
"""
Audit F -- Is the selection-rule.md #6 "conserved harmonic tensor" T_mu_nu a
genuine Noether/Hilbert stress tensor, i.e. is d^mu T_mu_nu = 0 on-shell?

Ground truth: Noether's theorem. For a Lagrangian with NO explicit x-dependence,
the canonical/symmetric stress tensor is conserved on-shell (using the EOM).

Adversarial point under test: the penalty (lambda/2)||(I-P_D)A||^2 uses a FIXED
divisor-harmonic projector P_D. Does that fixed projector break spacetime
translation invariance and spoil d^mu T_mu_nu = 0?

Method (all symbolic, sympy), Minkowski 1+1, metric diag(+1,-1):
  Part 1  plain complex scalar  -- ANCHOR: derive T, apply KG, show div = 0.
  Part 2  two modes (allowed a, forbidden b w/ penalty mass), FREE/decoupled --
          show the penalty is x-independent (translation invariant) and that
          T^a and T^b are SEPARATELY conserved => the "sum over allowed n" tensor
          is conserved WITH the penalty present.
  Part 3  two modes with an UNWRAPPED cross-sector interaction (modes leak across
          P_D) -- show d^mu T^a_mu_nu = source != 0 while the FULL T is conserved.
  Part 4  [P_D, H] = 0 check -- diagonal P_D commutes with the free/number
          operator but NOT with a cross-sector coupling: the emergence criterion.

No absolute paths; run from repo root:  python3 calculations/conserved-tensor/conserved_tensor.py
"""

import sympy as sp

t, x = sp.symbols('t x', real=True)
m, lam, g = sp.symbols('m lambda g', real=True, positive=True)

# metric diag(+1,-1); d^mu T_{mu nu} = d_t T_{t nu} - d_x T_{x nu}
def lower_div(Ttn, Txn):
    """d^mu T_{mu nu} with mostly-minus metric = d_t T_{t nu} - d_x T_{x nu}."""
    return sp.diff(Ttn, t) - sp.diff(Txn, x)

def dd(f, a, b):
    return sp.diff(f, a, b)

def box(f):
    """d'Alembertian d_t^2 - d_x^2."""
    return dd(f, t, t) - dd(f, x, x)


def stress_complex(phi, phic, mass2):
    """Symmetric stress tensor of a single complex scalar with mass^2 = mass2.
       L = d_t phic d_t phi - d_x phic d_x phi - mass2 * phic*phi
       T_{mu nu} = d_mu phic d_nu phi + d_nu phic d_mu phi - eta_{mu nu} L
       returns dict of the four lower-index components.
    """
    L = (sp.diff(phic, t)*sp.diff(phi, t)
         - sp.diff(phic, x)*sp.diff(phi, x)
         - mass2*phic*phi)
    def dmu(f):  # lower-index derivatives (d_t, d_x)
        return [sp.diff(f, t), sp.diff(f, x)]
    dp, dpc = dmu(phi), dmu(phic)
    eta = sp.diag(1, -1)
    T = {}
    for a in range(2):
        for b in range(2):
            T[(a, b)] = dpc[a]*dp[b] + dpc[b]*dp[a] - eta[a, b]*L
    return T, L


def apply_KG(expr, phi, phic, mass2):
    """On-shell substitution: box(phi) = -mass2*phi  (and conjugate).
       i.e. phi_tt = phi_xx - mass2*phi."""
    return expr.subs({
        dd(phi, t, t): dd(phi, x, x) - mass2*phi,
        dd(phic, t, t): dd(phic, x, x) - mass2*phic,
    })


print("="*74)
print("PART 1  Ground truth -- plain complex scalar (Noether anchor)")
print("="*74)
phi = sp.Function('phi')(t, x)
phic = sp.Function('phibar')(t, x)   # treated as independent field (phi*)
T, L = stress_complex(phi, phic, m**2)

for nu, name in [(0, 't'), (1, 'x')]:
    div = lower_div(T[(0, nu)], T[(1, nu)])        # off-shell divergence
    div_onshell = sp.simplify(apply_KG(sp.expand(div), phi, phic, m**2))
    print(f"  nu={name}:  d^mu T_mu_nu  (off-shell) has {sp.count_ops(sp.expand(div))} ops"
          f"  ->  ON-SHELL (KG applied) = {div_onshell}")
anchor_ok = all(
    sp.simplify(apply_KG(sp.expand(lower_div(T[(0, nu)], T[(1, nu)])), phi, phic, m**2)) == 0
    for nu in (0, 1))
print(f"  ANCHOR: d^mu T_mu_nu = 0 on-shell for a translation-invariant L ?  {anchor_ok}")


print()
print("="*74)
print("PART 2  Two modes, FREE/decoupled -- allowed a (mass m) + forbidden b")
print("        (penalty gives b an effective mass^2 = m^2 + lambda)")
print("="*74)
a  = sp.Function('a')(t, x)
ac = sp.Function('abar')(t, x)
b  = sp.Function('b')(t, x)
bc = sp.Function('bbar')(t, x)

# penalty term of the corpus action, in modes: (lambda/2)||(I-P_D)A||^2 = (lambda/2)*sum_{n not in D}|a_n|^2
# here the single forbidden mode is b, so penalty density = (lambda/2)*bc*b  -- a POTENTIAL (no d_x, no explicit x)
penalty = (lam/2)*bc*b
print("  penalty density (lambda/2)|b|^2 :  explicit x-derivative =",
      sp.diff(penalty, x) - (sp.diff(bc, x)*(lam/2)*b + (lam/2)*bc*sp.diff(b, x)))
print("    -> it depends on the FIELD b(t,x) only, with NO explicit x and NO derivatives:")
print("       a potential/mass-like term. Constant lambda => Lagrangian has no explicit x")
print("       => spacetime translation invariance intact (Noether hypothesis holds).")

# allowed-sector tensor T^a (this is exactly selection-rule.md #6: sum over n in D only)
Ta, La = stress_complex(a, ac, m**2)
# forbidden-sector tensor T^b, with penalty-shifted mass^2 = m^2 + lambda
Tb, Lb = stress_complex(b, bc, m**2 + lam)

Ta_ok = all(sp.simplify(apply_KG(sp.expand(lower_div(Ta[(0, nu)], Ta[(1, nu)])), a, ac, m**2)) == 0
            for nu in (0, 1))
Tb_ok = all(sp.simplify(apply_KG(sp.expand(lower_div(Tb[(0, nu)], Tb[(1, nu)])), b, bc, m**2 + lam)) == 0
            for nu in (0, 1))
print(f"  d^mu T^a_mu_nu = 0 on-shell (allowed sector, KG mass m)            ?  {Ta_ok}")
print(f"  d^mu T^b_mu_nu = 0 on-shell (forbidden sector, penalty mass m^2+lam)?  {Tb_ok}")
print(f"  => sum-over-ALLOWED tensor (the #6 form) is SEPARATELY conserved,")
print(f"     WITH the penalty present, because the forbidden sector decouples.")
print(f"     The penalty does NOT break conservation and does NOT break translation invariance.")


print()
print("="*74)
print("PART 3  Two modes with an UNWRAPPED cross-sector interaction")
print("        V = g*(abar*b + bbar*a)  -- momentum LEAKS across P_D")
print("="*74)
# Interaction couples allowed a <-> forbidden b. This is what happens when the
# nonlinear vertex is NOT wrapped in P_D (corpus prescribes wrapping; here we break it).
# EOM from L_full = |da|^2 - m^2|a|^2 + |db|^2 - (m^2+lam)|b|^2 - V :
#   box(a) = -m^2 a - g b      (dV/dabar = g b)
#   box(b) = -(m^2+lam) b - g a
def apply_EOM_coupled(expr):
    return expr.subs({
        dd(a, t, t):  dd(a, x, x) - m**2*a - g*b,
        dd(ac, t, t): dd(ac, x, x) - m**2*ac - g*bc,
        dd(b, t, t):  dd(b, x, x) - (m**2 + lam)*b - g*a,
        dd(bc, t, t): dd(bc, x, x) - (m**2 + lam)*bc - g*ac,
    })

# allowed-sector-only tensor (exactly the #6 "sum over n in D" prescription, unchanged form)
diva = [sp.simplify(apply_EOM_coupled(sp.expand(lower_div(Ta[(0, nu)], Ta[(1, nu)]))))
        for nu in (0, 1)]
print("  d^mu T^a_mu_nu on-shell, nu=t :", diva[0])
print("  d^mu T^a_mu_nu on-shell, nu=x :", diva[1])
allowed_leaks = any(d != 0 for d in diva)
print(f"  => sum-over-ALLOWED tensor NOT conserved when modes leak: div = source(g) != 0 ?  {allowed_leaks}")

# Now the FULL, honest tensor: T^a + T^b + interaction piece -eta_{mu nu} * (-V) ... build full T and check.
# T_full_{mu nu} = (a-kinetic sym) + (b-kinetic sym) - eta_{mu nu} L_full, with L_full including -V.
Lfull = (sp.diff(ac, t)*sp.diff(a, t) - sp.diff(ac, x)*sp.diff(a, x) - m**2*ac*a
         + sp.diff(bc, t)*sp.diff(b, t) - sp.diff(bc, x)*sp.diff(b, x) - (m**2+lam)*bc*b
         - g*(ac*b + bc*a))
def Tfull(mu, nu):
    da  = [sp.diff(a, t), sp.diff(a, x)]
    dac = [sp.diff(ac, t), sp.diff(ac, x)]
    db  = [sp.diff(b, t), sp.diff(b, x)]
    dbc = [sp.diff(bc, t), sp.diff(bc, x)]
    eta = sp.diag(1, -1)
    return (dac[mu]*da[nu] + dac[nu]*da[mu]
            + dbc[mu]*db[nu] + dbc[nu]*db[mu]
            - eta[mu, nu]*Lfull)
divfull = [sp.simplify(apply_EOM_coupled(sp.expand(lower_div(Tfull(0, nu), Tfull(1, nu)))))
           for nu in (0, 1)]
print("  d^mu T^FULL_mu_nu on-shell, nu=t :", divfull[0])
print("  d^mu T^FULL_mu_nu on-shell, nu=x :", divfull[1])
full_ok = all(d == 0 for d in divfull)
print(f"  => the FULL tensor (all modes + interaction) IS conserved ?  {full_ok}")
print("     Conservation requires the full spectrum; truncating to n in D drops the")
print("     leakage source -- unless the interaction never crosses P_D.")


print()
print("="*74)
print("PART 4  The emergence criterion  [P_D, H] = 0  is exactly the condition")
print("="*74)
# 3-mode toy Hilbert space: modes indexed [allowed, allowed, forbidden].
# P_D projects onto allowed subspace.
P_D = sp.diag(1, 1, 0)
N   = sp.diag(1, 2, 7)   # number operator (harmonic index) -- the free/translation generator, diagonal
# free / projector-closed context: H diagonal (each mode its own energy) or block-diagonal within sectors
H_free = sp.diag(sp.Symbol('E1'), sp.Symbol('E2'), sp.Symbol('E3'))
comm_free = sp.simplify(P_D*H_free - H_free*P_D)
comm_N    = sp.simplify(P_D*N - N*P_D)
print("  [P_D, N] (number/translation generator, diagonal) =")
print("   ", comm_N.tolist(), " -> zero: P_D commutes with the translation generator.")
print("  [P_D, H_free] (decoupled context) =")
print("   ", comm_free.tolist(), " -> zero: allowed sector conserved.")
# cross-sector coupling: off-diagonal element linking an allowed mode (index 1) to forbidden (index 2)
H_leak = sp.Matrix([[sp.Symbol('E1'), 0, 0],
                    [0, sp.Symbol('E2'), g],
                    [0, g, sp.Symbol('E3')]])
comm_leak = sp.simplify(P_D*H_leak - H_leak*P_D)
print("  [P_D, H_leak] (allowed<->forbidden coupling g) =")
print("   ", comm_leak.tolist())
leak_noncommute = comm_leak != sp.zeros(3, 3)
print(f"  -> nonzero when g != 0 ?  {leak_noncommute}  ==> [P_D,H] != 0 <=> allowed tensor leaks.")

print()
print("="*74)
print("SUMMARY")
print("="*74)
print(f"  P1 Noether anchor (plain scalar) conserved on-shell ......... {anchor_ok}")
print(f"  P2 penalty is x-independent, forbidden sector decouples,")
print(f"     allowed-only tensor conserved WITH penalty ............... {Ta_ok and Tb_ok}")
print(f"  P3 with cross-sector leak: allowed-only NOT conserved ....... {allowed_leaks}")
print(f"     full tensor (all modes) conserved ....................... {full_ok}")
print(f"  P4 conservation of allowed tensor  <=>  [P_D,H]=0 (emergence) {leak_noncommute}")
print()
print("  VERDICT: CONDITIONALLY CONSERVED.")
print("   * The fixed projector penalty does NOT break translation invariance")
print("     (it is a potential/mass term, no explicit x); the FULL Noether tensor")
print("     is conserved on-shell WITH the penalty.")
print("   * The #6 'sum over n in D' tensor is conserved iff the allowed and")
print("     forbidden sectors do not exchange momentum, i.e. iff [P_D,H]=0 --")
print("     which holds for the free theory and for the corpus's own")
print("     projector-wrapped interactions U[P_D A], and FAILS for any unwrapped")
print("     cross-sector coupling. The claim is right for the theory as built,")
print("     but 'conserved on-shell' is stated unconditionally where it is")
print("     conditional on P_D-closure -- the same [P_D,H]=0 the emergence pivot flagged.")

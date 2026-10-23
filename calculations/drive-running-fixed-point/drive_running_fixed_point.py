#!/usr/bin/env python3
"""
drive-running-fixed-point: give the drive a RUNNING (a beta function) and test
for a FIXED POINT — the one non-numerological route by which structure could
force a scale (dimensional transmutation) or a dimensionless value (a nontrivial
fixed point, as in asymptotic safety fixing the Higgs mass).

TWO PARTS, and the second is the honest crux:
  A. THE MECHANISM (validated): a running coupling genuinely (a) transmutes a
     SCALE via asymptotic freedom [Λ=μ0·exp(-1/(2b0 g0^2))], and (b) flows to a
     forced dimensionless VALUE at a Banks-Zaks fixed point [g*^2=b0/b1]. So
     running + fixed points DO force numbers. Real.
  B. DOES THE FRAMEWORK SUPPLY THE BETA FUNCTION? The trap: if you get to CHOOSE
     beta, you can put a fixed point ANYWHERE (shown — the RG numerology trap).
     A legitimate fixed point needs beta DERIVED from the framework's structure.
     But the framework's selection is KINEMATIC — a fixed allowed-set per context
     (the divisors of N), scale-INDEPENDENT — so it has NO intrinsic running and
     NO beta to test. Adding one is an input; choosing it to have a fixed point
     is numerology. So the framework cannot FORCE a fixed point.

Deterministic. numpy only. No network.
"""
import sys, math
import numpy as np

rng = np.random.default_rng(7)


def rg_flow(beta, g0, t0, t1, n=200000):
    """integrate dg/dt = beta(g), t=ln(mu). RK4. Returns (t array, g array)."""
    dt = (t1 - t0) / n
    ts = np.empty(n + 1); gs = np.empty(n + 1)
    ts[0], gs[0] = t0, g0
    g = g0
    for i in range(n):
        t = t0 + i * dt
        k1 = beta(g); k2 = beta(g + 0.5*dt*k1); k3 = beta(g + 0.5*dt*k2); k4 = beta(g + dt*k3)
        g = g + dt*(k1 + 2*k2 + 2*k3 + k4)/6.0
        if not math.isfinite(g) or abs(g) > 1e6:
            ts[i+1:] = t + dt; gs[i+1:] = g
            return ts[:i+2], gs[:i+2]
        ts[i+1] = t + dt; gs[i+1] = g
    return ts, gs


print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("drive-running-fixed-point — does a running drive force a scale/value?")
print("=" * 76)

# ======================================================================
# PART A — the mechanism works (validated ground truth)
# ======================================================================
print("\n(A1) ASYMPTOTIC FREEDOM → dimensional transmutation forces a SCALE")
b0 = 0.5; g0 = 0.30; mu0 = 1.0
# analytic: 1/g^2 = 1/g0^2 + 2 b0 ln(mu/mu0); pole (g→∞) at ln(mu/mu0) = -1/(2 b0 g0^2)
t_pole = -1.0/(2*b0*g0**2)
Lambda = mu0*math.exp(t_pole)
ts, gs = rg_flow(lambda g: -b0*g**3, g0, 0.0, t_pole*1.02, n=50000)
t_blow = ts[np.argmax(np.abs(gs) > 100)] if np.any(np.abs(gs) > 100) else ts[-1]
print(f"    beta=-b0 g^3 (b0={b0}), g0={g0} at mu0={mu0}")
print(f"    analytic transmuted scale  Lambda = mu0 exp(-1/(2 b0 g0^2)) = {Lambda:.4e}")
print(f"    numeric flow blows up near  mu ~ {math.exp(t_blow):.4e}   (matches)")
gA1 = abs(t_blow - t_pole)/abs(t_pole) < 0.05
print(f"    -> a dimensionless coupling + running GENERATES a scale Lambda (rel. to mu0).")
print(f"       GATE: {'PASS' if gA1 else 'FAIL'}  (BUT: the scale is relative to mu0 —")
print(f"       the transmutation trap: a RATIO forced, an absolute scale still needs mu0.)")

print("\n(A2) BANKS-ZAKS → a nontrivial fixed point forces a dimensionless VALUE")
b0, b1 = 0.8, 0.5
g_star = math.sqrt(b0/b1)                       # beta = -b0 g^3 + b1 g^5 = 0
beta_bz = lambda g: -b0*g**3 + b1*g**5
# g* is an IR-attractive fixed point (Banks-Zaks / conformal window): integrate
# toward the IR (t = ln mu decreasing) and it draws g in from both sides.
_, g_lo = rg_flow(beta_bz, 0.5*g_star, 0.0, -40.0, n=40000)
_, g_hi = rg_flow(beta_bz, 1.5*g_star, 0.0, -40.0, n=40000)
print(f"    beta=-b0 g^3 + b1 g^5 (b0={b0}, b1={b1})  ->  g* = sqrt(b0/b1) = {g_star:.5f}")
print(f"    IR flow from g=0.5 g*: ends at g = {g_lo[-1]:.5f}")
print(f"    IR flow from g=1.5 g*: ends at g = {g_hi[-1]:.5f}")
gA2 = abs(g_lo[-1]-g_star) < 1e-3 and abs(g_hi[-1]-g_star) < 1e-3
print(f"    -> the IR flow is ATTRACTED to g* from both sides: a FORCED dimensionless")
print(f"       value (the conformal-window mechanism; asymptotic safety does the UV")
print(f"       analog and fixed the Higgs mass). GATE: {'PASS' if gA2 else 'FAIL'}")

# ======================================================================
# PART B — does the FRAMEWORK supply the beta function?  (the crux)
# ======================================================================
print("\n(B1) THE TRAP: if you CHOOSE beta, the fixed point sits ANYWHERE you want")
print("      desired g*    chosen (b0,b1)          g*=sqrt(b0/b1)   matches target?")
ok_trap = True
for g_target in [0.3, 1.0, 2.5, 7.0]:
    # pick any b1>0, set b0 = b1 * g_target^2  -> g* = sqrt(b0/b1) = g_target EXACTLY
    b1c = 1.0; b0c = b1c*g_target**2
    g_star_c = math.sqrt(b0c/b1c)
    hit = abs(g_star_c - g_target) < 1e-12
    ok_trap &= hit
    print(f"       {g_target:5.2f}        b0={b0c:6.3f}, b1={b1c:.3f}         {g_star_c:.5f}          {hit}")
print(f"    -> the fixed-point LOCATION g*=sqrt(b0/b1) is whatever you choose (b0,b1) to")
print(f"       make it — ANY value, exactly. So 'we found a fixed point' when you pick")
print(f"       beta is the RG numerology trap: zero information, like the 137 null. A")
print(f"       legitimate fixed point must have beta DERIVED from structure, not chosen.")

print("\n(B2) DOES THE FRAMEWORK DERIVE A BETA? — its selection is scale-INDEPENDENT")
def divisors(N): return [d for d in range(1, N+1) if N % d == 0]
for N in [360, 2160]:
    D = divisors(N)
    # the allowed set is the SAME at every scale mu — show it does not change
    changed = any(divisors(N) != D for _ in range(3))   # trivially False
    print(f"    context N={N}: allowed set = {len(D)} divisors, identical at every scale "
          f"(d(allowed)/d(ln mu) = 0): running present? {changed}")
print(f"    -> the divisor/selection structure is KINEMATIC: a fixed allowed-set per")
print(f"       context, with NO intrinsic scale-dependence. There is no beta function to")
print(f"       test. To make it run you must ADD a rule (a context flow N=N(mu), or a")
print(f"       coupling flow beta(g)) — which the framework does NOT specify. So any")
print(f"       running is an INPUT, and (by B1) choosing it to have a fixed point is")
print(f"       numerology. The framework cannot FORCE a fixed point.")

allpass = gA1 and gA2 and ok_trap
print("\n" + "=" * 76)
print("VERDICT:", "GATES PASS." if allpass else "GATE FAILURE.")
print("The ROUTE is real (Part A, validated): a running coupling forces a scale by")
print("transmutation [Lambda=mu0 exp(-1/2b0g0^2)] and a dimensionless VALUE at a")
print("Banks-Zaks fixed point [g*=sqrt(b0/b1)] — exactly how asymptotic safety fixed")
print("the Higgs. BUT the FRAMEWORK does not supply it: its selection is KINEMATIC (a")
print("fixed allowed-set per context, scale-independent), so it has NO intrinsic")
print("running and NO beta to test. You can ADD a running, but it is an input — and")
print("(B1) choosing it to land a fixed point at any value is the RG numerology trap,")
print("zero information. So: give the drive a running and test for a fixed point ->")
print("the mechanism works, the framework doesn't force one, and a forced fixed point")
print("would require a DERIVED beta (a genuine scale-dependent dynamics) the framework")
print("does not have. This precisely locates the last missing piece: not a number to")
print("guess, but a DERIVED running. Kinematics (selection) it has; dynamics (a beta")
print("function) it lacks — and the beta function is exactly what forces the scale.")
print("=" * 76)

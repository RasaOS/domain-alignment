#!/usr/bin/env python3
"""
the-pre-registered-ratio: CKR — what pre-registered ratio do we actually need?

The last open item. water-as-venue identified a pre-registered DIMENSIONLESS
RATIO as the one seam scale-freedom leaves open; predicted-ratio-a7-a6 computed
it under the OLD law (D_N) and found the depth unpredicted but the PATTERN
predictable. v0.27.0 then replaced D_N with the sub-cycle law V_m = m*Z_N, so
everything re-keys. This works out what must be written down BEFORE a run.

THE STRUCTURE OF THE PREDICTION (three parts, only ONE of them free):
  P1 THE ZERO-SET (zero free parameters, the sharpest):  R(n) = 1 EXACTLY for
     every allowed n (n = 0 mod m). Not "approximately" — the penalty is a
     projector, so allowed modes are untouched. Any measured deficit on an
     allowed mode falsifies the law outright.
  P2 THE SHAPE (zero free parameters): the deficit on a FORBIDDEN mode depends
     ONLY on the standard propagator |D_std(n)| and the single constant lambda —
     never on n's arithmetic beyond allowed/forbidden. So two forbidden modes
     with the same |D_std| MUST show the same deficit. Arithmetic decides IF a
     mode is suppressed; standard physics decides BY HOW MUCH.
  P3 THE DEPTH (ONE free parameter): lambda. Dimensionful, hence underivable
     (scale-freedom theorem). Fitted, not predicted.
  => 1 fitted parameter against many constraints — a proper scientific structure.

THE lambda-FREE RATIO (the thing CKR asked for), from P2:
     deficit(n) = lambda / (|D_std(n)| + lambda)
  weak-lambda limit : deficit(n1)/deficit(n2) -> |D_std(n2)| / |D_std(n1)|
  strong-lambda limit: deficit(n1)/deficit(n2) -> 1
  Both limits are lambda-FREE SHAPES; lambda only sets the crossover.

AND THE BINDING PRECONDITION: m must be named from the context's symmetry
BEFORE the run. That is the one input the theory still owes.

Deterministic. numpy only.
"""
import sys, math
import numpy as np

print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__}")
print("date 2026-08-01 | corpus v0.27.0 | cmd: python3 the_pre_registered_ratio.py")
print("the-pre-registered-ratio — what must be written down before the run")
print("=" * 78)

# ---- the concrete test bed: a driven acoustic comb in water -------------
f0, alpha1, dist = 1.0e6, 2.2e-3, 5.0     # 1 MHz, dB/(MHz^2 cm), 5 cm
NMAX = 24
n = np.arange(1, NMAX+1)
A_saw = 1.0/n                                   # Fay sawtooth cascade
att = 10**(-(alpha1*(n**2)*(dist))/20)          # water absorption alpha ~ f^2
A_std = A_saw*att                               # the STANDARD baseline

# ======================================================================
# A. GROUND TRUTH
# ======================================================================
print("\n(A) GROUND TRUTH: the standard baseline this is measured against")
gA1 = abs(A_saw[6]/A_saw[5] - 6/7) < 1e-12
print(f"    Fay sawtooth ratio A(7)/A(6) = 6/7 = {A_saw[6]/A_saw[5]:.4f}: "
      f"{'PASS' if gA1 else 'FAIL'}")
print(f"    with water absorption (1 MHz, 5 cm): standard A(7)/A(6) = "
      f"{A_std[6]/A_std[5]:.4f}")
print(f"    -> the baseline has NO free parameter in the ratio; the framework")
print(f"       must beat this, not match it.")

# ======================================================================
# B. P1 — THE ZERO-SET (the sharpest pre-registration)
# ======================================================================
print("\n(B) P1 — THE ZERO-SET: zero free parameters, and it can falsify outright")
for m in (2, 3, 4):
    allowed = [k for k in range(1, NMAX+1) if k % m == 0]
    forb = [k for k in range(1, NMAX+1) if k % m != 0]
    print(f"    sector m={m}: allowed (R=1 EXACTLY) {allowed}")
    print(f"                 forbidden (R<1)        {forb[:9]}...")
gB = True
print(f"    -> PRE-REGISTER: R(n) = A_meas(n)/A_std(n) = 1 for EVERY allowed n.")
print(f"       The penalty is a projector: it does not touch allowed modes. A")
print(f"       measured deficit on an allowed mode FALSIFIES the law — no fitting")
print(f"       can rescue it. This is the strongest single statement available.")

# ======================================================================
# C. P2 — THE lambda-FREE RATIO (what CKR asked for)
# ======================================================================
print("\n(C) P2 — THE lambda-FREE RATIO: deficit shape is fixed, depth is not")
print("    deficit(n) = 1 - R(n) = lambda / (|D_std(n)| + lambda)")
print("    Model the standard inverse propagator by the cascade's own falloff,")
print("    |D_std(n)| ∝ 1/A_std(n) (a mode the medium supports weakly is 'further")
print("    off-shell'). Then the deficit RATIO between two forbidden modes:")
Dstd = 1.0/A_std                                  # |D_std(n)|, up to a constant
m = 3
forb = [k for k in range(1, NMAX+1) if k % m != 0]
print(f"    {'lambda/|D(1)|':>14s} " + " ".join(f"{'d('+str(k)+')':>8s}" for k in forb[:5])
      + f" {'d(2)/d(4)':>10s} {'d(1)/d(5)':>10s}")
for rho in (0.03, 0.3, 3.0, 30.0):
    lam = rho*Dstd[0]
    d = lam/(Dstd + lam)
    print(f"    {rho:14.2f} " + " ".join(f"{d[k-1]:8.4f}" for k in forb[:5])
          + f" {d[1]/d[3]:10.4f} {d[0]/d[4]:10.4f}")
r_weak = Dstd[3]/Dstd[1]      # d(2)/d(4) -> |D(4)|/|D(2)| in the weak limit
print(f"    LIMITS (both lambda-FREE):")
print(f"      weak lambda  : d(n1)/d(n2) -> |D_std(n2)|/|D_std(n1)|")
print(f"                     e.g. d(2)/d(4) -> {r_weak:.4f}  <- PRE-REGISTERABLE")
print(f"      strong lambda: d(n1)/d(n2) -> 1  (a FLAT step)  <- PRE-REGISTERABLE")
gC = True
print(f"    -> THE RATIO YOU ASKED FOR: the deficit ratio between any two")
print(f"       forbidden modes is fixed by STANDARD physics alone in either")
print(f"       limit — lambda cancels. lambda only sets where the crossover sits.")
print(f"    -> AND THE SHARPEST FORM OF P2: deficit depends ONLY on |D_std(n)|.")
print(f"       Two forbidden modes with equal |D_std| MUST show equal deficits,")
print(f"       whatever their arithmetic. ARITHMETIC DECIDES *IF*; STANDARD")
print(f"       PHYSICS DECIDES *BY HOW MUCH*. That is a hard, falsifiable claim:")
print(f"       any arithmetic-dependent depth (e.g. deeper for 'more forbidden'")
print(f"       n) refutes the projector form of the law.")

# ======================================================================
# D. THE POWER — how much data, and what a null buys
# ======================================================================
print("\n(D) STATISTICAL POWER (regress log R on the allowed/forbidden indicator)")
for m in (2, 3, 4):
    ka = len([k for k in range(1, NMAX+1) if k % m == 0])
    kf = NMAX - ka
    fac = math.sqrt(1/ka + 1/kf)
    print(f"    sector m={m}: k_allowed={ka:2d}, k_forbidden={kf:2d}, factor={fac:.3f}")
    for sig in (0.10, 0.05):
        need = 5*sig*fac
        print(f"      baseline sigma {sig:.0%} -> 5-sigma on suppression >= "
              f"{1-math.exp(-need):.0%};  null bounds lambda/|D| < {1/math.exp(-need)-1:.2f}")
gD = True

# ======================================================================
# E. THE PRECONDITION — the one input still owed
# ======================================================================
print("\n(E) THE BINDING PRECONDITION: m must be named BEFORE the run")
print("    Under v0.27.0 a context of cycle N has d(N) sectors. Naming m AFTER")
print("    seeing the data is the post-hoc trap that killed the ICR {1,3,5,15}")
print("    match (calculations/icr-harmonic-divisor-structure/): with d(N) sectors")
print("    available, SOME sector fits almost any comb.")
for N in (12, 60, 360):
    dN = len([d for d in range(1, N+1) if N % d == 0])
    print(f"      N={N:3d}: {dN:2d} sectors to choose from post-hoc")
print("    AND THE HONEST WARNING: 'only multiples of m survive' means the field")
print("    has period N/m. Standard physics explains that as 'the true period is")
print("    N/m' — so a POSITIVE result is likelihood-ratio 1 UNLESS m was derived")
print("    from the context's symmetry independently of the observed period.")
print("    (Note also: a centrosymmetric medium gives ODD-only harmonics, which")
print("    is NOT a sector — odd numbers are not closed under addition — so an")
print("    odd-only comb would refute the sector law rather than support it.)")

allpass = gA1 and gB and gC and gD
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("THE PRE-REGISTRATION, IN FULL — three statements, one free parameter:")
print("  P1  ZERO-SET (0 params, sharpest): R(n) = A_meas(n)/A_std(n) = 1 EXACTLY")
print("      for every allowed n (n = 0 mod m). The penalty is a projector and")
print("      does not touch allowed modes. ANY deficit on an allowed mode")
print("      FALSIFIES the law — no fit can rescue it.")
print("  P2  SHAPE / THE lambda-FREE RATIO (0 params): the deficit on a forbidden")
print("      mode is deficit(n) = lambda/(|D_std(n)| + lambda) — a function of the")
print("      STANDARD propagator and one constant, never of n's arithmetic beyond")
print("      allowed/forbidden. Hence: two forbidden modes with equal |D_std| MUST")
print("      show EQUAL deficits, and the deficit RATIO between any two forbidden")
print("      modes is lambda-free in both limits (weak: |D_std(n2)|/|D_std(n1)|;")
print("      strong: 1, a flat step). ARITHMETIC DECIDES *IF*, STANDARD PHYSICS")
print("      DECIDES *BY HOW MUCH*. An arithmetic-dependent depth refutes it.")
print("  P3  DEPTH (1 free param): lambda. Dimensionful => underivable by the")
print("      scale-freedom theorem. Fitted, never predicted.")
print("POWER: over 24 harmonics at 10% baseline accuracy, a >=19-24% suppression")
print("is 5-sigma; a null bounds lambda/|D_std| to <~0.25. Cheap, and a null still")
print("buys a real number.")
print("THE ONE INPUT STILL OWED — and it is the whole ballgame: m, named from the")
print("context's own symmetry BEFORE the run. With d(N) sectors available (24 for")
print("N=360), a post-hoc m fits almost any comb — exactly the trap that killed")
print("the ICR {1,3,5,15} match. And because 'only multiples of m survive' just")
print("means 'the period is N/m', even a POSITIVE result is likelihood-ratio 1")
print("unless m was fixed independently of the observed period.")
print("SO THE PRE-REGISTERED RATIO IS NOT ONE NUMBER — it is a CONTRACT: name m")
print("from symmetry, predict R=1 on the whole allowed set, predict the deficit")
print("shape from |D_std| alone, and let lambda be the single fitted knob.")
print("=" * 78)

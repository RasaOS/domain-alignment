#!/usr/bin/env python3
"""
can-structure-force-scale: CKR's question — there is a 'too small' (floor) and a
'too big' (ceiling); two known numbers. Can the SELECTION structure FORCE the
scale from them? And is reverse-engineering the value (hard-input, then derive)
legitimate?

Four parts:
  A. THE PHYSICAL floor & ceiling — Planck length l_P (floor) and Hubble length
     L_H (ceiling). Their ratio N ~ 10^61, N^2 ~ 10^122 = the cosmological-
     constant problem. Both are BUILT from dimensionful constants (inputs).
  B. THE STRUCTURAL floor & ceiling — the divisor lattice has floor 1 and
     ceiling N, ratio N — but N is the CONTEXT choice, not forced; and turning
     the dimensionless range into a physical scale needs a physical anchor
     (a second input). So structure gives a bounded RANGE, not its SIZE or SCALE.
  C. THE REVERSE-ENGINEER NULL — hard-inputting 10^61 and finding a simple
     expression that hits it carries ~zero information (exponents are cheap;
     the 137 look-elsewhere null, at cosmic scale, is even more decisive).
  D. THE ONE HONEST FORCING ROUTE — a self-consistency / FIXED-POINT + RUNNING
     (dimensional transmutation: Lambda_QCD from a dimensionless coupling).
     Demonstrated with a toy beta function. The framework has SELECTION but no
     RUNNING, so it cannot transmute — that is the concrete missing ingredient.

Deterministic. numpy only. No network.
"""
import sys, math
import numpy as np

# fundamental constants (SI, CODATA)
HBAR = 1.054571817e-34
G = 6.67430e-11
C = 2.99792458e8
MPC = 3.0856775815e22
H0 = 67.4e3 / MPC                       # Hubble constant in 1/s (Planck 2018-ish)
PHI = (1 + 5 ** 0.5) / 2

print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("can-structure-force-scale — floor, ceiling, and whether structure forces it")
print("=" * 76)

# ---- A. the PHYSICAL floor & ceiling ---------------------------------------
lP = math.sqrt(HBAR * G / C**3)         # Planck length (floor)
LH = C / H0                             # Hubble length (ceiling)
N = LH / lP
print("\n(A) THE PHYSICAL FLOOR & CEILING (two real numbers)")
print(f"    floor   l_P = √(ℏG/c³) = {lP:.4e} m   (known 1.616e-35)")
print(f"    ceiling L_H = c/H₀     = {LH:.4e} m   (known ~1.37e26)")
print(f"    ratio   N = L_H/l_P    = {N:.3e}   (~10^{math.log10(N):.1f})")
print(f"    N²                     = {N**2:.3e}   (~10^{2*math.log10(N):.1f})")
lam_planck = 1.0 / N**2
print(f"    Λ in Planck units ~ 1/N² = {lam_planck:.2e}   (observed Λl_P² ~ 1e-122)")
gateA = abs(lP - 1.616255e-35) / 1.616255e-35 < 0.01 and 60 < math.log10(N) < 62
print(f"    -> floor & ceiling are REAL — but both BUILT from ℏ,G,c,H₀ (inputs).")
print(f"       Their ratio N~10^61 (N²~10^122) IS the cosmological-constant / ")
print(f"       hierarchy problem — the deepest UNSOLVED scale puzzle. GATE: "
      f"{'PASS' if gateA else 'FAIL'}")

# ---- B. the STRUCTURAL floor & ceiling (divisor lattice) -------------------
print("\n(B) THE STRUCTURAL FLOOR & CEILING (divisor lattice D_N)")
for Nc in [360, 2160, 5040]:
    divs = [d for d in range(1, Nc + 1) if Nc % d == 0]
    print(f"    context N={Nc:5d}:  floor=min divisor={divs[0]}, ceiling=max={divs[-1]},"
          f"  dimensionless ratio = {divs[-1]//divs[0]} (= N)")
print(f"    -> the structure gives a bounded RANGE [1, N] with ratio N — but N is the")
print(f"       CONTEXT choice (a free input), and mapping [1,N] to a PHYSICAL")
print(f"       [l_P, L_H] needs a physical anchor (a second input). Structure fixes")
print(f"       the SHAPE (a bounded range); it fixes NEITHER the size N NOR the scale.")

# ---- C. the REVERSE-ENGINEER NULL (hard-input 10^61, find a formula) --------
print("\n(C) REVERSE-ENGINEER NULL — 'hard-input the value, then derive it'")
target_log = math.log10(N)             # ~60.9
bases = {"φ": PHI, "2": 2, "3": 3, "5": 5, "e": math.e, "π": math.pi,
         "√2": 2**0.5, "√5": 5**0.5, "6": 6, "10": 10, "12": 12}
hits = []
for name, b in bases.items():
    if b <= 1:
        continue
    # nearest integer exponent giving ~10^61
    k = target_log / math.log10(b)
    for kk in [math.floor(k), math.ceil(k)]:
        val_log = kk * math.log10(b)
        rel = abs(val_log - target_log) / target_log
        if rel < 5e-3:                 # within 0.5% in the exponent
            hits.append((f"{name}^{kk}", rel))
print(f"    target log10(N) = {target_log:.3f}")
print(f"    simple base^integer expressions within 0.5% of it: {len(hits)}")
for expr, rel in hits[:8]:
    print(f"        {expr:10s}  (rel err in exponent {rel:.1e})")
# null: how many random huge targets are hit equally well?
rng = np.random.default_rng(61)
ntar = 2000
cnt = np.zeros(ntar, int)
tars = rng.uniform(40, 120, ntar)
for i, t in enumerate(tars):
    for name, b in bases.items():
        if b <= 1:
            continue
        k = t / math.log10(b)
        for kk in [math.floor(k), math.ceil(k)]:
            if abs(kk * math.log10(b) - t) / t < 5e-3:
                cnt[i] += 1
                break
print(f"    NULL: over {ntar} random huge targets in 10^[40,120], the AVERAGE target is")
print(f"          hit by {cnt.mean():.1f} simple base^int expressions within 0.5% (10^61")
print(f"          gets {len(hits)}). EVERY huge number matches ~{cnt.mean():.0f} of them.")
print(f"    -> a HUGE number is hit by simple expressions trivially (exponents are")
print(f"       cheap; ~{cnt.mean():.0f} per target on average). Reverse-engineering 10^61 (or")
print(f"       any specific huge number) carries ~ZERO information — the 137 numerology")
print(f"       null, at cosmic scale, even more decisive.")

# ---- D. the ONE HONEST FORCING ROUTE: fixed-point + running -----------------
print("\n(D) THE ONE NON-NUMEROLOGICAL FORCING ROUTE — dimensional transmutation")
print("    A scale CAN be forced from a DIMENSIONLESS input — but only via RUNNING")
print("    to a fixed point / pole (QCD: Λ from α_s; asymptotic safety: the Higgs).")
# toy: asymptotically-free coupling  dg/d ln μ = -b g³  ⇒  blows up at Λ
b = 0.5
g0 = 0.30                               # dimensionless input at μ0
mu0 = 1.0                               # reference scale (the only dimensionful seed)
# 1/g(μ)² = 1/g0² + 2b ln(μ0/μ);  g→∞ (pole) at ln(μ0/Λ) = 1/(2 b g0²)
ln_ratio = 1.0 / (2 * b * g0**2)
Lambda = mu0 * math.exp(-ln_ratio)
print(f"    toy β: dg/dlnμ = -b g³, b={b}, dimensionless g0={g0} at μ0={mu0}")
print(f"    → a scale is GENERATED at Λ = μ0·exp(-1/(2b g0²)) = {Lambda:.4e}·μ0")
print(f"      (change g0 → the generated scale moves exponentially: g0=0.25→"
      f"{mu0*math.exp(-1/(2*b*0.25**2)):.2e}, g0=0.35→{mu0*math.exp(-1/(2*b*0.35**2)):.2e})")
print(f"    -> a dimensionless coupling + RUNNING forces a scale RATIO Λ/μ0. This is")
print(f"       the ONLY honest route. HONEST CATCH: it trades an explicit scale for")
print(f"       the reference μ0 (the transmutation trap) — the RATIO is forced, an")
print(f"       absolute scale still needs μ0. And the framework has SELECTION but NO")
print(f"       RUNNING: no β-function on the drive, so it cannot transmute at all.")

print("\n" + "=" * 76)
print("VERDICT: NO — the selection structure ALONE cannot force the scale.")
print("• The physical floor (Planck) & ceiling (Hubble) are real but are BUILT from")
print("  dimensionful inputs; their ratio N~10^61 IS the cosmological-constant problem.")
print("• The structure gives a bounded dimensionless RANGE [1,N], but N is a context")
print("  choice and the physical anchor is a second input — no scale is fixed.")
print("• Reverse-engineering the value (10^61) is pure numerology (137 null, worse).")
print("• The ONLY non-numerological forcing route is a fixed-point + RUNNING")
print("  (dimensional transmutation), which forces a RATIO (not an absolute scale)")
print("  and which the framework LACKS — selection has no β-function.")
print("CONCRETE NEXT STEP (not another number hunt): give the drive 𝓕 a running and")
print("ask whether the selection structure has a FIXED POINT. That is the one route")
print("by which structure could force a scale ratio. Until then: structure, not scale.")
print("=" * 76)

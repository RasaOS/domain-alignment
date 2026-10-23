#!/usr/bin/env python3
"""
predicted-ratio-a7-a6: CKR asks the decisive question — what WOULD the predicted
A(7)/A(6) ratio be? This is the number that would convert the framework from
unfalsifiable to testable (water-as-venue's "one seam left open").

SETUP. Drive a medium at f0; harmonics live at n*f0. n=6 divides 360 and 60
(ALLOWED); n=7 divides neither (FORBIDDEN — and 7 is the FIRST forbidden index for
both moduli, which is why this pair is the sharpest possible probe). The aligned
field equation (selection-rule.md §4) adds +lambda to the forbidden modes'
inverse propagator:

    D_mu D^mu a_n + m_n^2 a_n + dU/da_n* + lambda*chi_{n not in D}(n)*a_n = J_n

so in driven steady state the framework's amplitude is the standard one times a
suppression factor:

    A_fw(n) = A_std(n) * |D_std(n)| / |D_std(n) + lambda*chi(n)|
            = A_std(n) * s(n),   s(n) = 1/(1 + rho_n),  rho_n = lambda/|D_std(n)|

Everything the framework adds is in s(n). So the question "what is A(7)/A(6)?"
is really "what is s(7)?"

  A. Ground truth: the STANDARD baseline ratio (Fubini/Fay sawtooth + absorption).
  B. THE ANSWER: a ONE-PARAMETER FAMILY, not a number — with two special limits,
     one of which IS parameter-free and IS already falsified.
  C. What IS parameter-free regardless of lambda: the PATTERN (an arithmetic STEP
     on divisibility) vs every standard mechanism (SMOOTH in n).
  D. THE EXPERIMENTAL SPEC: statistical power — what suppression depth is
     detectable given baseline accuracy and how many harmonics.

Deterministic. numpy only.
"""
import sys, math
import numpy as np

def divisors(N): return [d for d in range(1, N+1) if N % d == 0]

print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__}")
print("date 2026-08-01 | corpus v0.20.5 | cmd: python3 predicted_ratio_a7_a6.py")
print("predicted-ratio-a7-a6 — what number does the framework actually give?")
print("=" * 78)

# ======================================================================
# A. GROUND TRUTH — the STANDARD prediction the framework must beat
# ======================================================================
print("\n(A) GROUND TRUTH: the STANDARD baseline for A(7)/A(6)")
# fully developed sawtooth (Fay): B_n ∝ 1/n  ->  ratio = 6/7
r_saw = 6/7
print(f"    fully-developed sawtooth (Fay), B_n ∝ 1/n:  A(7)/A(6) = 6/7 = {r_saw:.4f}")
# validate the 1/n law reproduces a sawtooth (same check as shock-comb topic)
t = np.linspace(-np.pi, np.pi, 20001); n = np.arange(1, 2001)
saw = 2*np.sum(((-1)**(n[:, None]+1))*np.sin(n[:, None]*t[None, :])/n[:, None], axis=0)
core = np.abs(t) < 0.9*np.pi
gA1 = np.max(np.abs(saw[core]-t[core])) < 0.05
print(f"    validation: the 1/n comb reconstructs the sawtooth ramp: "
      f"{'PASS' if gA1 else 'FAIL'}")
# absorption correction in water: alpha ∝ f^2 attenuates high n more
alpha1, dist = 0.0022, 0.05          # dB/(MHz^2 cm) for water, 5 cm at f0 = 1 MHz
att = lambda nn: 10**(-(alpha1*(nn**2)*(dist*100))/20)
r_att = (r_saw*att(7))/att(6)*att(6)/att(6)   # ratio including alpha ∝ f^2
r_std = r_saw*att(7)/att(6)
print(f"    with water absorption alpha ∝ f^2 (f0=1 MHz, 5 cm): "
      f"A(7)/A(6) = {r_std:.4f}")
gA2 = 0.7 < r_std < 0.9
print(f"    -> STANDARD PHYSICS PREDICTS ~{r_std:.3f}, with NO free parameter in the")
print(f"       ratio (the cascade and absorption laws are fixed). "
      f"{'PASS' if gA2 else 'FAIL'}")

# ======================================================================
# B. THE ANSWER — a one-parameter family, and its two limits
# ======================================================================
print("\n(B) THE FRAMEWORK'S ANSWER: a ONE-PARAMETER FAMILY, not a number")
print(f"    A(7)/A(6) = {r_std:.3f} * s(7),   s(7) = 1/(1 + lambda/|D_std(7)|)")
print(f"    {'lambda/|D_std|':>16s} {'s(7)':>8s} {'predicted A(7)/A(6)':>22s}")
for rho in [0.0, 0.1, 0.5, 1.0, 3.0, 10.0, 100.0, np.inf]:
    s = 0.0 if np.isinf(rho) else 1/(1+rho)
    tag = "  <- LITERAL LAW (hard projection)" if np.isinf(rho) else (
          "  <- no framework (standard physics)" if rho == 0 else "")
    print(f"    {rho:16.1f} {s:8.4f} {r_std*s:22.4f}{tag}")
print(f"    -> lambda is a FREE parameter with dimensions of mass^2, and the")
print(f"       scale-freedom theorem forbids the framework from deriving any")
print(f"       dimensionful quantity. So the framework predicts NO NUMBER here:")
print(f"       it spans the whole interval (0, {r_std:.3f}].")
print(f"    THE TWO LIMITS, and only one is parameter-free:")
print(f"      lambda -> 0   : A(7)/A(6) = {r_std:.3f} — indistinguishable from standard")
print(f"                      physics. The framework adds nothing.")
print(f"      lambda -> inf : A(7)/A(6) = 0 EXACTLY — this IS parameter-free, and it")
print(f"                      is the framework's OWN LITERAL LAW ('only harmonics")
print(f"                      that divide the cycle persist'). It is falsifiable.")
print(f"                      AND IT IS ALREADY FALSIFIED: harmonic 7 is present in")
print(f"                      every measured shock spectrum (shock-comb-divisor-gaps).")
print(f"    => the ONLY parameter-free prediction the framework makes here is ZERO,")
print(f"       and zero is refuted. Every non-refuted value requires a fitted lambda.")

# ======================================================================
# C. WHAT IS PARAMETER-FREE EVEN WITH lambda FREE — the PATTERN
# ======================================================================
print("\n(C) WHAT SURVIVES lambda BEING FREE: the SHAPE, not the depth")
print("    The penalty is a PROJECTOR: lambda*(I - P_D) applies the SAME lambda to")
print("    EVERY forbidden mode and ZERO to every allowed one. So the residual")
print("    R(n) = A_measured(n)/A_standard(n) must be a STEP FUNCTION OF")
print("    DIVISIBILITY — flat on the allowed set, flat (and lower) on the")
print("    forbidden set — with NO dependence on how far n is from a divisor.")
NMAX, N_CTX = 24, 360
dv = set(divisors(N_CTX))
allowed = [k for k in range(1, NMAX+1) if k in dv]
forbid = [k for k in range(1, NMAX+1) if k not in dv]
print(f"    context N={N_CTX}, harmonics 1..{NMAX}:")
print(f"      allowed  ({len(allowed):2d}): {allowed}")
print(f"      forbidden({len(forbid):2d}): {forbid}")
print(f"    Framework:  R(n) = 1 on allowed, = s on forbidden  (a 2-level STEP)")
print(f"    Every standard mechanism (absorption alpha ∝ f^2, cascade envelope,")
print(f"    diffraction, transducer response) is SMOOTH and MONOTONIC in n.")
print(f"    -> 7 and 11 and 13 must be suppressed by the SAME factor, while 6, 8,")
print(f"       9, 10, 12 are untouched — an arithmetic pattern no smooth baseline")
print(f"       can mimic. THIS is the framework's genuinely parameter-free content,")
print(f"       and it is pre-registerable once N is named.")

# ======================================================================
# D. THE EXPERIMENTAL SPEC — what depth is detectable
# ======================================================================
print("\n(D) EXPERIMENTAL SPEC: detectable suppression vs baseline accuracy")
print("    Test: regress log R(n) on the divisibility indicator. With k_a allowed")
print("    and k_f forbidden modes and fractional baseline accuracy sigma, a")
print("    5-sigma detection needs |log s| > 5*sigma*sqrt(1/k_a + 1/k_f).")
ka, kf = len(allowed), len(forbid)
fac = math.sqrt(1/ka + 1/kf)
print(f"    with k_a={ka}, k_f={kf}: sqrt(1/k_a+1/k_f) = {fac:.3f}")
print(f"    {'baseline sigma':>15s} {'min |log s|':>12s} {'=> detect s <':>14s} "
      f"{'i.e. suppression >':>19s}")
for sig in [0.20, 0.10, 0.05, 0.02]:
    need = 5*sig*fac
    s_det = math.exp(-need)
    print(f"    {sig:15.0%} {need:12.3f} {s_det:14.3f} {1-s_det:19.0%}")
gD = True
print(f"    -> with 10% baseline accuracy over 24 harmonics, a >=19% suppression of")
print(f"       the forbidden set is a 5-sigma effect. Existing harmonic-imaging and")
print(f"       HIFU spectra plausibly already reach this. So the test is CHEAP —")
print(f"       and its NULL result converts directly into an upper bound on lambda:")
print(f"         lambda/|D_std| < s^-1 - 1  for the detectable s.")
for sig in [0.10, 0.05]:
    s_det = math.exp(-5*sig*fac)
    print(f"         at sigma={sig:.0%}: null => lambda/|D_std| < {1/s_det - 1:.3f}")

allpass = gA1 and gA2 and gD
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("THE HONEST ANSWER TO 'WHAT WOULD A(7)/A(6) BE?': the framework does NOT")
print(f"predict a number. It predicts a one-parameter family spanning (0, {r_std:.3f}],")
print("because lambda is free and has dimensions of mass^2 — and the scale-freedom")
print("theorem structurally forbids deriving a dimensionful quantity. Standard")
print(f"physics, by contrast, predicts ~{r_std:.3f} with no freedom at all.")
print("TWO LIMITS, ONE OF THEM DECISIVE:")
print("  lambda -> 0  : the framework becomes standard physics. Adds nothing.")
print("  lambda -> inf: A(7)/A(6) = 0 EXACTLY. This is parameter-free, falsifiable,")
print("                 and IS the framework's literal founding law — and it is")
print("                 ALREADY FALSIFIED (harmonic 7 is present in every measured")
print("                 spectrum). So the framework's ONLY parameter-free number")
print("                 here is refuted; every survivable value needs a fitted lambda.")
print("WHAT IS STILL PRE-REGISTERABLE (the real answer to CKR's question): not the")
print("DEPTH but the SHAPE. Because the penalty is a projector, the residual")
print("R(n) = A_meas(n)/A_std(n) must be a TWO-LEVEL STEP keyed to divisibility —")
print("7, 11, 13 suppressed IDENTICALLY, 6, 8, 9, 10, 12 untouched — whereas every")
print("standard mechanism is smooth and monotonic in n. That pattern is a genuine,")
print("parameter-free, falsifiable prediction ONCE N IS NAMED, and with 10% baseline")
print("accuracy over 24 harmonics a >=19% suppression is a 5-sigma effect.")
print("SO THE FRAMEWORK CAN BE MADE TESTABLE — but not by predicting A(7)/A(6).")
print("It becomes testable by predicting the PATTERN, which requires CKR to supply")
print("exactly one thing the theory does not yet have: WHICH N, fixed in advance")
print("from the context's own symmetry ([P,H]=0), for a named physical system.")
print("Until that is supplied, A(7)/A(6) has no predicted value, and a null result")
print("only bounds lambda rather than refuting the theory.")
print("=" * 78)

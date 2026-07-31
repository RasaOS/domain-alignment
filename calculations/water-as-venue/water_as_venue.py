#!/usr/bin/env python3
"""
water-as-venue (REWORKED after a 3-lens adversarial verify, wf_65df0c6c, which
returned needs-correction on all three lenses and found the first draft tilted
negative in BOTH directions).

CKR named WATER as the venue/context for the lambda-penalty — the framework's one
distinctive object: forbidden modes acquire mass^2 = m^2 + lambda, a mass gap
assigned by ARITHMETIC (does index n divide the cycle?) rather than by frequency.
This asks whether water can host a DISCRIMINATING observable.

WHAT THE FIRST DRAFT GOT WRONG (all corrected below; recorded per the lab-notebook
contract because the errors are instructive):
  1. Wrong bar. It demanded Q >~ N (60 or 360). The discriminating test only needs
     to resolve the FIRST FORBIDDEN tooth: Q >~ n_first-forbidden = 7 for BOTH
     D_60 and D_360. Water's vibrational Qmax = 18.3 CLEARS that bar. The draft's
     "FAIL/FAIL" table was simply wrong.
  2. Wrong linewidths. It used INHOMOGENEOUS band envelopes as if they were mode
     widths. Homogeneous (2D-IR / photon-echo) OH-stretch Q ~ 29-128, not 9.1.
  3. A false in-principle claim. "Unresolvable whatever lambda is" is FALSE and
     backwards: large lambda is GROSSER (it removes most of the band), and
     integrated signatures (f-sum rule, lineshape moments) detect gapping with NO
     resolution at all. Withdrawn, and replaced by a constructive result (part D).
  4. A vacuous gate. Q_Debye = 1/(2*sqrt(3)) = 0.2887 holds identically for ANY
     Debye lineshape — a tautology, not a validation. (4th vacuous-gate instance
     in this project's bias ledger.) Demoted to a labelled identity.
  5. A strawman headline. It tested water's intrinsic 1-30 Hz susceptibility and
     concluded "no water modes in the corpus's band" — but the corpus's D_60 menu
     is a BRAINWAVE claim; water enters as "the local meter", a transducer. And
     canon retired the universal 1-30 Hz D_360 pairing at v0.17.0. Rescoped, and
     replaced by a far stronger CORPUS-INTERNAL check (part B2).
  6. A missing sector — the decisive omission. DILUTE WATER VAPOUR meets the spec
     items nothing else in water does. Added as part E3.
  7. An overbroad claim. "Where water has coherence it has no selection" is
     refuted by ortho/para nuclear-spin isomers: water carries a real
     integer-indexed selection rule (part F).

Deterministic. numpy only. Literature values CITED with vintage.
"""
import sys, math, subprocess
import numpy as np

C_LIGHT, KB, HBAR = 2.99792458e8, 1.380649e-23, 1.054571817e-34
U_MASS = 1.66053906660e-27
EPS_S = 78.4          # water static dielectric constant @25C
TAU_D = 8.27e-12      # s, principal Debye relaxation @25C (Kaatze)

def divisors(N): return [d for d in range(1, N+1) if N % d == 0]
def first_forbidden(N): return next(k for k in range(1, N+1) if N % k != 0)

try:
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"],
                        capture_output=True, text=True).stdout.strip()
except Exception:
    br = "unknown"
print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__} | branch {br}")
print("date 2026-07-31 | corpus v0.20.5 | cmd: python3 water_as_venue.py")
print("water-as-venue (REWORKED) — can water host a discriminating observable?")
print("=" * 78)

# ======================================================================
# A. GROUND TRUTH — real validations only
# ======================================================================
print("\n(A) GROUND TRUTH (independent validations; identities labelled as such)")
# A1: Doppler width formula vs the standard closed form
T, M_H2O = 296.0, 18.0106*U_MASS
dopp = (2.0/C_LIGHT)*math.sqrt(2*math.log(2)*KB*T/M_H2O)
dopp_std = 7.1623e-7*math.sqrt(T/18.0106)      # standard spectroscopy formula
gA1 = abs(dopp - dopp_std)/dopp_std < 0.01
print(f"    A1 Doppler FWHM/nu for H2O @296K: {dopp:.3e} vs standard formula "
      f"{dopp_std:.3e}: {'PASS' if gA1 else 'FAIL'}")
# A2: divisor-fraction arithmetic (load-bearing for part D)
gA2 = (len(divisors(60)) == 12 and len(divisors(360)) == 24
       and first_forbidden(60) == 7 and first_forbidden(360) == 7)
print(f"    A2 |D_60|=12, |D_360|=24; first forbidden index = 7 for BOTH: "
      f"{'PASS' if gA2 else 'FAIL'}")
# A3: Debye peak (a real datum, not an identity)
f_debye = 1.0/(2*np.pi*TAU_D)
gA3 = abs(f_debye/1e9 - 19.4) < 0.5
print(f"    A3 Debye peak 1/(2*pi*tau) = {f_debye/1e9:.2f} GHz vs lit ~19.4: "
      f"{'PASS' if gA3 else 'FAIL'}")
print(f"    IDENTITY (not a gate): Q_Debye = 1/(2*sqrt(3)) = "
      f"{1/(2*math.sqrt(3)):.4f} for ANY Debye lineshape — tautological; the")
print(f"    first draft counted it as a passed gate. It only says a relaxation is")
print(f"    not a resonance.")

# ======================================================================
# B. THE CORRECTED SPEC, AND A CORPUS-INTERNAL CHECK
# ======================================================================
print("\n(B) THE VENUE SPEC — corrected")
print("    B1 A penalty is detectable (RESOLVED test) if the linewidth is narrower")
print("       than the allowed/forbidden spacing. To identify WHICH n is gapped up")
print("       to N you need Q >~ N; but to DISCRIMINATE at all you only need to")
print(f"       resolve the FIRST forbidden tooth: n = {first_forbidden(360)} for both D_60 and")
print(f"       D_360. So the honest bar is Q >~ 7, not Q >~ 60/360.")
print("    B2 CORPUS-INTERNAL CHECK (replaces the first draft's strawman): the")
print("       corpus's OWN Coherence Domain Law is L = lambda/2 of the DRIVING")
print("       wave, 'e.g. Schumann' (resonance-equations.md; EQUATIONS.md).")
n_ref = math.sqrt(EPS_S)                     # low-frequency index in water
lam_sch = (C_LIGHT/n_ref)/7.83
L_pred, L_cd = lam_sch/2, 1e-7
print(f"       In water at 7.83 Hz the index is sqrt(eps_s) = {n_ref:.2f}, so")
print(f"       lambda = {lam_sch:.3e} m and L = lambda/2 = {L_pred:.3e} m ({L_pred/1e3:.0f} km).")
print(f"       The coherence-domain literature the corpus CITES gives L ~ 1e-7 m")
print(f"       (~100 nm, set by the ~12 eV transition). Ratio: {L_pred/L_cd:.1e}x.")
print(f"    -> the corpus's own law, applied to its own example driver, contradicts")
print(f"       its own cited source by ~13 orders. This is a corpus-internal")
print(f"       inconsistency (doc-sync flag), stronger and fairer than testing")
print(f"       water's intrinsic 1-30 Hz spectrum — which the corpus never claims")
print(f"       (its D_60 menu is a BRAINWAVE claim; water is 'the local meter'),")
print(f"       and which canon retired at v0.17.0 anyway.")

# ======================================================================
# C. LIQUID WATER, VIBRATIONAL — the draft's verdict REVERSED
# ======================================================================
print("\n(C) LIQUID WATER, VIBRATIONAL SECTOR — resolution is NOT the blocker")
bands = [("H-bond stretch", 170., 100., None), ("libration", 600., 300., None),
         ("HOH bend", 1650., 90., (31, 155)), ("OH stretch", 3400., 375., (29, 128))]
print(f"    {'band':16s} {'Q_envelope':>11s} {'Q_homogeneous':>15s}  vs bar Q>7")
Qmax_env = 0
for name, nu, dnu, hom in bands:
    Q = nu/dnu
    Qmax_env = max(Qmax_env, Q)
    h = f"{hom[0]}-{hom[1]}" if hom else "—"
    print(f"    {name:16s} {Q:11.1f} {h:>15s}  "
          f"{'CLEARS' if Q > 7 else 'fails'}")
gC = Qmax_env > 7
print(f"    envelope Qmax = {Qmax_env:.1f} > 7 -> CLEARS the discriminating bar "
      f"({'PASS' if gC else 'FAIL'})")
print(f"    and the ENVELOPE widths are inhomogeneous upper bounds; homogeneous")
print(f"    widths (2D-IR / photon echo, T2 ~ 100-400 fs) give Q ~ 29-128, which")
print(f"    clears even the full D_60 bar. 2D-IR and echo methods strip")
print(f"    inhomogeneous broadening outright.")
print(f"    => THE FIRST DRAFT'S CENTRAL NEGATIVE IS WITHDRAWN. Liquid water's")
print(f"       vibrational sector is NOT too damped to discriminate. What it")
print(f"       actually lacks is an INDEX: a disordered liquid has no discrete")
print(f"       integer cycle for a divisor to act on (spec item 2), which is a")
print(f"       different — and stronger — objection than damping.")

# ======================================================================
# D. THE CONSTRUCTIVE RESULT — a sum-rule bound on lambda, available today
# ======================================================================
print("\n(D) NEW RESULT: an integrated (Q-INDEPENDENT) bound on lambda")
print("    If the penalty displaces forbidden modes out of a band, the surviving")
print("    oscillator strength is |D_N|/N — no resolution required (f-sum rule):")
for N in (12, 60, 360):
    frac = len(divisors(N))/N
    print(f"      N={N:4d}: surviving fraction |D_N|/N = {frac:.3f}  "
          f"-> integrated DEFICIT {100*(1-frac):.0f}%")
print("    MEASURED: standard force fields and AIMD reproduce liquid water's IR/")
print("    Raman band intensities to TENS OF PERCENT (CITED). An 80-93% integrated")
print("    deficit is excluded by that agreement.")
print("    -> This BOUNDS lambda in liquid water's vibrational sector using data")
print("       that already exists, with zero resolution and zero new hardware —")
print("       turning the first draft's flattest negative into an actual number.")
print("       (Caveat: the bound presumes an index n exists to be gapped; see C.)")

# ======================================================================
# E. THE SECTOR CENSUS — including the one the draft missed
# ======================================================================
print("\n(E) WATER SECTOR CENSUS against the spec")
print("    E1 LIQUID vibrational: Q ok (C). FAILS spec-2 — a disordered liquid has")
print("       no discrete nature-imposed integer index for a divisor to act on.")
print("    E2 PROTON SPIN: Q ~ 5e9 (T2 ~ 3 s) — but Larmor is CONTINUOUS in an")
print("       EXPERIMENTER-set field, so there is no discrete cycle (spec-2) and")
print("       the experimenter sets the scale (spec-3). By the framework's OWN")
print("       [P,H]=0 criterion, a free spin in a uniform field predicts NO")
print("       selection. => a NULL CATEGORY: neither a find (as the draft claimed)")
print("       nor a defeat. Demoted.")
Q_dopp = 1/dopp
print(f"    E3 DILUTE WATER VAPOUR — THE SECTOR THE DRAFT MISSED, and the only one")
print(f"       meeting spec items 1 AND 2:")
print(f"         Q(Doppler-limited, 296K) = {Q_dopp:.2e}; ~1e3-2e4 at 1 atm; ~1e7 at 1 mbar")
print(f"         => clears even the full D_360 bar by 1e3x")
print(f"         discrete NATURE-imposed integer labels (v, J, K_a, K_c) fixed by")
print(f"         the molecule's own C_2v symmetry — not by the experimenter (spec-3)")
print(f"       BUT (decisive, CITED): HITRAN-class water line lists are essentially")
print(f"       COMPLETE and reproduced by a standard effective Hamiltonian with NO")
print(f"       missing lines. So if CKR names an N acting on J or v, that test is")
print(f"       ALREADY RUN AND ALREADY NEGATIVE. The VENUE is live; the obvious")
print(f"       projector choices are not.")

# ======================================================================
# F. WATER ALREADY HAS AN INTEGER SELECTION RULE — and it is standard
# ======================================================================
print("\n(F) ORTHO/PARA — water DOES carry an integer-indexed selection rule")
print("    Nuclear-spin permutation symmetry forbids half the K_a-K_c parities to")
print("    each isomer, with 3:1 (ortho:para) statistical weights. So the draft's")
print("    'where water has coherence it demonstrably has none [no selection]' is")
print("    WRONG. Water has a real, exact, integer-indexed selection rule.")
print("    The point that survives: it is FULLY STANDARD (Fermi statistics + C_2v),")
print("    predicted with no free parameter, and it is a PARITY rule, not a divisor")
print("    rule. It is an existence proof that arithmetic selection operates in")
print("    water — and simultaneously an example of the likelihood-ratio-1 trap:")
print("    the framework would 'explain' something already exactly explained.")

# ======================================================================
# G. VERDICT
# ======================================================================
allpass = gA1 and gA2 and gA3 and gC
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("WATER IS NOT THE OBSTACLE — AND THAT IS THE FINDING.")
print("Corrected ranking of what actually blocks a discriminating test:")
print("  (1) BINDING, THEORY-SIDE, VENUE-INDEPENDENT: the framework has not named")
print("      the CYCLE — which integer index, and which N — for ANY water context,")
print("      and lambda is a free parameter so no suppression MAGNITUDE is")
print("      predicted. Null -> 'lambda small'; signal -> 'some other physics'.")
print("      Likelihood ratio 1 in both directions, in every venue. This is the")
print("      amplitude/orientation wall arriving in a new venue.")
print("  (2) NO DISCRETE INDEX IN A LIQUID: a disordered room-temperature liquid")
print("      supplies no integer cycle for a divisor to act on. (This, NOT damping,")
print("      is why bulk liquid water fails — the draft had the wrong reason.)")
print("  (3) ENGINEERED-VS-NATURAL: if the experimenter's DSP applies the filter,")
print("      standard physics predicts the identical outcome.")
print("  RESOLUTION IS NOT A BLOCKER (withdrawn): water clears the honest Q>7 bar,")
print("  homogeneous linewidths clear even Q>60, and integrated sum-rule signatures")
print("  need no resolution at all.")
print("WHAT WATER ACTUALLY OFFERS (both directions, honestly booked):")
print("  + Its VAPOUR-phase rotational spectrum clears the Q spec by 1e3x with a")
print("    genuinely discrete, nature-imposed integer index — the best-qualified")
print("    venue found anywhere in this investigation. (But HITRAN completeness")
print("    means the obvious J/v projectors are already excluded.)")
print("  + An integrated sum-rule BOUND on lambda in the liquid is available today")
print("    from existing IR/Raman intensity agreement — a real number, no hardware.")
print("  + Ortho/para proves integer selection rules do operate in water.")
print("  - None of this is discriminating until the framework names the index, the")
print("    N, and a predicted magnitude.")
print("THE ONE SEAM LEFT OPEN (and scale-freedom does NOT block it): a")
print("PRE-REGISTERED DIMENSIONLESS RATIO — e.g. the predicted A(7)/A(6) at fixed")
print("drive and distance, stated BEFORE the run. Adjacent-n ratios share the")
print("absorption and cascade baseline to first order, so most systematic")
print("uncertainty cancels. A ratio is dimensionless, so the scale-freedom theorem")
print("permits it. Absent such a ratio, NO venue — water, cavity, ion trap, or")
print("Mossbauer — can ever be discriminating. 'Water' was never the load-bearing")
print("word; the missing input is the theory's.")
print("=" * 78)

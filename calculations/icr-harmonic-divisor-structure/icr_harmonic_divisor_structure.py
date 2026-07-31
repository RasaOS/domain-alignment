#!/usr/bin/env python3
"""
icr-harmonic-divisor-structure: CKR — test the ion-cyclotron-resonance harmonics
for divisor structure. ICR of hydrated ions in the geomagnetic field is the one
venue candidate that clears the framework's structural hurdles: an integer-indexed
comb (n*f_c), NATURE-imposed (B_earth is not the experimenter's), sitting in the
corpus's own 1-30 Hz band.

THE STRIKING FACT THIS CALC EXISTS TO SCRUTINIZE. Smith/Liboff et al. (1987,
diatom Amphora coffeaeformis, J. Bioelectricity 6(2)) tested ICR harmonics
through N = 17 and reported effects at exactly

        N = 1, 3, 5, 15

and D_15 = {1, 3, 5, 15} EXACTLY. That is a complete divisor set — the framework's
own signature — in real published data. This is the single most striking numerical
match in the whole investigation, and therefore the one most in need of hostile
scrutiny (documented bias: 14 logged instances of mis-calibration).

Four independent tests, any one of which is decisive:
  A. Ground truth: cyclotron frequencies vs the literature band.
  B. THE MATCH + LOOK-ELSEWHERE: is {1,3,5,15}=D_15 beyond chance, and is the
     modulus N=15 PREDICTED or chosen post-hoc?
  C. REPLICATION: does the underlying effect exist?
  D. THE PHYSICS: can an ICR comb exist in liquid water at 300 K at all
     (collision-broadening / the kT problem)? This is the venue-spec test Q > N.

Deterministic. numpy only. Literature facts are CITED (tier: cited-not-measured).
"""
import sys, math, itertools
import numpy as np

print("=" * 78)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("icr-harmonic-divisor-structure — the {1,3,5,15} = D_15 match, scrutinized")
print("=" * 78)

E_CHG = 1.602176634e-19      # C
U_MASS = 1.66053906660e-27   # kg
KB, HBAR = 1.380649e-23, 1.054571817e-34
F_FARADAY = 96485.33212      # C/mol

def divisors(N): return [d for d in range(1, N+1) if N % d == 0]

# ======================================================================
# A. GROUND TRUTH — cyclotron frequencies
# ======================================================================
print("\n(A) GROUND TRUTH: f_c = qB/(2*pi*m) for biological ions")
ions = [  # name, charge z, mass u, limiting molar conductivity S*cm^2/mol
    ("Ca2+", 2, 40.078, 119.0),
    ("Mg2+", 2, 24.305,  106.0),
    ("Na+",  1, 22.990,  50.08),
    ("K+",   1, 39.098,  73.48),
]
print(f"    {'ion':6s} {'f_c @40uT':>10s} {'f_c @50uT':>10s}")
fc = {}
for name, z, mu_amu, _ in ions:
    f40 = z*E_CHG*40e-6 / (2*np.pi*mu_amu*U_MASS)
    f50 = z*E_CHG*50e-6 / (2*np.pi*mu_amu*U_MASS)
    fc[name] = (f40, f50)
    print(f"    {name:6s} {f40:9.2f}  {f50:9.2f}   Hz")
ca40, ca55 = fc["Ca2+"][0], 2*E_CHG*55e-6/(2*np.pi*40.078*U_MASS)
gA = 29 < ca40 < 32 and 40 < ca55 < 44
print(f"    Ca2+ over the temperate-latitude band 40-55 uT: "
      f"{ca40:.1f}-{ca55:.1f} Hz")
print(f"      vs literature 'about 30-42 Hz' (CITED): {'PASS' if gA else 'FAIL'}")
print(f"    -> the comb IS in the corpus's 1-30 Hz neighbourhood and IS integer-")
print(f"       indexed (n*f_c) and nature-imposed. The venue's premise is sound.")

# ======================================================================
# B. THE MATCH, AND THE LOOK-ELSEWHERE
# ======================================================================
print("\n(B) THE MATCH: reported active harmonics vs divisor sets")
active = {1, 3, 5, 15}
tested = list(range(1, 18))          # "harmonic studies extended through N=17"
print(f"    reported ACTIVE (CITED, Smith/Liboff 1987): {sorted(active)}")
print(f"    tested range: N = 1..17")
print(f"    D_15 = {divisors(15)}   -> EXACT MATCH: {set(divisors(15)) == active}")
# how many 4-element complete divisor sets live inside 1..17?
four_div = [N for N in range(1, 18) if len(divisors(N)) == 4 and max(divisors(N)) <= 17]
print(f"    complete 4-element divisor sets available in 1..17: "
      f"{[(N, divisors(N)) for N in four_div]}")
n_all = math.comb(17, 4)
p_uncond = len(four_div)/n_all
odds = [k for k in tested if k % 2 == 1]
four_div_odd = [N for N in four_div if all(d % 2 == 1 for d in divisors(N))]
p_cond = len(four_div_odd)/math.comb(len(odds), 4)
print(f"    NULL 1 (any 4-subset of 1..17): {len(four_div)}/{n_all} = {p_uncond:.4f} "
      f"(~1 in {round(1/p_uncond)})")
print(f"    NULL 2 (conditioned on ODD — the paper's own framing, and what")
print(f"      Lednev-type parametric-resonance models predict): "
      f"{len(four_div_odd)}/{math.comb(len(odds),4)} = {p_cond:.4f} "
      f"(~1 in {round(1/p_cond)})")
print(f"    -> the match is genuinely striking: ~1-in-{round(1/p_cond)} even under the")
print(f"       generous odd-conditioned null. NOT dismissible as trivial numerology.")
print(f"    BUT — THE POST-HOC PROBLEM (decisive on its own):")
print(f"      the framework does NOT predict N=15 for diatoms. The modulus is read")
print(f"      OFF the answer. Had the active set been {{1,2,3,6}} we would have said")
print(f"      D_6; {{1,2,4,8}} -> D_8; {{1,2,5,10}} -> D_10; {{1,2,7,14}} -> D_14.")
print(f"      A theory that accommodates any of {len(four_div)} outcomes post-hoc has not")
print(f"      predicted this one. To be evidence, N must be FIXED IN ADVANCE from")
print(f"      the system's own context (the v0.17.0 criterion [P,H]=0) — and no such")
print(f"      derivation exists for a diatom.")

# ======================================================================
# C. REPLICATION — does the effect exist?
# ======================================================================
print("\n(C) REPLICATION STATUS of the underlying effect (CITED)")
print("    - Parkinson & Sulik (1992, Radiation Research 130:319): same protocol,")
print("      16/30/60 Hz, varied Ca -> 'We find no evidence of a cyclotron")
print("      resonance effect.'")
print("    - Davies et al. (1998, Biol. Bull. 194): five strains, broad field range")
print("      -> no effect on population motility; an ICR-condition increase appeared")
print("      only after >=1 month pre-incubation at 20 pT, and was EPHEMERAL.")
print("    - Clarkson et al. (1999): ELF EMF at resonance conditions did NOT")
print("      increase diatom motility.")
print("    - Field's own summary: the system is 'not consistently reproducible'.")
print("    -> THE {1,3,5,15} PATTERN SITS IN AN EFFECT THAT DID NOT REPLICATE across")
print("       at least three independent laboratories. A divisor pattern in a")
print("       non-replicating signal is a pattern in noise, however pretty. This")
print("       alone closes the empirical case.")

# ======================================================================
# D. THE PHYSICS — can an ICR comb exist in water at all?
# ======================================================================
print("\n(D) THE VENUE SPEC IN THE ICR SECTOR: Q = omega*tau vs Q > N")
print("    momentum relaxation from limiting ionic mobility: tau = m*mu/q,")
print("    mu = Lambda/(z*F)")
print(f"    {'ion':6s} {'mu (m2/Vs)':>12s} {'tau (s)':>10s} {'coll/orbit':>12s} {'Q=w*tau':>10s}")
Qs = {}
for name, z, mu_amu, lam in ions:
    m = mu_amu*U_MASS
    q = z*E_CHG
    mob = (lam*1e-4)/(z*F_FARADAY)          # S*cm^2/mol -> S*m^2/mol, then /zF
    tau = m*mob/q
    f = fc[name][1]                          # at 50 uT
    Q = 2*np.pi*f*tau
    Qs[name] = Q
    print(f"    {name:6s} {mob:12.3e} {tau:10.2e} {1/Q:12.2e} {Q:10.2e}")
Qmax = max(Qs.values())
gD = Qmax < 1e-6
print(f"    -> an ion in water suffers ~1e12 COLLISIONS PER CYCLOTRON ORBIT.")
print(f"       Best Q = {Qmax:.1e}, vs the venue spec Q > 15 (for D_15) — short by")
print(f"       ~{math.log10(15/Qmax):.0f} ORDERS OF MAGNITUDE. GATE (Q<<1): "
      f"{'PASS' if gD else 'FAIL'}")
# the kT problem, independently
f_ca = fc["Ca2+"][1]
E_cyc, E_th = HBAR*2*np.pi*f_ca, KB*300
print(f"    kT problem (independent): hbar*omega_c({f_ca:.1f} Hz) = {E_cyc:.2e} J vs")
print(f"      kT(300K) = {E_th:.2e} J -> ratio {E_cyc/E_th:.1e}")
print(f"    -> BOTH the coherence test and the energy test fail by ~1e-12. There is")
print(f"       NO ion-cyclotron mode comb in liquid water at 300 K: the 'comb' whose")
print(f"       arithmetic we set out to test does not physically exist. (This is the")
print(f"       standard Adair objection, here computed rather than cited.)")
print(f"    STEELMAN considered: Del Giudice/Preparata coherence domains are")
print(f"    proposed precisely to shield the ion from thermal collisions. But CDs")
print(f"    are themselves theoretical and contested (cf. zero-parameter-scorecard")
print(f"    S4c), so this rescue replaces a refuted premise with an unestablished")
print(f"    one — it makes the venue UNTESTABLE rather than viable.")

allpass = gA and gD
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("THE MOST STRIKING MATCH OF THE INVESTIGATION — AND IT DOES NOT SURVIVE.")
print("The find is real and worth recording: published ICR data reports biological")
print(f"effects at exactly N = 1, 3, 5, 15, and D_15 = {{1,3,5,15}} exactly — a")
print(f"complete divisor set, ~1-in-{round(1/p_cond)} under the generous odd-conditioned null.")
print("If any single observation in this corpus looked like the selection rule")
print("showing up in nature, this is it. It fails on three independent grounds,")
print("each sufficient:")
print("  (1) POST-HOC MODULUS: the framework does not predict N=15 for a diatom;")
print(f"      it reads the modulus off the answer. {len(four_div)} different 4-element divisor")
print("      sets in 1..17 would each have been 'confirmations'. Accommodation,")
print("      not prediction. (v0.17.0's own [P,H]=0 criterion demands the context")
print("      fix N in advance; no such derivation exists here.)")
print("  (2) NON-REPLICATION: the underlying diatom ICR effect failed in at least")
print("      three independent labs (Parkinson & Sulik 1992: 'no evidence of a")
print("      cyclotron resonance effect'; Davies 1998; Clarkson 1999), and the")
print("      field calls the system not consistently reproducible. The pattern")
print("      lives in a signal that isn't there.")
print("  (3) NO COMB EXISTS: in liquid water at 300 K an ion undergoes ~1e12")
print(f"      collisions per cyclotron orbit (Q ~ {Qmax:.0e}, vs the spec Q > 15 — short")
print(f"      by ~{math.log10(15/Qmax):.0f} orders), and the cyclotron energy is ~1e-12 of kT. The")
print("      integer comb whose divisor structure we set out to test is not a")
print("      physical mode structure at all. The CD rescue swaps a refuted premise")
print("      for an unestablished one.")
print("NET: the ICR venue is closed. This was the last structurally-qualified water")
print("candidate in the corpus's own band, and the one genuinely arresting numerical")
print("coincidence found all session — which is exactly why it earned this scrutiny")
print("rather than a headline.")
print("=" * 78)

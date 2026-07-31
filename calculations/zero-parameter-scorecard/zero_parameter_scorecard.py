#!/usr/bin/env python3
"""
zero-parameter-scorecard: the "test it as physics" run. Collect EVERY surviving
zero-parameter (no-fit) claim the framework makes that contacts measured data,
score each against PDG/NuFIT values, and calibrate the hits against chance
(look-elsewhere). Companion to the corpus-wide data-contact sweep (workflow) and
the existing piecewise audits (sm-parameters.md registry, yukawa-hierarchy,
flavor-transport, coupling-coincidence).

What counts as zero-parameter: a claim whose content survives after every fit
parameter is removed — orderings (which angle/mass is largest), gap-direction
(which mass gap is bigger), and the kappa-ELIMINATED relations of the {1,2,5}
texture (relations among observables with kappa cancelled, O(1) coeffs set to 1).

Measured values hardcoded with vintage:
  CKM sines (PDG 2024 global fit): s12=0.22501, s13=0.003732, s23=0.04183
  Lepton masses (PDG): m_e=0.51099895 MeV, m_mu=105.6583755 MeV, m_tau=1776.93 MeV
  PMNS (NuFIT 5.x, NO): th12=33.4deg, th13=8.5deg, th23 in 42-49deg (octant
  unstable across analyses -- every conclusion below is checked at both ends)

Deterministic. numpy only. No network.
"""
import sys, math, itertools
import numpy as np

print("=" * 78)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("zero-parameter-scorecard — every no-fit claim vs measured data")
print("=" * 78)

# measured inputs
s12_ckm, s13_ckm, s23_ckm = 0.22501, 0.003732, 0.04183          # PDG 2024
m_e, m_mu, m_tau = 0.51099895, 105.6583755, 1776.93             # MeV, PDG
th12_pmns, th13_pmns = 33.4, 8.5                                # deg, NuFIT NO
th23_pmns_lo, th23_pmns_hi = 42.0, 49.0                          # octant band

# ======================================================================
# G0. GROUND-TRUTH VALIDATION (before any interpretation)
# ======================================================================
print("\n(G0) VALIDATION")
# G0a: p-value of an exact 3-item ordering under a random permutation = 1/6
perms = list(itertools.permutations([0, 1, 2]))
p_order = sum(1 for p in perms if list(p) == sorted(p)) / len(perms)
g0a = abs(p_order - 1/6) < 1e-12
print(f"    G0a p(exact 3-ordering by chance) = {p_order:.6f} (=1/6): {'PASS' if g0a else 'FAIL'}")
# G0b: the gap-ratio R = ln(m1/m2)/ln(m2/m3) on an exact power-law texture
# m_i = S * c * kappa^(e*n_i) on sites {1,2,5} equals (5-2)/(2-1) = 3 for ANY
# kappa, exponent convention e, and overall scale S — i.e. R is the
# kappa-INDEPENDENT, scale-INDEPENDENT zero-parameter content of the sites.
g0b = True
for kap in (0.1, 0.24, 0.5):
    for e in (1, 2):
        for S in (1.0, 7.3):
            n = np.array([5, 2, 1], dtype=float)      # m1 lightest <-> n=5
            m = S * kap ** (e * n)
            R = math.log(m[0]/m[1]) / math.log(m[1]/m[2])
            g0b &= abs(R - 3.0) < 1e-12
print(f"    G0b gap-ratio R = 3 exactly on power-law texture, all (kappa,e,scale): "
      f"{'PASS' if g0b else 'FAIL'}")
print("    (G0 gates validate the MACHINERY only — they are not physics results.)")

# ======================================================================
# S1. SURVIVING ZERO-PARAM CLAIM #1: mixing-angle ORDERINGS
#     (spectral-triple.md §5, post-v0.20.3: the ladder th12~k/2 > th23~k^3 >
#      th13~k^4 claims the ORDERING only. Two mixing matrices exist in nature.)
# ======================================================================
print("\n(S1) ORDERINGS — the corpus's own surviving claim (v0.20.3: 'ordering only')")
ckm_hit = s12_ckm > s23_ckm > s13_ckm
print(f"    CKM measured sines: s12={s12_ckm}, s23={s23_ckm}, s13={s13_ckm}")
print(f"      predicted ordering th12 > th23 > th13:  {'HIT' if ckm_hit else 'MISS'}   "
      f"(p_chance = 1/6 = {1/6:.3f})")
pmns_miss_lo = not (th12_pmns > th23_pmns_lo)      # ladder says th12 largest
pmns_miss_hi = not (th12_pmns > th23_pmns_hi)
print(f"    PMNS measured (deg): th12={th12_pmns}, th23∈[{th23_pmns_lo},{th23_pmns_hi}], "
      f"th13={th13_pmns}")
print(f"      predicted 'th12 largest':  {'MISS' if (pmns_miss_lo and pmns_miss_hi) else 'HIT'}"
      f"   (robust across the octant band; th23 > th12 at both ends)")
print(f"      NOTE: canon itself CONCEDES this (spectral-triple.md §5: 'CKM-sized ...")
print(f"      misses the large near-maximal PMNS angles') — canon-conceded, not new here.")
print(f"      Two legitimate bookings: (i) same-D_F-object reading -> a MISS (exempting")
print(f"      PMNS while banking CKM would be selection-in-reverse); (ii) sector-scoped")
print(f"      FN reading -> 'no zero-parameter PMNS claim offered'. Scored under (i);")
print(f"      the chance verdict below is robust to either booking.")
# gap-direction on lepton masses: lower gap (e-mu) larger than upper (mu-tau)
lg, ug = math.log(m_mu/m_e), math.log(m_tau/m_mu)
gapdir_hit = lg > ug
print(f"    Lepton gap-direction: ln(m_mu/m_e)={lg:.4f} > ln(m_tau/m_mu)={ug:.4f}: "
      f"{'HIT' if gapdir_hit else 'MISS'}  (p_chance = 1/2; CAVEAT: sites {{1,2,5}} were")
print(f"      chosen WITH the lepton masses in view — semi-input, weakest evidence tier)")
# family calibration: expected hits by chance = p_CKM + p_PMNS + p_gapdir
#                                              = 1/6   + 1/3    + 1/2   = 1.0
# (p_PMNS = 1/3 for 'th12 largest of 3'; gap-direction p=1/2 — but its taint means
#  its effective null p is ~1, pushing honest expectation toward ~1.5.)
exp_chance = 1/6 + 1/3 + 1/2
print(f"    FAMILY SCORE: 2 hits + 1 miss; expected by chance = {exp_chance:.2f} "
      f"(~1.5 counting the taint).")
print(f"    Robust to every pooling choice: all 3 tests -> P(>=2 hits by chance) = 25%;")
print(f"    drop the tainted test -> P(>=1 of 2) = 44%; claimed-scope-only (CKM alone,")
print(f"    the corpus's one surviving claim) -> a single hit at p = 1/6. No pooling")
print(f"    yields significance. Mild credit where due: the CKM hit IS an untainted")
print(f"    cross-sector transfer (lepton-informed sites -> quark-sector ordering) —")
print(f"    but generic to ANY distance-decaying hierarchical texture, hence weak.")
print(f"    Double-booking note: the gap-direction 'hit' is the DIRECTION of the same")
print(f"    log-gap ratio whose MAGNITUDE (R=1.889 vs 3) misses in S2 — one measurement,")
print(f"    viewed twice; do not count it as independent support.")
print(f"    -> the ordering family performs AT CHANCE LEVEL. One weak surviving hit")
print(f"       (CKM, p=1/6); no signal.")

# ======================================================================
# S2. ZERO-PARAM MAGNITUDE SKELETON of the {1,2,5} texture (O(1) coeffs = 1)
# ======================================================================
print("\n(S2) MAGNITUDES — the kappa-ELIMINATED skeleton (no fit left)")
kappa_lep = math.sqrt(m_mu/m_tau)                  # kappa's own definition (corpus)
kappa_ckm = s13_ckm / s23_ckm                      # from th13/th23 = k^4/k^3 = k
print(f"    kappa from lepton masses  sqrt(m_mu/m_tau) = {kappa_lep:.4f}   (corpus kappa≈0.24)")
print(f"    kappa from CKM angles     s13/s23          = {kappa_ckm:.4f}")
print(f"      -> the coupling determined two ways differs by {kappa_lep/kappa_ckm:.2f}x.")
print(f"         STATUS: documentation of WHY canon withdrew the magnitude claims")
print(f"         (v0.20.3 'ordering only'), NOT a fresh failure of a surviving claim.")
R_lep = math.log(m_e/m_mu) / math.log(m_mu/m_tau)
print(f"    lepton gap-ratio R = ln(m_e/m_mu)/ln(m_mu/m_tau) = {R_lep:.4f}  vs predicted 3")
print(f"      -> miss {abs(R_lep-3)/3:.0%} (kappa-independent — no parameter can absorb it;")
print(f"         this is WHY yukawa-hierarchy found the alpha-VEV fit carrying 94%)")
# the ladder magnitudes with O(1)=1, using kappa_lep (the corpus's value)
preds = {"s12 = kappa/2": kappa_lep/2, "s23 = kappa^3": kappa_lep**3,
         "s13 = kappa^4": kappa_lep**4}
meas  = {"s12 = kappa/2": s12_ckm, "s23 = kappa^3": s23_ckm, "s13 = kappa^4": s13_ckm}
print(f"    CKM ladder magnitudes (O(1)=1, kappa={kappa_lep:.4f}):")
factors = {}
for k in preds:
    f = meas[k]/preds[k]
    factors[k] = f
    print(f"      {k:16s} pred {preds[k]:.6f}  meas {meas[k]:.6f}  off by {f:５.2f}x")
# look-elsewhere on the s13 near-hit
f13 = factors["s13 = kappa^4"]
others = [factors["s12 = kappa/2"], factors["s23 = kappa^3"]]
span = math.log(3.0)                                # null: log-miss uniform in [1/3,3]x
p_one = 2*abs(math.log(f13))/ (2*span)
p_any = 1 - (1 - p_one)**3
print(f"    the s13 near-hit ({f13:.3f}x, {abs(f13-1):.1%}): look-elsewhere — under a null of")
print(f"      log-miss uniform in [1/3,3]x (span set by the neighbor misses "
      f"{others[0]:.2f}x, {others[1]:.2f}x),")
print(f"      P(one specified angle this close) ≈ {p_one:.3f}; P(any of 3) ≈ {p_any:.2f}.")
print(f"      Null-choice robust: [1/2,2]x -> ~1-in-5; [1/5,5]x -> ~1-in-10. And decisive:")
print(f"      s13 'hits' while s23 misses 2.88x, so s13/s23 = {kappa_ckm:.3f} != kappa = "
      f"{kappa_lep:.3f} —")
print(f"      the near-hit is TWO MISSES COMPENSATING, not structure. NOT evidence (and")
print(f"      the corpus never claims the s13 magnitude; cf. coupling-coincidence).")
# O(1)-band honesty: the FN-genre standard band is [1/3,3] (a [1/2,2] band is
# NARROWER than customary and would manufacture a spurious 's23 fails').
in_band = {k: 1/3 <= f <= 3.0 for k, f in factors.items()}
print(f"    FN-standard O(1) band c∈[1/3,3] per angle: " +
      ", ".join(f"{k.split()[0]}:{'absorbs' if v else 'FAILS'}" for k, v in in_band.items()))
print(f"      -> ALL three CKM magnitudes absorb: the skeleton is COMPATIBLE-BUT-VACUOUS —")
print(f"         par-for-genre for published FN textures (each magnitude needs its own")
print(f"         O(1); nothing beyond ordering is predicted). With O(1)=1 it misses at")
print(f"         1.1-2.9x. Neither reading yields a prediction.")
# PMNS magnitudes (cite flavor-transport Test H; recompute the simple ratios)
th12_pred_deg = math.degrees(kappa_lep/2)
print(f"    PMNS magnitudes: ladder th12 = kappa/2 = {th12_pred_deg:.1f} deg vs measured "
      f"{th12_pmns} deg ({th12_pmns/th12_pred_deg:.1f}x);")
print(f"      th13: kappa-hop max attainable 0.046 deg vs measured {th13_pmns} deg "
      f"({th13_pmns/0.046:.0f}x) [flavor-transport Test H, canon].")
print(f"      -> NO O(1) rescues PMNS: the misses are 4.8x and ~{th13_pmns/0.046:.0f}x.")

# ======================================================================
# S3. THE REST OF THE CORPUS (from the piecewise audits + the sweep)
# ======================================================================
print("\n(S3) EVERYTHING ELSE — status from the existing audited ledger")
rows = [
 ("SM masses/couplings/scales (30 params)", "sm-parameters.md registry (12-agent)",
  "derived: 0 | partial-fit(ordering): 6 | relabel: 20 | none: 4"),
 ("Lepton mass MAGNITUDES", "yukawa-hierarchy", "FIT (kappa 6% / alpha-VEV 94%)"),
 ("theta23 PMNS value", "flavor-transport + v0.20.1", "FIT (scored vs measured target)"),
 ("delta_CP (both matrices)", "yukawa-hierarchy", "free-phase choice (uniform null)"),
 ("m3 = 0.058 eV", "yukawa-hierarchy", "overall-scale fit to sqrt(dm2_atm)"),
 ("g=0.204 / lambda_C=0.224 / kappa=0.24", "coupling-coincidence", "coincidence (~1-in-10)"),
 ("alpha_em^-1 = 137 numerology", "look-elsewhere-137", "null (look-elsewhere)"),
 ("phi in M-sigma exponent / phi^3 growth", "phi_msigma_lookelsewhere", "null"),
 ("Bi/proton/neutron golden-ratio claims", "bismuth-proton-neutron-golden-ratio", "null/owned"),
 ("Any dimensionful value (G, v, Lambda, masses)", "framework-predicts-only-dimensionless",
  "structurally unreachable (scale-freedom theorem)"),
]
for what, where, status in rows:
    print(f"    - {what:44s} [{where}]\n        {status}")

# ======================================================================
# S4. THE SWEEP'S FINDS — 3 untested data-contact claims, scored here
#     (5-agent corpus sweep wf_ce9d8882: all three in resonance-equations.md,
#      interpretive register, B360 compendium. Tier: ARITHMETIC-OF-CITED-DATA —
#      the measured facts are cited literature/bedrock, not recomputed here.)
# ======================================================================
print("\n(S4) SWEEP FINDS — the 3 untested claims, tested")
# S4a. flux quantization restricted to divisor windings: Phi_B = 2*pi*n, n in D360
nondiv = [n for n in range(1, 15) if 360 % n != 0]
print(f"    S4a  'Phi_B = 2*pi*n, n in D360' predicts NO fluxoid/vortex state at")
print(f"         non-divisor windings: n ∈ {{{', '.join(map(str, nondiv))}, ...}}")
print(f"         MEASURED (composite): Deaver-Fairbank/Doll-Nabauer (1961) establish h/2e")
print(f"         quantization with consecutive steps at LOW n (~0-4); individual high-n")
print(f"         resolution comes from mesoscopic-disk vorticity counting (Geim et al.,")
print(f"         Nature 1997/2000 — stable states at L=7 and L=11 established, with some")
print(f"         multi-quanta entries at high field) + routine SQUID flux counting and")
print(f"         vortex imaging; bulk type-II lattices realize every integer count.")
print(f"         -> the universal reading is REFUTED by the composite record. The ring's")
print(f"         own symmetry is U(1) -> winding group Z (all integers) — what is measured.")
# S4b. charge as divisor-aligned phase winding
zs = [7, 11, 13]
print(f"    S4b  'q = loop-integral of grad(phi), twists align to divisors' — two readings:")
print(f"         STRONG (restriction on the total loop integral): forbids q = {zs}e ->")
print(f"         REFUTED by the periodic table (N Z=7, Na Z=11, Al Z=13 are stable nuclei).")
print(f"         CHARITABLE (each elementary twist is n=1, itself a divisor): any composite")
print(f"         charge is allowed -> VACUOUS (collapses to standard charge quantization,")
print(f"         a relabel). Score: REFUTED-or-VACUOUS — no reading leaves content. NOTE:")
print(f"         near-redundant with S4a (Z=7 total winding ~ a 7-vortex state) — this is")
print(f"         corroborating weight, not an independent third refutation.")
# S4c. water coherence domains L = lambda/2 with the Schumann driver
c_light = 2.998e8
lam_sch = c_light / 7.83
L_pred, L_meas = lam_sch/2, 1.0e-7                 # ~0.1 um QED-coherence CD size (theory)
print(f"    S4c  'water coherence domains L = lambda/2' with the SCHUMANN driver (7.83 Hz):")
print(f"         L_pred = {L_pred:.3e} m ({L_pred/1e3:.0f} km) vs the QED-coherence")
print(f"         literature's CD size ~1e-7 m — which is THEORY-PREDICTED (Preparata/")
print(f"         Del Giudice: the ~12.06 eV transition -> lambda ≈ 103 nm), contested")
print(f"         observationally, and itself the corpus's own cited source. Schumann")
print(f"         pairing off by {L_pred/L_meas:.1e}x even within that literature ->")
print(f"         REFUTED-or-relabel (the defensible pairing merely restates Preparata,")
print(f"         and there the size is ~lambda, not lambda/2 — nothing framework-specific")
print(f"         survives in the defensible branch).")
print(f"    NOTE (calibrated per adversarial verify): all three lines are PRE-PIVOT")
print(f"    universal-D360 readings canon already withdrew (v0.17.0). The refutations are")
print(f"    CONSISTENT WITH the pivot — which in these contexts REDUCES TO standard")
print(f"    physics (ring winding Z, nuclear charge Z, the actual driver), so the")
print(f"    likelihood ratio framework-vs-standard is 1: ZERO differential support for")
print(f"    the pivot. They confirm only that the withdrawn universal claim deserved")
print(f"    withdrawal. Their proper output is doc-hygiene, not a fourth failure bullet.")
print(f"    Doc-sync flag (for CKR, not edited): resonance-equations.md should carry the")
print(f"    projector-context caveat on these three lines.")

# ======================================================================
# VERDICT
# ======================================================================
print("\n" + "=" * 78)
gates = g0a and g0b
print("VALIDATION:", "machinery checks PASS." if gates else "VALIDATION FAILURE.")
print("VERDICT — the ratio-vs-data test, run in full (calibrated per 3-lens verify):")
print("The framework's zero-parameter claims, tested against every measured value they")
print("contact, show NO statistically significant agreement with data:")
print("  (1) ORDERINGS (its own post-audit claim): ONE WEAK SURVIVING HIT — the CKM")
print("      ordering, p=1/6, generic to any hierarchical distance-decaying texture.")
print("      PMNS: a canon-conceded miss (or, sector-scoped: no claim offered). The")
print("      gap-direction 'hit' is tainted AND double-books the R measurement.")
print("      Family = chance under every pooling choice (P(>=2 of 3)=25%).")
print("  (2) MAGNITUDES (kappa eliminated): everywhere parameter-free, it fails —")
print("      R = 1.889 vs 3 (37%, no parameter can absorb it, on the very masses the")
print("      sites were chosen to fit — the one genuinely damaging result); PMNS off")
print(f"      4.8-{th13_pmns/0.046:.0f}x (no O(1) rescues). The CKM ladder is")
print("      FN-compatible-but-VACUOUS (all three angles absorb at the standard [1/3,3]")
print("      band; nothing beyond ordering predicted). The s13 near-hit is two misses")
print(f"      compensating (~1-in-{round(1/p_any)} under any reasonable null). The kappa")
print("      cross-sector 2.7x documents WHY canon withdrew magnitudes (not a fresh fail).")
print("  (3) EVERYTHING ELSE contacting data is already classified by the audited")
print("      ledger: fit / relabel / coincidence-null / barred-by-scale-freedom.")
print("      The registry headline stands: derived = 0 of 30.")
print("  (4) THE SWEEP found 3 untested claims (flux, charge, water-Schumann) — the")
print("      universal-D360 readings are refuted by the composite experimental record;")
print("      canon had already withdrawn those readings (v0.17.0), so this is doc-")
print("      hygiene confirming the withdrawal was right. CONSISTENT with the pivot;")
print("      ZERO differential support for it (it reduces to standard physics here).")
print("CONCLUSION: one weak surviving hit (CKM ordering, p=1/6) — otherwise the")
print("framework fails, is vacuous under O(1) freedom, or coincides with standard")
print("physics wherever it touches existing data. Nothing statistically significant.")
print("Its distinctive content (selection dynamics, the amplitude law, the penalty")
print("flow) remains UNTESTED not for lack of data but for lack of a DISCRIMINATING")
print("observable: post-pivot, even the corpus's own 12-site ring test confirms")
print("standard physics equally (a Z_12 ring's divisor structure is mathematically")
print("guaranteed). The framework awaits not an experiment but the DESIGN of one —")
print("an observable where its prediction DIFFERS from the standard one. None has")
print("been exhibited. That design problem is the honest frontier.")
print("=" * 78)

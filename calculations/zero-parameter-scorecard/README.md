---
topic: zero-parameter-scorecard
title: "Test it as physics: does any zero-parameter prediction survive contact with measured data?"
question: "CKR: test it as physics — run the ratio-vs-data test. Collect EVERY surviving zero-parameter (no-fit) claim the framework makes that contacts measured data — including a corpus-wide sweep for untested ones — score each against PDG/NuFIT/bedrock experimental values, and calibrate every hit against chance."
date: 2026-07-31
logged: 2026-07-31
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — test it as physics; the blind-spot question), Claude (implementation)]
status: complete
version-context: "Worktree canon docs through v0.20.5 (sm-parameters.md shows later ingestions ≥v0.26.0 exist on other branches; calcs don't bump versions, no collision). The capstone data-test: synthesizes sm-parameters registry + yukawa-hierarchy + flavor-transport + coupling-coincidence + the numerology nulls, adds the ordering/magnitude null-calibration and a 5-agent corpus sweep (wf_ce9d8882) that found and scored 3 previously-untested claims."
scripts: [zero_parameter_scorecard.py]
runs: [run-2026-07-31.txt]
requires: [python3, numpy]
ground-truth:
  - "G0a: p(exact 3-item ordering by chance) = 1/6, verified by permutation enumeration"
  - "G0b: the gap-ratio R = ln(m1/m2)/ln(m2/m3) = (5−2)/(2−1) = 3 exactly on any power-law texture m ∝ S·κ^(e·n) over sites {1,2,5} — κ-, exponent-convention-, and scale-independent (verified over κ∈{0.1,0.24,0.5}, e∈{1,2}, S∈{1,7.3})"
  - "PDG 2024 CKM sines (0.22501/0.04183/0.003732), PDG lepton masses (m_τ=1776.93 MeV), NuFIT NO angles with the θ₂₃ octant band [42°,49°] — all conclusions checked at both octant ends"
verdict: "NO statistically significant zero-parameter agreement with data — one weak surviving hit (CKM ordering, p=1/6, generic to any hierarchical texture); everything else fails, is vacuous under O(1) freedom, or coincides with standard physics. ADVERSARIALLY VERIFIED (3 lenses: flavor-pheno, condensed-exp, bias-red-team — unanimous needs-correction on FRAMING both directions, numbers all confirmed; corrections applied). (1) ORDERINGS (canon's own surviving claim, v0.20.3): CKM θ₁₂>θ₂₃>θ₁₃ HIT at p=1/6 — a genuine untainted cross-sector transfer (lepton-informed sites → quark ordering) but generic to any distance-decaying texture; PMNS = a canon-conceded miss (spectral-triple §5 concedes it verbatim) or, sector-scoped, no claim offered; the lepton gap-direction 'hit' is tainted (sites chosen in view of the data) AND double-books the R measurement. Family = chance under every pooling (P(≥2 of 3)=25%; drop tainted: 44%; CKM alone: p=1/6). (2) MAGNITUDES (κ-eliminated): everywhere parameter-free it fails — R=1.889 vs 3 (37% miss, κ/scale/convention-independent, on the very masses the sites were chosen to fit: THE one genuinely damaging result, and WHY yukawa-hierarchy found α-VEV carrying 94%); PMNS off 4.8–185× (no O(1) rescues; θ₁₃ from flavor-transport Test H); the CKM ladder is FN-compatible-but-VACUOUS (all three angles absorb at the field-standard [1/3,3] O(1) band — the earlier [1/2,2] 's23 fails' was a band artifact); the s13 5.6% near-hit is TWO MISSES COMPENSATING (s13/s23=0.089≠κ=0.244), ~1-in-7 under any reasonable null ([1/2,2]→1-in-5, [1/5,5]→1-in-10); the κ cross-sector 2.73× discord documents why canon withdrew magnitudes, not a fresh failure. (3) LEDGER: all other data contacts already classified — sm-parameters registry derived 0/30 (partial-fit 6 ordering-only, relabel 20, none 4), masses=fit (κ 6%/α 94%), θ₂₃=fit, δ_CP=free phases, m₃=scale fit, coupling triple=coincidence, 137/φ/bismuth=nulls, dimensionful=barred by scale-freedom. (4) SWEEP (5 agents, 30 corpus files): 3 previously-untested data-contact claims found, all in resonance-equations.md (interpretive register) — (a) flux quantization restricted to n∈D₃₆₀ → REFUTED by the composite experimental record (Deaver-Fairbank/Doll-Näbauer 1961 low-n consecutive steps; Geim et al. mesoscopic vorticity counting, stable L=7 and L=11 established; SQUID counting/imaging; bulk vortex lattices at every integer); (b) divisor-aligned charge winding → REFUTED-or-VACUOUS (strong reading: periodic table, Z=7/11/13 stable; charitable per-unit-twist reading: collapses to standard quantization; near-redundant with (a)); (c) water CDs L=λ/2 with Schumann driver → 19,144 km vs the QED-coherence literature's ~0.1 μm CD size (THEORY-predicted — Preparata/Del Giudice ~12.06 eV → λ≈103 nm — and contested observationally; the corpus's own cited source), off 1.9×10¹⁴ even within that literature; the defensible pairing merely restates Preparata (size ~λ not λ/2). All three are PRE-PIVOT universal-D₃₆₀ readings canon already withdrew (v0.17.0): the refutations are CONSISTENT WITH the pivot and give it ZERO differential support (the pivot reduces to standard physics in these contexts — likelihood ratio 1); they confirm the withdrawal was right. Doc-hygiene output: doc-sync flag for resonance-equations.md (CKR's ruling, not edited). THE HONEST FRONTIER (the real answer to 'test it as physics'): the framework's distinctive content remains untested NOT for lack of data but for lack of a DISCRIMINATING OBSERVABLE — post-pivot, even the corpus's own 12-site ring test confirms standard physics equally (a ℤ₁₂ ring's divisor structure is mathematically guaranteed, per dirac-selection). What's needed is not an experiment but the DESIGN of one: an observable where the framework's prediction (the penalty dynamics, the amplitude law under drive, the relaxation flow) DIFFERS from the standard prediction. None has been exhibited. That design problem is the frontier."
canon: ["content/tables/sm-parameters.md (the 30-parameter registry this synthesizes; scorecard confirms its headline derived=0)", "calculations/yukawa-hierarchy + flavor-transport + coupling-coincidence + look-elsewhere-137 + phi_msigma_lookelsewhere + bismuth-proton-neutron-golden-ratio (the piecewise audits rolled up in S3)", "calculations/dirac-selection (why the 12-ring divisor structure is guaranteed → the discriminating-observable gap)", "calculations/resonant-multimode-controls + divisor-window-diffraction (prior tests the sweep matched 9 claims against)", "content/framework/resonance-equations.md (DOC-SYNC FLAG for CKR: the flux/charge/water lines should carry the projector-context caveat — universal readings refuted, pre-pivot)", "memory framework-predicts-only-dimensionless + amplitude-orientation-open-problem (the structural backdrop: only dimensionless reachable; the distinctive content is the unbuilt dynamics)"]
register: "rigorous (numerical + statistical) + a 5-agent corpus sweep + 3-lens adversarial verify (wf_641a07d2, unanimous needs-correction → all corrections applied before commit). Verify caught the bias firing BOTH directions in one calc (instance #14 for the ledger): OVER-credit — 'refutations independently CORROBORATE the v0.17.0 pivot' struck (likelihood ratio 1: the pivot reduces to standard physics in those contexts; agreement carries zero differential support; 'independently' doubly wrong — postdiction of the same failure mode that motivated the pivot); OVER-harsh — 'NO prediction survives' overstated (the CKM ordering hit survives at p=1/6 — say 'one weak surviving hit, no signal'), the κ-discord and ladder lines tested canon-withdrawn magnitude claims (relabeled documentation), the [1/2,2] O(1) band was narrower than the FN-standard [1/3,3] (the 's23 FAILS' was a band artifact), PMNS-miss novelty misstated (canon concedes it verbatim). FACTUAL fixes: water CD ~0.1 μm is theory-predicted (contested), not 'measured'; the 1961 flux papers carry only low-n, high-n rests on Geim et al. + SQUID/imaging (composite citation); charge claim scored REFUTED-or-VACUOUS with the reading fork shown. Also verified fair: the null models (p=1/6 exact; family expectation 1.0 arithmetically right and GENEROUS given the taint; the s13 look-elsewhere robust across null choices), and scoring interpretive-register equations against data (an equation with n∈D₃₆₀ contacts data regardless of register)."
---

# Zero-parameter scorecard — the "test it as physics" run

## What was tested

Every claim in the corpus that (a) contacts measured data and (b) survives with
**zero fit parameters** — plus a 5-agent sweep of all 30 non-SM corpus files for
data-contact claims never tested before (3 found, all scored). Null-calibrated
throughout; adversarially verified (3 lenses) before commit.

## The scoreboard

| Claim family | Result |
|---|---|
| **CKM angle ordering** (canon's surviving claim) | **HIT — the one survivor.** p = 1/6, generic to any hierarchical texture. Genuine cross-sector transfer; not significant. |
| **PMNS ordering** | Canon-conceded **miss** (or sector-scoped: no claim). Robust across the θ₂₃ octant band. |
| **Lepton gap-direction** | Tainted hit (sites data-informed) that double-books R. |
| **Gap-ratio R** (κ-independent) | **1.889 vs 3 — 37% miss no parameter can absorb**, on the very masses the sites were fit to. The one genuinely damaging result. |
| **CKM ladder magnitudes** | FN-compatible-but-**vacuous** (all absorb at the standard [1/3,3] O(1) band). The s13 "5.6% hit" = two misses compensating (~1-in-7). |
| **PMNS magnitudes** | Off **4.8–185×**; no O(1) rescues (θ₁₃: flavor-transport Test H). |
| **Everything in the SM registry** | derived **0** / 30 (partial-fit 6, relabel 20, none 4). |
| **Sweep find: divisor-restricted flux** | Universal reading **refuted** (composite vortex/flux record: every integer winding, incl. 7 and 11). |
| **Sweep find: divisor-aligned charge** | **Refuted-or-vacuous** (periodic table Z=7/11/13 vs a contentless charitable reading). |
| **Sweep find: water L=λ/2 (Schumann)** | Off **1.9×10¹⁴** even within the corpus's own cited (theory-predicted, contested) CD literature. |

All three sweep finds are pre-pivot universal-D₃₆₀ readings canon already
withdrew (v0.17.0): **consistent with the pivot, zero differential support for
it** (it reduces to standard physics in those contexts). Doc-sync flag raised
for [resonance-equations.md](../../content/framework/resonance-equations.md).

## The conclusion, and the real frontier it exposes

**No zero-parameter prediction shows statistically significant agreement with
existing data** — one weak generic hit, everything else fails, goes vacuous, or
coincides with standard physics. And the sharpest finding is about *testability*:
the framework's distinctive content (the penalty dynamics, the drive, the
amplitude law) is untested **not for lack of data but for lack of a
discriminating observable** — post-pivot, even the corpus's own 12-site ring
test confirms standard physics equally (a ℤ₁₂ ring's divisor structure is
mathematically guaranteed). **The framework awaits not an experiment but the
design of one: a single observable where its prediction differs from the
standard prediction. None has been exhibited. That is the honest frontier.**

## Reproduce

```
python3 calculations/zero-parameter-scorecard/zero_parameter_scorecard.py
```

Deterministic, numpy only. G0 gates validate the statistical machinery
(permutation p, R-invariance); PDG/NuFIT values hardcoded with vintage; sweep
and verify workflow IDs in frontmatter.

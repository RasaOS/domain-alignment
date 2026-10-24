---
topic: resonant-multimode-controls
title: "The decisive control — divisor selection gives NO coherence advantage (robust TIE, red-team-hardened); the wave-turbulence/KZ seam closes"
question: "Does Alignment's divisor-of-N selection make a nonlinear resonant network resist thermalization MORE than its triad-count + compactness alone predict — i.e. is the earlier ~1σ hint a real divisor-specific effect or the confound? (Confound-controlled by regression, swept over coupling g, then red-teamed and fixed.)"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — finish the resonant-coupling controls), Claude (implementation), 3-lens adversarial red-team (verification)]
status: complete
version-context: "v0.26.0. The literature-grounded decisive test (alignment-literature-scout: wave turbulence/KZ is the one non-fit amplitude engine in Alignment's regime). Follows resonant-multimode-circulation (raw ~1σ hint, confounded). Two scripts: resonant_multimode_controls.py (regression control + g-sweep) and refit_and_recurrence.py (red-team fixes: saturating fit + recurrence observable)."
scripts: [resonant_multimode_controls.py, refit_and_recurrence.py]
runs: [run-2026-07-28.txt, run-refit-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "energy-conserving three-wave (Manley-Rowe) network, validated (single-triad rel. energy drift 1e-11; network <3e-7); metric = time-avg spectral entropy S/ln(M)∈[0,1]; recurrence = time-MIN 2nd-half entropy"
  - "confound control: regress entropy ~ triad_count + compactness over an 80-90-set random ensemble (triads 0-16, compactness 0.25-1.0); place the divisor set; residual z = (actual-predicted)/resid_std"
  - "swept over N∈{12,24} × g∈{0.3,0.6,1.0}; refit with saturating logit link; named controls {1..M} and sub-divisor scored explicitly"
verdict: "TIE (robust), the seam CLOSES. Divisor-of-N selection buys NO coherence advantage. Residual z (linear / saturating logit): N=12 -0.83/-0.89, N=24 -0.81/-0.71 — g-invariant across g∈{0.3,0.6,1.0}, a clean TIE at every config and under both fits. Divisors are NOT special vs the random ensemble NOR vs the {1..M} control. RED-TEAM-DRIVEN FIXES (a 3-lens adversarial pass caught two framing errors in the first draft — {1..M} is not a clean null, and 'the seam is dead' overreached): (FIX1) the linear-ceiling-artifact hypothesis was TESTED and REJECTED — residuals barely move under a saturating logit fit, so the small negative lean is not a ceiling artifact (but stays a TIE for divisors either way). (FIX2) the recurrence observable (time-MIN entropy) that the time-average was blind to shows NO near-integrability advantage — divisor and {1..M} both recur 'like random' (z +0.65 to +1.32 vs the ensemble); only trivially low-triad sets recur (fewer coupling channels). THE ONE RESIDUAL CURIOSITY: {1..M} — the first-M HARMONIC SERIES, NOT the framework's divisor set — carries an anomalous z=-1.47 to -1.84 that survives the saturating fit; but it is a HIGH-LEVERAGE EXTRAPOLATION point (at/beyond the ensemble's triad range) with NO recurrence signature, so not clean evidence — and it is a DIFFERENT set the framework does NOT privilege (divisors-of-N tie; the non-divisor harmonic series weakly leans, if anything mildly anti-framework). NET: the earlier raw ~1σ hint was triad-density + compactness; there is no divisor-specific, and no clean commensurate-class, coherence engine. The wave-turbulence/KZ seam — the literature's single non-fit amplitude engine matching Alignment's regime — does not deliver a coherence advantage for the framework's selection. Caveats retained: one observable (inter-mode phase-locking / mutual coherence) untested; and per the literature map, even a real KZ effect is a dimensionless exponent, never a value-engine. Scale-freedom + selection-not-engine stand."
canon: ["calculations/resonant-multimode-circulation (the raw ~1σ hint this confound-controls away)", "alignment-literature-scout workflow (KZ/wave-turbulence = the one non-fit amplitude engine; this tests it)", "memory amplitude-orientation-open-problem (this closes the last live seam)", "memory lean-generous-on-interpretive-claims (bias-guarded: the red-team corrected two draft framing errors; leans NOT inflated, seam NOT prematurely declared dead until the fixes ran)"]
register: "rigorous. Energy-conserving three-wave validated; the regression control, the g-sweep, the saturating-fit robustness, the recurrence observable, and the named-set (divisor / {1..M} / sub-divisor) scoring are all exact + deterministic. ADVERSARIALLY VERIFIED by a 3-lens red-team (hidden-effect / over-reading-the-lean / methodology) that materially improved the verdict — it caught that {1..M} is itself anomalous (not a clean null) and that the draft's 'seam is dead' overreached; both corrected by the follow-up run. The residual {1..M} extrapolation curiosity and the one untested observable are flagged, not swept."
---

# The decisive control

## Question

`resonant-multimode-circulation` found the divisor set marginally more coherent
(~1σ) than a triad-matched null, but **confounded** (divisors are triad-dense, so
the null had a wider range → "divisor" tangled with "compact"). You cannot match
both triad-count and range with a random null. So control **both at once** by
regression: regress coherence on (triad-count, compactness) over a random
ensemble, and ask whether the divisor set sits **below** what those confounds
predict. Sweep g; then red-team and fix.

## Key results

- **Divisor set: robust TIE.** Residual z = −0.83/−0.89 (N=12), −0.81/−0.71
  (N=24), linear/saturating fit; g-invariant. Not special vs the ensemble, not
  special vs {1..M}.
- **FIX 1 — ceiling-artifact hypothesis rejected.** The red-team guessed the lean
  was the linear fit extrapolating past entropy=1. A saturating logit fit barely
  changes the residuals → not a ceiling artifact (still a tie for divisors).
- **FIX 2 — recurrence blind-spot came up empty.** Time-MIN entropy (the observable
  the time-average washes out): divisor and {1..M} both recur "like random"
  (z +0.65 to +1.32). No hidden near-integrability effect; only low-triad sets
  recur (trivially — fewer channels).
- **The one curiosity: `{1..M}`** (harmonic series, z −1.47 to −1.84) survives the
  saturating fit — but is a high-leverage **extrapolation** point with no
  recurrence signature, and is **not the framework's divisor set**. Divisors tie;
  the non-divisor harmonic series weakly leans.

## Interpretation

**The last live seam closes, honestly.** The wave-turbulence/KZ regime — the
literature's one non-fit amplitude engine matching Alignment's resonant-coupling
wheelhouse — gives the framework's **divisor selection no coherence advantage**.
The earlier ~1σ hint was triad-density + compactness, confirmed by controlling
both and by two red-team-driven fixes. The only residual anomaly is for `{1..M}`,
a set the framework doesn't privilege, and it's extrapolation-confounded with no
recurrence signature.

Two honest caveats kept: (1) one observable (inter-mode phase-locking / mutual
coherence) is untested — a fully exhaustive close would measure it; (2) even a
real KZ effect would be a dimensionless power-law exponent, never the dimensionful
value-engine the framework's open problems need (per the literature map). So the
practical door is closed: **Alignment's selection is a real *framing* of textbook
commensurate structure, not a coherence or amplitude engine.**

## Reproduce

```
python3 calculations/resonant-multimode-controls/resonant_multimode_controls.py   # regression control + g-sweep
python3 calculations/resonant-multimode-controls/refit_and_recurrence.py          # saturating fit + recurrence
```

Deterministic (seeded), numpy only. Three-wave machinery validated; regression,
g-sweep, saturating-fit, recurrence, and named-set scoring all exact.
Adversarially verified (3-lens red-team, which corrected the draft verdict).

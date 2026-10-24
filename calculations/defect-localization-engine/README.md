---
topic: defect-localization-engine
title: "The defect-localization engine — the exponential-overlap CLASS accommodates the mass hierarchy, but no framework-native rule PREDICTS the values (a fit, by look-elsewhere)"
question: "Best-hope engine test: fermions as defects localized in the internal space, mass = wavefunction overlap (exp-sensitive to position). Does a framework-native (quasicrystal) position rule PREDICT the mass ratios with fewer inputs than outputs — and does localization at least accommodate the exponential SHAPE the polynomial feedback loops could not?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (run, rev2 after adversarial verify). Follows self-consistency-engine (polynomial loops fail → try the EXPONENTIAL/localization mechanism, since the hierarchy is exponential)."
scripts: [defect_localization_engine.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "charged-lepton masses (PDG): m_e=0.5109989, m_mu=105.6584, m_tau=1776.86 MeV; log-gap ratio log(m_e/m_mu)/log(m_mu/m_tau) = 1.8890 (width-independent geometry)"
  - "exp(-x^2/w^2) is the standard split-fermion (Arkani-Hamed–Schmaltz) overlap ansatz — IMPORTED, not framework-derived"
  - "pre-registered 0-param rules (both Gaussian & linear overlap): φ-inflation → 2.618/1.618, {1,2,5} → 7.0/3.0, equal 0,1,2 → 3.0/1.0, equal 1,2,3 → 1.667/1.0 (closest 11.8% off)"
  - "look-elsewhere: only 0.8% of 240 arbitrary integer/√-triple rules land within 5% of 1.889 (0.4% within 3%) — near-hits are chance"
verdict: "Localization is the right mechanism CLASS for the SHAPE but still FITS the VALUES. (SHAPE — a modest, real lesson) the exponential-OVERLAP class accommodates a multi-decade hierarchy from O(1) internal positions (3.5 vs 0.6 decades for a bounded/polynomial map), which the polynomial feedback loops (self-consistency-engine) could not — they regressed to near-uniform. So the mechanism CLASS compatible with the observed hierarchy is localization, not feedback. BUT exp(-x^2/w^2) is an IMPORTED split-fermion ansatz, so this is 'compatible with a standard mechanism', not a framework derivation, and not a prediction. (VALUES — a fit, by look-elsewhere) the width-independent log-gap ratio is 1.889; EVERY pre-registered framework rule misses it by >10% (φ-inflation 2.618, {1,2,5} 7.0, equal 1.667/3.0; closest 11.8%), and the wide-catalog near-hits ({2,5,8}@1.7% etc.) are LOOK-ELSEWHERE artifacts — only 0.8% of 240 arbitrary rules land within 5% (the same numerology trap growth-ratio-search null-tested). So the positions must be tuned ~1 per mass ⇒ 2 params for 2 lepton ratios ⇒ a FIT; mixing is downstream of that fit. NET across the three engine tests: the framework SELECTS and the exponential class accommodates the SHAPE, but no mechanism PREDICTS the VALUES. Derives no number; scale-freedom intact."
canon: ["calculations/self-consistency-engine (polynomial loops fail → this tests the exponential mechanism)", "calculations/growth-ratio-search (the same look-elsewhere / numerology null-test the near-hits fall to)", "content/framework/particles-duality.md (fermions as topological defects — the framework-native basis)", "memory framework-predicts-only-dimensionless; commensurate-vs-incommensurate-tension; lean-generous-on-interpretive-claims (the verify caught an under-searched §2 gate)"]
register: "rigorous (the log-gap-ratio geometry, the pre-registered rule evaluations, the params-vs-outputs count, and the look-elsewhere null are exact + gated; the 'shape' claim is an explicitly-labelled mechanism-CLASS discriminator with the imported-ansatz caveat). Adversarially verified — an earlier §2 gate ('no rule within 10%') was under-searched and false; corrected to pre-registered-miss + look-elsewhere, which is the STRONGER honest position."
---

# The defect-localization engine

## Question

`self-consistency-engine` showed the polynomial/continuous feedback loops FAIL —
they regress to a near-uniform fixed point. But the real mass hierarchy is
**exponential** (m_e/m_τ ≈ 3×10⁻⁴, ~4 decades), and exponentials come from
tunneling / RG / **wavefunction overlap**. The framework says fermions are
**topological defects**; a defect Gaussian-localized at position x_n has overlap
**exp(−x_n²/w²)** with a condensate at the origin (the split-fermion mechanism) —
O(1) positions → exponentially-spaced masses. This is the best-hope engine. Does it
predict, and does it at least accommodate the exponential shape?

## Key results (5/5 gates; rev2 after adversarial verify)

- **§1 — SHAPE: the exponential-overlap CLASS accommodates the hierarchy (modest,
  real).** O(1) positions give a spectrum spanning **3.5 decades** under an
  exponential overlap, vs only **0.6 decade** under a bounded/polynomial response.
  So the mechanism *class* compatible with the observed hierarchy is
  localization, not feedback — a genuine discriminator, and more than the
  polynomial loops (which collapsed to near-uniform) managed. **Caveat (from the
  verify):** `exp(−x²/w²)` is an **imported** standard ansatz, *not*
  framework-derived — this is "compatible with a standard mechanism," not a
  framework explanation, and not a prediction.
- **§2 — VALUES: a fit, by look-elsewhere.** The ratio-of-log-gaps is
  **width-independent** geometry = **1.889**. **Every pre-registered framework rule
  misses it by >10%** (φ-inflation → 2.618, {1,2,5} → 7.0, equal → 1.667/3.0;
  closest 11.8%). A wide catalog *does* contain near-hits (Gaussian {2,5,8} ≈ 1.857,
  1.7% off) — **but these are look-elsewhere artifacts:** only **0.8% of 240
  arbitrary rules land within 5%** of 1.889 (0.4% within 3%), so a near-hit is
  expected by chance (the same trap `growth-ratio-search` null-tested). No
  *principled, pre-specified* rule predicts 1.889.
- **§3 — PARAMS ≈ OUTPUTS ⇒ a fit.** Fitting the 3 lepton masses costs 2 free
  positions for 2 independent ratios (overall scale barred). Params not fewer than
  outputs ⇒ a fit, not a prediction.
- **§4 — Mixing is downstream.** Mixing elements are overlaps of the *same* tuned
  positions — not a free extra output.

## Interpretation

**Localization is the best mechanism we found — and it still doesn't predict the
values.** The honest split:

- **Shape (a modest gain):** the exponential-overlap *class* accommodates a
  multi-decade hierarchy from O(1) inputs, which the polynomial feedback loops could
  not. That identifies the right mechanism *class* (overlap, not feedback) — but via
  an *imported* ansatz, so it is *compatibility*, not derivation or prediction.
- **Values (a fit):** no *principled* framework rule delivers the measured geometry;
  the tempting near-hits are chance (look-elsewhere), exactly as in
  `growth-ratio-search`; the positions must be tuned ~1 per mass.

**Net across all three engine tests** (`growth-ratio-search`,
`self-consistency-engine`, this): the framework **selects**, and the
exponential-overlap class **accommodates the shape** of the hierarchy — but **no
mechanism predicts the values.** It is the substrate's **selection + structure
theory** (the "thermodynamics"), not its value-engine.

### Honesty note (the verify earned it)

The first version of §2 asserted a false universal ("no 0-parameter rule gives
1.889, all miss >10%") — it was *under-searched*. Adversarial verification found
wide-catalog near-hits, and the fix made the conclusion **stronger**: the
pre-registered rules genuinely miss, and the near-hits are demonstrably
look-elsewhere. The "shape" claim was likewise trimmed from "explains / a real
advance" to a labelled mechanism-*class* discriminator with the imported-ansatz
caveat. A logged instance of the over/under-credit calibration, caught and fixed.

## Reproduce

```
python3 calculations/defect-localization-engine/defect_localization_engine.py
```

Deterministic (seeded). numpy only, no network. The log-gap geometry, the
pre-registered rule evaluations, the params-vs-outputs count, and the
look-elsewhere null are exact + gated.

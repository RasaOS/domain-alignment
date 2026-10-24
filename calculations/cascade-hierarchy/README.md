---
topic: cascade-hierarchy
title: "The cascade — sequential mirror-SSB breakings do NOT build the mass hierarchy (forced factors too small; fitted = a fit)"
question: "mirror-breaking-engine gave O(1) SSB factors. The cascade hope: k sequential breakings MULTIPLY into an exponential hierarchy (real in physics — successive phase transitions). Does a cascade of FORCED SSB factors reach the lepton ladder's span (3.54 decades) AND its non-geometric pattern (log-gap ratio 1.889) in the few steps 3 generations allow — or only as a fit?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — chase the cascade), Claude (implementation)]
status: complete
version-context: "v0.26.0. Follows mirror-breaking-engine (SSB real but O(1)); this tests the one remaining route to a hierarchy FROM breaking — multiplicative composition. Problem-1 (amplitude/mass) face of memory amplitude-orientation-open-problem."
scripts: [cascade_hierarchy.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "charged-lepton ladder (log10, from electron): [0, 2.315, 3.541]; log-gaps [2.315, 1.226]; gap-ratio 1.889 (NON-geometric); full charged-fermion span 5.53 decades"
  - "FORCED per-step SSB factors recomputed inline (n=3 mirror-SSB gap ratios): M=12→3.32×, M=30→5.48×, M=60→3.17×, M=360→3.29× (log-factors 0.50–0.74); one step buys ≤ ~5.5×"
verdict: "NEGATIVE, decisive. The cascade does NOT deliver the hierarchy. (Q1 span) two FORCED SSB steps span 1.26 decades; the lepton ladder needs 3.54 — undershoots by 2.28. Even the best case (two 15× steps) reaches only 2.35 decades < 3.54; a 2-step cascade would need ~59×/step and forced SSB gives ≤5.5×. The full fermion span (5.53) is worse. (Q2 pattern) the required log-gap ratio is 1.889 (non-geometric); forced factors give ~1.4 and a uniform cascade is geometric (ratio→1) — the pattern is not reproduced without per-step tuning. (Q3 params) 2 lepton gaps need 2 factors: FORCED → 0 free params but wrong (undershoots + wrong ratio); FREE → 2 params for 2 gaps = an exact FIT, not a prediction. (Q4 null) 0.00% of random SSB-range [2–15×] 2-step cascades land within 0.15 decade of the ladder — the range CANNOT even reach it (2·log₁₀15 = 2.35 < 3.54). NET: multiplicative breaking relocates 'why these masses' to 'why these factors,' the framework does not force the needed factors, and they are quantitatively too small regardless. Fifth independent engine hunt to come back negative (with growth-ratio, self-consistency, localization, multiplicity). Derives no number; scale-freedom intact."
canon: ["calculations/mirror-breaking-engine (supplies the forced O(1) factors this cascades; SSB real but too weak)", "calculations/defect-localization-engine (the only mechanism that reaches the decades — exp/overlap — but by importing the ansatz)", "memory amplitude-orientation-open-problem (Problem-1 face; this closes the cascade door)", "memory framework-predicts-only-dimensionless (scale-freedom — this is another empirical confirmation)"]
register: "rigorous. The lepton ladder, the inline-recomputed forced SSB factors, the span arithmetic, the pattern (gap-ratio) comparison, the parameter count, and the null (0.00% within 0.15 dec; the analytic reach bound 2·log₁₀15 < 3.54) are all exact + deterministic."
---

# The cascade

## Question

`mirror-breaking-engine` confirmed spontaneous symmetry breaking is real but only
O(1) (≤1.2 decades). The one remaining route to a hierarchy *from* breaking: a
**cascade** — k sequential breakings whose O(1) factors **multiply** into decades
(a real mechanism: successive phase transitions). Does a cascade of the
**framework-forced** SSB factors reach the lepton ladder — span (3.54 decades)
*and* non-geometric pattern (log-gap ratio 1.889) — in the few steps three
generations allow? Or only as a fit?

## Key results

- **Q1 span — undershoots by 2.28 decades.** Two forced SSB steps span **1.26**
  decades; the lepton ladder needs **3.54**. Even two maximal (15×) steps reach
  only 2.35 < 3.54. Forced SSB (≤5.5×) is far too small; you'd need ~59×/step.
- **Q2 pattern — wrong.** The lepton ladder is non-geometric (gap ratio **1.889**);
  forced factors give ~1.4 and a uniform cascade is geometric (→1). Not
  reproduced without per-step tuning.
- **Q3 params — forced fails, fitted is a fit.** 2 gaps, 2 factors: forced → 0
  params but wrong; free → 2 params for 2 gaps = an exact fit, not a prediction.
- **Q4 null — the range can't even reach it.** 0.00% of random SSB-range 2-step
  cascades land within 0.15 decade of the ladder; analytically 2·log₁₀15 = 2.35 <
  3.54.

## Interpretation

**The cascade does not deliver the hierarchy.** Multiplicative breaking relocates
"why these masses" to "why these factors," and (a) the framework doesn't force the
factors, (b) they're quantitatively too small even cascaded, and (c) the pattern
needs tuning. This is the **fifth** independent engine hunt to return negative
(growth-ratio, self-consistency, localization, multiplicity, cascade). The
exponential mass hierarchy is not framework-derivable by any mechanism tried; the
only thing that reaches the decades is imported exp/overlap. Scale-freedom stands,
now hard.

## Reproduce

```
python3 calculations/cascade-hierarchy/cascade_hierarchy.py
```

Deterministic, numpy only. Forced factors recomputed inline; span/pattern/param/
null all exact.

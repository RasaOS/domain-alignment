---
topic: garage-ring-spec-fix
title: "Three garage designs came back — my spec was impossible, and all three named the same real enemy"
question: "CKR: what did the three designs come back with? (LC / acoustic / mechanical, workflow wf_1d96efd0) — and what do their findings force?"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — build the garage version), Claude (implementation), 3 design agents (wf_1d96efd0)]
status: complete
version-context: "v0.27.0. Synthesis node after the three-platform design workflow; corrects the requirement set from ring-test-build and adds a mandatory protocol step."
scripts: [garage_ring_spec_fix.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "C12 symmetry theorem: w_k = w_(12-k) EXACTLY, so 12 modes carry only 7 distinct eigenfrequencies (5 doublets + 2 singlets) — verified"
  - "every doublet is uniformly allowed or forbidden, for every sector m | 12 — verified exhaustively; for m=2 the 7 lines ALTERNATE A F A F A F A"
  - "amplitude extrapolation: fitting shift(A) = lambda + c*A^2 recovers lambda to 2.4% even when the artifact is 4x LARGER than the signal at full drive; null returns 1.4% of lambda on pure-artifact data"
verdict: "TWO CORRECTIONS, BOTH TO THE EXPERIMENT RATHER THAN THE HARDWARE. (1) MY SPEC WAS IMPOSSIBLE — AND UNNECESSARY. I required all 12 modes individually resolvable; all three designers independently reported this is unachievable on ANY platform, because a ring with exact C_N symmetry has w_k = w_(N-k) EXACTLY, so 12 modes carry only SEVEN distinct frequencies (five doublets + two singlets). No Q resolves a degeneracy. They were right and I was wrong. But it does NOT hurt the test: garage-ring-disorder already proved degenerate partners SHARE allowed/forbidden status (m|N => [m|k <=> m|N-k]), so each doublet is uniformly one or the other and the 7 distinct lines carry the ENTIRE two-level pattern — verified for every sector, and for m=2 they even ALTERNATE (A F A F A F A), the cleanest signature available. REVISED REQUIREMENT: resolve 7 distinct lines, not 12 — LC clears it by 4.2x at the worst pair, mechanical by 34x. (2) THE REAL ENEMY, NAMED INDEPENDENTLY BY ALL THREE: drive-dependent frequency pulling (core nonlinearity / Duffing / heating). It is uniquely dangerous because the protocol compares ONE mode across TWO DRIVE settings, so any drive-to-frequency coupling forges exactly the signature being sought — 'a false positive with precisely the right symmetry, and no amount of averaging removes it'. THE CONTROL THAT KILLS IT: lambda is a MASS term and therefore AMPLITUDE-INDEPENDENT, while Duffing pulling scales as A^2. Sweep the drive amplitude and fit shift(A) = lambda + c*A^2 — the intercept is physics, the slope is the artifact, and they are ORTHOGONAL rather than degenerate. Validated on synthetic data: lambda recovered to 2.4% even with an artifact 4x LARGER than the signal at full drive, and the null returns only 1.4% of lambda on a pure-artifact dataset. AMPLITUDE EXTRAPOLATION IS NOW A MANDATORY PROTOCOL STEP. THE THREE DESIGNS: LC $466 / Q~130 / 7 days / 4.2x margin / ~32 ppm-per-C (C0G + iron-powder tempcos partly cancel), exact digital 12-phase control, per-site trimmers, comb inside one ADALM2000 octave. ACOUSTIC $466 / Q~110 / 9 days — superb readout (soundcard, df/f ~ 1e-9 in 10 s) and exact phase control, but tempco 1652 ppm/C (~50x worse) and its own designer flagged the thermal enclosure as a SHARED ACOUSTIC VOLUME that breaks nearest-neighbour-only coupling; this confirms garage-ring-disorder's prediction that acoustic cannot reach the floor. MECHANICAL $491 / Q~1700 / 16 days / 34x margin — best physics by far because the coupling can be made STRONG (4*kappa/w0^2 = 1, 41% fractional bandwidth), surviving even total vacuum loss (5.1x in air); this directly exploits garage-ring-disorder's finding that disorder must bridge the DISPERSION, not the linewidth. RECOMMENDATION: build LC first as the fastest route to a working rig; hold MECHANICAL as the precision follow-up if LC's drive-pulling control proves marginal; ACOUSTIC is a fine teaching rig but is ruled out as the measurement instrument."
canon: ["calculations/garage-ring-disorder (proved the degeneracy protection that makes 7 lines sufficient, and predicted acoustic's drift failure — both confirmed here by independent designers)", "calculations/ring-test-build (the protocol this amends: amplitude extrapolation becomes a mandatory step, and the resolvability requirement is corrected 12 -> 7)", "calculations/twelve-ring-which-m (the m = gcd(n,12) sectors whose A/F line patterns are enumerated here)", "calculations/ring-q-budget (the garage tier these three designs instantiate)"]
register: "rigorous (numerical verification + synthesis of three independent design studies). Notable: this records a SPEC ERROR OF MINE caught independently by all three designers — the 12-resolvable-modes requirement is impossible by a C_N symmetry theorem — and the correction is verified rather than asserted (7 lines, uniform doublet status, exhaustive over all m | 12). The amplitude-extrapolation control is validated in both directions: it recovers lambda under an artifact 4x the signal, AND it does not manufacture a detection from pure artifact. Design numbers (cost, Q, tempco, build days) are CITED from the three design agents, tier: agent-reported-not-independently-verified; the physics claims derived from them (degeneracy, doublet status, amplitude scaling) are computed here."
---

# What the three designs came back with

## They caught a spec error of mine — all three, independently

I required **all 12 modes individually resolvable**. That is **impossible on any
platform**: a ring with exact C_N symmetry has **w_k = w_(N-k) exactly**, so 12
modes carry only **seven distinct frequencies** (five doublets + two singlets). No
Q resolves a degeneracy. They were right; I was wrong.

**But the test never needed 12.** `garage-ring-disorder` already proved degenerate
partners *share* allowed/forbidden status, so each doublet is uniformly one or the
other:

| sector m | the 7 lines (k = 0..6) |
|---|---|
| 2 | **A F A F A F A** — perfect alternation |
| 3 | A F F A F F A |
| 4 | A F F F A F F |
| 6 | A F F F F F A |

**Seven lines carry the entire pattern.** Revised requirement: resolve 7, not 12 —
LC clears it 4.2x, mechanical 34x.

## All three named the same real enemy

**Drive-dependent frequency pulling.** It is uniquely dangerous because the
protocol compares one mode across two *drive* settings, so any drive-to-frequency
coupling forges exactly the signature — *"a false positive with precisely the right
symmetry, and no amount of averaging removes it."*

**The control that kills it:** lambda is a *mass* term, so it is
**amplitude-independent**; Duffing pulling scales as **A^2**. Sweep drive amplitude
and fit **shift(A) = lambda + c*A^2** — intercept is physics, slope is artifact,
and they are **orthogonal**.

Validated: lambda recovered to **2.4%** with an artifact **4x larger** than the
signal at full drive; the null returns **1.4%** of lambda on pure-artifact data.
**This is now a mandatory protocol step.**

## The three designs

| | cost | Q | days | gap/FWHM | tempco |
|---|---|---|---|---|---|
| **LC** | $466 | ~130 | 7 | 4.2x | **~32 ppm/C** |
| acoustic | $466 | ~110 | 9 | — | 1652 ppm/C |
| **mechanical** | $491 | ~1700 | 16 | **34x** | 141 ppm/C |

**Acoustic** has superb readout (soundcard, df/f ~ 1e-9 in 10 s) but a 1652 ppm/C
medium, and its own designer flagged the thermal enclosure as a **shared acoustic
volume** that breaks nearest-neighbour-only coupling — confirming the earlier
prediction that acoustic cannot reach the floor.

**Mechanical** wins the physics by far: strong coupling (4*kappa/w0^2 = 1, 41%
fractional bandwidth) gives a **34x** margin that survives *total vacuum loss*
(5.1x in air) — directly exploiting the finding that disorder must bridge the
**dispersion**, not the linewidth.

**LC** is the fastest route to a working rig: 7 days, best tempco, exact digital
phase control, per-site trimmers.

## Recommendation

**Build LC first.** Hold **mechanical** as the precision follow-up if LC's
drive-pulling control proves marginal. **Acoustic** is a fine teaching rig, ruled
out as the measurement instrument.

## Reproduce

```
python3 calculations/garage-ring-spec-fix/garage_ring_spec_fix.py
```

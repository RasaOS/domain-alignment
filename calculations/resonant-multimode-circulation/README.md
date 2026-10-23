---
topic: resonant-multimode-circulation
title: "Multimode circulation — a MARGINAL, CONFOUNDED hint that divisor networks resist thermalization better than triad-matched nulls (~1σ; the first non-dead framework-favorable signal)"
question: "In the one regime a divisor/gcd-LCM selection could add value — simultaneous multi-mode internal resonance in a NONLINEAR network — does the divisor structure make energy circulate more coherently (resist thermalization), and does it beat a null MATCHED on triad count (isolating structure from mere triad density)?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — resonant accumulation / coupling at the right ratio), Claude (implementation)]
status: complete
version-context: "v0.26.0. The resonant-coupling direction (the framework's actual wheelhouse: dimensionless ratio-SET selection, conservation-respecting). Design from the resonant-coupling-scout workflow (recommended Design 2). Related: memory amplitude-orientation-open-problem."
scripts: [resonant_multimode.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "energy-conserving three-wave (Manley-Rowe) network: for every triad f_i+f_j=f_k, db_i=-ig b_k conj(b_j) etc. VALIDATED: single triad {1,2,3} relative energy drift 3.2e-11; network drift <1.4e-7 (energy Σf|b|² conserved analytically per triad and numerically)"
  - "metric = time-averaged spectral entropy of modal energy S/ln(M) ∈ [0,1] (0=coherent, 1=thermalized); Alignment Index A=1-S/ln(M)∈[0,1] bounded by construction (over-unity tripwire)"
  - "Sidon (triad-free) sanity: entropy ~0.08-0.12 (no triads → no coupling → stays coherent) — metric validated in both limits"
verdict: "MARGINAL + CONFOUNDED — a HINT, not a finding; the first framework-favorable signal all session that survived a first pass. Headline (divisor vs triad-count-matched non-divisor null): the divisor set is CONSISTENTLY more coherent (lower spectral entropy) across all three N — Δ = +0.039 (N=12), +0.040 (N=24), +0.030 (N=60). Consistent in sign and magnitude. BUT: (1) SIGNIFICANCE is only ~0.8-1.2σ per N relative to the null's set-to-set spread (the divisor is one set ~1σ into the coherent tail of the triad-matched-null distribution); combined across 3 N ~1.6σ — short of any claim threshold. (2) CONFOUNDED: divisor sets are UNUSUALLY triad-dense, so to match their triad count the null had to be drawn from a wider range [1,4M] than the divisors' [1,N]; 'divisor more coherent' may therefore be 'compact/harmonic-series-like set more coherent,' NOT divisor-specific. Two live, UNSEPARATED hypotheses: (a) an artifact of null range/compactness; (b) a real effect — divisor triad-networks are more structured/near-integrable than random triad-matched networks and resist thermalization. (3) single coupling g=0.6, single seed-mode/integration-time — no robustness sweep. Coarse null (random [1,N], fewer triads) is LOWER entropy than divisor (0.50-0.61 vs 0.74) — expected (less coupling), which is why the triad-MATCHED null is the fair comparison. NET: real, clean measurement of a marginal, confounded, unreplicated hint. DECISIVE CONTROLS (unrun): a range/compactness-matched null to separate (a) from (b); a g-sweep; more null sets + seeds for tighter CIs. Until then it is a HINT. Derives no number; conservation respected (A∈[0,1]); scale-freedom intact."
canon: ["resonant-coupling-scout workflow (framework E360 content + physics map + this design)", "memory amplitude-orientation-open-problem (the selection-vs-engine thread; this is the resonant-coupling probe in the framework's wheelhouse)", "memory lean-generous-on-interpretive-claims (CRITICAL here — resisted reading a consistent ~1σ framework-favorable effect as a result; flagged the range confound myself)", "content/framework/resonant-energy.md + resonant-cavity.md (κ_{n→m}≈1 iff n·m∈D, Alignment Index A∈[0,1] — the coupling formalism this operationalizes)"]
register: "rigorous for the MECHANISM and conservation (three-wave EOM validated: single-triad energy drift 3e-11, network <1.4e-7; Sidon triad-free sanity → coherent as required; the divisor-vs-null entropy comparison is an EXACT measurement). The INTERPRETATION is explicitly a flagged HINT: the effect is sub-2σ and confounded by the null's range, so it is NOT a claim and requires the named controls. Bias guard applied and documented — a consistent framework-favorable ~1σ effect was NOT promoted to a result."
---

# Multimode circulation

## Question

The scouts (resonant-coupling-scout) agreed on the ONE regime where a
divisor/gcd-LCM selection could add non-trivial value: **simultaneous multi-mode
internal resonance in a NONLINEAR network**, where energy either circulates
coherently or thermalizes. Does the divisor structure resist thermalization — and
does it beat a null **matched on triad count** (separating divisor structure from
mere triad density)?

## Key results

- **Machinery validated.** Energy-conserving three-wave network; single-triad
  relative energy drift 3×10⁻¹¹, network <1.4×10⁻⁷. Sidon (triad-free) sanity →
  entropy ~0.1 (no coupling → coherent). Metric sound in both limits.
- **The hint.** Divisor sets are consistently more coherent than the
  triad-matched null: Δ entropy = +0.039 / +0.040 / +0.030 for N = 12 / 24 / 60.
  Same sign, same size, all three.
- **But only ~1σ.** Each is 0.8–1.2σ relative to the null's set-to-set spread;
  combined ~1.6σ. Not a claim.
- **And confounded.** Divisor sets are unusually triad-dense, so the matched null
  had to be drawn from a wider range [1,4M] than the divisors' [1,N]. "Divisor
  more coherent" may be "compact/harmonic set more coherent" — unseparated.

## Interpretation

**A hint, not a finding — but the first non-dead one.** After six flatly-negative
engine hunts, this is the first framework-favorable signal that a first-pass null
didn't kill. Two live hypotheses remain unseparated: (a) a boring artifact of the
null's range/compactness; (b) a genuine, mildly interesting effect — that the
divisor lattice's triad network is more *structured / near-integrable* than a
random network of equal connectivity, so it thermalizes less. Only the controls
below can tell them apart. The disciplined stance: **do not call this anything
until a range-matched null and a g-sweep are run.**

## Decisive controls (unrun)

1. **Range/compactness-matched null** — non-divisor sets matched on triad count
   *and* drawn from [1,N] (or with matched value-spread), to kill hypothesis (a).
2. **g-sweep** — divisor vs matched null across coupling strengths (0.3–1.5); a
   real effect should persist in some regime, noise will flicker.
3. **Tighter CIs** — 20–50 null sets, more seeds.

## Reproduce

```
python3 calculations/resonant-multimode-circulation/resonant_multimode.py
```

Deterministic (seeded), numpy only. Energy-conserving three-wave RK4 (validated);
spectral-entropy metric; divisor vs triad-matched null.

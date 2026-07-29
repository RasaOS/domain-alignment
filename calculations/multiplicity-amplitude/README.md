---
topic: multiplicity-amplitude
title: "The multiplicity door — 'amplitude = φ(d)' cannot supply the engine (structural bound + look-elsewhere)"
question: "The amplitude problem: selection gives a space but no amplitudes on it. One framework-native candidate for the amplitude is the MULTIPLICITY of each allowed harmonic (in Z_N, the modes of period d number φ(d), and Σ_{d|N} φ(d)=N). Does 'amplitude ∝ φ(d)' (or any simple per-mode weight on the divisor lattice) reproduce the observed fermion spectrum with zero tuned parameters?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (post-referee on the θ23 paper; opens the amplitude/orientation open problem — see memory amplitude-orientation-open-problem). First test of the 'amplitude' half of engine-vs-selection."
scripts: [multiplicity_amplitude.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "divisor lattice of N=360: 24 divisors; φ(d) computed and verified Σ_{d|360} φ(d)=360 (exact)"
  - "charged-fermion mass hierarchy (PDG, dimensionless span): all 9 span 5.53 decades (e 0.511 MeV → t 172.76 GeV); charged leptons e,μ,τ span 3.54 decades"
  - "mixing angles (NuFIT-ish): θ12≈33.4°, θ23≈49°, θ13≈8.6° — all O(1), span < 1 decade"
verdict: "NEGATIVE, structural. 'Amplitude = multiplicity' does not open. (1) φ(d) spans only 1.98 decades; EVERY per-mode weight tested (φ(d), d, 1/d, φ(d)/d, d/φ(d), σ(d), τ(d)) spans ≤ 2.56 decades, because any function of d is bounded by d ≤ N = 360, so the max achievable span is log₁₀(N) = 2.56 decades. The fermion hierarchy needs 5.53 decades — to reach it a per-mode weight would need a cycle N ≈ 10^5.53 ≈ 3×10⁵, which destroys the '24 divisors = structure' picture. Multiplicity gives NO exponentiation; the hierarchy is exponential (cf. defect-localization: only an exp/overlap mechanism reaches the decades, and that imports its ansatz). (2) The only regime a compressed weight could touch — O(1) mixing angles — is look-elsewhere: 3.4% of φ(d)/φ(d′) ratios land within 5% of the θ12/θ23 target by chance, so any 'match' there is expected, not evidence. NET: amplitude ≠ multiplicity. The DIAGNOSTIC is the compression itself — a SYMMETRIC selection-weight yields a symmetric (flat, low-dynamic-range) spectrum, while the real amplitudes are ASYMMETRIC and exponential. That points off the selection (symmetric) side and onto the mirror/asymmetric side (chiral-symmetry-breaking; the 'cracked mirror'/neutrino) — the next test. Derives no number; scale-freedom intact."
canon: ["memory amplitude-orientation-open-problem (this is the first probe of that open problem's amplitude half)", "calculations/defect-localization-engine (the hierarchy is exponential — polynomial/per-mode weights can't reach it; localization can but by importing the ansatz)", "calculations/self-consistency-engine + growth-ratio-search (prior engine tests: symmetric/feedback structure → trivial/flat)", "content/framework/parity-violation.md + the-cycle.md (the 'one cracked mirror' primitive the mirror-side next test would connect to)", "memory framework-predicts-only-dimensionless; lean-generous-on-interpretive-claims"]
register: "rigorous (the divisor lattice, φ(d), the Σφ(d)=N check, the per-mode span computations, the log₁₀(N) structural bound, and the look-elsewhere fraction are all exact + deterministic). The 'mirror side is where the amplitude lives' reading is an explicitly-flagged POINTER to the next test, not a claim proved here."
---

# The multiplicity door

## Question

The **amplitude problem** (see memory `amplitude-orientation-open-problem`): the
selection rule hands you a *space* — the allowed harmonics (divisors of the
cycle) — but nothing on it. No amplitudes, no weights, no occupation. The one
**framework-native** candidate for the amplitude we had not yet tried: the
**multiplicity** of each allowed harmonic. In the cyclic group Zₙ the number of
modes of period exactly `d` (for `d | N`) is Euler's totient **φ(d)**, and
`Σ_{d|N} φ(d) = N`. So each allowed harmonic carries a natural, zero-parameter
weight φ(d).

Does **amplitude ∝ φ(d)** — or any simple per-mode weight on the divisor lattice
— reproduce the observed fermion spectrum with **no tuned parameters**? This is
the "numerology door," so it is tested with pre-registered laws + a
look-elsewhere null, per `growth-ratio-search` discipline.

## Key results

- **§1 — the multiplicity spectrum is too compressed.** φ(d) over the 24
  divisors of 360 spans only **1.98 decades**. Every pre-registered per-mode law
  (φ(d), d, 1/d, φ(d)/d, d/φ(d), σ(d), τ(d)) spans **≤ 2.56 decades**.
- **§2 — the structural bound (why this is not fixable by choosing a cleverer
  weight).** Any weight that is a function of `d` is bounded by `d ≤ N = 360`, so
  the maximum span any per-mode weight can produce is **log₁₀(N) = 2.56
  decades**. The charged-fermion hierarchy needs **5.53 decades**. Reaching it
  would require a cycle **N ≈ 3×10⁵**, which destroys the "24 divisors =
  structure" picture. Multiplicity supplies **no exponentiation**; the hierarchy
  is **exponential**. (Consistent with `defect-localization-engine`: only an
  exp/overlap mechanism spans the decades — and that *imports* its ansatz.)
- **§3 — the one soft regime is look-elsewhere.** A compressed weight could only
  plausibly touch **O(1) mixing angles** (span < 1 decade). But **3.4%** of
  φ(d)/φ(d′) ratios land within 5% of the θ12/θ23 target *by chance* — so a
  "match" there is expected, not evidence. (Same trap `growth-ratio-search`
  null-tested.)

## Interpretation

**Amplitude ≠ multiplicity.** The door does not open — and the *way* it fails is
the signal. A **symmetric** selection-weight (φ(d) treats every mode of a given
period identically) produces a **symmetric, compressed, flat** spectrum. The
real amplitudes are **asymmetric and exponential** (a 5.5-decade hierarchy). So
the amplitude does not live on the symmetric selection side at all — it lives on
the **mirror/asymmetric side**: the chiral-symmetry-breaking that turns a
massless (mirror-symmetric) fermion into a massive (mirror-broken) one, with the
neutrino as the extreme "cracked mirror." That is the next test — *not* proved
here, flagged as the direction the compression points.

## Reproduce

```
python3 calculations/multiplicity-amplitude/multiplicity_amplitude.py
```

Deterministic, numpy only, no network. The divisor lattice, φ(d), the Σφ(d)=N
check, the span computations, the log₁₀(N) bound, and the look-elsewhere fraction
are all exact.

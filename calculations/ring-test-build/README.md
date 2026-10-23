---
topic: ring-test-build
title: "The 12-site ring test, BUILT — simulator + analysis pipeline, validated before any data exists"
question: "CKR: let's build the ring test. (twelve-ring-which-m fixed m = gcd(n_drive,12) with zero freedom and identified the discriminating observable; this builds the experiment: a faithful simulator under both hypotheses, the estimator that will be applied to real data, and the validation that it recovers a known injected λ.)"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — build it), Claude (implementation)]
status: complete
version-context: "v0.27.0 (the sub-cycle correction). Terminal build node: zero-parameter-scorecard → water-as-venue → predicted-ratio-a7-a6 → derive-n-from-symmetry → sub-cycle-repair-vs-corpus → the-pre-registered-ratio → twelve-ring-which-m → HERE. Implements the corpus's own device (selection-rule.md §9, alignment-laws.md Law 1) with the missing m supplied."
scripts: [ring_test.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "numeric 12-site ring eigenvalues vs the closed form ω_k² = ω₀² + 4κ·sin²(πk/N): max |diff| = 8.9e-16"
  - "estimator recovers an injected λ = 2.0e-3 as λ̂ = 1.9988e-3 (0.1% error)"
  - "P1 validated: allowed-mode shifts max |Δ| = 1.25e-5 = 0.6% of λ (consistent with zero)"
  - "NULL validated: on λ=0 data the forbidden-vs-allowed separation is 7.8e-6 ≪ λ — the estimator manufactures no signal"
verdict: "BUILT AND VALIDATED — ALL GATES PASS. The key design decision: MEASURE FREQUENCIES, NOT AMPLITUDES. The penalty enters the equation of motion as an added mass on forbidden modes (ω_k² → ω_k² + λ), so a forbidden mode's RESONANCE SHIFTS UP by exactly λ in ω². A resonance frequency is measurable to ~1/Q; an amplitude is not — this converts the weak amplitude-deficit test into a sharp frequency-shift test and buys orders of magnitude of sensitivity. THE PRE-REGISTERED PREDICTIONS (frozen before any data): P1 allowed modes (k ≡ 0 mod m) shift by ZERO exactly — any nonzero shift on an allowed mode falsifies the law, zero free parameters, no fit; P2 forbidden modes all shift by the SAME constant λ, independent of k — a k-dependent shift refutes the projector form; P3 λ itself is the single fitted number. VALIDATION RESULTS: (a) ring dispersion verified against the closed form to 8.9e-16; (b) with an injected ground-truth λ = 2.0e-3 unknown to the estimator, λ̂ = 1.9988e-3 — 0.1% error; (c) P1 holds — allowed-mode shifts are ≤1.25e-5, i.e. 0.6% of λ, consistent with zero; (d) P2 holds — the forbidden-mode shift is k-independent to 0.1% spread; (e) THE NULL HOLDS — run on standard (λ=0) data the estimator returns a forbidden-vs-allowed separation of 7.8e-6 ≪ λ, i.e. it does NOT manufacture a signal from standard physics. SENSITIVITY: the resolvable shift is set by the linewidth, λ_min ≈ 2ω²/Q — so Q is the whole ballgame. A modest Q = 10⁴ acoustic/mechanical ring already probes λ/ω² ~ 2e-4; Q = 10⁶ reaches 2e-6. THE PROTOCOL (5 steps, in order): (0) build the ring at the highest available Q and measure its linear dispersion with NO main drive — this baseline is measured first and FROZEN; (1) DECLARE the drive mode n, which fixes m = gcd(n,12) with zero freedom — write m down before measuring; (2) drive at n, probe each mode k = 1..11 with a weak second actuator, fit each resonance; (3) compute Δ(ω_k²) against the frozen baseline; (4) test P1 → P2 → P3 in that order; (5) REPEAT with a different drive n′ (hence m′) so the SAME physical mode crosses from forbidden to allowed — the ring's dissipation, geometry and actuator response are identical between runs and cancel, so only the arithmetic changes. That cross-over is the signature no standard mechanism produces. NET: the analysis pipeline is written, validated on synthetic data with known ground truth, and frozen BEFORE any real data exists — which is what makes this a genuine pre-registration rather than a fit."
canon: ["calculations/twelve-ring-which-m (fixed m = gcd(n_drive,12) and identified the injection/cross-over observable — this builds it)", "calculations/the-pre-registered-ratio (P1/P2/P3 — this is their concrete instantiation, with P1 upgraded from an amplitude test to a frequency test)", "content/framework/selection-rule.md §9 (the corpus's own 12-site ring experiment — this supplies its missing m, its estimator, and its validated protocol)", "content/framework/alignment-laws.md Law 1 (the falsification clause — this is its executable form)", "calculations/derive-the-dynamics (the λ-as-added-mass structure the frequency shift exploits)"]
register: "rigorous (numerical simulation + estimator validation against known ground truth). Constructive terminal build. The load-bearing validation is the NULL test (D4): the estimator returns no signal on λ=0 data, which is what distinguishes a pre-registered analysis from a fit. Honest scope: this is a SIMULATOR and an analysis pipeline, not hardware and not data — no physical claim is made or tested here; the deliverable is that the analysis is written and frozen in advance. The Lorentzian-response and centroid-estimator choices are explicit modelling decisions stated in the script; the P1/P2 predictions do not depend on them (they are properties of the added-mass structure), only the specific noise-limited error bars do."
---

# The ring test — built

## The design decision that makes it work

**Measure frequencies, not amplitudes.** The penalty enters as an added mass on
forbidden modes:

```
ω_k²  →  ω_k² + λ·χ_forbidden(k)
```

so a forbidden mode's **resonance shifts up by exactly λ in ω²**. A resonance
frequency is measurable to ~1/Q; an amplitude is not. This turns the weak
amplitude-deficit test into a sharp frequency-shift test and buys orders of
magnitude of sensitivity.

## What is pre-registered (frozen before any data)

| | prediction | free params |
|---|---|---|
| **P1** | allowed modes (k ≡ 0 mod m) shift by **zero, exactly**. Any nonzero shift **falsifies** the law. | **0** |
| **P2** | forbidden modes all shift by the **same constant**, independent of k. A k-dependent shift refutes the projector form. | **0** |
| **P3** | λ = that common shift | 1 |

## Validation — it recovers a known truth, and stays silent on the null

| check | result |
|---|---|
| ring dispersion vs closed form | max diff **8.9×10⁻¹⁶** |
| recover injected λ = 2.0×10⁻³ | **λ̂ = 1.9988×10⁻³** (0.1% error) |
| P1: allowed modes unshifted | max \|Δ\| = 1.25×10⁻⁵ = **0.6% of λ** |
| P2: shift k-independent | spread **0.1%** |
| **NULL: run on λ=0 data** | separation **7.8×10⁻⁶ ≪ λ** — *no manufactured signal* |

That last row is the one that matters. An analysis that finds a signal in
standard data is worthless; this one doesn't.

## Sensitivity — Q is the whole ballgame

λ_min ≈ 2ω²/Q:

| Q | smallest detectable λ/ω² |
|---|---|
| 10² | 2×10⁻² |
| 10³ | 2×10⁻³ |
| **10⁴** | **2×10⁻⁴** |
| 10⁶ | 2×10⁻⁶ |

A modest Q = 10⁴ acoustic or mechanical ring is already a real probe.

## The protocol

0. **Build** the ring at the highest available Q. Measure its linear dispersion
   with **no main drive** — this baseline is measured first and **frozen**.
1. **Declare** the drive mode n. This fixes **m = gcd(n,12)** with zero freedom.
   Write m down *before* measuring.
2. **Drive** at n; **probe** each mode k = 1…11 with a weak second actuator and
   fit each resonance.
3. **Compute** Δ(ω_k²) against the frozen baseline.
4. **Test P1 → P2 → P3**, in that order.
5. **Repeat with a different drive n′** (hence m′), so the *same physical mode*
   crosses from forbidden to allowed. Dissipation, geometry and actuator response
   are identical between runs and **cancel** — only the arithmetic changes. **That
   cross-over is the signature no standard mechanism produces.**

## Scope, honestly

This is a **simulator and an analysis pipeline** — not hardware, not data. No
physical claim is tested here. The deliverable is that the analysis is written,
validated against known ground truth, and **frozen before any real data exists**,
which is what makes it a pre-registration rather than a fit.

## Reproduce

```
python3 calculations/ring-test-build/ring_test.py
```

Deterministic, numpy only.

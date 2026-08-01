---
topic: garage-ring-disorder
title: "The go/no-go spec for a garage 12-site ring — how well must the components match?"
question: "CKR: let's build the garage version. Before choosing a platform: does the pipeline survive REAL component disorder and drift, and what is the component-matching spec?"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — build the garage version), Claude (implementation)]
status: complete
version-context: "v0.27.0. Engineering node between ring-q-budget (which named the garage tier) and the platform choice. Answers the feasibility question that is platform-independent."
scripts: [garage_ring_disorder.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "clean-ring dispersion: numeric vs closed form ω_k² = ω₀² + 4κ·sin²(πk/12), max diff ~1e-15"
  - "DEGENERACY PROTECTION (proved + verified): modes k and N−k are degenerate, and if m | N then m | k ⟺ m | (N−k) — degenerate partners ALWAYS share allowed/forbidden status"
  - "contrast vs component tolerance: 1% → 0.999, 5% → 0.976, 10% → 0.930, 20% → 0.758 (threshold 0.8)"
  - "full pipeline at 5% disorder: two-level separation 0.982·λ (ideal 1.000)"
verdict: "THE GARAGE BUILD IS VIABLE, AND THE HEADLINE IS GOOD NEWS: the component-matching spec is ~10%, not ppm. WHY THIS WAS THE RIGHT QUESTION: the idealized pipeline (ring-test-build) assumed a perfect ring where eigenmodes ARE Fourier modes. Real components have 1–10% tolerance, so a disordered ring's eigenmodes are SUPERPOSITIONS and each picks up a shift proportional to its FORBIDDEN-FOURIER WEIGHT, shift(a) = λ·Σ_{k forbidden}|⟨a|k⟩|² — which can smear the clean two-level pattern into mush. THE PROTECTIVE FACT (proved and verified, and it is why the spec is so forgiving): on a ring, modes k and N−k are degenerate, and if m | N then m | k ⟺ m | (N−k) — so degenerate partners ALWAYS share allowed/forbidden status. Mixing INSIDE a doublet is therefore harmless; only mixing BETWEEN different-status modes degrades the test, and those are separated by the DISPERSION (~κ) rather than by the linewidth (~ω/Q). Those two scales differ by a factor ~Q, which is exactly why the tolerance spec lands at percent level instead of ppm. THE SPEC: contrast (forbidden-mean minus allowed-mean shift, in units of λ; ideal 1.0) measures 0.999 at 1% tolerance, 0.976 at 5%, 0.930 at 10%, and only degrades below the 0.8 threshold at 20%. So σ ≤ 10% preserves the pattern — 5% parts are ordinary hobby stock and 1% parts are cheap. THE BUILD IS NOT TOLERANCE-LIMITED. FULL PIPELINE VERIFIED at a realistic 5% disorder: the two-level separation is 0.982·λ, allowed-dominated modes sit at ≤0.02·λ and forbidden-dominated at ≥0.98·λ, and P1 survives intact — because protocol step 0 freezes the AS-BUILT baseline and every shift is measured against that, never against the ideal ring. Disorder is STATIC and absorbed. DRIFT IS THE SYSTEMATIC THAT ACTUALLY BINDS. A temperature excursion ΔT shifts ω² fractionally by 2·tempco·ΔT, giving a drift floor λ_min/ω² = 2·tempco·ΔT. Against the garage SNR floor of ~7e-7: C0G/NP0 capacitors (30 ppm/°C) give 6e-6 at ΔT=0.1°C and 6e-7 at 0.01°C — so reaching the SNR floor needs ΔT ≤ 0.012 °C held across the cross-over pair. X7R (1000 ppm/°C) and the acoustic route (speed of sound, 1700 ppm/°C) CANNOT reach it at any practical ΔT. THE DESIGN RULES THAT FOLLOW: use C0G/NP0 and never X7R; run the two cross-over settings back-to-back in MINUTES not hours; and INTERLEAVE them (ABABAB…) so linear drift cancels in the difference. NET: a garage 12-site ring is viable with ordinary parts, and the engineering effort belongs on THERMAL STABILITY and fast interleaved cross-over runs — NOT on precision component matching, which the ring's own degeneracy structure protects."
canon: ["calculations/ring-q-budget (named the garage tier and the 7e-7 SNR floor this compares drift against)", "calculations/ring-test-build (the idealized pipeline whose perfect-ring assumption this stress-tests; protocol step 0's frozen baseline is what absorbs the disorder)", "calculations/twelve-ring-which-m (the m = gcd(n,12) sectors whose degeneracy structure supplies the protection)"]
register: "rigorous (numerical + a proved group-theoretic protection). The headline (a ~10% tolerance spec) rests on the degeneracy-protection fact, which is proved analytically (m | N ⇒ [m | k ⟺ m | N−k]) and verified numerically, then confirmed end-to-end by running the full pipeline at 5% disorder. Both directions guarded: the POSITIVE (percent-level tolerance suffices, the build is not tolerance-limited) is established by computation rather than assertion; the NEGATIVE (drift, not disorder, is the binding systematic, and the acoustic route cannot reach the SNR floor at any practical ΔT) is stated in the same breath and drives the design rules. One framing bug found and fixed mid-build: the drift section originally reported '°C needed for a given λ', which is backwards and depends on an arbitrary injected λ — reframed as the λ-floor each stability level buys, and compared against the independently-derived SNR floor, which is the decision-relevant form."
---

# The garage go/no-go: how well must the parts match?

## The question the idealized pipeline hid

`ring-test-build` assumed a **perfect** ring, where eigenmodes *are* Fourier modes.
Real parts have 1–10% tolerance, so a disordered ring's eigenmodes are
**superpositions**, and each picks up

```
shift(a) = λ · Σ_{k forbidden} |⟨a|k⟩|²
```

If those weights leak toward ½, the clean two-level pattern smears into mush.

## The protective fact — and it's why this works

On a ring, modes **k and N−k are degenerate**. And if m | N, then
**m | k ⟺ m | (N−k)** — so **degenerate partners always share allowed/forbidden
status.** Mixing *inside* a doublet is harmless. Only *different-status* mixing
hurts, and those modes are separated by the **dispersion (~κ)**, not the
**linewidth (~ω/Q)** — two scales that differ by a factor ~Q.

**That is why the spec lands at percent level instead of ppm.**

## The spec

| component tolerance | contrast (ideal 1.0) | |
|---|---|---|
| 1% | 0.999 | OK |
| 5% | 0.976 | OK |
| **10%** | **0.930** | **OK** |
| 20% | 0.758 | degraded |

**σ ≤ 10% preserves the pattern.** 5% parts are ordinary hobby stock; 1% parts are
cheap. **The build is not tolerance-limited.**

Verified end-to-end at a realistic 5% disorder: two-level separation **0.982·λ**,
allowed modes at ≤0.02·λ, forbidden at ≥0.98·λ, **P1 intact** — because protocol
step 0 freezes the *as-built* baseline and every shift is measured against that.
**Disorder is static and absorbed.**

## Drift is what actually binds

λ_min/ω² = 2·tempco·ΔT, against the garage SNR floor of ~7×10⁻⁷:

| capacitor / medium | ΔT = 1 °C | 0.1 °C | 0.01 °C |
|---|---|---|---|
| **C0G/NP0 (30 ppm/°C)** | 6×10⁻⁵ | 6×10⁻⁶ | **6×10⁻⁷** |
| X7R (1000 ppm/°C) | 2×10⁻³ | 2×10⁻⁴ | 2×10⁻⁵ |
| acoustic, speed of sound (1700 ppm/°C) | 3×10⁻³ | 3×10⁻⁴ | 3×10⁻⁵ |
| steel flexure (250 ppm/°C) | 5×10⁻⁴ | 5×10⁻⁵ | 5×10⁻⁶ |

Reaching the SNR floor needs **ΔT ≤ 0.012 °C** across the cross-over pair with
C0G. **X7R and the acoustic route cannot reach it at any practical ΔT.**

## The design rules that follow

1. **C0G/NP0 capacitors. Never X7R.**
2. Run the two cross-over settings **back-to-back in minutes**, not hours.
3. **Interleave them (ABABAB…)** so linear drift cancels in the difference.

**Put the engineering effort into thermal stability and fast interleaved runs —
not into precision component matching, which the ring's own degeneracy structure
already protects.**

## Reproduce

```
python3 calculations/garage-ring-disorder/garage_ring_disorder.py
```

Deterministic, numpy only.

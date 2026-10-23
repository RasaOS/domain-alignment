---
topic: growth-ratio-search
title: "Do any 'natural' growth ratios fit the measured dimensionless ratios? — an exhaustive search with a null test says NO (numerology trap)"
question: "CKR: the amplitude ladder (masses, mixing, ratios) is a geometric growth-closure structure — find the growth ratio that fits, test them all. Honest test: do the real measured ratios match a pool of principled candidate ratios (golden/harmonic/octave/root) BETTER than random numbers do?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (run). Tests whether the 'engine' (what fixes the amplitude/growth ratio) is a simple closed form. It is not."
scripts: [growth_ratio_search.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "1/φ³ = 0.2360679; Farey(12) has Σφ(q)_{q=2..12} = 45 reduced fractions in (0,1)"
  - "candidate pool: 78 unique 'natural' ratios from 4 principled families covering the target range [0.001, 0.92]"
  - "12 pre-registered measured dimensionless targets (PDG lepton/quark masses, CKM λ, sin²θ_W, α, K2/K1) fixed before matching"
  - "under the no-signal null the per-target null-percentiles are UNIFORM on [0,1] (mean 0.5)"
verdict: "NUMEROLOGY TRAP — no growth ratio fits beyond chance. An exhaustive search of 78 principled candidate ratios (golden φ-powers, small-integer harmonics, octaves, inverse roots) against 12 pre-registered measured dimensionless ratios, arbitrated by a null test (400k random log-uniform fake targets). The pool is dense (~41% of the range within 3% of some candidate), so raw 'X ≈ 1/φ³!' matches are EXPECTED by chance. The real targets match at mean null-percentile 0.445 (uniform-null 0.50), Fisher combined z = +0.51 — INDISTINGUISHABLE from random; only 8/12 are matched within 5% even by 78 candidates, and no single candidate wins more than 2 (a pool-floor artifact). The famous κ=0.2438 ≈ 1/φ³=0.2361 is a 3% MISS with an unremarkable null-percentile (0.37) — one of many chance near-hits. Lone exception m_c/m_t=0.00782 ≈ 2⁻⁷ (0.04% miss, %ile 0.009) is 1 good match in 12 (≈ chance expectation) and does not move the combined test. CONCLUSION: the amplitude growth ratio is NOT a simple closed form; fitting one ratio to one sector is always possible with a dense pool and is not a prediction. A real growth ratio needs a MECHANISM (an engine), not a match. Derives no number; scale-freedom intact."
canon: ["memory framework-predicts-only-dimensionless (the amplitude/growth ratio is a dimensionless target — reachable in principle, but not a simple closed form)", "memory lean-generous-on-interpretive-claims (the null test is the guard against the golden-ratio near-hit bias)", "calculations/phi-power-identities-audit (prior: golden-ratio identity coincidences are true-but-ungrounded)", "calculations/phason-elastic-ratio + the K2/K1 closure scout (the ratio is not fixed by symmetry or a natural principle)"]
register: "rigorous (an exhaustive, pre-registered search with a proper null/look-elsewhere test; the negative is statistical, not impressionistic)"
---

# Do any 'natural' growth ratios fit the measured dimensionless ratios?

## Question

We had established: shape (symmetry) fixes *which* modes exist and how many free
numbers remain; the **amplitude/growth ratio** of the geometric ladder (mass
ratios, mixing, K₂/K₁) is the residual free number — the engine's job. CKR's
move: *maybe the growth ratio is a simple closed form — test them all.* This calc
does exactly that, honestly.

## Why it needs a null test

A pool of "natural" ratios (golden powers, small-integer harmonics, octaves,
roots) fills (0,1) so densely that **almost any target has a candidate within a
few percent by chance** — the mechanism behind every numerology (Eddington,
Dirac's large numbers). A raw match proves nothing. The only honest question is:
**do the real measured ratios match the pool *better than random numbers do*?**

## Method

- **12 pre-registered targets** (fixed before matching): lepton/quark mass ratios,
  κ=√(m_μ/m_τ), Cabibbo sinθ_C, sin²θ_W, α, |K₂/K₁| — sourced, not curated.
- **78 candidate ratios** in 4 principled families, each a stated rule and extended
  to cover the target range: golden φ⁻ᵏ (quasicrystal ratio), harmonic p/q≤12
  ("divide the cycle"), octaves 2⁻ᵐ + roots (CKR's octave growth), inverse roots.
- Each target → nearest candidate in log space (fractional miss).
- **Null test**: 400k random log-uniform "fake targets"; each real target gets a
  null-percentile `p = P(a random target matches at least this well)`. Under the
  no-signal null the `p` are uniform; a real signal skews them small. Combined by
  Fisher; per-candidate hit counts checked for a repeatedly-winning ratio.

## Key results

- **The pool is dense:** ~41% of the range sits within 3% of some candidate (55%
  within 5%). Raw near-hits are expected by chance.
- **Real targets match no better than random:** mean null-percentile **0.445**
  (uniform-null 0.50), Fisher combined **z = +0.51** — statistically
  indistinguishable from noise. Only **8/12** targets are matched within 5% even by
  78 candidates, and no candidate wins more than 2 targets (a pool-floor artifact).
- **The famous near-hit is not special:** κ = 0.2438 vs 1/φ³ = 0.2361 is a **3%
  miss**, null-percentile **0.37** — unremarkable. The one genuinely close match,
  m_c/m_t = 0.00782 ≈ 2⁻⁷ (0.04%, %ile 0.009), is **1 good hit in 12** (≈ what
  chance gives) and does not move the combined test.

## Interpretation

**No growth ratio (golden, harmonic, octave, or root) fits the measured ratios
beyond chance.** This is the honest, statistically-backed answer to "test them all":
the amplitude growth ratio is **not a simple closed form.** Fitting one ratio to
one sector is *always* possible with a dense pool — it is a coincidence, not a
prediction. The residual free number (the growth ratio) genuinely requires a
**mechanism — an engine (a free energy whose minimum fixes it)** — not a lookup.
This closes the "maybe a nice number fits" door with statistics rather than
impression, and re-locates the open problem precisely where the session put it: the
engine, not a match.

## Robustness (added after adversarial verification, which was clean)

The negative survives every attempt to break it:

- **The one suggestive family is a single coincidence.** The octave family, tested
  alone, gives Fisher z = **+2.69** — the closest thing to a signal. But drop the
  lone m_c/m_t ≈ 2⁻⁷ target and it **collapses to z = +1.02.** The apparent "octave
  signal" *is* that one coincidence (and it's post-hoc — 1 of several families
  scanned; look-elsewhere ≈ 0.10). Flagged here so no future reader "discovers" 2.69.
- **A redundancy check:** κ = √(m_μ/m_τ) is the same measurement as the m_μ/m_τ
  target, so N=12 double-counts one; dropping it leaves full-pool z = **+0.54** —
  immaterial.
- **Power/scope:** a *planted* exact octave ladder is caught easily (z ≈ +92); the
  same with ±2% noise sits near the gate (z ≈ +3). So the test rigorously excludes a
  **tight / near-exact** growth ratio (roughly the precision of a few percent of
  candidates), **not** a loose few-percent one. On this data (z = +0.51) that
  distinction is moot — there is no octave/golden/harmonic structure at any level.
- Independent re-verification also ran KS (p=0.63), Anderson–Darling (A²=0.74 ≪ 2.49
  crit), and Tippett/min-p (0.098) on the 12 null-percentiles — all agree: no signal.

### Over-credit guard (the whole point of the calc)

The temptation is to seize a near-hit ("κ ≈ 1/φ³!", "m_c/m_t ≈ 2⁻⁷!") as a
discovery. The null test exists exactly to defeat that: both are ordinary chance
products of a dense pool, with unremarkable (or, for m_c/m_t, lone-among-12)
null-percentiles. Nothing is banked. Derives no number; scale-freedom intact.

## Reproduce

```
python3 calculations/growth-ratio-search/growth_ratio_search.py
```

Deterministic (seeded). numpy only, no network. Ground-truth gates assert the pool
+ targets + null are well-formed; the coverage, matches, null-percentiles, Fisher
statistic and hit counts are printed results; the verdict is derived from them.

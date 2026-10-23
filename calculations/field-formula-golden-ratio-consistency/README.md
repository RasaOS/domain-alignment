---
topic: field-formula-golden-ratio-consistency
title: "Do magnetic field radii sit at golden-ratio boundaries φ⁻³:φ⁻²:2φ:φ³?"
question: "Wheeler (ledger C1) claims a field formula with boundary radii in ratios φ⁻³:φ⁻²:2φ:φ³ and precession=φ⁻³. Are the φ identities right, do the ratios form a consistent scale, and does a real dipole field have such shells?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [field_formula_golden_ratio_consistency.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["φ⁻³=0.23607, φ⁻²=0.38197, 2φ=3.23607, φ³=4.23607", "2φ+1=φ³ and φ³−φ⁻³=4 exact", "dipole |B|∝1/r³ is scale-free"]
verdict: "True φ arithmetic, physically ungrounded: the φ identities are exact, but the four field radii are not self-similar (consecutive ratios φ, 8.47, 1.31) and a dipole |B|∝1/r³ is scale-free — boundary radius slides continuously with threshold, no φ-spaced shells; precession=0.236 is a dimensionful-vs-dimensionless category error."
canon: ["content/reference/external/wheeler/CLAIMS.md (C1)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Do magnetic field radii sit at golden-ratio boundaries φ⁻³:φ⁻²:2φ:φ³?

## Question

Wheeler's "Magnetic & Dielectric Field Formula" (ledger C1) places the
field's boundary radii at the ratios φ⁻³ : φ⁻² : 2φ : φ³
(0.23606 : 0.38197 : 3.23606 : 4.23606) and labels the gyromagnetic
"precession movement" as φ⁻³ = 0.236. Three sub-questions: (a) is the φ
arithmetic actually correct? (b) do those four numbers form a consistent,
self-similar scale — the kind of nested "shells" the picture implies? and
(c) does a real magnetic (dipole) field have any such intrinsic
golden-ratio boundary radii at all?

## Method

Pure-Python, one constant only: φ = (1+√5)/2. Everything else is derived.

1. **Ground truth (gate).** Compute φ⁻³, φ⁻², 2φ, φ³ and check them
   against their known decimal values, plus the two exact algebraic
   identities 2φ+1 = φ³ and φ³ − φ⁻³ = 4.
2. **Self-similarity test.** Take the four radii in order and compute the
   three consecutive ratios (φ⁻²/φ⁻³, 2φ/φ⁻², φ³/2φ). A geometric
   progression / nested-shell picture requires these to be equal.
3. **Scale-freedom test.** For a magnetic dipole |B| ∝ 1/r³, the radius
   at which the field crosses a threshold B_thr is r = (k/B_thr)^(1/3).
   Tabulate r across a range of thresholds to see whether any radius is
   picked out intrinsically or whether it slides with the (arbitrary)
   threshold.
4. **Dimensional check.** Note the units of a gyromagnetic ratio /
   precession rate vs a bare number.

## Ground truth & validation

φ⁻³ = 0.2360680, φ⁻² = 0.3819660, 2φ = 3.2360680, φ³ = 4.2360680, all
matching the stated values to 1e-5 (PASS). The identities 2φ+1 = φ³ and
φ³ − φ⁻³ = 4 hold to machine precision (residual 0.0e+00, PASS). The gate
asserts all six before any interpretation. My ground truth is these
closed-form φ values; the script is written to reproduce them exactly.

## Key results

| Check | Result |
|-------|--------|
| φ⁻³ / φ⁻² / 2φ / φ³ | 0.23607 / 0.38197 / 3.23607 / 4.23607 (all PASS) |
| 2φ+1 = φ³ | exact (residual 0.0e+00) |
| φ³ − φ⁻³ = 4 | exact (residual 0.0e+00) |
| consecutive ratios | φ⁻²/φ⁻³ = **1.618**, 2φ/φ⁻² = **8.472**, φ³/2φ = **1.309** |
| self-similar? | **No** — ratios span 1.31…8.47 (factor 6.47), not constant |
| dipole boundary radius r=(k/B_thr)^(1/3) | slides continuously (2.154 → 0.464 as B_thr 0.1 → 10) |
| "precession = 0.236" | dimensionful rate ≠ bare number (category error) |

## Interpretation

The arithmetic is genuinely correct: φ⁻³, φ⁻², 2φ, φ³ are exactly what
Wheeler quotes, and the identities 2φ+1 = φ³ and φ³ − φ⁻³ = 4 are real,
elegant golden-ratio facts. That is the whole of what checks out.

The physics does not follow. First, the four "field radii" are not a
self-similar set: a nested-shell / geometric-progression reading would
need one common ratio, but the consecutive ratios are φ (1.618), 2φ³
(8.472), and φ²/2 (1.309) — differing by a factor of ~6.5. So the quartet
is an ad hoc collection of φ-expressions with a gap in the middle (nothing
lives between 0.382 and 3.236), not a coherent ladder of shells. Second,
and more fundamentally, a magnetic dipole field is scale-free: |B| ∝ 1/r³
has no built-in length, so the radius at which the field reaches any given
strength is set entirely by the threshold you pick — it slides smoothly
and continuously, with no golden-ratio (or any other) preferred boundary.
There is nothing in the field for φ-spaced shells to attach to. Third,
calling a "precession movement" equal to 0.236 conflates a dimensionful
quantity (a gyromagnetic ratio / precession rate carries units like
rad·s⁻¹·T⁻¹ or MHz/T) with a pure number; the numeric value of a
dimensionful rate changes with the unit system, while φ⁻³ does not, so the
equality cannot hold in any unit-independent sense.

**What this does NOT show.** It does not show that φ is absent from
nature, nor that φ can never appear in any electromagnetic context — only
that *this specific* claim (that a magnetic/dielectric field has intrinsic
boundary radii at φ⁻³:φ⁻²:2φ:φ³, and a precession equal to 0.236) is
physically ungrounded. It is a test of one ledger row, not a general
verdict on golden-ratio numerology.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the
Wheeler claims ledger row **C1** at
`content/reference/external/wheeler/CLAIMS.md` (verdict: true φ
arithmetic, physically ungrounded). Nothing here touches the Alignment
corpus, its equations, or its axioms.

## Reproduce

```
python3 field_formula_golden_ratio_consistency.py
```

Pure Python 3 (no numpy, no scipy, no file I/O). Env-stamped capture in
`run-2026-07-27.txt`; the run exits 0 with all six ground-truth gates
PASS.

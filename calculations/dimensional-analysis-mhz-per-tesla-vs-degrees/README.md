---
topic: dimensional-analysis-mhz-per-tesla-vs-degrees
title: "Can a frequency-per-field (MHz/T) equal an angle (degrees), and is ω=γeH right?"
question: "Wheeler (ledger D2) writes magnetic precession as '42.5 degrees, or MHz/T' — identifying an angle with a frequency-per-field — gives Larmor as ω=γeH, and 'precession movement = φ⁻³ = 0.236'. Do these survive dimensional analysis?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [mhz_per_tesla_vs_degrees.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["[MHz/T] = kg⁻¹·s·A", "[degree] = dimensionless", "Larmor ω=γB is dimensionally consistent"]
verdict: "Dimensional category error. MHz/T has dimensions kg⁻¹·s·A; a degree is dimensionless — '42.5° = 42.5 MHz/T' cannot hold. The correct Larmor relation ω=γB is dimensionally clean; Wheeler's ω=γeH inserts a spurious charge factor and gives the wrong dimension. 'Precession = φ⁻³ = 0.236' equates a dimensionful precession (or an angle) to a bare number. Frequencies, angles, and pure ratios are being treated as interchangeable — the root move under the precession/golden-ratio chapter."
canon: ["content/reference/external/wheeler/CLAIMS.md (row D2; supports D1 and C1-C4)"]
register: rigorous (SI dimensional analysis) — external-source test
---

# MHz/T vs degrees: a dimensional category error

## Question

The precession chapter repeatedly identifies an **angle** (42.5°) with a
**frequency-per-field** (42.5 MHz/T), writes the Larmor relation as
ω = γeH (an extra charge e), and calls the "precession movement" a bare
φ⁻³ = 0.236. Do any of these hold dimensionally?

## Method

Assign SI base-dimension vectors [kg, m, s, A] to each quantity and
compare: [MHz/T] vs [degree]; the correct Larmor ω=γB vs Wheeler's ω=γeH
(target: a frequency, s⁻¹); and the dimension of a bare φ⁻³.

## Ground truth & validation

[MHz/T] reduces to kg⁻¹·s·A; a radian/degree is dimensionless; ω=γB
reduces to s⁻¹ (a frequency). These are the closed-form dimensional
facts the test is built on.

## Key results

| Claim | Dimensional result |
|-------|--------------------|
| 42.5° = 42.5 MHz/T | kg⁻¹·s·A **≠** dimensionless → false |
| ω = γB | s⁻¹ ✓ consistent |
| ω = γeH | A **≠** s⁻¹ → inconsistent (spurious charge) |
| precession = φ⁻³ = 0.236 | dimensionless number = a precession → category error |

## Interpretation

A frequency-per-field and an angle are different kinds of quantity;
equating their numerical values ("42.5 = 42.5") is a category error, not
a physical identity. The genuine Larmor relation ω=γB is dimensionally
clean and needs no extra charge; ω=γeH does not balance. This single
error — treating frequencies, angles, and pure ratios as interchangeable
— is what lets the precession/golden-ratio chapter equate 42.5 MHz/T,
42.5°, and φ-derived numbers. **Not shown:** anything about whether
precession itself is real (it is — see the D1/D3 rows); only that this
notation collapses distinct quantities.

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger row D2 (third-party test).

## Reproduce

```
python3 calculations/dimensional-analysis-mhz-per-tesla-vs-degrees/mhz_per_tesla_vs_degrees.py
```

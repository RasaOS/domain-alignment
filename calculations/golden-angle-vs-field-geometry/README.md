---
topic: golden-angle-vs-field-geometry
title: "Do magnetic field lines radiate at the golden angle 137.5°, universally and shape-independently?"
question: "Wheeler (ledger C2) claims magnetic field lines follow the golden angle 137.5077° (=360/φ²) — the same as phyllotaxis, galaxies, and DNA, regardless of magnet shape — but also writes 137.52788°. Are those the same number, and does the magnetic claim hold?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [golden_angle_field_geometry.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["golden angle = 360/φ² = 137.50776°", "dipole field direction α(θ)=atan(tanθ/2)", "spiral-galaxy arm pitch ~10–40°", "phyllotaxis divergence ≈137.5° (real)"]
verdict: "Real constant, misapplied — and self-inconsistent. 137.5077° IS the golden angle (and IS real in phyllotaxis), but Wheeler's other value 137.52788° is NOT (off 0.020°; needs φ=1.61792 vs 1.61803) — his two values disagree. A magnetic dipole's field-line direction α(θ)=atan(tanθ/2) sweeps 0°→90° continuously and depends on magnet shape, so there is no universal 137.5° magnetic spacing; measured galaxy pitch angles (~10–40°) refute the 'same angle everywhere' claim."
canon: ["content/reference/external/wheeler/CLAIMS.md (row C2)"]
register: rigorous (closed-form geometry, arithmetic) — external-source test
---

# Golden angle vs magnetic field geometry

## Question

Wheeler ties magnetic field-line geometry to the golden angle 137.5077°
and calls it universal (phyllotaxis, galaxies, DNA) and shape-independent
— while elsewhere writing 137.52788°. Are those the same angle, and does
a real magnetic field actually radiate at a fixed 137.5°?

## Method

Compute the true golden angle (360/φ²), compare Wheeler's two stated
values and back out the φ each implies, tabulate the dipole field
direction α(θ)=atan(tanθ/2) across colatitudes, and check the claim
against the real domains he cites (phyllotaxis, spiral galaxies).

## Ground truth & validation

360/φ² = 137.50776°, matching the known golden angle to 1e-5. PASS.

## Key results

| Check | Result |
|-------|--------|
| 137.5077° − golden | −0.00006° (**is** the golden angle) |
| 137.52788° − golden | **+0.02012°** (is **not**; needs φ=1.61792) |
| dipole α(θ) | 5° → 88° continuously as θ: 10°→89° (no fixed 137.5°) |
| galaxy arm pitch | ~10–40° measured ≠ 137.5° |
| phyllotaxis | ≈137.5° **real** (Wheeler right here) |

## Interpretation

The golden angle is real, and Wheeler is genuinely right that it governs
phyllotaxis. But the *magnetic* application fails three ways: (1) his own
two values disagree by 0.02°, so at least one is wrong; (2) a dipole has
no single field-line angle — the direction varies continuously with
position and with magnet shape, contradicting "shape-independent 137.5°";
(3) real spiral galaxies have pitch angles of ~10–40°, not 137.5°.
**Not shown:** that φ is irrelevant to nature — only that this specific
"magnetic field radiates at the golden angle" claim is unsupported and
internally inconsistent.

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger row C2 (third-party test).

## Reproduce

```
python3 calculations/golden-angle-vs-field-geometry/golden_angle_field_geometry.py
```

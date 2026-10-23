---
topic: golden-gnomon-triangle
title: "Are the five golden attributes of Wheeler's 1-1-Φ Pythagorean triangle self-consistent?"
question: "Pythagoreanism.pdf Fig 6/10 labels the golden-gnomon triangle with FIVE golden attributes at once — legs=1, base=φ, height=1/φ, area=0.5, apex=108° (base 36°). Are those consistent, and which are the true values?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [golden_gnomon_triangle.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["unit-leg isosceles apex θ: base=2·sin(θ/2), height=cos(θ/2), area=½·sin θ", "φ=1.6180340; 2·sin54°=φ; ½·sin108°=0.4755283; cos54°=0.5877853"]
verdict: "Partly right, over-determined. For the true unit-leg 108-36-36 golden gnomon, Wheeler's base (φ) and angles (108-36-36) are EXACTLY right, but the height is cos54°=0.5878 (not 1/φ=0.618) and the area is ½·sin108°=0.4755 (not 0.5) — both 4.89% off. The five labels {legs=1, base=φ, height=1/φ, area=0.5, apex=108°} cannot coexist: area=0.5 with legs=1 forces a 90° apex (not 108°), and base=φ with height=1/φ forces legs=1.018 / apex=105.25° (not 1 / 108°). Same over-determination as the field-formula (C1)."
canon: ["content/reference/external/wheeler/CLAIMS.md (Pythagoreanism.pdf; sibling of the C1 field-formula over-determination)", "calculations/phi-power-identities-audit (the φ identities audit)"]
register: rigorous (closed-form trig, exact ground truth) — external-source test
---

# The 1-1-Φ golden gnomon: are its five golden labels consistent?

## Question

Wheeler's centerpiece figure labels the golden-gnomon (108-36-36) triangle
with five golden attributes simultaneously: sloping legs = 1, base = φ,
vertical height = 1/φ, area = 0.5, apex = 108°. Can a real triangle carry
all five, and what are the true values?

## Method

Closed-form trig for a unit-leg isosceles triangle of apex θ:
base = 2·sin(θ/2), height = cos(θ/2), area = ½·sin θ. Evaluate at
θ = 108° and compare each to Wheeler's Fig-6 label; then test the two
sub-claims that fail against the constraints they'd require.

## Ground truth & validation

base = 2·sin54° = φ = 1.6180340 (exact); area = ½·sin108° = 0.4755283;
height = cos54° = 0.5877853. Gates confirm base==φ and area==½·sin108°.

## Key results

| Label | Wheeler | true (legs=1, 108°) | verdict |
|-------|---------|---------------------|---------|
| base | φ = 1.61803 | 1.61803 | **MATCH** |
| angles | 108-36-36 | 108-36-36 | **MATCH** |
| legs | 1 | 1 | **MATCH** |
| height | 1/φ = 0.61803 | cos54° = 0.58779 | **OFF 4.89%** |
| area | 0.5 | ½·sin108° = 0.47553 | **OFF 4.89%** |

Over-determination: area=0.5 (legs=1) requires apex=90°, not 108°; and
base=φ with height=1/φ requires legs=1.018 and apex=105.25°, not 1 / 108°.

## Interpretation

Wheeler's base (φ) and angles (108-36-36) are exactly correct — the
figure genuinely is the golden gnomon. But its true height and area are
0.5878 and 0.4755, not the 1/φ and 0.5 the figure prints; those two
labels are 4.89% off and belong to a *different* triangle (legs 1.018,
apex 105.25°). The five golden attributes are mutually inconsistent — you
can satisfy any consistent subset, not all five. **What it does NOT show:**
that φ is absent from the pentagram/gnomon — φ genuinely pervades this
geometry (base=φ, the 108-36-36 angles, the pentagram ratios are all real);
only the specific height=1/φ and area=0.5 labels are wrong. This is the
same over-determination pattern as the magnetism book's field-formula
(ledger C1): individually-meaningful φ values pinned onto one figure whose
constraints conflict.

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger (Pythagoreanism.pdf entry).
Cross-links the C1 field-formula over-determination and the φ-identities
audit.

## Reproduce

```
python3 calculations/golden-gnomon-triangle/golden_gnomon_triangle.py
```

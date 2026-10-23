---
topic: extra-dimensional-gravity
title: "Is gravity weak because it leaks into extra dimensions? (ADD — the computable form of 'gravity is higher than 4D')"
question: "Could gravity be higher-dimensional, and would spreading into N extra dimensions explain its ~10^36 weakness? What extra-dimension size does that need, and does it survive experiment?"
date: 2026-07-26
logged: 2026-07-26
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — the differential-seam version of 'gravity is higher-D'"
scripts: [extra_dimensional_gravity.py]
runs: [run-2026-07-26.txt]
requires: [python3]
ground-truth: ["Gauss's law in D space dims → F ∝ 1/r^(D-1); D=3 gives Newton 1/r²", "ADD landmarks reproduced: N=1 → astronomical R (excluded), N=2 → sub-mm..mm R"]
verdict: "Real, testable, currently DISFAVORED. ADD makes gravity's ~10^36 weakness a geometric dilution — gravity spreads into N extra dimensions (size R) so its brane 1/r² tail looks feeble even if the true scale M_* ~ 1 TeV. For M_*=1 TeV: N=1 → 197 AU (excluded by celestial mechanics), N=2 → 2.4 mm (why sub-mm tests exist; now excluded — Eöt-Wash 1/r² to 52 µm forces M_* > 6.8 TeV), N≥3 → sub-nm (collider/astro bounds). The DIFFERENTIAL prediction (1/r^(2+N) at short range) has been tested and NOT seen; LHC found nothing. Honest 'gravity is higher-dimensional': testable, tested, constrained — and N is a FREE parameter, not derived from '3→9'."
canon: ["dialogue 2026-07-26 (gravity-higher-than-4D thread)", "calculations/gravitoelectromagnetism (the ~10^36 weakness this tries to explain)", "calculations/cl3-1-signature (the Clifford closure — which gives 8-dim algebra / 4D spacetime, a different 'number from 3' than ADD's free N)"]
register: rigorous (model + real bounds) / exploratory (the substrate reading)
---

# Is gravity weak because it leaks into extra dimensions? (ADD)

## Question

From the dialogue ("could gravity be higher than 4D… 3D closed creates 9D"):
the honest, computable form. In the **ADD** model (Arkani-Hamed–Dimopoulos–
Dvali, 1998) gravity propagates in 3+N space dimensions while the Standard
Model stays on a 3D brane. Does that explain gravity's ~10³⁶ weakness
(measured in `gravitoelectromagnetism`), what extra-dimension size R does it
need, and does it survive experiment?

## Method

Gauss's law in D space dimensions (F ∝ 1/r^(D−1)); the ADD hierarchy relation
M_Pl² = M_*^(2+N) R^N solved for R = (1/M_*)(M_Pl/M_*)^(2/N) with M_* = 1 TeV
(the hierarchy-solving choice); the short-range 1/r^(2+N) prediction vs the
Eöt-Wash torsion-balance bound (~52 µm). PDG constants; ℏc = 0.197327 GeV·fm.

## Ground truth & validation

- **Gauss law:** D=3 → F ∝ 1/r² (Newton) exactly; D=3+N → 1/r^(2+N). PASS.
- **ADD landmarks reproduced:** N=1 → R = 197 AU (astronomical — excluded);
  N=2 → R = 2.4 mm (sub-mm — the range tabletop tests target). PASS. (Factors
  of 2π in the compactification convention shift R by O(1–10); the landmark
  scales are robust.)

## Key results

| N | R (M_*=1 TeV) | status |
|---|---|---|
| 1 | 197 AU | excluded (celestial mechanics) |
| 2 | 2.4 mm | excluded (Eöt-Wash 1/r² to 52 µm → M_* > 6.8 TeV) |
| 3 | 10 nm | below tabletop; collider/astro bounds |
| 6 | 45 fm | collider/astro bounds (6 = string extra-dim count) |
| 7 | 8 fm | collider/astro bounds (7 = M-theory) |

**Differential prediction:** gravity → 1/r^(2+N) for r < R. **Tested** — Eöt-Wash
confirms 1/r² to ~52 µm with no deviation; LHC saw no missing-energy gravitons
or micro-black-holes. Both push M_* to multi-TeV for low N.

## Interpretation

This is the honest, computable version of "gravity is higher than 4D": it turns
gravity's ~10³⁶ weakness into a **geometric dilution** — gravity spreads into
extra-dimensional volume, so its brane-projected 1/r² tail looks feeble even
if the true scale M_* ~ 1 TeV (the electroweak scale). That directly connects
the intuition to the number measured in `gravitoelectromagnetism`.

**What this does NOT do (honest):** it is a real, serious, but **unconfirmed
and now disfavored** framework — no 1/r² deviation, no LHC signal. And it does
**not derive** the dimension count: **N is a free parameter**, chosen to fit,
not predicted by "3 closes to 9." (Contrast the Clifford closure of 3D,
`cl3-1-signature`, which gives an 8-dim algebra → 4D spacetime — a *different*
"number from 3," and a derived one.) So "3D → 9D" remains a number pattern
unless a mechanism *fixes* N; ADD leaves it open.

## Canon disposition

No `content/` change — a dialogue arbiter and the differential-seam form of
"gravity higher-D." If pursued, the real open question is whether the
framework's selection rule could *fix N* (turn a free parameter into a
prediction) — that would be the first genuinely differential result.

## Reproduce

```
python3 calculations/extra-dimensional-gravity/extra_dimensional_gravity.py
```

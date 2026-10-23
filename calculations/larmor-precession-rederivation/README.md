---
topic: larmor-precession-rederivation
title: "Re-deriving Wheeler's ω = γeH as the correct Larmor law ω = γB"
question: "Wheeler writes the Larmor relation as ω = γeH (ledger D2). What is the correct law, derived from first principles, and where do his extra e and his H go wrong?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source re-derivation; adversarially reviewed (wf_66995bff, verdict holds)"
scripts: [larmor_precession_rederivation.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["γ = g_p·e/(2m_p) = 2.6752e8 rad/s/T; γ/2π = 42.5775 MHz/T (CODATA)", "dL/dt = γ L×B integrates to precession at exactly γB (|L| conserved 1e-8; phase closes 4e-15 over one period)", "in vacuum B = μ0·H"]
verdict: "The correct Larmor law is ω = γB, derived here from the torque dL/dt = μ×B = γ L×B: integrating it, |L| is conserved and the transverse phase closes to 4×10⁻¹⁵ after one period 2π/(γB), so the precession rate is exactly γB. With the standard gyromagnetic ratio γ = g_p·e/(2m_p) it gives 42.5775 MHz/T, matching the measured proton value. Wheeler's ω = γeH makes two errors: (a) γ ALREADY contains the charge (γ = g·e/2m), so the extra ×e double-counts it (dimensionally broken, per D2); and (b) H (A/m) is not B (T) — off by μ0 in vacuum. Right phenomenon (Larmor precession is real), wrong formula. (Adversarial review confirmed; verdict holds.)"
canon: ["content/reference/external/wheeler/CLAIMS.md (ledger D2, D1)", "companion: gyromagnetic-ratio-proton, dimensional-analysis-mhz-per-tesla-vs-degrees", "adversarial review wf_66995bff"]
register: rigorous (RK4 integration + CODATA); adversarially reviewed — external-source test
---

# Re-deriving ω = γeH as the correct Larmor law ω = γB

## Question

Wheeler writes magnetic precession as ω = γeH. What is the correct law
derived from the physics, does it reproduce the measured proton value, and
where exactly do his extra charge e and his H-field go wrong?

## Method

Compute the standard gyromagnetic ratio γ = g_p·e/(2m_p) from CODATA and
check γ/2π against 42.5775 MHz/T; then integrate the torque equation
dL/dt = μ×B = γ L×B (RK4, B = 1 T ẑ, L tipped 30°) and measure the
precession rate via |L|-conservation and transverse-phase closure over one
predicted period 2π/(γB).

## Ground truth & validation

γ = 2.6752×10⁸ rad/s/T, γ/2π = 42.5775 MHz/T (matches CODATA); the
integration conserves |L| to 10⁻⁸ and closes the transverse phase to
4×10⁻¹⁵ after 2π/(γB), confirming the rate is γB. Gates PASS.

## Key results

| Check | Result |
|-------|--------|
| γ = g_p·e/2m_p, γ/2π | 42.5775 MHz/T ✓ (CODATA) |
| dL/dt = γ L×B | precesses at exactly γB (\|L\| conserved 1e-8; phase closes 4e-15) |
| Wheeler's extra e | γ already holds e → ×e double-counts charge (dims wrong, D2) |
| Wheeler's H vs B | B = μ0·H in vacuum → ω=γH off by μ0, wrong units |

## Interpretation

Larmor precession is real and its law is **ω = γB**, derived here directly
from the torque on a magnetic moment. The gyromagnetic ratio γ = g·(q/2m)
*already* carries the charge, so Wheeler's extra factor of e double-counts
it, and the driving field is B (Tesla), not H (A/m). **What this does NOT
show:** anything against precession itself (it's standard, confirmed) — only
that Wheeler's *written form* γeH is dimensionally and physically wrong.
Right phenomenon, wrong formula. (Minor caveat: the two-error diagnosis
assumes γ is the standard g·e/2m gyromagnetic ratio, which the calc
verifies against CODATA.)

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger (D2, corroborating D1).
Cross-links `gyromagnetic-ratio-proton` and
`dimensional-analysis-mhz-per-tesla-vs-degrees`.

## Reproduce

```
python3 calculations/larmor-precession-rederivation/larmor_precession_rederivation.py
```

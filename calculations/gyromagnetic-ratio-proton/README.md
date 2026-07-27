---
topic: gyromagnetic-ratio-proton
title: "Is the proton gyromagnetic ratio 42.4923 MHz/T (Wheeler) or 42.5775 MHz/T (measured)?"
question: "Wheeler (Uncovering the Missing Secrets of Magnetism, ledger D1) states the proton γ/2π = 42.4923 MHz/T, 'fixed by a 1:φ golden ratio (21.246×2),' rejecting the published 42.5775. Which is right, and does the φ justification hold?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [gyromagnetic_ratio_proton.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["CODATA proton γ/2π = 42.577478518 MHz/T", "independent build g_p·μ_N/h reproduces it to 1e-4", "g_p = 5.5856946893"]
verdict: "MEASURED value wins; the 42.4923 is a φ-flavored fudge. The proton γ/2π = 42.5775 MHz/T is fixed by g_p, μ_N, h (built independently to 1e-4). Wheeler's 42.4923 is +0.200% off and would require g_p = 5.5745 vs the measured 5.5857 (known to ~1e-8). No simple golden-ratio expression reproduces 42.4923 or 21.246 to 4 sig figs (closest is 10φ³ = 42.36, 0.31% off) — the '1:φ' claim is a post-hoc label, not a derivation."
canon: ["content/reference/external/wheeler/CLAIMS.md (row D1)"]
register: rigorous (CODATA-gated) — external-source test
---

# Proton gyromagnetic ratio: 42.4923 or 42.5775 MHz/T?

## Question

Wheeler discards the published proton gyromagnetic ratio (42.5775 MHz/T)
for 42.4923 MHz/T, which he says is "fixed by a 1:φ golden ratio"
(= 21.246 × 2). Is the measured value derivable from fundamental
constants, how far off is Wheeler's, and does any clean golden-ratio
expression actually produce 42.4923?

## Method

Reproduce the CODATA proton γ/2π two ways (the recommended value and an
independent build γ/2π = g_p·μ_N/h). Compute Wheeler's offset, the proton
g-factor his value would require, and search a library of simple
golden-ratio forms (n·φ^k, n/φ^k for small n,k) for a match to 42.4923
and to 21.246.

## Ground truth & validation

γ/2π built from g_p·μ_N/h = 42.577479 MHz/T, matching the CODATA
recommended 42.577478518 to 1e-4. PASS before any comparison.

## Key results

| Quantity | Value |
|----------|-------|
| CODATA / built γ/2π | 42.5775 MHz/T |
| Wheeler | 42.4923 MHz/T (**+0.200% off**) |
| g_p Wheeler needs | 5.5745 vs measured **5.5857** (known ~1e-8) |
| closest φ-form to 42.4923 | 10φ³ = 42.36 (**0.31% off** — no clean match) |
| closest φ-form to 21.246 | 5φ³ = 21.18 (0.31% off) |

## Interpretation

The measured γ/2π is not a free number — it is fixed by g_p, μ_N, h, and
reproduced here to 1e-4. Wheeler's 42.4923 is 0.2% low, which would
demand a proton g-factor of 5.5745 that flatly disagrees with the
measured 5.5857 (one of the best-known constants in physics). And the
"1:φ" justification does not survive: no simple golden-ratio expression
lands on 42.4923 or 21.246 within 4 significant figures. **Not shown:**
that Wheeler's number is meaningless — only that it is neither the
measured value nor a clean φ quantity, i.e. a fudge between the two.

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger row D1 (third-party test).

## Reproduce

```
python3 calculations/gyromagnetic-ratio-proton/gyromagnetic_ratio_proton.py
```

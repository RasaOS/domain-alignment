---
topic: dielectric-voidance-vs-newton-inverse-square
title: "Is Newton’s law "Dielectric Voidance" M₁M₂/d² with G dropped, and is ¾ of the force "missing" at 2r?"
question: "Wheeler (ledger I1) drops G from Newton’s law and claims a "missing three-fourths of the force" at doubled distance. Do the units survive, and is anything missing?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [dielectric_voidance_vs_newton_inverse_square.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["G=6.674e-11 m³kg⁻¹s⁻²", "M₁M₂/d² has units kg²·m⁻² ≠ force kg·m·s⁻²", "F(2r)/F(r)=1/4 for inverse-square"]
verdict: "Newton minus its constant; the "missing ¾" is a misreading of 1/r². M₁M₂/d² is kg²·m⁻², not force — G is required. F(2r)/F(r)=1/4 exactly: the ¼ IS the force at 2r; nothing is missing in counterspace, just ordinary inverse-square falloff."
canon: ["content/reference/external/wheeler/CLAIMS.md (I1)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Is Newton's law "Dielectric Voidance" M₁M₂/d² with G dropped, and is ¾ of the force "missing" at 2r?

## Question

Ken Wheeler, *Uncovering the Missing Secrets of Magnetism* (3rd ed. 2014,
paraphrased — ledger row I1), reframes Newton's law of universal
gravitation as a law of "Dielectric Voidance," written **D.V. = M₁M₂/d²**,
with the gravitational constant **G simply dropped**. He further claims
that at doubled distance there is a **"missing three-fourths of the
force"** which is mediated "in counterspace." Two questions: do the units
survive the removal of G, and is any force actually missing at 2r?

## Method

Two independent checks, pure Python (no numpy/scipy), dimensions carried as
integer exponent triples over (kg, m, s):

1. **Dimensional / numerical.** Compute the dimension of `M₁M₂/d²`
   (mass·mass·length⁻²) and compare it to the SI dimension of force
   (kg·m·s⁻², from F = m·a). Then restore G and re-check the dimension of
   `G·M₁M₂/r²`. Numerically, evaluate both `M₁M₂/d²` and the real
   `F = G·M₁M₂/r²` for two 1 kg masses at 1 m.
2. **The "missing ¾".** For an inverse-square force compute `F(2r)/F(r)`,
   plus the general falloff `F(k·r)/F(r) = 1/k²` for k = 1..4, and the
   complementary "fraction dropped" `1 − 1/k²`.

The script ends with an assert gate: two ground-truth checks (Newton's law
with G has force dimensions; F for 1 kg/1 kg/1 m equals G numerically) and
the two claim tests (dimensions of M₁M₂/d² differ from force; F(2r)/F(r) is
exactly 0.25), then prints a VERDICT block.

## Ground truth & validation

Supplied constants only (nothing invented): `G = 6.674e-11 m³·kg⁻¹·s⁻²`;
`F = G·M₁M₂/r²`; SI force = `kg·m·s⁻²`. Validation gates that passed before
any claim reading: `dim(G·M₁M₂/r²) == (1, 1, −2)` (force), and
`F(1 kg, 1 kg, 1 m) == G = 6.674e-11 N` (Newton's law reproduces the
constant when all inputs are unity). Both PASS — the dimensional algebra
and the force function are correct against known physics.

## Key results

| Quantity | Value | Meaning |
|---|---|---|
| dim(M₁M₂/d²) | (2, −2, 0) = kg²·m⁻² | not a force |
| dim(force), SI | (1, 1, −2) = kg·m·s⁻² | the target |
| dim(G·M₁M₂/r²) | (1, 1, −2) = kg·m·s⁻² | G restores force units |
| M₁M₂/d² (1 kg,1 kg,1 m) | 1 kg²/m² | a bare number |
| real F (same inputs) | 6.674e-11 N | = G |
| mismatch factor | ≈ 1.5e10 (= 1/G) | exactly the dropped constant |
| F(2r)/F(r) | 0.25 (exact) | the ¼ that remains at 2r |
| 1 − F(2r)/F(r) | 0.75 | how much has fallen off |

## Interpretation

Dropping G is not a change of notation — it changes the dimensions.
`M₁M₂/d²` carries kg²·m⁻², which is not a force; multiplying by G
(kg⁻¹·m³·s⁻²) is exactly what converts it into kg·m·s⁻². Numerically the
two differ by 1/G ≈ 1.5×10¹⁰, so the "constant-free" form is off by ten
orders of magnitude. G is required, not droppable.

The "missing three-fourths" is a misreading of the inverse-square law.
`F(2r)/F(r) = 1/4` exactly: the ¼ **is** the force present at doubled
distance. The remaining ¾ is not a quantity that went anywhere — it is
simply the amount by which an inverse-square force has already decreased
between r and 2r (and at 3r the "missing" fraction is 8/9, at 4r it is
15/16, tracking `1 − 1/k²`). There is no residual force to be "mediated in
counterspace"; there is only ordinary 1/r² falloff.

**What this does NOT show:** it does not evaluate whether an aether or
"dielectric" ontology could ever *reproduce* Newtonian gravity by some
other route, nor does it touch the empirical status of gravitation itself
(Newton's law is validated elsewhere by orbital mechanics, torsion-balance
G measurements, etc.). It only shows that Wheeler's two specific
arithmetic claims — G is droppable, and ¾ of the force is missing at 2r —
are false on their own terms: one breaks dimensional analysis, the other
misreads what an inverse-square ratio means.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the
Wheeler claims ledger row **I1** at
`content/reference/external/wheeler/CLAIMS.md`, not any Alignment content
file. The parent session owns updating the ledger row and the calculations
index; this topic folder only records the run.

## Reproduce

```
python3 calculations/dielectric-voidance-vs-newton-inverse-square/dielectric_voidance_vs_newton_inverse_square.py
```

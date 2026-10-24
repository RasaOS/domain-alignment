---
topic: the-pre-registered-ratio
title: "What pre-registered ratio do we actually need? — the contract that makes the law testable"
question: "CKR: what's the pre-registered ratio we need? (the last open item: water-as-venue named a pre-registered dimensionless ratio as the one seam scale-freedom leaves open; v0.27.0 replaced D_N with the sub-cycle law, so everything re-keys)"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (the question), Claude (implementation)]
status: complete
version-context: "v0.27.0 (the sub-cycle correction — allowed set V_m = m·ℤ_N). Supersedes predicted-ratio-a7-a6's D_N-keyed version. Terminal node of the testability thread."
scripts: [the_pre_registered_ratio.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "Fay sawtooth A(7)/A(6) = 6/7 exactly; with water absorption α ∝ f² (1 MHz, 5 cm) the standard ratio is 0.843 — no free parameter"
  - "deficit(n) = λ/(|D_std(n)|+λ): weak-λ limit gives d(n₁)/d(n₂) → |D_std(n₂)|/|D_std(n₁)| (λ cancels); strong-λ limit gives 1 (a flat step)"
  - "5σ power over 24 harmonics: 10% baseline accuracy detects ≥18–21% suppression (m=2,3,4); a null bounds λ/|D_std| < 0.23–0.27"
verdict: "THE ANSWER IS NOT ONE NUMBER — IT IS A THREE-PART CONTRACT WITH EXACTLY ONE FREE PARAMETER. P1 THE ZERO-SET (zero free params, and the sharpest single statement available): R(n) = A_meas(n)/A_std(n) = 1 EXACTLY for every allowed n (n ≡ 0 mod m). The penalty is a projector — it does not touch allowed modes — so ANY measured deficit on an allowed mode FALSIFIES the law outright, with no fit able to rescue it. P2 THE SHAPE, i.e. THE λ-FREE RATIO CKR ASKED FOR (zero free params): the deficit on a forbidden mode is deficit(n) = λ/(|D_std(n)| + λ) — a function of the STANDARD propagator and one constant, NEVER of n's arithmetic beyond allowed/forbidden. Two consequences are pre-registerable and λ-free: (a) the deficit RATIO between any two forbidden modes is fixed by standard physics alone in both limits — weak λ → |D_std(n₂)|/|D_std(n₁)| (computed e.g. d(2)/d(4) → 2.03 for the water comb), strong λ → 1 (a flat step); λ only sets where the crossover sits; (b) SHARPEST FORM — two forbidden modes with equal |D_std| MUST show EQUAL deficits whatever their arithmetic. ARITHMETIC DECIDES *IF* A MODE IS SUPPRESSED; STANDARD PHYSICS DECIDES *BY HOW MUCH*. Any arithmetic-dependent depth (deeper for 'more forbidden' n) refutes the projector form of the law. P3 THE DEPTH (ONE free parameter): λ — dimensionful, hence underivable by the scale-freedom theorem; fitted, never predicted. So the structure is 1 fitted knob against many constraints, which is a proper scientific prediction. POWER: over 24 harmonics at 10% baseline accuracy a ≥18–21% suppression is 5σ (m=2,3,4); at 5% it is ≥10–11%; a NULL bounds λ/|D_std| < 0.23–0.27 — cheap, and a null still buys a real number. THE BINDING PRECONDITION, WHICH IS THE WHOLE BALLGAME: m must be named from the context's own symmetry BEFORE the run. With d(N) sectors available (24 for N=360, 12 for N=60), a post-hoc m fits almost any comb — precisely the trap that killed the ICR {1,3,5,15} match. And because 'only multiples of m survive' just means 'the field has period N/m', even a POSITIVE result is likelihood-ratio 1 unless m was fixed independently of the observed period. Two honest riders: a centrosymmetric medium gives ODD-only harmonics, which is NOT a sector (odd numbers are not closed under addition), so an odd-only comb would REFUTE the sector law rather than support it; and the sharpest falsifier remains P1, which needs no λ, no fit, and no limit-taking."
canon: ["calculations/predicted-ratio-a7-a6 (the D_N-keyed predecessor — superseded by v0.27.0; its 'first forbidden index = 7' becomes 1 for m>1)", "calculations/sub-cycle-repair-vs-corpus (established V_m and the cost; this supplies the resulting test contract)", "calculations/icr-harmonic-divisor-structure (the post-hoc-modulus trap this pre-registration exists to prevent)", "content/framework/alignment-laws.md Law 1 (the falsification clause — this is its quantitative form under v0.27.0)", "content/framework/selection-rule.md §3a + §9 (the projector's subgroup property is what makes P1 exact, and §9's ring experiment is the natural venue)"]
register: "rigorous (numerical + statistical power analysis). Constructive terminal result: converts 'the framework needs a pre-registered ratio' into a concrete, three-part, one-free-parameter contract with computed effect sizes and power. Both directions guarded: the POSITIVE (a genuine λ-free ratio exists, and P1 is an outright falsifier needing no fit) is stated fully; the NEGATIVE (m must be named in advance or the whole thing collapses to the ICR post-hoc trap, and even a positive result is likelihood-ratio 1 unless m is fixed independently of the observed period) is stated in the same breath, including the centrosymmetric-medium rider that would refute rather than support. The |D_std(n)| ∝ 1/A_std(n) modelling of the inverse propagator is an explicit, labelled modelling choice — the λ-free limits do not depend on it, only the specific numeric ratio (2.03) does."
---

# The pre-registered ratio — what has to be written down first

**Short answer: it is not one number. It is a contract with three parts and
exactly one free parameter.**

## P1 — The zero-set (0 parameters, and the sharpest thing we have)

**R(n) = A_measured(n) / A_standard(n) = 1 *exactly*, for every allowed n
(n ≡ 0 mod m).**

The penalty is a *projector* — it does not touch allowed modes. So **any**
measured deficit on an allowed mode **falsifies the law outright**, and no
fitting can rescue it. This needs no λ, no limit-taking, and no model of the
propagator.

## P2 — The shape: the λ-free ratio you asked for (0 parameters)

```
deficit(n) = 1 − R(n) = λ / ( |D_std(n)| + λ )
```

The deficit depends **only** on the *standard* propagator and one constant —
**never on n's arithmetic** beyond allowed/forbidden. Two pre-registerable
consequences, both λ-free:

| limit | deficit ratio between two forbidden modes |
|---|---|
| weak λ | **\|D_std(n₂)\| / \|D_std(n₁)\|** — e.g. d(2)/d(4) → **2.03** for the water comb |
| strong λ | **1** — a perfectly flat step |

λ only sets *where the crossover sits*, never the shape.

**Sharpest form:** two forbidden modes with equal |D_std| **must** show equal
deficits, whatever their arithmetic. **Arithmetic decides *if* a mode is
suppressed; standard physics decides *by how much*.** An arithmetic-dependent
depth refutes the projector form of the law.

## P3 — The depth (1 free parameter)

**λ.** Dimensionful, therefore underivable (scale-freedom theorem). Fitted,
never predicted. One knob against many constraints — a proper prediction
structure.

## Power (cheap, and a null still pays)

| sector | 10% baseline accuracy | 5% |
|---|---|---|
| m=2 | 5σ on ≥18% suppression | ≥10% |
| m=3 | ≥19% | ≥10% |
| m=4 | ≥21% | ≥11% |

A **null** bounds λ/|D_std| < 0.23–0.27.

## The precondition — and it is the whole ballgame

**m must be named from the context's own symmetry *before* the run.** With d(N)
sectors on offer (24 for N=360), a post-hoc m fits almost any comb — exactly the
trap that killed the ICR {1,3,5,15} match. And since "only multiples of m
survive" just means "the field has period N/m", **even a positive result is
likelihood-ratio 1 unless m was fixed independently of the observed period.**

Two riders: a **centrosymmetric medium gives odd-only harmonics, which is *not* a
sector** (odd numbers aren't closed under addition) — an odd-only comb would
*refute* the law, not support it. And P1 remains the cleanest falsifier: no λ, no
fit, no limits.

## Reproduce

```
python3 calculations/the-pre-registered-ratio/the_pre_registered_ratio.py
```

Deterministic, numpy only.

---
topic: emergence-stress-test
title: "Stress-testing the selection-rule projector against known mathematics"
question: "Is there known math the projector can be tested against — and which allowed sets hold up: the hard D₃₆₀ table, or sets that emerge from the context?"
date: 2026-07-14
logged: 2026-07-14
session: claude/undertow-water-geometry-iot4s2
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.16.1 (run) → v0.17.0 (the emergence pivot — this is its evidence base)"
scripts: [selection_rule_known_math.py]
runs: [run-2026-07-14.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Cauchy interlacing theorem (compressions must interlace)", "scipy Mathieu a₀(q) (Galerkin convergence target)", "von Neumann criterion: P conserved ⇔ [P,H] = 0 (Bloch mod-M as worked instance)"]
verdict: "The projector machinery passes every theorem it must (interlacing exact; emergent sets converge to Mathieu truth; commuting projectors conserved to ~10⁻¹⁶). What fails every content test is the fixed D₃₆₀ table: permanent convergence error floor, commutes with no generic context, leaks under exact dynamics from an all-allowed start. What passes is selection emergent from the context's own symmetry — including gcd/LCM composition. The math endorsed the pivot before the pivot was made."
canon: ["content/reference/sources/emergence-pivot-2026-07-14.md (the ruling this evidenced)", "content/framework/selection-rule.md §13 (the emergence criterion)", "content/EQUATIONS.md §I (Emergence-criterion + Composition rows; D₃₆₀-vs-σ(H) reconciliation RESOLVED)", "content/framework/harmonic-law.md (pivot note)"]
register: rigorous (numerical validation)
---

# Stress-testing the selection-rule projector against known mathematics

## Question

Follow-up to [projected-schrodinger](../projected-schrodinger/README.md):
the author asked whether known math problems exist that the projector
can be tested against "to see if it can hold up more" — concurrent with
the stated intent to fold D₃₆₀ into a contextual/emergent selection
rule. Four known results serve as judges.

## Method

Same ring/plane-wave machinery (|n| ≤ 360 for spectra; |n| ≤ 48 for
commutators; |n| ≤ 32 for exact dynamics). Potentials V = Σ 2q_M cos(Mx)
give exact couplings n ↔ n±M. Projectors as diagonal masks: mod-M
sectors, and ±D₃₆₀. Exact evolution via eigendecomposition.

## Ground truth & validation

- Full-basis pendulum ground state matches scipy `mathieu_a(0, q)` to
  1.3×10⁻¹¹ at q = 25 (and 8×10⁻¹¹ at q = 1).
- Interlacing checked on a seeded random 40×40 Hermitian with a random
  17-dim compression (pure-math control) as well as the physical case.

## Key results

| Test (known math) | Result |
|---|---|
| **1. Cauchy interlacing** | 0 violations (random + pendulum/D₃₆₀ cases) — machinery sound; projected levels can only shift up (min–max), explaining projected-schrodinger's all-positive shifts |
| **2. Galerkin convergence vs Mathieu a₀(q=25)** | emergent \|n\|≤16 (33 modes): error 9.5×10⁻¹¹ → machine precision. Hard ±D₃₆₀ (48 modes): error **0.346, permanent**. Even D₃₆₀∪{0} (49 modes): floor **1.8×10⁻⁶** — modes 14, 16, … don't divide 360 and never will |
| **3. von Neumann criterion [P,H] = 0** | cos(2x) conserves mod-2 **exactly (0.0)**; cos(3x) flips the menu to mod-3; cos(2x)+cos(4x) conserves **gcd = 2**; cos(2x)+cos(3x): gcd = 1, nothing conserved. **P_D₃₆₀ commutes with no generic context** (only the free ring, trivially) |
| **4. Exact-dynamics conservation** | start 100% inside D₃₆₀ (n = 1,2,4): ⟨P_mod2⟩ constant to **5.6×10⁻¹⁶**; ⟨P_D₃₆₀⟩ leaks immediately (1.000 → 0.913, sloshing ~0.94) |

## Interpretation

Three verdicts in one run: (i) the projector *formalism* is sound —
it satisfies the theorems any compression must; (ii) the *content* of
the allowed set is where physics lives, and the fixed table fails every
content test; (iii) the sets that pass are exactly the ones the
context's own symmetry writes — with composition doing gcd/LCM ratio
arithmetic automatically. **What this does not show:** that nature
obeys any particular selection rule; it discriminates hard-table from
emergent selection as mathematics. The leakage in test 4 oscillates
(unitary sloshing), it does not decay monotonically.

## Canon disposition

The evidence base for **v0.17.0 — the emergence pivot**: the author
withdrew the universal-D₃₆₀ claim the same day
(`content/reference/sources/emergence-pivot-2026-07-14.md`, which
carries the ruling verbatim and cites these results as its annex).
Downstream: selection-rule.md §13 (emergence criterion), EQUATIONS.md
new rows + resolved reconciliation, harmonic-law/PHILOSOPHY/CORPUS
pivot notes.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/emergence-stress-test/selection_rule_known_math.py
```

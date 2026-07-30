---
topic: projected-schrodinger
title: "What the selection-rule projector does to Schrödinger's equation"
question: "The registry's plug-in reading gives i∂ₜΨ = P_D Ĥ P_D Ψ — what does that concretely do to a known quantum problem?"
date: 2026-07-14
logged: 2026-07-14
session: claude/undertow-water-geometry-iot4s2
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.16.1 (run) → fed the operator-reframe note (v0.16.1) and set up emergence-stress-test"
scripts: [selection_rule_schrodinger.py]
runs: [run-2026-07-14.txt]
requires: [python3, numpy, scipy]
ground-truth: ["free ring E_n = n² (closed form)", "quantum pendulum ↔ scipy Mathieu a_m/b_m characteristic values"]
verdict: "A well-defined spectral (Galerkin) truncation: hard projection stays Hermitian and reshapes the spectrum (ground state lifts 0→1, forbidden momenta deleted, Mathieu levels shift by definite amounts); the soft §12 rule is non-unitary and decays forbidden amplitudes — the crisp on/off signature of selection-rule.md §9."
canon: ["content/EQUATIONS.md §I (the operator-note host-forms table)", "content/framework/selection-rule.md §§1,3,8,9,12", "content/framework/phase-mechanics.md §2"]
register: rigorous (numerical validation)
---

# What the selection-rule projector does to Schrödinger's equation

> **Context relabel (added 2026-07-30).** This topic (v0.16.1, *pre*-pivot)
> applies the **fixed** ±D₃₆₀ mask to a quantum pendulum (Mathieu) — a
> context whose own cycle is **not** 360. Per the projector-context rule
> (`calculations/README.md`), D₃₆₀ here is the **ℤ₃₆₀ context's** mask, not
> a universal law; a generic dynamical problem has its own emergent allowed
> set fixed by its own symmetry ([P,H] = 0). **The math is unaffected** —
> hard `P_D Ĥ P_D` is a Hermitian Galerkin truncation and the §12 soft rule
> is non-unitary *for any fixed mask*; read the pendulum run as "what an
> arbitrary fixed mode-mask does," not "nature obeys D₃₆₀." The physical
> claim that a fixed table is *the* law was refuted downstream in
> `calculations/emergence-stress-test` (fixed P_D₃₆₀ commutes with no
> generic context). No re-run needed; framing relabeled.

## Question

After the registry reframed the selection rule as an operator with host
forms (EQUATIONS.md §I), the natural test: plug `P_D₃₆₀` into the
Schrödinger equation of a *known* problem and read off exactly what
changes. Known problem chosen: a **particle on a ring** (x ∈ [0,2π),
eigenstates e^{inx}, energies n²) — the circle is where D₃₆₀ is
defined — plus the **quantum pendulum** (V = 2q·cos 2x), which maps
exactly to the Mathieu equation.

## Method

Plane-wave basis {e^{inx}}, |n| ≤ 360 (dim 721); ħ = 1, 2m = 1 so
e^{inx} has energy exactly n². Build H (kinetic diagonal + cos-2x
coupling n ↔ n±2), apply P_D as a mask on ±D₃₆₀ (0 excluded — not a
divisor), diagonalize the compression, and for dynamics evolve
diagonal free-ring modes with and without §12 context damping
(γ = 0.5 on forbidden n).

## Ground truth & validation

- Free ring: lowest nine eigenvalues reproduce {0,1,1,4,4,9,9,16,16}
  exactly.
- Pendulum q = 1: lowest six eigenvalues match scipy's Mathieu
  characteristic values (a_m/b_m) to **8×10⁻¹¹**.

## Key results

| Consequence of P_D₃₆₀ | Number |
|---|---|
| Free-ring ground state | lifts **0 → 1** (n = 0 forbidden → n = ±1) |
| Forbidden low momenta | {0, 7, 11, 13, 14} deleted from the spectrum |
| Pendulum (q=1) level shifts | e.g. level 1: −0.110 → +1.859 (**+1.97**); all shifts ≥ 0 |
| Seeded forbidden mode n=7, standard QM | \|a₇\| = 1 forever (persists) |
| Same under soft rule (γ=0.5) | \|a₇\| → 0.018 by t = 8 (decays) |

The persist-vs-decay contrast is the binary signature the corpus's
12-site-ring experiment (selection-rule.md §9) proposes.

## Interpretation

The projected equation is mathematically well-defined and quantifiable:
hard `P_D Ĥ P_D` remains Hermitian (unitary *within* the allowed
subspace); the soft contextual form is non-unitary by design. **What
this does not show:** that nature obeys D₃₆₀. Standard QM is exactly
the null hypothesis the validation section reproduces; only the
physical experiment can discriminate. All-upward level shifts were
later explained as *required* (Cauchy interlacing — see
[emergence-stress-test](../emergence-stress-test/README.md)).

## Canon disposition

Grounded the operator-note ("the selection rule is an operator, not an
equation") shipped at v0.16.1, and directly motivated the known-math
stress test that became the evidence for the v0.17.0 emergence pivot.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/projected-schrodinger/selection_rule_schrodinger.py
```

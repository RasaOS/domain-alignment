---
topic: protected-closure
title: "Is the topological charge Q_top nonzero only for linked configurations?"
question: "Is Q_top (the Hopf-type invariant of Law 6) nonzero only when the defect is linked — i.e. Q_top ≠ 0 ⟺ at least dyadic (two threaded loops)?"
date: 2026-07-18
logged: 2026-07-18
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.19.0 (run) → motivates a proposed Law of Protected Closure (Law 9, draft — not yet ingested)"
scripts: [hopf_linking.py]
runs: [run-2026-07-18.txt]
requires: [python3, numpy]
ground-truth: ["Gauss linking integral on known links (unlink = 0 exact; Hopf link = ±1 to 4×10⁻⁵; (2,4)/(2,6) torus links = ∓2/∓3)", "standard Hopf map has Hopf invariant 1; constant map has 0", "Whitehead's theorem: the Hopf invariant equals the linking number of the preimages of two regular values"]
verdict: "Confirmed. Linking number is an integer that is exactly 0 for a single or unlinked loop and non-zero only when loops thread; the field-theoretic Hopf invariant carrying the corpus's own 1/16π² prefactor reproduces it (→1 for the Hopf map, 0 for trivial). By Whitehead, Q_top = linking of preimages, so Q_top ≠ 0 ⟺ linked (at least dyadic). A single vortex carries Q_top = 0; only a linked dyad carries conserved charge."
canon: ["content/framework/alignment-laws.md Law 6 (Q_top, the invariant tested here)", "content/EQUATIONS.md §V Law 6 + §III charge-as-winding", "content/SYMBOLS.md Q_top / q rows", "→ proposed Law of Protected Closure (draft in this record; ingestion pending author approval)"]
register: rigorous (numerical validation)
---

# Is the topological charge Q_top nonzero only for linked configurations?

## Question

In the corpus, matter = topological defects and Law 6 assigns each a
conserved integer **Q_top** (a Hopf-type invariant). A session argument
ran: a single vortex has an open core line and does not persist; a
**dyadic** (linked) vortex is closed and persists. The sharp claim
behind it: **Q_top ≠ 0 requires linking** — carrying conserved charge is
impossible for a single loop and only becomes possible for a linked,
dyadic-or-higher structure. This topic tests that claim before it is
allowed to motivate a law.

## Method

Two independent lines, each validated against a *known* answer first.

**Part 1 — Gauss linking integral.** For two closed curves,
Lk = (1/4π) ∮∮ (r₁−r₂)·(dr₁×dr₂)/|r₁−r₂|³, evaluated as a discrete
double sum over 400-point polygonal loops. Applied to: a single loop
(no partner), two unlinked circles (far, and side-by-side), a Hopf link
(both orientations), and (2,4)/(2,6) torus links.

**Part 2 — field-theoretic Hopf invariant with the corpus prefactor.**
Build the standard Hopf map **n**: ℝ³→S² on a grid; form the pullback
area 2-form B_i = ½ε_ijk **n**·(∂_j**n**×∂_k**n**); solve ∇×A = B,
∇·A = 0 by FFT (Â = i k×B̂/|k|²); evaluate **Q_H = (1/16π²)∫A·B d³x** —
the same 1/16π² normalization Law 6 writes for Q_top. Compared against a
trivial (constant) field.

## Ground truth & validation

**No novel number is read until this passes.**

- Gauss integral reproduces the *known* linking integers exactly:
  unlinked → 0 (err 0), Hopf link → ±1 (err 4×10⁻⁵). **PASS gate.**
- Standard Hopf map returns Q_H → 1 (grid-limited); constant field → 0.

## Key results

| Configuration | Linking / Q | Meaning |
|---|---|---|
| single loop | 0 | nothing to thread — no charge |
| unlink (far) | +0.0000 | closed but unlinked → no charge |
| unlink (side-by-side) | +0.0000 | closed but unlinked → no charge |
| **Hopf link** | **+1.0000** | one threading → unit charge |
| Hopf link, reversed | −1.0000 | orientation flips the sign |
| (2,4) torus link | −2.0003 | double threading → charge 2 |
| (2,6) torus link | −3.0007 | triple threading → charge 3 |
| Hopf **field** invariant Q_H (N=64→96→128) | 0.911 → 0.942 → 0.955 | 1/16π² integral → 1 (converging) |
| trivial field | 0.0000 | no structure → no charge |

## Interpretation

Linking number is a **quantized integer**: exactly 0 for a single or
unlinked loop, non-zero only when loops thread, and it grows by whole
units with each additional threading (1, 2, 3). The field-theoretic
Hopf invariant carrying Law 6's own 1/16π² prefactor reproduces this
integer (→1 for the Hopf map). By Whitehead's theorem the Hopf invariant
**is** the linking number of the field's preimages. Chaining these:

> **Q_top ≠ 0 ⟺ the defect is linked (at least dyadic).**
> A single vortex carries Q_top = 0; only a linked dyad carries
> conserved charge. Persistence-by-protection begins at the dyad.

**What this does NOT show (honest caveats):**
- **Dimensional reading.** The registered Q_top is written in 4-index
  form ε^{μνρσ}A_μ∂_νA_ρ∂_σA d⁴x (a 4D θ-term). What is verified here is
  the **3D spatial Hopf/Whitehead invariant** (linking of loops in
  space) — the natural formalization of "linked vortex loops persist."
  Whether the corpus intends the 3D spatial invariant or the 4D
  θ-term is a reading to confirm with the author; both share the
  "nonzero ⟺ topologically nontrivial/linked" property, but the
  linking-number content is the 3D one.
- Part 2 is grid-limited (Q_H = 0.955 at N=128, converging toward 1, not
  landing on it); the **exact** integer evidence is Part 1's Gauss
  integral. Part 2 confirms the *prefactor and sign*, not a sharp 1.
- This establishes *necessity* of linking for nonzero charge, not that
  every linked state is stable dynamically (energetics is separate).

## Canon disposition

Motivates a **proposed Law of Protected Closure** (draft Law 9), stated
in this session and reproduced here — **not yet ingested** (awaiting
author approval per the ingestion protocol):

> **Law 9 — Protected Closure.** A defect persists in proportion to its
> linking: only linked (dyadic-or-higher) closures carry conserved
> topological charge. Formally **Q_top ≠ 0 ⇔ the defect is linked**; a
> single loop has Q_top = 0 and is unprotected. Bridges Law 6 (matter =
> quantized defect) and the persistence⟺closure reading of the
> selection law.
> *Register:* interpretive law on a rigorous (topological) result.
> *Falsifiable:* in a driven lattice, only defects whose cores link
> carry conserved integer charge and survive below the cutting
> threshold; unlinked loops decay (shrink) with no charge barrier.

On approval: add the Law-9 row to `content/framework/alignment-laws.md`
and `content/EQUATIONS.md §V`, register any new symbol, CHANGELOG +
minor version bump, and link this record ↔ canon both ways.

## Reproduce

```
python3 calculations/protected-closure/hopf_linking.py
```
(numpy only; scipy not required.)

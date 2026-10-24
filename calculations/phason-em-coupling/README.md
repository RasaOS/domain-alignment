---
topic: phason-em-coupling
title: "Does the phason linearly couple to EM under icosahedral symmetry? — a documented NEGATIVE that kills the 'phason = EM sector' hypothesis"
question: "The lowest-order linear phason–EM coupling is d'_ijk w_ij E_k (phason strain w ∈ T1⊗T2 = G⊕H, times E ~ T1). Under icosahedral symmetry, is it allowed — i.e. is the internal/phason sector the substrate's electromagnetic/charge sector, as hypothesised?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (run). Closes the linear leg of the 'phason = EM/charge sector' hypothesis raised after charge-coupling-not-dimension + piezo-subgroups-electrostriction; found in a scouting sweep (wf_5f9dcc74-77f) and formalised here."
scripts: [phason_em_coupling.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "icosahedral I=A5 character table: A,T1,T2,G,H over classes E,12C5(72°),12C5²(144°),20C3(120°),15C2(180°); |I|=60; golden-ratio characters"
  - "known tensor products: T1⊗T1 = A⊕T1⊕H; T1⊗T2 = G⊕H (the two phason channels); Sym²(T1) = A⊕H"
verdict: "The 'phason = EM sector' hypothesis loses its LINEAR leg. Gate-verified (icosahedral rep theory, ground-truthed against known tensor products): the linear phason–E coupling d'_ijk w_ij E_k has trivial-rep multiplicity 0 in (G⊕H)⊗T1 — SYMMETRY-FORBIDDEN under the chiral group I; phason–B is likewise 0 (B is T1 for proper rotations); and under the centrosymmetric group I_h the phason–E term is parity-ODD (E odd, phason strain even) so it is doubly forbidden. The ONLY surviving low-order coupling is a QUADRATIC w:E² (electrostriction-style, trivial mult 1 via H⊗H) — but that even-order coupling exists in essentially any medium and gives the phason NO special charge/EM status. So the phason does not linearly couple to EM under icosahedral symmetry; charge-topology still lives in the abelian phase/torus sector (charge-coupling-not-dimension), which is a DIFFERENT object from the icosahedral phason. Standard crystallographic rep theory; derives no number and no α (scale-freedom untouched); conditional on the contested icosahedral substrate symmetry."
canon: ["calculations/charge-coupling-not-dimension (charge = a coupling, topological charge in the abelian sector — the hypothesis this refutes was built on it)", "calculations/piezo-subgroups-electrostriction (the sound↔EM hinge needs inversion-breaking; the quadratic survivor here is the electrostriction analog)", "calculations/phason-elastic-ratio (the phason G⊕H channel structure)", "scouting sweep wf_5f9dcc74-77f (thread that found this)", "memory framework-predicts-only-dimensionless; commensurate-vs-incommensurate-tension; lean-generous-on-interpretive-claims"]
register: "rigorous (icosahedral character-table computation, ground-truthed against known tensor products) for the multiplicity counts; the parity argument for I_h is a standard inversion-parity assignment; the 'hypothesis refuted' reading is the interpretation (a documented negative, not a prediction)"
---

# Does the phason linearly couple to EM under icosahedral symmetry?

## Question

After `charge-coupling-not-dimension` (charge is a dimensionless *coupling*, and
an integer topological charge lives in the abelian internal sector) and
`piezo-subgroups-electrostriction` (the linear sound↔EM hinge needs
inversion-breaking), a natural hypothesis was floated: **the internal / phason
sector *is* the substrate's electromagnetic / charge sector.** This calc tests
the linear leg of that hypothesis — and refutes it.

## Method

The lowest-order linear phason–EM coupling is a free-energy term
`d'_ijk w_ij E_k` — the phason strain `w_ij` (physical gradient index *i* ×
internal/perp index *j*) times the E-field. Whether it can be nonzero is pure
icosahedral representation theory: `w` lives in **T1 ⊗ T2 = G ⊕ H** (the two
phason channels), `E` (and `B`, for proper rotations) is a physical vector **T1**,
and the coupling exists iff **(G⊕H)⊗T1 contains the trivial rep A**. Computed by
the class-weighted character inner product on the icosahedral A5 table,
ground-truthed against the known products T1⊗T1 and T1⊗T2 first.

## Key results (8/8 gates)

- **Linear phason–E coupling: FORBIDDEN.** `(G⊕H)⊗T1` decomposes with **trivial
  multiplicity 0** — no invariant `d'_ijk`. Symmetry-forbidden under the chiral
  group I. **Phason–B is likewise 0** (B transforms as T1 under rotations).
- **Doubly forbidden under I_h.** E is parity-odd (polar vector); the phason
  strain `w = ∂(perp-displacement)` is parity-even; so `w·E` is parity-**odd** and
  cannot be a centrosymmetric (I_h) invariant.
- **The one survivor is quadratic.** `Sym²(E) = A⊕H`, and `(G⊕H)⊗Sym²(E)` has
  **trivial multiplicity 1** (via H⊗H) — a `w:E²`, electrostriction-style
  coupling. But that even-order coupling exists in essentially *any* medium; it
  gives the phason **no special charge/EM-sector status.**

## Interpretation

**The 'phason = EM sector' hypothesis loses its linear leg.** The phason does not
linearly couple to the electromagnetic field under icosahedral symmetry — the same
symmetry that forbids ordinary piezoelectricity (`substrate-symmetry-and-piezo`)
also forbids the linear phason–EM term. Charge-topology *does* live in the abelian
phase/torus sector (`charge-coupling-not-dimension`: U(1)/T^k winding, π₁=ℤ), but
that is a **different object** from the icosahedral phason; the appealing
identification "phason = the substrate's charge sector" does not survive the
symmetry check.

This is a **documented negative** — recorded so the hypothesis isn't re-litigated.
It is standard crystallographic representation theory (Neumann's principle); the
Alignment content is only that it closes a door. It derives no number and no α
(scale-freedom untouched), and is conditional on the contested icosahedral
substrate symmetry.

### Over-credit guard

- Do **not** read the surviving quadratic `w:E²` as "the phason still couples to
  EM in a special way" — it is the generic electrostriction channel present in any
  medium.
- Do **not** conflate the abelian topological charge (which is real, in the
  U(1)/torus sector) with the icosahedral phason–EM coupling (which is forbidden) —
  different objects.

## Reproduce

```
python3 calculations/phason-em-coupling/phason_em_coupling.py
```

Deterministic, numpy only, no network. All 8 gates asserted; ground-truthed
against the known icosahedral tensor products before the new counts are read.

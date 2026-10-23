---
topic: piezo-subgroups-electrostriction
title: How much symmetry-breaking turns on the sound↔EM hinge, and what survives in the bulk?
question: >
  Push the icosahedral-piezo result. (1) Which symmetry-breaking makes a linear
  piezoelectric (sound↔EM) coupling appear? Build a chain of chiral matrix
  subgroups of I — T(12), D5(10), D3(6), D2(4), C5(5), C3(3), C2(2), C1(1) — and
  compute each linear-piezoelectric component count via the trivial-rep
  multiplicity in V⊗Sym²(V). (2) Which sound↔EM coupling survives inversion in
  the bulk? Compute the electrostriction count (even-rank, Sym²V⊗Sym²V) under
  I_h and I and contrast it with the piezo count.
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: >
  Alignment corpus post-v0.20.5. Direct follow-on to
  calculations/substrate-symmetry-and-piezo (which found piezo = 0 for both I
  and I_h). Bears on the D360/E360 device/energy tracks (quartz-phase-array,
  harmonic-array) and the parity/inversion-breaking thread: WHERE the linear
  sound↔EM transducer can live (broken-symmetry sites) and WHAT survives in the
  unbroken bulk (a weaker quadratic coupling).
scripts: [piezo-subgroups-electrostriction.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "linear piezo component counts (textbook): C1/1=18, C2/2=8, C3/3=6, D2/222=3, D3/32=2, T/23=1"
  - "icosahedral piezo = 0 for I(60) and I_h(120) — established in substrate-symmetry-and-piezo"
  - "electrostriction free tensor = dim(Sym²V⊗Sym²V) = 36 (C1)"
  - "cubic electrostriction constants = 3 (Q11,Q12,Q44) — O/432"
  - "isotropic even-rank constants = 2 [CITED] (Sym²V = D0⊕D2 under SO(3))"
  - "group orders: |I|=60, |I_h|=120, |O|=24; subgroups |T|=12,|D5|=10,|D3|=6,|D2|=4,|C5|=5,|C3|=3,|C2|=2,|C1|=1"
verdict: >
  GATE-VERIFIED (24/24). BLOCK 1: breaking inversion alone (I_h→I) leaves the
  LINEAR piezoelectric count at 0; it turns on only after breaking DOWN to a
  lower chiral subgroup — T→1, D3→2, D2→3, C3→6, C2→8, C1→18 (all gated to
  textbook), with the non-crystallographic 5-fold subgroups C5→4, D5→1
  (reported, matching the cyclic-n≥4 and dihedral-n≥4 patterns). BLOCK 2: the
  even-rank ELECTROSTRICTION coupling is NONZERO in the bulk — I_h electro = 2
  (= isotropic; icosahedral even-rank tensor is isotropic) while I_h piezo = 0.
  So the bulk substrate's sound↔EM coupling exists but is QUADRATIC
  (electrostrictive), not linear (piezoelectric); the linear hinge is
  symmetry-forbidden in bulk icosahedral and lives only at broken-symmetry
  sites (defects/domain walls — flagged as interpretation, not derived).
  Standard crystallographic rep theory; conditional on the (contested)
  icosahedral substrate symmetry.
register: rigorous
---

## Question

`substrate-symmetry-and-piezo` established a gate-verified zero: a **linear**
piezoelectric (sound↔EM) tensor is symmetry-forbidden under icosahedral symmetry,
both chiral **I** (60) and centrosymmetric **I_h** (120). This calc pushes that
in the two directions the negative result opens up:

1. **How much symmetry must break to turn the linear coupling on?** Breaking
   inversion alone (I_h → I) is not enough (still 0). How far *down* the subgroup
   ladder do you have to go, and what count appears where?
2. **What sound↔EM coupling survives in the unbroken bulk?** The next-simplest
   channel is **electrostriction** — strain ∝ field-squared, an *even-rank* tensor
   that survives inversion. Is it allowed under full I_h even though piezo is not?

## Method

Same trivial-rep projection as the parent calc; counts are class functions, hence
orientation-independent.

- **Linear piezoelectric** tensor d_i(jk) ∈ **V ⊗ Sym²(V)**:
  `n_piezo = (1/|G|) Σ_g χ_V(g)·χ_{Sym²V}(g)`, with χ_{Sym²V}(g) = ½(tr(g)²+tr(g²)).
- **Electrostriction** Q_ijkl (S_ij = Q_ijkl E_k E_l), symmetric in (ij) and in
  (kl) but the two pairs are physically distinct → **Sym²(V) ⊗ Sym²(V)** (dim 36):
  `n_electro = (1/|G|) Σ_g χ_{Sym²V}(g)²`.

The chiral subgroups are extracted as **genuine matrix subgroups of the closed I
group** (not canonical stand-ins): C_n from powers of an order-n element of I;
D_n from an n-fold generator plus a *perpendicular* C2 of I; T (A4) as the first
C3×C2 pair of I that closes to order 12. Every subgroup's order is gate-checked,
and every count with a textbook value is gated before the non-crystallographic
and headline answers are read.

## Key results

All **24 gates pass** (`run-2026-07-27.txt`). I has element orders {1,2,3,5}
only (it is A5), consistent with every extracted subgroup.

**Block 1 — the linear-piezo breaking chain** (I_h → I → chiral subgroups):

| Group | order | piezo count | anchor |
|-------|------:|------------:|--------|
| I_h (centro)      | 120 | **0** | (parent calc) |
| I (chiral)        | 60  | **0** | ← breaking inversion alone: still 0 |
| T / 23            | 12  | **1** | gated (textbook) |
| D5                | 10  | **1** | reported (5-fold, matches D_{n≥4}=1) |
| D3 / 32           | 6   | **2** | gated (α-quartz) |
| D2 / 222          | 4   | **3** | gated |
| C5                | 5   | **4** | reported (5-fold, matches C_{n≥4}=4) |
| C3 / 3            | 3   | **6** | gated |
| C2 / 2            | 2   | **8** | gated |
| C1 / 1            | 1   | **18**| gated (free) |

The transition is sharp: **0 all the way down through I, then nonzero the moment
you reach a proper chiral point subgroup.** Removing the center of symmetry
(I_h→I) does nothing; you must lower the *rotational* symmetry to a
crystallographic (or 5-fold) chiral subgroup.

**Block 2 — electrostriction (even-rank, survives inversion):**

| Group | order | electro count | anchor |
|-------|------:|--------------:|--------|
| C1                | 1   | **36** | gated (= full dim, free) |
| O / 432 (cubic)   | 24  | **3**  | gated (Q11,Q12,Q44) |
| isotropic         | —   | **2**  | [CITED] (Sym²V = D0⊕D2) |
| **I_h (centro)**  | 120 | **2**  | gated — **nonzero** |
| I (chiral)        | 60  | **2**  | gated |

**KEY gate (both sides computed): I_h electrostriction = 2 (> 0) AND I_h piezo = 0.**

## Interpretation

**Block 1 — where the linear hinge lives.** The linear sound↔EM coupling is not
merely "off" under icosahedral symmetry; it stays off through the *entire*
inversion-breaking step (I_h→I both 0) and switches on only at a genuine
lower-symmetry chiral subgroup. Physically, in a substrate whose bulk symmetry is
icosahedral, the natural home for a nonzero linear piezoelectric response is
wherever the symmetry is locally broken down — **defects, domain walls, grain
boundaries** (this last clause is *interpretation*, not derived: the calc says
*which* subgroups carry a nonzero count, not that the substrate actually realizes
them at defects). The counts themselves (1, 2, 3, 6, 8, 18 …) are standard
crystallographic values, reproduced here as a check that the subgroup extraction
is honest.

**Block 2 — what survives in the bulk.** The even-rank electrostriction tensor is
symmetry-*allowed* under full centrosymmetric I_h (count 2), in direct contrast to
the forbidden linear piezo (count 0). So the bulk substrate is **not** electrically
inert to sound: it has a sound↔EM coupling — but a **quadratic** one (strain ∝ E²),
weaker than and qualitatively different from the linear piezoelectric channel. And
that bulk response is **elastically isotropic**: I_h electrostriction = 2 = the
isotropic value, the same "icosahedral even-rank tensor is isotropic" fact seen in
the parent calc's elastic count.

**The honest verdict:** the *linear* sound↔EM hinge is symmetry-forbidden in bulk
icosahedral symmetry and turns on ONLY where the symmetry is broken to a chiral
crystallographic subgroup (defects/domains); meanwhile a **weaker, quadratic
electrostrictive** coupling is allowed everywhere in the bulk.

**What this calc does NOT establish (guardrails):**

- **No dimensionful quantity.** Coupling strengths, frequencies, field magnitudes
  are untouched — only *how many* independent components each tensor has. The
  scale-freedom theorem stands; nothing here predicts a magnitude.
- **"Defects/domain walls" is interpretation, not derivation.** The calc shows
  low-symmetry chiral subgroups carry a nonzero linear count; it does *not* show
  the substrate physically realizes those subgroups at its defects.
- **Electrostriction ≠ a strong or resonant transducer.** A nonzero count means
  "symmetry-allowed," nothing about strength; the quadratic coupling is generically
  weaker than a linear one and this calc says nothing about whether it is useful.
- **Conditional on a contested premise.** Icosahedral substrate symmetry is a
  *candidate*, in explicit tension with the framework's commensurate "divide the
  cycle" (D360) law (see `commensurate-vs-incommensurate-tension`). The Alignment
  content is the **framing** (which breaking, where; bulk vs defect) — not a
  prediction the framework earns.

register: **rigorous** (theorem-level counts, 24/24 gate-anchored to textbook
values; the two "reported" 5-fold counts follow the standard C_{n≥4}/D_{n≥4}
patterns).

## Reproduce

```
python3 calculations/piezo-subgroups-electrostriction/piezo-subgroups-electrostriction.py
```

Deterministic, numpy only, no network. The script asserts all 24 gates at the end,
so any regression fails loudly. Env-stamped capture: `run-2026-07-27.txt`.

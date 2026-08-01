---
title: "The Harmonic Law: Cycle, Phase, and the Divisors of 360"
element: rasa.domain.alignment
layer: core/framework
pillar: Foundation
sources: [a360-defs-2026-07-01, a360-outline-2026-07-01, b360-evi-2026-07-01, selection-rule-2026-07-02, emergence-pivot-2026-07-14]
---

# The Harmonic Law

*Cycle, Phase, and the Divisors of 360*

The single law the whole theory unifies under:

> **"Only harmonics the sub-cycle divides persist."**

This law becomes the backbone for understanding energy, structure,
consciousness, and civilization.

> **THE SUB-CYCLE CORRECTION (v0.27.0 — author ruling 2026-08-01; provenance
> `calculations/derive-n-from-symmetry/`, `calculations/sub-cycle-repair-vs-corpus/`,
> both adversarially verified).** The law's *form* stands and its *arithmetic is
> vindicated* — what turned is **which way the divisibility runs**. The allowed
> set is not the divisors of the cycle but the **multiples of a sub-cycle**:
>
> ```
> allowed set  V_m = { n : m | n } = m·ℤ_N ,   one sector per m | N
> ```
>
> **Why the change was forced.** As a *mode set*, D_N fails three independent
> tests, all coinciding at N ≤ 2: (a) it is **not closed under mode addition** —
> and a pointwise nonlinear vertex convolves, i.e. *adds* mode indices, so the
> `U_int[P_D A]` wrapping cannot work; the projected field's own self-interaction
> repopulates forbidden modes at the first vertex. (b) It is **not closed under
> negation** k → N−k, and reality means a₋ₖ = ā_k — so `P_D` maps a **real** field
> to a complex one (max|Im| = 0.683 on ℤ₁₂; a genuine subgroup projector gives
> 8×10⁻¹⁶). (c) It is **not Aut(ℤ_N)-invariant**: at benzene (N = 6)
> ‖[P_D, H]‖ ≈ 3×10⁻¹⁵ but **‖[P_D, σᵥ]‖ = 2.000** — it takes exactly one member
> of each degenerate doublet, so it *violates the reflection symmetry* and fails
> the theory's own **[P,H] = 0** criterion against the full symmetry group.
>
> **What is vindicated — the divisors were always right.** They are the **index**,
> not the content. Closure under mode addition (precisely what a nonlinear vertex
> demands) is *not* vacuous, and it singles out **exactly d(N) admissible allowed
> sets, one per divisor of N** — verified exhaustively over all 2^N subsets
> (ℤ₆ → 4, ℤ₈ → 4, ℤ₁₂ → 6). They are precisely the subgroups m·ℤ_N, and each is a
> genuine **symmetry-protected sector**: the modes invariant under translation by
> N/m. The **gcd/LCM composition axiom survives exactly**, upgraded from assertion
> to theorem: V_{m₁} ∩ V_{m₂} = V_{lcm(m₁,m₂)}, V_{m₁} + V_{m₂} = V_{gcd(m₁,m₂)}.
>
> **What it costs.** Every specific allowed set changes. D₃₆₀'s 24 members are no
> longer the allowed modes — **24 is now the number of *sectors*** (one per
> divisor of 360), and the allowed modes of sector m number 360/m. The repaired law
> is a **commensurate superstructure** — Bloch folding / reduced Brillouin zone,
> CDW lock-in, umklapp selection, and temporally the ℤ_N discrete time crystals
> where period multiplication must divide N. It is correct, physically real, and
> **already known**. The theory trades novelty for soundness; that trade was the
> author's explicit ruling.

**The emergence pivot (v0.17.0, author ruling
`emergence-pivot-2026-07-14`).** The law stands verbatim — what turned
is *whose cycle*. The cycle is **the context's own**: each system
brings its modulus, and alignment is divisibility relative to it
(*the* cycle → *its* cycle). The universal claim — that 360 is the
cosmos's one cycle — is withdrawn: "no hard numbers like 360 can
universally work… everything is about emergence." D₃₆₀ persists as the
**founding instance** of the law and as the theory's engineering
modulus — the most generous of cycles (2³·3²·5), the number the theory
learned the law on, not the number the universe runs on. The formal
criterion (a selection rule is what the context conserves, [P,H] = 0)
and the surviving ratio arithmetic (gcd/LCM composition) are
[selection-rule.md](selection-rule.md) §13; the operator form (the menu
is the context's own spectrum σ(H)) is
[operator-system.md](operator-system.md) §5–6. Everything below is the
founding layer, read through that lens.

---

## 1. The base concepts

The foundational vocabulary (definitions carried verbatim from the
A360 definitions document):

- **Cycle** — the closed loop; parent symmetry (360).
- **Phase** — position within a cycle; **the true coordinate of
  reality**.
- **Harmonic** — a resonance mode carried by the sub-cycle: an integer
  multiple of the sector modulus m (v0.27.0; formerly "a mode that
  divides the cycle evenly"). The sub-cycles themselves are indexed by
  the divisors m | N.
- **Coherence** — alignment of phases; when modes lock in resonance.
- **Defect** — a persistent misalignment; a knot in phase (matter,
  particle, scar).
- **Resonance** — reinforcement of aligned waves; energy stored in
  coherence.
- **Entropy (Misalignment)** — forbidden harmonics/noise breaking
  coherence.
- **Substrate** — the universal harmonic lattice (base fabric of
  cycles).

## 2. Base-60 and the harmonic alphabet D₃₆₀

- **Base-60 / D₃₆₀** — the founding harmonic alphabet: the divisor
  set of 360 (styled *universal* before the v0.17.0 pivot; see the
  pivot note above).
- The universe is a closed loop, not a line; base-60 symmetry gives
  360° its meaning.
- **Base-60 cycles, ticks, and degrees are interchangeable units**
  (Hz ↔ ticks/sec ↔ geometry).
- **Resonance tables** map harmonics to geometry, sound, color, and
  biological coherence. The digit-by-digit enumeration over one
  base-60 cycle — each digit's angle, allowed/forbidden status,
  symbolic reading, and generated `n`-gon — is
  [../tables/base-60-harmonic-table.md](../tables/base-60-harmonic-table.md).
- Historical lineage (per the book outline, ch. 1): Pythagoras →
  Plato → Atlanteans → modern quantum field theory. From chaos to
  resonance: the universe as a **phase engine seeking coherence**.

## 3. The Alignment Formula

The formal statement of allowed modes:

```
Ψ(x) = Σ_{n ∈ V_m} aₙ e^{inx} ,     V_m = { n : m | n } = m·ℤ_N
```

- Only modes whose index n is a **multiple of the sector modulus m**
  appear in the sum — these are the **allowed modes**. Everything that
  persists is built from them. Sector m has **N/m** allowed modes, and
  a field built from them has spatial period N/m — a **commensurate
  superstructure**.
- **The divisors index the sectors.** There are exactly **d(N)** admissible
  sectors, one per divisor m | N — for N = 360 that is **24 sectors**
  (the old "24 members" number, correctly relocated: 24 is how many
  allowed *sets* exist, not how many modes are allowed). 360 remains the
  most generous founding modulus (2³·3²·5) because it is maximally
  factor-rich, i.e. it carries the most sub-cycles.
- Relation to standard machinery: quantum wavefunctions, Fourier
  decomposition, and geometric standing waves are all views of this
  same harmonic expansion. Under the correction the sector V_m is
  exactly a **folded Brillouin zone** / commensurate lock-in sector.
- **Forbidden mode** — a mode the sub-cycle does not divide (n ∉ V_m);
  it cannot persist in that sector. The source of noise, decay, disease.
  *(Pre-v0.27.0 this read "n ∉ D₃₆₀"; see the correction note above.)*
- **The formal treatment** — the rule as a spectral projector, its
  action principle, the conserved tensor, and the experiment that can
  falsify it — is [selection-rule.md](selection-rule.md).
- **Math-layer evolution (v2):** the operator axiomatization
  ([operator-system.md](operator-system.md)) generalizes this law —
  the allowed set becomes the eigen-spectrum σ(H) of the relevant
  Hermitian, with triadic closure {λ,2λ,3λ} ⊂ σ(H) as the stability
  criterion ("the correct mathematical analog of your 360-divisors").
  Meanwhile the rigorous NCG construction
  ([spectral-triple.md](spectral-triple.md)) keeps D₃₆₀ load-bearing —
  as a projector algebra from which gauge structure is *derived*. Both
  registers are canon; see the two-register note in
  [../CORPUS.md](../CORPUS.md). **As of v0.17.0 this succession is
  ruled complete:** the spectral/contextual form is the foundation and
  this section's fixed D₃₆₀ is its founding instance (pivot note above;
  [selection-rule.md](selection-rule.md) §13). The spectral triple is
  unaffected — it *builds from* divisor projectors as a chosen context,
  which is exactly what a context is entitled to do.

## 4. The marks of alignment

Three criteria listed in the definitions document:

- **Harmonic resonance** — aligned with divisor-based cycles.
- **Structural coherence** — organized, cyclic closure, and systemic
  clarity.
- **Suppression of noise** — no forbidden/disruptive modes.

And the epistemic-social principles stated alongside them:

- **Alignment = truth; falsehoods dissolve as forbidden modes.**
- **Authority = coherence, not coercion.**
- Social stability emerges from resonance, ritual, and harmonic
  councils. (Developed in
  [civilization-grid.md](civilization-grid.md).)

## 5. The Alignment Tree

**Alignment Tree** — the layered map of the theory: cycles → harmonics
→ matter → consciousness. Each layer is the previous layer's resonance
made persistent: divisor harmonics lock into defects (matter), defects
organize into living coherence domains, coherence domains phase-lock
into consciousness.

---

## Synthesis

The founding document's "1 is 360" principle
([spirals-vortices.md](spirals-vortices.md) §5,
[the-cycle.md](the-cycle.md)) here receives its formal engine: the
cycle is the parent symmetry, phase is the true coordinate, and the
divisors of 360 are the alphabet of everything that endures. What the
founding document called "the substrate's allowed harmonics" is now
explicit — **D₃₆₀**. Sacred geometry, the platonic resonators, and the
resonance tables are this law expressed as structure
([civilization-grid.md](civilization-grid.md),
[CORPUS.md](../CORPUS.md) Domain II); the operational energy math is
this law expressed as engineering
([resonant-energy.md](resonant-energy.md)).

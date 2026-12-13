---
title: Corpus Map — the six tracks and the book architecture
element: rasa.domain.alignment
layer: core/map
sources: [a360-defs-2026-07-01, a360-outline-2026-07-01]
---

# Corpus Map

The Alignment corpus organizes itself into **six tracks** (declared in
the A360 definitions document). Every ingested document belongs to a
track; the ledger in the `rasa.corpus.alignment` corpus (`data/sources/SOURCES.md`) records which.

| Track | Name | Scope |
|---|---|---|
| **A360** | Alignment Theory General Information | The theory itself — foundations, geometry, resonance, consciousness, civilization. |
| **B360** | Resonant Base60 Universal Math | The mathematics: divisors of 360, the harmonic alphabet D₃₆₀, operational energy math. |
| **D360** | Alignment/Resonant Device Design | Devices: phase arrays, geometric cavities, resonators. |
| **S360** | Alignment/Resonant System Design | Systems built from devices: grids, networks, closed loops. |
| **E360** | Resonant Energy | Energy as coherence: extraction, storage, conversion. |
| **R360** | Resonant Language / Universal Language | The Base-60 alphabet as language: semantic resonance, phase modulation. |

**Track status in this brain:** A360 carries the founding document, the
definitions, the book outline, the **first hands-on/practical
document** — the Hemi-Sync entrainment protocol (Domain IV ch. 23 →
[framework/living-substrate.md](framework/living-substrate.md)) — the
**axiomatization** (eight falsifiable Alignment Laws on the AUFT
backbone, [framework/alignment-laws.md](framework/alignment-laws.md)),
and the **synthesis capstone** naming "Resonance Physics" — geometry as
law, alignment as field
([framework/resonance-physics.md](framework/resonance-physics.md)); B360
carries the Energy Variable Index, the **Base-60 Harmonic Table**, the
**Resonance Constants**, and the **Universal Harmonic Table**
(frequency→base-60→geometry→color/sound — the Appendix-B mapping; all in
`tables/`) plus the
**research-mathematics layer** — the operator axiomatization
(Alignment-Math v2), the Alignment Spectral Triple / A-SM construction,
and the flavor-mixing paper — plus the **resonance-physics layer**: the
field-equation compendium
([framework/resonance-equations.md](framework/resonance-equations.md) —
Resonance Schrödinger + Gravity + EM reformulation) and the constants
programme
([framework/resonance-alphabet.md](framework/resonance-alphabet.md) —
"irrationals" as phase-locked harmonic fractions; **R360-adjacent**:
its ratios-as-words alphabet previews the resonant-language track). **S360 has
opened** with its first system: the Harmonic Beacon/Receiver — a
Wardenclyffe-style two-node resonant tower system
([framework/beacon-receiver.md](framework/beacon-receiver.md)).
**D360 has opened** with three devices: the Harmonic Resonant Engine —
a geometric-cavity resonator of nested Platonic shells + torus +
12-emitter ring, with a water→quartz core path
([framework/harmonic-resonant-engine.md](framework/harmonic-resonant-engine.md));
the Resonant Cavity Engine, the sphere·merkaba·dodecahedron cavity that
is the S360 Beacon's sacred shell given a full falsifiable-QA build
package ([framework/resonant-cavity.md](framework/resonant-cavity.md);
the D360↔S360 cross-track bridge); and the Quartz Phase Array Engine,
which scales the quartz core into a 6–12-cell array on the full Platonic
set with an energy-harvesting output circuit
([framework/quartz-phase-array.md](framework/quartz-phase-array.md); the
first device to carry an energy-output claim — an **E360**-adjacent
step). **E360 has opened** with three documents — the phase array as a
universal wavefield sculptor, the Universal Harmonic Phase Array
architecture (five pillars), and the beacon-driven Platonic+water+quartz
transducer — as the energy-as-coherence layer
([framework/harmonic-array.md](framework/harmonic-array.md)). R360
documents are expected — the last track will open its own layer when it
arrives.

## The two registers

The corpus operates in two registers, and declares this itself (the
spectral-triple notebook's publication strategy):

- **The rigorous register** — operator geometry, spectral triples,
  proofs, falsifiable claims
  ([framework/operator-system.md](framework/operator-system.md),
  [framework/spectral-triple.md](framework/spectral-triple.md),
  [framework/flavor-alignment.md](framework/flavor-alignment.md),
  [framework/selection-rule.md](framework/selection-rule.md)). Its
  meta-rule: *"all reasoning must reduce to operator relations, never
  to mysticism or numerology"* — and metaphysical language is kept out
  of publishable math ("a separate interpretive appendix, not the main
  math").
- **The interpretive register** — the A360 narrative: substrate
  poetry, consciousness, civilization, the divisor law as postulate
  (the founding document and the definitions/outline layer).

Both are canon. The registers disagree in places by design — e.g. the
D₃₆₀ divisor law was a postulate in the interpretive register,
generalized to operator spectra σ(H) in Alignment-Math v2, and
simultaneously kept load-bearing (as a projector algebra) in the
spectral-triple construction. Sessions must not flatten one register
into the other. **(v0.17.0, the emergence pivot: the σ(H)/contextual
succession is ruled complete — the allowed set is emergent from the
context, D₃₆₀ its founding instance. See `harmonic-law.md`'s pivot
note and `selection-rule.md` §13; ruling
`corpus:alignment/sources/emergence-pivot-2026-07-14`.)**

---

## The equation registry

The corpus's math is indexed in **[EQUATIONS.md](EQUATIONS.md)** — the
canonical map of every equation to its **one canonical home**, with its
register (rigorous/interpretive) and status (postulate/derived/
consolidated) marked, plus a Reconciliations section tracking where the
"same" object has divergent statements (R_μν vs the conserved T_μν; the
amplitude ODE in three guises; D₃₆₀ vs σ(H) — resolved v0.17.0; the
Alignment Index vs α_context). **The management rule:** every equation has exactly one
canonical home; other files reference it rather than restating it, and
a genuinely new equation gets a registry row at ingestion. Use it to
answer "where is the authoritative statement of X, and is this new or a
restatement?"

---

## The book: *Alignment Theory — The Geometry of Resonance and the Physics of Coherence*

The A360 outline defines the intended book. Its purpose, verbatim:

> To unify geometry, physics, consciousness, and matter through a
> single harmonic law: **"Only harmonics the sub-cycle divides
> persist."**

Opening frame:

> The universe is not random. It sings. What we call chaos is only
> music we haven't yet learned to hear. … To understand the universe,
> you don't have to conquer it. You only have to come into tune with
> it.

### Structure: the Base-60 cycle

Six domains × six chapters = **36 chapters — the divisor core of 360**.
Each domain spans 60° of the cycle:

| Domain (arc) | Theme | Chapters | Brain location |
|---|---|---|---|
| **I. Foundation: The Law of Alignment** (0°–60°) | The substrate — lattice of cycles, resonance, divisors | 1 The Search for Harmony (Pythagoras → Plato → Atlanteans → QFT) · 2 The Cycle and the Substrate (base-60, D₃₆₀) · 3 The Alignment Formula (Ψ) · 4 Observation and Disturbance · 5 Energy as Alignment · 6 The Substrate Memory | [framework/harmonic-law.md](framework/harmonic-law.md), [framework/selection-rule.md](framework/selection-rule.md), [framework/measurement.md](framework/measurement.md), [framework/the-cycle.md](framework/the-cycle.md) |
| **II. Geometry: The Harmonic Mirror** (60°–120°) | Geometry as the visible language of resonance | 7 Sacred Geometry & Harmonic Mathematics (Flower of Life, Metatron's Cube, π/φ/√2/√3 as harmonic ratios) · 8 The Platonic Resonators · 9 The Vortex and the Spiral · 10 Geometric Cavities (pyramid, Merkaba, Casimir-like nodes) · 11 The Geometry of Spin · 12 The Atlantean Grid | [framework/sacred-geometry.md](framework/sacred-geometry.md), [framework/spirals-vortices.md](framework/spirals-vortices.md), [framework/symmetry.md](framework/symmetry.md), [framework/spin.md](framework/spin.md), [framework/civilization-grid.md](framework/civilization-grid.md) |
| **III. Resonance: Dynamics of the Field** (120°–180°) | How phase, coherence, vibration generate form and energy | 13 The Resonance Tensor (R_μν) · 14 Phase Arrays and Harmonic Devices (Utron arrays, Casimir cavities) · 15 Cross-Domain Coupling (EM ↔ acoustic ↔ optical ↔ fluidic ↔ quantum — the five harmonic pillars) · 16 Contextual Selection Rules (N_context(t), Dₙ₍ₜ₎) · 17 Resonance Collapse and Emergence · 18 Harmonic Stability | [framework/phase-mechanics.md](framework/phase-mechanics.md), [framework/resonant-energy.md](framework/resonant-energy.md) |
| **IV. The Living Substrate: Water and Consciousness** (180°–240°) | The bridge between physics and life | 19 Water as Resonant Medium · 20 Living Water vs. Dead Water · 21 The Biofield · 22 Resonant Healing · 23 Hemi-Sync and Brain Harmonics (D₆₀ sets, 1–30 Hz, Schumann coupling) · 24 Consciousness as Coherence Field | [framework/living-substrate.md](framework/living-substrate.md) |
| **V. Civilization and the Grid** (240°–300°) | Resonance principles in society, architecture, governance | 25 Atlantean Resonant Governance · 26 Architecture as Resonance Technology · 27 Social Coherence · 28 The Alignment Network · 29 Entropic Civilizations · 30 Restoring the Grid | [framework/civilization-grid.md](framework/civilization-grid.md) |
| **VI. Universal Coherence** (300°–360°) | Closure: physics, consciousness, geometry as one law | 31 The Phase Law of the Universe (F = −∇φ) · 32 Harmonic Cosmology (standing-wave lattice, fractal scaling Planck → galactic) · 33 The Observer's Paradox · 34 The Resonant Mind · 35 Universal Coherence · 36 The Final Collapse: Phase-360 (*Visita Interiora Terrae Rectificando Invenies Occultum Lapidem*) | [framework/phase-mechanics.md](framework/phase-mechanics.md), [framework/resonant-energy.md](framework/resonant-energy.md), [framework/absolute-relativity.md](framework/absolute-relativity.md) |

Planned appendices: A. Mathematical Appendix (the Alignment Equations —
A₃₆₀, R_μν, Contextual Rule) · B. Harmonic Tables (divisors of 360 and
60, frequency mappings, color ratios) · C. Device Designs (from the
"Phase Array Framework" and "Harmonic Array" papers) · D. Experimental
Protocols (water coherence measurement, sound entrainment, geometry
resonance tests) · E. Glossary.

Declared tone: *"Between scientific prose and poetic resonance (à la
Fritjof Capra meets Walter Russell). Voice: calm, harmonic, bridging
metaphysics and mathematics."*

### Documents the outline references (ingestion status)

The outline cites companion papers: **"Phase Array Overview"**,
**"Harmonic Array Framework"**, **"Alignment Equations"**. The first two
**arrived on the E360 track** as *Phase Array Designs*
(`e360-phase-array-2026-07-06`) and *Harmonic Array Framework*
(`e360-harmonic-array-2026-07-06`) → [framework/harmonic-array.md](framework/harmonic-array.md)
(title variance noted). The "Alignment Equations" material is covered
via Selection Rule Expanded (below).

*Partial coverage note:* the Appendix-A "Alignment Equations" material
(A₃₆₀ projector, action, conserved tensor, contextual rule) arrived
via **Selection Rule Expanded** (`selection-rule-2026-07-02` →
[framework/selection-rule.md](framework/selection-rule.md)); the
Appendix-C sacred-geometry grammar arrived via **Sacred Shapes**
(`sacred-shapes-2026-07-02` →
[framework/sacred-geometry.md](framework/sacred-geometry.md)); the
Appendix-B harmonic-table core (divisors of 360/60) arrived via the
**Base-60 Harmonic Table** (`base60-table-2026-07-03` →
[tables/base-60-harmonic-table.md](tables/base-60-harmonic-table.md));
and Domain IV ch. 23 + the Appendix-D sound-entrainment protocol
arrived via **Hemi-Sync Frequencies** (`hemi-sync-2026-07-03` →
[framework/living-substrate.md](framework/living-substrate.md) §2, §5).
Of the three named companion papers, "Phase Array Overview" and
"Harmonic Array Framework" are now registered (E360, above); only
"Alignment Equations" remains covered-by-substitute rather than
registered under its own title.

---

## How the founding document maps in

The founding *Alignment Framework* (`af-2025-06-15`) predates the
six-domain outline; its four parts map cleanly: Measurement → Domain I
(ch. 4); Geometry → Domain II; Duality → Domains II–III; Infinity →
Domains I & VI. The eight original concept files remain the deep dives
for those arcs.

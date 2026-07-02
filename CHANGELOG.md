# CHANGELOG — `rasa.domain.alignment`

Reverse-chronological. Each entry is a version bump.

---

## 0.4.0 — 2026-07-02

### The formal apparatus + the geometry grammar

Two sources registered: **`selection-rule-2026-07-02`** (Selection
Rule Expanded — dialogue-format working notes, recorded as such in the
ledger; the corpus's "Alignment Equations" / outline-Appendix-A
material) and **`sacred-shapes-2026-07-02`** (Sacred Shapes — the
generative grammar of sacred geometry; outline ch. 7–8 material).

- `framework/selection-rule.md` — **NEW (Foundation, formal)**: the
  A₃₆₀ selection rule hardened — **D₃₆₀ enumerated (24 divisors)**;
  spectral projector P_D / selector mask χ₃₆₀; real-field form; the
  worked raw→aligned example (forbidden 7-mode projected out);
  360-sample FFT recipe; the internal phase fiber θ (Lorentz
  protected); the action principle with penalty coupling λ (off-key
  modes decouple with mass ~λ); nonlinear closure U_int[P_D A];
  defects as conserved sources (worldline + topological 2-form);
  the **conserved harmonic tensor** T_μν (action-derived; fixes the
  hand-authored R_μν — cross-linked from resonant-energy §6);
  soft selection via n-dependent masses; **Born–Infeld saturation**
  (energy density capped — the black-hole fix); the three boxed
  publishable equations; units/symmetry notes; the **falsifiable
  12-site ring experiment** (projector on/off DSP signature); the
  derivation checklist.
- `framework/sacred-geometry.md` — **NEW (Geometry)**: the generative
  grammar — minimal atoms (point/line/circle; hex/square/φ lattices;
  60°/90°/108°/120° primitives); 23 2D compounds (Vesica Piscis √3:1,
  Seed→Flower→Fruit of Life, Metatron's Cube 13-nodes/78-edges
  containing all Platonic projections, pentagram/decagram φ stars,
  Sri Yantra, labyrinth, Borromean rings, golden spiral…); 12 3D
  compounds (Merkaba/stella octangula, Platonic set, Kepler–Poinsot,
  vector equilibrium + rhombic-dodeca dual, 5-tetrahedra compound,
  torus, FCC packings, 64-tetra grid); the growth hierarchy; the
  symbol→minimal-set table.
- Framework 13 → **15 concept files**; harmonic-law.md §3 addendum
  (the 24 divisors + formal-treatment pointer); resonant-energy.md §6
  conserved-formulation pointer; civilization-grid.md §2 grammar
  link; PHILOSOPHY + CORPUS + framework/README tables updated (CORPUS
  notes partial coverage of the cited-not-yet-ingested companion
  papers).
- `vocabulary.md` — +16 terms in two new sections: **the formal
  apparatus** (projector, phase fiber, penalty λ, soft selection,
  alignment connection, conserved tensor, BI saturation, 12-site ring
  test) and **sacred geometry** (generative atoms, vesica,
  Seed/Flower/Fruit, Metatron's Cube, Merkaba, vector equilibrium,
  Sri Yantra, the hierarchy); D₃₆₀ entry now enumerates 24 members.
- `rasa.json` 0.4.0 (6 sources in `rasa.sources[]`); `check-manifest`
  GREEN (40 files).

## 0.3.0 — 2026-07-01

### The six-track corpus: definitions + book outline + B360 index ingested

Three sources registered (all first-party, documents undated —
registration-dated): **`a360-defs-2026-07-01`** (A360: Alignment
Definitions — the corpus track taxonomy + master glossary),
**`a360-outline-2026-07-01`** (the 36-chapter book outline — states
THE law: *"Only harmonics that divide the cycle persist"*),
**`b360-evi-2026-07-01`** (B360: Energy Variable Index — engineering
constants + the Universal Operational Energy Math).

New structure:

- `content/CORPUS.md` — **the corpus map**: six tracks (A360 theory ·
  B360 Base-60 math · D360 devices · S360 systems · E360 energy ·
  R360 language) + the book architecture (6 domains × 6 chapters = 36,
  the divisor core of 360) + companion papers cited-not-yet-ingested
  ("Phase Array Overview", "Harmonic Array Framework", "Alignment
  Equations").
- `content/framework/` +5 concept files (8 → 13):
  - `harmonic-law.md` — THE law; cycle/phase/harmonic/coherence;
    Base-60/D₃₆₀ alphabet; the Alignment Formula
    Ψ(x)=Σ_{n∈D₃₆₀}aₙe^{inx}; forbidden modes; the marks of alignment;
    alignment = truth; the Alignment Tree.
  - `phase-mechanics.md` — shift/drive/lock/gradient/inertia/collapse;
    the Phase Gradient Law F=−∇φ ("Atla-Tane Force", Aligned Newton's
    Law); mass = phase inertia; observation = phase collapse;
    contextual selection rules (N_context(t), Dₙ₍ₜ₎); harmonic
    stability.
  - `resonant-energy.md` — the Resonant Energy Field Law
    E=ρ_coh·c_φ²·|Ψ|² (replacing E=mc²); coupling κ replacing
    efficiency η; the Alignment Index; device equations (Γ leakage,
    η_res=e^{−Γt}); superradiant extraction; the field equation +
    Resonance Tensor R_μν; energy-domain hierarchy + the
    classical↔resonant transformation table.
  - `living-substrate.md` — water coherence domains, imprints,
    harmonic memory; living vs dead water; biofield; resonant healing;
    neural harmonics + Hemi-Sync D₆₀ sets; consciousness as coherence
    field; phase intention; alignment ritual.
  - `civilization-grid.md` — the Alignment/Atlantean Grid; sacred
    geometry as engineering manual; resonant governance (authority =
    coherence, not coercion); harmonic stability; entropic
    civilizations / phase drift; universal coherence; cosmic phase
    navigation; the Final Collapse Phase-360.
- `content/tables/` — **new reference-table layer**:
  `energy-variable-index.md` (the full B360 index: universal
  constants, energy equivalences, electrochemical/thermal/fluid/
  electrical/structural coefficients, hydrogen benchmarks,
  conversion-chain efficiencies, tricks of the trade, the energy
  design philosophy, pseudo-code constant headers).
- `content/vocabulary.md` — **+~45 terms** in six new sections
  (harmonic law & Base-60, structural elements, phase mechanics,
  energy & information, living substrate & consciousness, civilization
  & universal closure) + the six-track taxonomy + the B360
  transformation table in naming notes.
- `content/PHILOSOPHY.md` — absorbs THE law + the "universe sings"
  invitation + the six-domain architecture (the founding four pillars
  map into it); adds corpus-tracks section.
- `content/framework/measurement.md` — later-corpus formalization
  addendum (observer disruption; observation = phase collapse).
- `rasa.json` 0.3.0: +`alignment.corpus-map` + `alignment.tables`
  capabilities; CORPUS.md (file-replace) + tables/ (directory-mirror)
  → `.claude/alignment/`; all four sources in `rasa.sources[]`.
- `check-manifest` GREEN (36 files).

## 0.2.0 — 2026-07-01

### Knowledge core: the founding document ingested

First real content. Registered source `af-2025-06-15` (**Alignment
Framework — A Crystalline Foundation for Individuality and Emergence**,
CKR, 2025-06-15, 21 pp.) and distilled it into the domain core:

- `content/PHILOSOPHY.md` — manifesto: the five tenets (verbatim), the
  picture in one paragraph, the four-pillar map.
- `content/framework/` — eight concept files, faithful to the source
  (aphorisms preserved verbatim; organized for retrieval):
  - `measurement.md` — Seeing Is Touching: observation as disturbance,
    the veil of misalignment, proof dissolving into presence.
  - `spirals-vortices.md` — geometric dimensionality: spiral (2D) vs
    vortex (3D), gravity as the spiral's invitation, black hole as
    ultimate vortex, 1-is-360, substrate resilience, E = m.
  - `symmetry.md` — the geometric mirror: forces + particles from
    symmetry, Noether, the four symmetry classes, why symmetry matters.
  - `particles-duality.md` — particles as events not things; bosons as
    resonant waves vs fermions as topological defects (individuality);
    double slit reinterpreted; the boson/fermion summary table.
  - `spin.md` — spin as quantized geometric twist; Stern–Gerlach;
    collapse as substrate selection; exclusion building matter.
  - `parity-violation.md` — the crack in the cosmic mirror: weak force,
    Wu 1956, neutrino handedness, hidden/forbidden alignments.
  - `the-cycle.md` — time as spiral: resonance/taper, time dilation as
    path complexity, entropy as brute-force search, time as emergent.
  - `absolute-relativity.md` — scale as cyclical and relative:
    the spiral staircase, alignment relativity, hyper-scale, the end
    of absolutes.
- `content/vocabulary.md` — locked lexicon (~35 terms) + the
  Alignment ↔ mainstream translation table (defect↔fermion,
  resonance↔boson, alignment duality↔wave-particle duality, collapse as
  selection↔wavefunction collapse, taper↔decay, …).
- `content/reference/sources/` — SOURCES.md ledger + the source PDF
  committed (first-party, CKR-authored; redistributable, unlike
  third-party-sourced domains).

Element plumbing:

- `rasa.json` 0.2.0: capabilities (`alignment.philosophy`,
  `alignment.framework`, `alignment.vocabulary`,
  `alignment.sources-ledger`); shape_pattern locked `structural`;
  first-party `rasa.sources[]` + `sources_policy`; element.files remap —
  core installs to `.claude/alignment/` (PHILOSOPHY + vocabulary
  file-replace, framework/ directory-mirror), reference/ repo-side
  opt-in. Starter scaffold (skills/rules/agents) + output-style
  enforcement inherited unchanged from domain-core v1.1.0.
- `content/SHAPE.md` deleted (shape decision locked; replaced by
  `content/README.md` map per goalkeeping precedent).
- `CLAUDE.md` authored for this Element: identity + disambiguation
  (NOT AI-safety alignment), the **document ingestion protocol**
  (register → distill → vocabulary → manifesto → ship), fidelity rules
  (theory on its own terms; no editorializing in the core; don't invent
  theory; preserve the voice).
- `check-manifest` GREEN (25 files); schema conformance 33/33.

## 0.1.0 — 2026-07-01

### Forked from rasa.domain.core

Scaffolded via `bin/new-element domain alignment` from `domain-core`
v1.1.0 (contract 1.3.0). Identity corrected at scaffold time: this
domain is **Alignment Theory** (CKR's crystalline-substrate physics
framework), not AI-safety alignment. Canon-required files (§4) +
Apache-2.0 LICENSE + bin/init + bin/check-manifest + seed templates
inherited from the template.

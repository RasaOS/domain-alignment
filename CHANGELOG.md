# CHANGELOG — `rasa.domain.alignment`

Reverse-chronological. Each entry is a version bump.

---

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

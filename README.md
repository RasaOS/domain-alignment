# Rasa · Domain · Alignment

**Canonical name:** `rasa.domain.alignment`
**Repo / folder:** `domain-alignment`
**Kind:** `domain` (canon Spec §6) — structural shape
**Contract:** Element Contract v1.3.0
**Version:** 0.18.0
**Status:** Live — 28 sources ingested across the interpretive + rigorous registers (27 documents + 1 conversational ruling); corpus grows by ingestion.

## What this is

The knowledge domain for **Alignment Theory** — CKR's
crystalline-substrate framework for physics. Observation as disturbance
("seeing is touching"), bosons as substrate resonances, fermions as
topological defects, symmetry as the source of physical law, time as
spiral rather than line, scale as forever relative.

This Element is the accumulating brain for the Alignment Framework
document corpus: each first-party source document is registered in the
`rasa.corpus.alignment` corpus (RasaOS/corpus-alignment `data/sources/SOURCES.md`)
and distilled into the domain
core per the ingestion protocol in `CLAUDE.md`.

**Disambiguation:** this is NOT the AI-safety sense of "alignment"
(RLHF, evals, interpretability). It is Alignment Theory — the physics
framework.

## The core (as of v0.18.x)

| Piece | What | Installs to |
|---|---|---|
| `content/PHILOSOPHY.md` | Manifesto — the harmonic law, the five tenets, the six domains of the cycle | `.claude/alignment/` |
| `content/CORPUS.md` | Corpus map — the six tracks (A360…R360), the 36-chapter book architecture, the **two-register rule** | `.claude/alignment/` |
| `content/EQUATIONS.md` | The **equation registry** — every equation → its one canonical home + register + status, with a Reconciliations section (the corpus's math index) | `.claude/alignment/` |
| `content/framework/` | Twenty-seven concept files: the founding eight (measurement, spirals-vortices, symmetry, particles-duality, spin, parity-violation, the-cycle, absolute-relativity) + the corpus layer (harmonic-law, phase-mechanics, resonant-energy, living-substrate, civilization-grid) + the formal layer (selection-rule, sacred-geometry) + the research-math layer (operator-system, spectral-triple, flavor-alignment) + the resonance-physics layer (resonance-equations, resonance-alphabet) + the axiom set (alignment-laws) + the synthesis capstone (resonance-physics) + the S360 system-design layer (beacon-receiver) + the D360 device-design layer (harmonic-resonant-engine, resonant-cavity, quartz-phase-array) + the E360 resonant-energy layer (harmonic-array) | `.claude/alignment/framework/` |
| `content/tables/` | Operational reference tables — the B360 Energy Variable Index, the Base-60 Harmonic Table, the Resonance Constants, the Universal Harmonic Table | `.claude/alignment/tables/` |
| `content/vocabulary.md` | Locked lexicon (~194 terms) + the Alignment ↔ mainstream translation table | `.claude/alignment/` |
| `content/reference/` | Pointer to the provenance: the sources and their ledger moved to the `rasa.corpus.alignment` corpus (SA-038); `external/` keeps third-party claim notes | repo-side only |
| `content/skills/calc/` | The **/calc skill** — enforces the lab-notebook contract: every calculation gets a topic folder (stamped record + exact script + captured run) | `.claude/skills/calc/` |
| `calculations/` | The **lab notebook** — one topic per question; founding topics: `projected-schrodinger`, `emergence-stress-test` (the v0.17.0 evidence base) | repo-side only |

Sources are **first-party** (CKR-authored), so original PDFs are
committed as provenance — unlike third-party-sourced domains (cf.
`domain-soccer-goalkeeping`, where sources are cited but not
redistributed).

## Forked from

`rasa.domain.core` v1.1.0. Shape pattern: **structural** (knowledge
core; a toolkit layer may sit on top later in `content/skills/`).

## See also

- `CLAUDE.md` — the per-repo contract, including the document
  **ingestion protocol** and the fidelity rules
- `content/framework/README.md` — map of the twenty-seven concept files
- Workspace `elements/REGISTRY.md` — live Element registry

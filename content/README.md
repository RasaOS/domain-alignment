# content/ — rasa.domain.alignment

The Alignment Theory knowledge core. Structural-shape domain (shape
pattern picked per domain-core `SHAPE.md`; that file was removed once
the choice locked — this README replaces it).

## Layout

| Path | What | Installs to |
|---|---|---|
| `PHILOSOPHY.md` | The manifesto — the harmonic law, five tenets, the six domains of the cycle. | `.claude/alignment/PHILOSOPHY.md` |
| `CORPUS.md` | The corpus map — the six tracks (A360…R360) + the 36-chapter book architecture. | `.claude/alignment/CORPUS.md` |
| `EQUATIONS.md` | The equation registry — every equation → its one canonical home + register + status + reconciliations (the math index). | `.claude/alignment/EQUATIONS.md` |
| `SYMBOLS.md` | The symbol registry — every glyph → meaning + canonical home + status, the A-mark designation contract, the collisions log (the notation index). | `.claude/alignment/SYMBOLS.md` |
| `SYMBOLS-VISUAL.md` | The visual symbol atlas — one picture per glyph (the gestures, the quantities, the constants, the corpus's marks). | `.claude/alignment/SYMBOLS-VISUAL.md` |
| `vocabulary.md` | The locked lexicon + the Alignment ↔ mainstream translation table. | `.claude/alignment/vocabulary.md` |
| `framework/` | The twenty-seven concept files carrying the theory (see `framework/README.md`). | `.claude/alignment/framework/` |
| `tables/` | Operational reference tables — the Energy Variable Index, the Base-60 Harmonic Table, the Resonance Constants, and the Universal Harmonic Table. | `.claude/alignment/tables/` |
| `reference/` | Provenance: `sources/SOURCES.md` ledger + the first-party source documents. | *(repo-side only, opt-in)* |
| *(repo `docs/`)* | The rendered Visual Symbol Atlas — `visual-symbol-atlas.html` (seventeen drawn plates) + `atlas/` build source. | *(repo-side only, never installed)* |
| `skills/`, `rules/`, `agents/` | Empty toolkit scaffold — a future toolkit layer (e.g. an explain-through-Alignment skill, a document-ingestion skill) sits here. | *(opt-in until populated)* |
| `output-style-enforcement/` | Inherited domain-core v1.1.0 enforcement pattern (unchanged). | per rasa.json |

## How the core grows

This domain is the accumulating brain for the Alignment Framework
corpus. Concept files are **cumulative** — each newly ingested document
extends the existing concept files (or adds new ones when it opens a
genuinely new pillar), and registers in
`reference/sources/SOURCES.md`. The full ingestion protocol is in the
repo `CLAUDE.md`.

## Fidelity rule

The core carries the theory **on its own terms** — the author's
aphorisms and argument structure are preserved (much of it verbatim),
organized for retrieval. Mainstream-physics correspondences live in one
place only: the translation table in `vocabulary.md`. Framework files
do not editorialize for or against the theory.

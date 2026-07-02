# content/ — rasa.domain.alignment

The Alignment Theory knowledge core. Structural-shape domain (shape
pattern picked per domain-core `SHAPE.md`; that file was removed once
the choice locked — this README replaces it).

## Layout

| Path | What | Installs to |
|---|---|---|
| `PHILOSOPHY.md` | The manifesto — five tenets, the picture in one paragraph, the four pillars. | `.claude/alignment/PHILOSOPHY.md` |
| `vocabulary.md` | The locked lexicon + the Alignment ↔ mainstream translation table. | `.claude/alignment/vocabulary.md` |
| `framework/` | The eight concept files carrying the theory (see `framework/README.md`). | `.claude/alignment/framework/` |
| `reference/` | Provenance: `sources/SOURCES.md` ledger + the first-party source PDFs. | *(repo-side only, opt-in)* |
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

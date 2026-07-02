# Rasa · Domain · Alignment

**Canonical name:** `rasa.domain.alignment`
**Repo / folder:** `domain-alignment`
**Kind:** `domain` (canon Spec §6) — structural shape
**Contract:** Element Contract v1.3.0
**Version:** 0.2.0 (knowledge core authored from the founding document)
**Status:** Live — core carries the Alignment Framework founding document; corpus grows by ingestion.

## What this is

The knowledge domain for **Alignment Theory** — CKR's
crystalline-substrate framework for physics. Observation as disturbance
("seeing is touching"), bosons as substrate resonances, fermions as
topological defects, symmetry as the source of physical law, time as
spiral rather than line, scale as forever relative.

This Element is the accumulating brain for the Alignment Framework
document corpus: each first-party source document is registered in
`content/reference/sources/SOURCES.md` and distilled into the domain
core per the ingestion protocol in `CLAUDE.md`.

**Disambiguation:** this is NOT the AI-safety sense of "alignment"
(RLHF, evals, interpretability). It is Alignment Theory — the physics
framework.

## The core (v0.2.0)

| Piece | What | Installs to |
|---|---|---|
| `content/PHILOSOPHY.md` | Manifesto — the five tenets, the picture in one paragraph, the four pillars | `.claude/alignment/` |
| `content/framework/` | Eight concept files: measurement, spirals-vortices, symmetry, particles-duality, spin, parity-violation, the-cycle, absolute-relativity | `.claude/alignment/framework/` |
| `content/vocabulary.md` | Locked lexicon + the Alignment ↔ mainstream translation table | `.claude/alignment/` |
| `content/reference/` | Provenance — SOURCES.md ledger + first-party source PDFs | repo-side only |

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
- `content/framework/README.md` — map of the eight concept files
- Workspace `elements/REGISTRY.md` — live Element registry

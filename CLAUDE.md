# CLAUDE.md — `rasa.domain.alignment`

Per-repo working contract for Claude sessions opened inside this
folder. Extends the user-level Claude contract and the workspace
contract of the `rasa.tenant.rasaos` tenant; does not override them.
(Referenced by identity, not filesystem path — no absolute paths in
this file.)

## What you are when you're in this folder

You are working on **`rasa.domain.alignment`** — the knowledge domain
for **Alignment Theory**, CKR's crystalline-substrate framework for
physics. This Element is the accumulating brain for the Alignment
Framework document corpus: first-party documents (authored by CKR) get
registered and distilled into a retrievable core.

**Disambiguation, permanently:** "alignment" here means the substrate's
orientational order — Alignment Theory. It is NOT the AI-safety sense
(RLHF, evals, interpretability). Never drift the content that way.

The theory in one paragraph: underneath everything is a substrate — a
universal lattice whose natural state is perfect symmetry. Bosons are
its resonant waves; fermions are its topological defects; observation
is disturbance ("seeing is touching"); physical law is what the
substrate's symmetry permits (the weak force / neutrino being the one
cracked mirror); time is a spiral of cycles (entropy = brute-force
search for resonance); and scale is forever relative. Full statement:
`content/PHILOSOPHY.md`.

## Layout

- `content/PHILOSOPHY.md` — manifesto (five tenets + four pillars)
- `content/vocabulary.md` — locked lexicon + Alignment ↔ mainstream
  translation table
- `content/framework/` — eight cumulative concept files (measurement,
  spirals-vortices, symmetry, particles-duality, spin,
  parity-violation, the-cycle, absolute-relativity)
- `content/reference/sources/` — SOURCES.md ledger + first-party PDFs
- `content/skills|rules|agents/` — empty toolkit scaffold; a future
  toolkit layer sits on top of the knowledge core

Install shape: PHILOSOPHY, vocabulary, and framework/ install to
`.claude/alignment/` in consumers; reference/ stays repo-side.

## The ingestion protocol (how documents become brain)

When Chazz brings a new Alignment document:

1. **Register the source.** Add an entry to
   `content/reference/sources/SOURCES.md` with the next key
   (`<slug>-YYYY-MM-DD`), commit the normalized-name PDF beside it
   (first-party — sources ARE redistributable here, unlike
   third-party-sourced domains).
2. **Distill into concept files.** Extend existing framework files
   where the document deepens a pillar; add a new concept file only
   when it opens a genuinely new one. Update each touched file's
   frontmatter `sources:` list.
3. **Extend the vocabulary.** New terms get lexicon entries; if a term
   reinterprets a mainstream concept, fill the standard-counterpart
   column.
4. **Keep PHILOSOPHY.md current.** If the document adds founding
   tenets or reshapes the pillar map, the manifesto absorbs it.
5. **Ship.** Minor version bump (additive content = minor), CHANGELOG
   entry naming the ingested source, commit + tag. Update workspace
   REGISTRY/track-#2 per workspace contract.

## Fidelity rules (the hard ones)

- **Carry the theory on its own terms.** Framework files preserve the
  author's aphorisms and argument structure — much of it verbatim.
  Distillation means organizing for retrieval, not summarizing away
  substance and not correcting the physics.
- **No editorializing in the core.** Framework files neither argue for
  the theory nor hedge against it. The single sanctioned
  mainstream-contact surface is the translation table in
  `vocabulary.md` (term ↔ standard counterpart). Keep it that way —
  one place, not scattered disclaimers.
- **Don't invent theory.** If a distillation choice requires deciding
  what the theory claims (an ambiguity in the source, a gap between
  documents), ask Chazz — he's the author. Never paper over a gap with
  plausible-sounding extrapolation.
- **Preserve the voice.** The corpus is deliberately aphoristic
  ("Matter is the memory of gentle defects"). The voice is part of the
  content; keep load-bearing lines as quotes.

## Don'ts

- Don't hardcode filesystem paths (universal rule; see the
  contract-rules inherited from domain-core).
- Don't add AI-safety-alignment content — wrong domain, permanently.
- Don't bin/init this Element into itself (`content/` is source).
- Don't restructure the concept-file set casually — it mirrors the
  founding document's four pillars; new files need a real new pillar.
- Don't push without Chazz's explicit go-ahead.

## Version discipline

Forked from `domain-core` v1.1.0 (contract 1.3.0). v0.1.0 = shell;
v0.2.0 = knowledge core from the founding document. Additive
ingestions bump minor. Follows domain-core minors opportunistically.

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
universal lattice whose natural state is perfect symmetry. The single
law: **"Only harmonics that divide the cycle persist"** (the divisors
of 360, D₃₆₀). Bosons are its resonant waves; fermions are its
topological defects; observation is disturbance ("seeing is touching"
= phase collapse); force is phase gradient, mass is phase inertia;
energy is coherence (E = ρc_φ²|Ψ|²); physical law is what the
substrate's symmetry permits (the weak force / neutrino being the one
cracked mirror); time is a spiral of cycles (entropy = brute-force
search for resonance); scale is forever relative; and the same
harmonic law extends through water and consciousness to civilization.
Full statement: `content/PHILOSOPHY.md`.

**The corpus has six tracks** (see `content/CORPUS.md`): A360 theory ·
B360 Base-60 math · D360 device design · S360 system design · E360
resonant energy · R360 resonant language. Each ingested document
belongs to a track; D360/S360/E360/R360 documents are expected and
will open their own layers when they arrive.

## Layout

- `content/PHILOSOPHY.md` — manifesto (the law + five tenets + the six
  domains of the cycle)
- `content/CORPUS.md` — corpus map (six tracks + the 36-chapter book
  architecture + the **two-register rule**: rigorous vs interpretive,
  both canon, never flattened into each other)
- `content/vocabulary.md` — locked lexicon + Alignment ↔ mainstream
  translation table
- `content/framework/` — eighteen cumulative concept files (see
  `content/framework/README.md` for the domain-organized table),
  including the research-mathematics layer (operator-system,
  spectral-triple, flavor-alignment)
- `content/tables/` — operational reference tables (B360 Energy
  Variable Index)
- `content/reference/sources/` — SOURCES.md ledger + first-party
  source documents
- `content/skills|rules|agents/` — empty toolkit scaffold; a future
  toolkit layer sits on top of the knowledge core

Install shape: PHILOSOPHY, CORPUS, vocabulary, framework/, and tables/
install to `.claude/alignment/` in consumers; reference/ stays
repo-side.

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
v0.2.0 = knowledge core from the founding document; v0.3.0 = the
six-track corpus (definitions + book outline + B360 index); v0.4.0 =
the A₃₆₀ formal apparatus + sacred-geometry grammar; v0.5.0 = the
research-mathematics layer (operator system + spectral triple + flavor
paper). Additive ingestions bump minor; doc-sync fixes bump patch.
Follows domain-core minors opportunistically.

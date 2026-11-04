# CLAUDE.md — `rasa.domain.alignment`

> **Who you are (SA-025).** `rasa.domain.alignment` — the RasaOS domain for Alignment Theory — CKR's crystalline-substrate physics. Substrate: **RasaOS**; role: **domain**. On install `bin/init` renders this into `.claude/rasa-identity.md`; `/whoami` composes the full identity with the project's deployment layer.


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
law: **"Only harmonics the sub-cycle divides persist"** — and since the
emergence pivot (v0.17.0) **the cycle is the context's own**: the
allowed set emerges from each context's symmetry (criterion [P,H] = 0;
composition by gcd/LCM), with 360 as the founding modulus, no longer a
universal claim. Since the **sub-cycle correction (v0.27.0)** the
divisibility runs *from the sub-cycle*: a context of cycle N carries
**d(N) sectors**, one per divisor m | N, and the modes that persist in
sector m are the **multiples of m** (V_m = m·ℤ_N) — so a surviving field
has period N/m, a commensurate superstructure. The divisors remain the
theory's skeleton as the **index of the sectors**, not as the modes;
they are exactly the d(N) mode-sets closed under nonlinear mixing, and
gcd/LCM composition is now a theorem. The trade, made knowingly: the
repaired law is mathematically sound and physically real, and is
standard commensurability physics (Bloch folding, CDW lock-in). Bosons are its resonant waves; fermions are its
topological defects; observation is disturbance ("seeing is touching"
= phase collapse); force is phase gradient, mass is phase inertia;
energy is coherence (E = ρc_φ²|Ψ|²); physical law is what the
substrate's symmetry permits (the weak force / neutrino being the one
cracked mirror); time is a spiral of cycles (entropy = brute-force
search for resonance); scale is forever relative; and the same
harmonic law extends through water and consciousness to civilization.
Full statement: `content/PHILOSOPHY.md`.

**Projector-context rule (enforced 2026-07-30).** D₃₆₀ (the divisors of
360) is the **ℤ₃₆₀ context and the Base-60 engineering modulus only** —
never a universal or cross-context selector (universal claim withdrawn
v0.17.0). Every calculation and every equation states its context and
derives the allowed set from *that* context's symmetry ([P,H] = 0;
gcd/LCM composition): a quasicrystal's cycle is the golden φ-orbit / ℤ[φ]
units, and spacetime's / a triad's / a KK tower's are their own — never
imported ±D₃₆₀. Degrees (360°), φ-digit strings, time units, and the
`D360`/`E360`… track names are not projectors. Lab-notebook form of the
rule: `calculations/README.md` § "Projectors declare their context".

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
- `content/EQUATIONS.md` — **the equation registry**: every equation →
  its one canonical home + register (rigorous/interpretive) + status,
  with a Reconciliations section. Check it before ingesting new math —
  is this a new equation (new row + canonical home) or a restatement
  (cross-link)?
- `content/vocabulary.md` — locked lexicon + Alignment ↔ mainstream
  translation table
- `content/framework/` — twenty-seven cumulative concept files (see
  `content/framework/README.md` for the domain-organized table): the
  founding eight + the corpus layer + the formal layer (selection-rule,
  sacred-geometry) + the research-mathematics layer (operator-system,
  spectral-triple, flavor-alignment) + the resonance-physics layer
  (resonance-equations, resonance-alphabet) + the axiom set
  (alignment-laws) + the synthesis capstone (resonance-physics) + the
  device/system/energy layers (S360 beacon-receiver; D360
  harmonic-resonant-engine / resonant-cavity / quartz-phase-array; E360
  harmonic-array)
- `content/tables/` — operational reference tables (Energy Variable
  Index, Base-60 Harmonic Table, Resonance Constants, Universal
  Harmonic Table)
- `content/reference/sources/` — SOURCES.md ledger + first-party
  source documents
- `content/skills/` — the toolkit layer: `/whoami`, `/sync`, `/promote`
  (element machinery) + **`/calc`** (the lab-notebook discipline —
  the domain's first own skill); `rules/` and `agents/` still scaffold
- `calculations/` — **the lab notebook** (repo-side, like reference/):
  one topic folder per question — stamped record (TEMPLATE.md) + the
  exact script + the env-stamped run capture. Contract in
  `calculations/README.md`, enforced by `/calc`. Every quoted number
  must trace to a topic here.

Install shape: PHILOSOPHY, CORPUS, EQUATIONS, vocabulary, framework/,
and tables/ install to `.claude/alignment/` in consumers; reference/
stays repo-side.

**Track status:** five of six corpus tracks carry content — A360
(theory + axioms + synthesis), B360 (math + research-math +
resonance-physics + tables), S360 (systems), D360 (devices), E360
(resonant energy). Only R360 (resonant language) is still expected; the
resonance-alphabet is R360-adjacent.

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

## The calculation protocol (the lab notebook)

Every calculation, numerical test, or math script gets logged as a
topic in `calculations/` — record + exact script + env-stamped run
capture — per the contract in `calculations/README.md` (enforced by the
`/calc` skill). The hard lines: one topic = one question; no orphan
numbers (a number quoted anywhere durable traces to a committed run
capture); validate against known ground truth before interpreting;
never edit a past run capture (new run = new file); calculations alone
don't bump the version — the canon changes they motivate do, via the
ingestion protocol above.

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
paper); v0.6.0 = Base-60 Harmonic Table + Hemi-Sync; v0.7.0 = the S360
system layer (beacon/receiver); v0.8.0–v0.10.0 = the D360 device layer
(harmonic-resonant-engine, resonant-cavity, quartz-phase-array);
v0.11.0 = the E360 energy layer (universal harmonic phase array);
v0.12.0 = the B360 resonance-physics layer (equation compendium +
resonance alphabet); v0.13.0 = **the equation registry** + selection-
rule consolidation (math organization); v0.14.0 = the axiomatization
(eight Alignment Laws) + the Resonance-Physics synthesis; v0.15.0 = the
quasicrystal chamber + the Universal Harmonic Table; v0.16.0 = the
"Reads as" column (plain-language readings for every equation, +
registry rule); v0.17.0 = **the emergence pivot** (universal D₃₆₀
withdrawn — selection is contextual/emergent, criterion [P,H] = 0,
gcd/LCM composition; first conversational source); v0.18.0 = **the lab
notebook + the toolkit layer opens** (`calculations/` topic structure +
the `/calc` skill; founding topics backfilled from the pivot's
validation suite); v0.19.0 = **the symbol registry** (`content/SYMBOLS.md`
+ the **A-mark** designation contract — unmarked glyphs stay mainstream,
Alignment quantities wear the mark; EQUATIONS.md renotated + audited);
v0.20.0 = **Law 9, Protected Closure** (the axiom set grows to nine —
only linked/dyadic⁺ defects carry conserved charge, Q_top ≠ 0 ⇔ linked;
validated in `calculations/protected-closure/`); v0.20.1 = **the θ₂₃
correction** (flavor-alignment.md §4/Thm 3 restated as a consistency/fit
construction — the misalignment functional's minimum is *minimal* mixing,
and the code fixes θ₂₃ by scoring against the measured angle; Theorems 1–2
intact; motivated by `calculations/flavor-transport/` + its `CODE-AUDIT.md`);
v0.20.2 = **the SU(3)_A correction** (spectral-triple.md §4 — the 2-3
lattice does not seed su(3): [T₂,T₃]=0 exactly, closure su(2)⊕sp(2) dim 13;
SU(2)_A/U(1)_A stand, σ₃ orientation fixed, 12:1:6 couplings flagged
conditional; motivated by `calculations/triad-first-tests/` + its
`CODE-AUDIT.md`); v0.20.3 = **the overclaim sweep** (four audits correct the
corpus's "derive a specific SM number" claims: spectral-triple.md §5 Yukawa
masses/δ_CP/m₃ = fit not derived — κ gives ordering only [`yukawa-hierarchy/`];
§5 Higgs Tr(H⁴)=½Tr(H²)² math fix, triadic term is cubic [`higgs-traces/`];
alignment-laws.md Law 5 "fixes K=8π"→"matches Einstein" [`gravity-coupling/`];
spectral-triple.md §4 κ/λ/g "possibly linked"→coincidence
[`coupling-coincidence/`]; the ten axioms + Thm 1–2 + fibers untouched);
v0.20.4 = **the Tier-3 sweep** (three "rigorous · derived" rows audited:
selection-rule §6 T_μν "conserved on-shell" confirmed for the full tensor,
qualified [P_D,H]=0 for the allowed-only form [`conserved-tensor/`]; §7
Born–Infeld caps field-strength not amplitude, V_sat soft, T₀₀ density diverges
[`born-infeld-saturation/`]; operator-system §3 E_△ gives K_n/(n−1)-simplex not
n-simplex — 3 sectors → triangle, real content = cyclic frustration
[`triadic-simplex/`]; the derived cores stand); v0.20.5 = **the dirac-selection
clarification** (`calculations/dirac-selection/` — the divisor selection is the
closed cycle's topology, not the Dirac operator: on ℤ₃₆₀ realizable periods =
exactly the divisors, mult. φ(d), and on the free ring [P,H]=0 is satisfied by
*every* Fourier-diagonal mask; spectral-triple.md §1 clarified — `D_geom=Φ̂` is the
number operator that *grades* the harmonics, the divisor selection is the projector
algebra's imposed input, not Dirac-derived; selection-rule.md §13 corroborated; ten
axioms untouched); v0.21.0 = **the comparative-traditions lineage
extension** (`resonance-alphabet.md` §1 — Vedic Nāda Brahma
[OM/spanda/mantra] + Egyptian/Mesopotamian creative word added as
conversational comparative strands beside the source-named Pythagorean/
Daoist/Hermetic ones; a distinct gateway/crossing motif logged;
Atla-Tane reframed as the claimed-root; comparative-only, no
historical/physics claim; source `comparative-traditions-2026-07-24`).
Additive ingestions bump minor;
doc-sync fixes bump patch. Follows domain-core
minors opportunistically.

**Dedup discipline:** before ingesting, compare the incoming file's
*extracted text* against the registered sources (byte-hash differs on
re-download; text-identical = duplicate). Skip duplicates and record the
decision. Before choosing a version number, `git tag -l` (parallel
worktree sessions can collide).

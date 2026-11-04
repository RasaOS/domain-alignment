# CHANGELOG — `rasa.domain.alignment`

Reverse-chronological. Each entry is a version bump.

---

## 0.28.0 — 2026-11-04

**Consolidation: every unmerged branch folded into main.** No new theory; this is a
merge release. Content that lived only on side branches is now in one line.

- **Crew work (PR #8 branch `save/2026-10-27-all-crews`):** flavor-fit v0.27.2,
  scale-and-universality bridge, crystal-spacetime, Fourier quasicrystals + A4.
- **Flavor-obstruction records:** `flavor-extra-dimension` topic, the paper-crew run
  records and the D1 RG-scale check.
- **Visual Symbol Atlas (was v0.25.0):** `content/SYMBOLS-VISUAL.md` + `docs/atlas/`
  + rendered HTML.
- **Comparative traditions (was v0.21.0):** `comparative-traditions-2026-07-24` source.
- **Lab topics from side branches:** gravity-4d-magnetism, planetary-orbital-plane
  (vortex-scale-check), and the voyage/Voynich cipher-wheel series (35 commits).
- **Merge resolutions:** VERSION / rasa.json kept at the main line; CHANGELOG,
  SOURCES.md, `calculations/README.md` index and `requirements.txt` kept both sides.
  The side-branch CHANGELOG entries keep their original numbers (0.25.0, and a second
  0.21.0), which now sit out of order below; they are history, not new releases.

---

## 0.27.2 — 2026-10-25

### Doc-sync — flavor-fit sweep (author-approved canon update)

Patch (doc-sync; no new claim). Author ruling (CKR, 2026-10-25): "Update
the canon accordingly" — applying the proposals of
`calculations/_crew/flavor-fit/R1-derivation.md` Part 6 §6.1 (crew record:
`calculations/_crew/flavor-fit/`). Motivating topics:
`flavor-emergence-baseline`, `triangle-frustration-spectra`,
`flavor-triple-candidates`, `flavor-sector-modifications`,
`flavor-survivor-null`, `ls-ratio-from-triple`.

- **A — triadic / isospectral wording.** `operator-system.md` §3: cyclic
  frustration holds for isospectral sectors *with differing eigenbases*;
  with a shared eigenbasis (or spectra-only input) min E_△ = ΣB_ij
  (pairwise Hoffman–Wielandt bounds); E_ij ≠ E_ji and single-sector
  relabelling moves the minimum. `EQUATIONS.md` triadic row and v0.20.4
  Reconciliation qualified likewise (the 4.39 was on non-Hermitian inputs).
  `calculations/triadic-simplex/README.md`: pointer note (capture unedited).
- **B — the Higgs H (OPEN author question, Q7′/Q12; no reading chosen).**
  `spectral-triple.md` §3 and the §5 note, `EQUATIONS.md` Reconciliation:
  both readings stated with consequences — single commutator
  (literal [D_F,A_F] is antisymmetric; i[D_F,A_F] gives det H ≡ 0, flat VEV
  direction) vs general fluctuation (det H = 2Re(c₁₂c₂₃c₃₁)κ⁸, democratic
  1/√6 extremum, κ-independent).
- **C — stale "all Yukawa hierarchies" → ordering only (magnitudes fit):**
  `spectral-triple.md` §1 and §7 table, `vocabulary.md`, `EQUATIONS.md`,
  `SYMBOLS.md` (κ_A row).
- **D — scope notes:** `flavor-alignment.md` Theorem 1 (Majorana
  m_ν → R m_ν Rᵀ) and Theorem 2 (exact degeneracy: β drops out; excluded by
  NuFIT 6.0).
- **E — not canon:** no row for the commuting no-go (standard
  Jarlskog-type statement); the survivor P4c-e1-T1 and the D₁₄ θ_C = π/14
  result stay in the crew record only.

---

## 0.27.1 — 2026-10-23

### Doc-sync — the θ₂₃ restatement reaches the vocabulary and the framework index

Patch (doc-sync, no new claim). The existing ruling (CKR, 2026-07-19,
recorded in `calculations/flavor-transport/CODE-AUDIT.md:85`: "§4 is
restated as a consistency/fit construction; Theorems 1–2 stand", v0.20.1)
had not reached two summary lines, which still said the functional *fixes*
θ₂₃:

- `content/vocabulary.md` — *Alignment energy functional (flavor)* row
  restated to `flavor-alignment.md` §4: minimum = aligned configuration
  (θ₂₃ → 0); flat on the exact Theorem-2 premise; θ₂₃ fixed in the code by
  scoring against the measured angle (fit, not derived).
- `content/framework/README.md` — flavor-alignment row: Theorems 1–2
  resolve the residual SO(2); Theorem 3 restated as a consistency/fit
  construction.

Left untouched: `flavor-alignment.md` (title and §4, already correct) and
the `EQUATIONS.md` Reconciliations note (historical record of the
correction).

**`VERSION` file:** it read 0.18.0 (not updated since v0.18.0; `rasa.json`
and tags carried 0.19.0–0.27.0). Set to 0.27.1 to match `rasa.json`.

---

## 0.27.0 — 2026-08-01

### The sub-cycle correction — the founding law, repaired

**Author ruling (CKR, 2026-08-01): take the sound law.** The corpus's single
law is restated:

> **"Only harmonics the sub-cycle divides persist."**

The allowed set is no longer the divisors of the cycle but the **multiples of
a sub-cycle** — `V_m = { n : m | n } = m·ℤ_N`, one sector per `m | N`.

**Why it was forced.** As a *mode set*, `D_N` fails three independent tests,
all coinciding at N ≤ 2 (verified exhaustively, `calculations/derive-n-from-symmetry/`):

- **not closed under mode addition** — a pointwise nonlinear vertex convolves,
  i.e. *adds* mode indices, so `U_int[P_D A]` cannot work: the projected field's
  own self-interaction repopulates forbidden modes at the first vertex;
- **not closed under negation** `n → −n` — and reality means `a₋ₙ = āₙ`, so the
  old projector maps a **real** field to a complex one (max|Im| = 0.683 on ℤ₁₂);
- **not Aut(ℤ_N)-invariant** — at benzene (N = 6) `‖[P_D, H]‖ ≈ 3e-15` but
  `‖[P_D, σᵥ]‖ = 2.000`: it violates the reflection symmetry and so fails the
  theory's **own** `[P,H] = 0` criterion against the full symmetry group.

**What is vindicated.** The divisors were always the right organizing structure
— as the **index**, not the content. Closure under mode addition (exactly what a
nonlinear vertex demands) is *not* vacuous and singles out **exactly d(N)
admissible allowed sets, one per divisor** — verified exhaustively over all 2^N
subsets (ℤ₆ → 4, ℤ₈ → 4, ℤ₁₂ → 6); they are precisely the subgroups `m·ℤ_N`, and
each is a **symmetry-protected sector** (the modes invariant under translation
by N/m). The **gcd/LCM composition axiom survives exactly** and is upgraded from
assertion to theorem: `V_m₁ ∩ V_m₂ = V_lcm`, `V_m₁ + V_m₂ = V_gcd` (verified over
all pairs of divisors of 360).

**What it costs.** Every specific allowed set changes. **D₃₆₀'s 24 members are no
longer the allowed modes — 24 is now the number of *sectors*** (one per divisor),
and sector m has 360/m modes. Predictions keyed to `k | N` re-key to `k ≡ 0 mod m`
(the first forbidden index moves 7 → 1; an arithmetic signature becomes a periodic
comb). And the repaired law **is** a commensurate superstructure — Bloch folding,
CDW lock-in, umklapp selection, ℤ_N discrete time crystals: correct, physically
real, and **already known**. The theory trades novelty for soundness; that trade
was the author's explicit ruling.

### Files

- `content/framework/harmonic-law.md` — the law restated; full correction note;
  §1 Harmonic redefined; §3 Alignment Formula rewritten (`Σ_{n∈V_m}`), the "24"
  relocated to sectors.
- `content/PHILOSOPHY.md` — the manifesto law + a sub-cycle paragraph beside the
  emergence-pivot paragraph.
- `content/framework/selection-rule.md` — correction note; §3 projector `P_D → P_m`;
  **new §3a** deriving why the projector must be a subgroup projector (the
  three-property table).
- `content/framework/alignment-laws.md` — **Law 1 restated** in sub-cycle form,
  with the old form explicitly withdrawn and the falsification test's scope
  honestly narrowed (it is now the standard commensurate-lock-in signature).
- `content/EQUATIONS.md` — registry banner + three rows restated (Alignment
  Formula, projector `Ŝ₃₆₀ → P̂_m`, divisor law → sector law).
- `content/CORPUS.md`, `content/vocabulary.md`, `content/framework/README.md`,
  `resonance-alphabet.md`, `living-substrate.md` — law restatement propagated.
- `CLAUDE.md` — the domain contract's one-paragraph theory summary.

**Provenance:** `calculations/derive-n-from-symmetry/` (the trilemma + the three
kill-shots) and `calculations/sub-cycle-repair-vs-corpus/` (the repair verified,
composition preserved, cost quantified) — both adversarially verified
(wf_55d7e597, 3 lenses, unanimous needs-correction incorporated).

---

## 0.26.0 — 2026-07-27

### The Standard Model Parameter Registry — a living gap-map (`content/tables/sm-parameters.md`)

An honest, adversarially-verified registry of **every hard-input parameter
of physics** (30: the SM's ~19 + the neutrino sector + G + Λ) — what each is
exactly, its measured value, and precisely what Alignment Theory does with
it. Built to answer "can anything we have eliminate SM parameters?" and to
track the holes as we go.

- **Headline: 0 of 30 eliminated.** The framework's contribution is
  overwhelmingly ontological **relabel** (20/30 — force = phase gradient,
  mass = phase inertia, "there is a medium"). Only **6 partial-fit** handles
  exist (m_e/m_μ/m_τ + the 3 CKM angles), all *ordering-direction only* via a
  κ≈0.24 fit to the lepton masses (κ carries ~6% of the hierarchy; the mass
  audit's own verdict is "≈zero predictive content"). **4 untouched**
  (θ_QCD, PMNS θ₁₂/θ₁₃, Majorana phases).
- **The neutrino sector is where the framework visibly *fails*** — the large
  PMNS angles are missed by construction (θ₁₃ off by >2 orders of magnitude,
  max 0.046° vs 8.6°). Recorded as honestly as any win.
- **Everything dimensionful is barred** by the scale-freedom theorem (G, Λ,
  v, every mass) — permanently input, only relabeled.
- **Plug-able targets identified** (dimensionless only): λ (sign-constrained
  only), θ_QCD (unaddressed), the PMNS angles (a correct large-angle
  mechanism would overturn a failure), and α (if the symmetry work reaches
  the EM sector).

Living document: each future dimensionless handle (K₂/K₁, φ³, α-mechanism)
updates the affected row. Verified by a 12-agent both-directions workflow
(`wf_a8076bc8-4d9`): the verify pass downgraded 7 rows for over-credit (6
quark masses + PMNS θ₂₃) and upgraded 2 for under-credit (g₃, Λ). Synthesis
of the already-corrected corpus + calc ledger; adds no new theory claim.
Additive minor bump. (0.25.0 is authored on a divergent worktree — "notation
demotion"; this line skips to 0.26.0 to avoid the collision.)
## 0.25.0 — 2026-08-07

### The visual symbol atlas — every glyph gets a picture

New core index `content/SYMBOLS-VISUAL.md`, the **picture layer** of the
notation and the visual sibling of `SYMBOLS.md`. Where the registry gives
each glyph its meaning and canonical home, the atlas gives it a **one-word
gesture** and a **one-sentence picture** — ∇ is *slope*, e is *growth*,
i is *rotation*, π is *cycle*, ϕ is *proportion*.

Four parts:

- **I. The gestures** — operators as verbs, in eight families: slope
  (Δ ∂ d ∇ ∇· ∇× ∇² □), accumulation (Σ Π ∫ ∮ ⟨·⟩), turn (i e^{iθ} π θ ω × ∧),
  growth (e ln ϕ ∝ √), balance (= ≡ ≈ ∼ → lim ∞ ± ≪), combining
  (· ⊗ ⊕ [,] {,} † ⟨|⟩), size (|x| ‖v‖ |ψ|² ‖·‖_F), sets/logic (∈ ∀ ∃ ⇒ ∂Ω).
  Opens on **the two triangles** — Δ upright = *how much changed*,
  ∇ inverted = *which way it changes fastest*.
- **II. The quantities** — letters as roles: mechanics, energy/heat,
  waves/fields, quantum, relativity/gravity.
- **III. Constants that are pictures** — π e i ϕ √2 √3 √5, closing on
  e^{iπ}+1 = 0 read as a picture rather than a curiosity.
- **IV. The corpus's own marks** — the same treatment for the A-marked
  symbols (Ψ, φ, ∇φ, c_φ, P_D, χ₃₆₀, D₃₆₀, D_{N(t)}, N(t), σ(H), [P,H]=0,
  α_A, γ_A, Γ_A, S_A, η_A, κ_A, λ_A, Λ_A, E_A, ρ_A, R^(A)_μν, T^(A)_μν,
  h^(A)_μν, q, Q_top, Lk, the six hatted operators, 𝓔, 𝓕), **meanings taken
  from SYMBOLS.md** — the atlas adds the picture and nothing else.

Closes with a four-step *read an unfamiliar formula* habit (find the verb →
read the balance → name the nouns → say it aloud symbol-free), which hands
off to EQUATIONS.md's Reads-as column.

**Hard boundary, carried in the file's header:** this is notation literacy,
not theory. Parts I–III are mainstream mathematics and physics read
visually — unmarked glyphs in their mainstream senses, per the A-mark
contract; Alignment ↔ mainstream *correspondences* stay in the one
sanctioned place, `vocabulary.md`'s translation table.

**The rendered edition.** `docs/visual-symbol-atlas.html` — a self-contained
page carrying the same content with **seventeen drawn plates**: Δ against ∇ ·
∂ into ∇ · divergence against curl · the Laplacian's neighbour gap · Σ becoming
∫ · ∮ as a round trip with its winding unrolled · the unit circle holding
i, π, θ and Euler · e's subtangent of exactly 1 · the golden spiral over its
Fibonacci squares · dot against cross · ⊗ against ⊕ · the commutator's unclosed
square · the metric's stretched grid · the selection sieve · 8-divides-360
against 7-does-not · linked against unlinked rings · time's spiral. Hand-authored
inline SVG throughout — no libraries, no external requests, fonts embedded.
Build source and reproduction steps in `docs/atlas/` (generator, stylesheet,
font conversion + subsetting). **Repo-side only** — deliberately not in the
install manifest; consumers get the markdown.

Wiring: cross-link from `SYMBOLS.md`, rows in `content/README.md` (which
was also missing `SYMBOLS.md` itself), install entry in `rasa.json`
(`.claude/alignment/SYMBOLS-VISUAL.md`, file-replace), and a pointer from
`SYMBOLS-VISUAL.md` to the rendered page. Additive minor bump.

**Doc-sync:** the `VERSION` file was stale at 0.18.0 while `rasa.json`
carried 0.24.0 — both now read 0.25.0.

---

## 0.24.0 — 2026-07-25

### The refresh-rate ladder — every rate is a Compton clock, Planck the ceiling (source `emergent-time-2026-07-24`)

Synthesis of `compton-clock` + `planck-refresh-rate` into one canon
object, answering "have we linked h to c as a harmonic refresh rate?":

- **Every internal refresh rate is a Compton clock** ω_C = m c²/ℏ — h and
  c are the fixed converters (energy↔rate, mass↔energy), the **mass is the
  dial**. Ladder from the electron (7.8×10²⁰ rad/s, 10²²·⁴ below the top)
  to the Planck ceiling.
- **The Planck frequency is exactly the Compton clock of the Planck mass:**
  1/t_P = m_P c²/ℏ = ω_C(m_P) (machine-exact), the ceiling at the
  black-hole edge (reduced λ_C = ℓ_P, r_s = 2ℓ_P at m_P).
- **Three regimes:** h,c alone can't make a rate (need a third scale);
  h,c + mass → per-particle rate; h,c + G → the universal ceiling.

Homes: `particles-duality.md` §1 (the internal-clock block), `EQUATIONS.md`
§VI (new row), `vocabulary.md` (Refresh-rate ladder / Planck ceiling).
Backed by `calculations/refresh-rate-ladder/`. **Honest boundary carried
in every home:** standard physics (E=hf, E=mc², Planck-unit definitions)
assembled — the ladder/ceiling framing is the substrate lens, not a new
law. Additive minor bump.

---

## 0.23.0 — 2026-07-24

### dτ∝dL scoped: fundamental ruled out, contextual confirmed (source `emergent-time-2026-07-24`)

Resolves the dτ∝dL entropy/loss question with two lab results — after the
author clarified **L = context-dependent energy loss** (dissipation, not
thermodynamic entropy):

- **Fundamental dτ∝dL — RULED OUT.** Proper time is reversible; a
  free/coherent system (the Compton phase clock) ages while losing
  nothing. The thermodynamics-of-clocks candidate fails — the TUR floors
  clock *precision*, not elapsed proper time (entropy/tick = ln r → 0),
  and a coherent clock evades it. Verified negative result,
  `calculations/clock-entropy-bound/`.
- **Contextual dτ∝dL — CONFIRMED (weak).** A driven dissipative resonator
  loses 2πE/Q per internal cycle, so cumulative loss is linear in cycle
  count (∝ proper time) with a context-dependent slope; the lossless
  limit ages at zero loss. `calculations/loss-vs-proper-time/`.
- **Keep dτ∝dS_action** as the fundamental relation.

`EQUATIONS.md` §VI dτ∝dL note rewritten to the full scoping;
`vocabulary.md` +1 (Loss operator L · dτ∝dL scoping). PHILOSOPHY tenets
untouched. **Process note:** the negative result's initial "closes the
seam" framing was an overclaim, caught by an adversarial-verification
pass (4 skeptic agents) **before** ingestion — so canon was never
polluted. Additive minor bump.

---

## 0.22.0 — 2026-07-24

### The triadic closure forces the Lorentzian signature (source `emergent-time-2026-07-24`)

Follow-up ingestion from the same 2026-07-24 thread — the Clifford-algebra
strand, run after the v0.21.0 ingestion, resolved the open "why
Lorentzian?" question:

- **3D space (Cl(3,0), the Pauli algebra) is the even/relative part of 4D
  spacetime (Cl(1,3)).** The relative-space vectors σ_k = γ_kγ0 satisfy
  σ_k² = +1 and regenerate Cl(3,0); the 3D pseudoscalar = the 4D
  pseudoscalar (both square to −1 — the same emergent element as
  cl3-signature's I² = −1).
- **The signature is forced.** From σ_k² = −(γ_k²)(γ0²), a Euclidean
  relative 3-space exists only when the 4th axis has opposite signature
  to the three — the Lorentzian 3+1 split, not Euclidean Cl(4,0). This
  *derives* the signature split rather than assuming it.

Homes: `spin.md` §7 (derivation + the honest two-assumption boundary),
`EQUATIONS.md` §VII (pseudoscalar + signature-forcing rows — also the
first registry record of cl3-signature's I² = −1), `vocabulary.md`
(spacetime algebra / signature forcing). Backed by
`calculations/cl3-1-signature/` (+ `calculations/cl3-signature/`).

**Honest boundary:** rigorous algebra given two demands (observed 3-space
Euclidean; it is the even/relative part of the 4D algebra); does NOT
prove physical spacetime is built that way, nor derive the GR metric, nor
Lorentz-invariant dynamics (that is the causal-invariance condition).
Additive minor bump.

---

## 0.21.0 — 2026-07-24

### Emergent-time / standing-wave ingestion (source `emergent-time-2026-07-24`)

A working session (branch `claude/4d-emergent-triadic-closure`) walked
the substrate's refresh-rate / standing-wave picture from intuition to
**eight ground-truth-gated lab topics**, then directed three conclusions
into canon. The corpus's **second conversational source**.

**Three canon conclusions:**

- **Fermion = redirected standing wave** (not a "crack"): the substrate's
  own wave folded into a standing pattern that reads, from outside, as a
  localized defect. `particles-duality.md` §1–2 reframed; new
  internal-clock block (Compton clock f_C = mc²/h; mass of confined light
  M c² = 2E; proper time = internal-cycle count) as the canonical home.
  Backed by `calculations/compton-clock/` (reproduces CODATA Compton
  wavelengths to ~1e-12) and `calculations/trapped-light-mass/`.
- **dτ ∝ dL — rigorous half only.** Proper time = free-particle action
  over −mc² = internal Compton-cycle count (S = −mc²τ) is exact; the
  identification with the **L (loss/entropy)** operator is a *separate*,
  still-owed claim (action is reversible, entropy has an arrow). Register
  split logged in `EQUATIONS.md` §VI, not flattened. Backed by
  `calculations/proper-time-as-action/`.
- **Causal-invariance strengthening of the emergence criterion.**
  `[P,H] = 0` is necessary but **not sufficient** for a relativistic
  context: strengthen to `[P, Poincaré] = 0` ⇒ selection by a Casimir
  (mass, spin). A spatial D₃₆₀ leaks ~0.55 of its set under a rapidity-1
  boost while invariant-mass selection leaks 0 — the operator-level
  reason hard D₃₆₀ failed the emergence stress test, and independent
  support for the v0.17.0 pivot. `selection-rule.md` §13 + `EQUATIONS.md`
  emergence-criterion row + Reconciliations. Backed by
  `calculations/causal-invariance/`.

**Lab notebook — eight new `calculations/` topics** (compton-clock,
trapped-light-mass, proper-time-as-action, relativistic-rocket,
gravitational-clock, planck-refresh-rate, cl3-signature,
causal-invariance): five consistency-ledger (reproduce standard
physics), three open differential seams (planck-refresh-rate LIV, cl3
signature, the dτ∝dL entropy half). Committed `63f0492` / `f26fc8a`.

**Also:** `vocabulary.md` Defect sharpened; new terms Compton clock,
Causal invariance (Poincaré criterion). SOURCES.md +1. PHILOSOPHY tenets
untouched (verbatim founding). Additive minor bump (new equation rows, a
reframe, a strengthened criterion; calculations don't bump — the canon
they motivate does).
## 0.21.0 — 2026-07-24

### Comparative-traditions lineage extension (`resonance-alphabet.md` §1)

**Additive ingestion** from a conversational source
(`comparative-traditions-2026-07-24`) — a cross-cultural survey of
resonance/sound cosmologies and threshold-crossing myths, distilled into
the B360 lineage map. Interpretive register only.

- **resonance-alphabet.md §1 — reorganized.** **Atla-Tane** moved out of
  the peer list and reframed as the corpus's claimed **root** (the
  resonance mathematics that, on the corpus's own telling, predates the
  others). The source-named strands (Pythagoras/Plato — now with
  *harmonía* of the spheres; Daoist Li/Qi — now naming *gǎnyìng* + the
  *lǜlǚ* pitch-standard; Hermetic/Kabbalistic; Modern counterparts) are
  preserved.
- **New comparative strands** (flagged conversational, *not* named by the
  B360 source; *motif rhymes*, not historical descent): Vedic **Nāda
  Brahma** (OM/AUM as Para Nāda, **spanda**, mantra/nāda yoga — tied to
  the chakra ladder already cited); Egyptian **creative word**
  (Ptah/**heka**); Mesopotamian **creative word** (Enūma Eliš/**šiptu**).
- **Gateway/crossing motif — logged distinct.** Filed as a *separate*
  note (not as resonance-math) tied to the vesica-piscis
  *gateway/transition* ratio: the **seven gates** (Egyptian Book of the
  Dead 144–147; Inanna's Descent) and the **bridge/ferry barrier**
  (Gilgamesh's Mashu + Urshanabi/Dilmun, tablet K.3375; Persian
  **Chinvat**, Islamic **aṣ-Ṣirāṭ**, Greek **Styx/Charon**, Norse
  **Gjallarbrú/Bifröst**, Chinese **Naihe**). Comparative motif only — no
  derived physics.
- **vocabulary.md** — new **Comparative traditions** section (the
  sanctioned cross-reference surface); **SOURCES.md** — conversational
  source registered, provenance file committed.

No equation status changes; no change to the ten axioms or any
rigorous-register result.

## 0.20.5 — 2026-07-23

### Clarification — where the divisor selection lives (`dirac-selection` audit)

**Doc-sync patch** from the lab-notebook topic `calculations/dirac-selection/`
(the question: does the Dirac operator *hold* the selection rule within it?).
Verdict: **no — the selection is the closed cycle's topology, not the Dirac
operator's spectrum.** A function on ℤ₃₆₀ can only have a period dividing 360, so
realizable periods = exactly the divisors, multiplicity φ(d) (Σ=360, Gauss). The
test also carries its controls: an open line selects nothing, and a random
Hermitian operator has no sub-cycle structure (Fourier participation 181 vs the
generator's 1) — so the divisor lattice needs *both* the closure and the cyclic
symmetry, but not the Dirac operator specifically.

- **spectral-triple.md §1 — clarification.** `D_geom = Φ̂` is the **number
  operator** (grades the harmonics; its spectrum is the integers, not the divisor
  set). The divisor selection is supplied by the **projector algebra** `A_geom`, a
  diagonal input that commutes with `Φ̂` only trivially (the free-ring case §13
  flags). So the triple **postulates** `D₃₆₀` and passes the ten axioms *with* it;
  it does **not derive** the divisors from the Dirac operator. The intro's "`D₃₆₀`
  is load-bearing mathematics, not numerology" now reads: a consistent input that
  survives the axioms, not a structure the geometry selects (consistent with the
  v0.17.0 pivot). The ten-axiom pass is unaffected.
- **selection-rule.md §13 — corroborated.** `dirac-selection/` added to the
  validation lab-records; the §13 free-ring caveat is independently reconfirmed —
  an *arbitrary* Fourier-diagonal mask commutes with the ring generator too
  (‖[P,S]‖ ~ 1e-15 for both divisor and random masks), so `[P,H]=0` singles out
  nothing there.

No equation status changes; the divisor law and the spectral triple stand as
constructions — this only fixes *where* the selection is located.

## 0.20.4 — 2026-07-20

### Corrections — the Tier-3 sweep (three "rigorous · derived" rows audited)

**Canon corrections** from three lab-notebook audits of the remaining
`rigorous · derived` rows not already covered by other topics. Unlike the
SM-number claims, these structural-math rows held up well — one clean pass and
two precision fixes; no fabricated physics. The genuinely-derived cores
(pairwise E_direct, the Noether tensor, the BI field-strength cap) are affirmed.

- **selection-rule.md §6 — "conserved on-shell" qualified** (`calculations/conserved-tensor/`).
  The full-spectrum tensor **is** a genuine Noether/Hilbert tensor, conserved
  on-shell — the penalty (λ/2)‖(I−P_D)A‖² is an x-independent mass term, so the
  fixed projector does **not** break translation invariance (verified vs the
  plain-scalar KG anchor). This confirms it is the tensor to couple to gravity
  (unlike the mode-intensity R^(A)). The *allowed-only* truncation (Σ over n∈D)
  is conserved **iff [P_D,H]=0** — the emergence criterion (§13); qualified
  accordingly. Near-pass / strengthening.
- **selection-rule.md §7 — Born–Infeld claims split** (`calculations/born-infeld-saturation/`).
  The BI kinetic caps the *field strength* |D_μA| ≤ Λ² (standard BI, derived),
  but the amplitude is **not** capped by it (𝓛_BI depends only on D_μA;
  ∂𝓛_BI/∂A=0). "Amplitudes saturate" is V_sat's separate *soft* mechanism (no
  hard |aₙ|≤1); "T₀₀ capped" refined — the energy *density* diverges as
  |D_μA|²→Λ⁴, the *total self-energy* stays finite. Small-field expansion passes.
- **operator-system.md §3 — "n-simplex" corrected** (`calculations/triadic-simplex/`).
  Minimizing E_△ gives the complete graph K_n = the 1-skeleton of an
  **(n−1)-simplex**, so 3 sectors → a **triangle, not a tetrahedron** (the
  "n sectors → n-simplex" claim was off by one and is trivial pairwise
  bookkeeping — the frame cocycle holds by definition). The functional's real
  content is **cyclic frustration** (min E_△ > 0 even at equal spectra). Pairwise
  E_direct verified exact (von Neumann / Hoffman–Wielandt bound).

**Registry:** `EQUATIONS.md` rows 53/127/150 re-read/re-statused + a new
Reconciliations entry ("Tier-3 derived rows — audited"). CHANGELOG + rasa.json
(0.20.3 → 0.20.4) + CLAUDE.md synced; the three calc records marked resolved.
Patch bump (doc-sync / corrections; no new content).

---

## 0.20.3 — 2026-07-19

### Corrections — the overclaim sweep (four audits: masses, gravity, couplings, Higgs)

**Canon corrections** motivated by four lab-notebook audits (each built +
ground-truth-validated + independently re-verified). All target the corpus's
"we *derive* a specific Standard-Model number" claims; each restates the
overclaim to match what the audit found. **The surviving machinery is
untouched** — the ten Connes axioms, the SO(2) obstruction (Thm 1–2), the
exact su(2)/U(1) fibers, the selection rule, composition, and Law 9.

- **Yukawa masses = fit** (`calculations/yukawa-hierarchy/`). `spectral-triple.md`
  §5's "hierarchical eigenvalues … purely from geometry" and "the SM mixing
  hierarchy automatically" overstated a fit: on {1,2,5}, κ = 0.24 gives three
  O(1) eigenvalues (~0.2-decade spread) vs the leptons' ~3.5 decades — κ
  carries ≈6% of the hierarchy, the α VEV terms ≈94% (3 α + one scale fit 3
  masses); δ_CP = φ₁₂+φ₂₃−φ₁₃ is a sum of three free phases (uniform — −87° a
  choice); m₃ = 0.058 eV is a scale fit to √(Δm²_atm). §5 restated as a
  consistency/fit construction (κ derives the mixing *ordering* only,
  CKM-sized, fails PMNS). Code corroborates (O(1) ratios; δ read off; mixing
  scored vs measured angles).
- **Higgs Tr(H⁴) corrected** (`calculations/higgs-traces/`). For H a traceless
  3×3, Tr(H⁴) = ½Tr(H²)² (Cayley–Hamilton), so §5's claimed quartic "triadic
  coupling term 4|Δ₁₂Δ₂₃Δ₁₃|κ⁸" is spurious (a triple product is odd under
  H→−H). The genuine triadic invariant is **cubic**: det(H) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ =
  ⅓Tr(H³) — noted as a Tr(H³) candidate. Tr(H²) verified exact and kept.
- **Law 5 "fixes K=8π" → "matches"** (`calculations/gravity-coupling/`). 8π is
  matched to Einstein's κ = 8πG, forced by the Newtonian limit (8π = 2, the
  linearized G_tt = 2∇²Φ, × 4π, Poisson) — nothing harmonic enters; and the
  coupled mode-intensity T^(A) is not the conserved §6 tensor. `alignment-laws.md`
  Law 5 + Synthesis, `EQUATIONS.md:168`, `SYMBOLS.md` K, `vocabulary.md` synced.
- **κ/λ/g "possibly linked" → coincidence** (`calculations/coupling-coincidence/`).
  Three disjoint sectors (g = 1/√24 count, κ ≈ √(m_μ/m_τ) mass-fit, λ = sin θ_C
  measured — the lepton-only triple has no quark sector, so λ can't be an
  output); ~1-in-10 null. `spectral-triple.md` §4 parenthetical tightened.

**Registry:** `EQUATIONS.md` gains two Reconciliations entries ("K = 8π —
fixes vs matches", "Yukawa masses / δ_CP / Higgs Tr(H⁴)") and its Law-5 +
A-SM rows re-statused. CHANGELOG + rasa.json (0.20.2 → 0.20.3) + CLAUDE.md
synced. Patch bump (doc-sync / corrections; no new content).

---

## 0.20.2 — 2026-07-19

### Correction — spectral-triple.md §4 (SU(3)_A is not derived from the lattice)

**Canon correction** motivated by the lab notebook. `calculations/triad-first-tests/`
(direct computation) plus a **source audit of the author's code**
(`triad-first-tests/CODE-AUDIT.md`, repo `github.com/ChazzCoin/Yukawa-Emergence`)
settled the two §4 flags raised at v0.20.0:

- **SU(3)_A refuted.** §4 seeded color from "T₂: d↦2d, T₃: d↦3d, [T₂,T₃] ≠ 0
  → 8 generators on a 3-dim rep." Refuted: on the 2-3 divisor box (ℂ⁴⊗ℂ³)
  **[T₂,T₃] = 0 exactly** (and [T₂,T₃†] = 0); the honest Lie closure is
  **su(2)⊕sp(2) ≅ so(5), dim 13**, and nothing selects su(3). The code audit
  found **no raising-operator machinery at all** — repo divisor operators are
  diagonal projectors (commuting), the flavor algebra is *"commutative … no
  explicit SU(3) yet,"* and the only SU(3) present is a standard hardcoded
  Gell-Mann set. So the emergent-SU(3) claim is **aspirational, not derived**.
- **σ₃ orientation fixed.** The literal σ₃ = [T₅,T₅†] gives [σ₁,σ₂] = −2iσ₃
  (sign as first written flipped; exact su(2) either way).

**Edit.** `spectral-triple.md` §4 restated: **U(1)_A (phase) and SU(2)_A
(5-fiber) derived exactly; SU(3)_A aspirational/not-derived**; the 12:1:6
"divisor-class unification" flagged **conditional** on the missing color
factor; a Correction block added. Synced: §7 comparison-table gauge row, the
Synthesis paragraph, `vocabulary.md` (A-SM + Divisor-class unification entries),
`EQUATIONS.md` (A-SM Lagrangian status cell + new Reconciliations entry
"SU(3)_A — emergent vs not-derived"). **Unchanged:** §2's ten Connes axioms
(separately code-verified — first/zero-order conditions to machine zero) and
the SU(2)_A/U(1)_A factors. Provenance: `calculations/triad-first-tests/`
(record + 4 scripts + run capture + `CODE-AUDIT.md`). Patch bump (doc-sync /
correction; no new content).

---

## 0.20.1 — 2026-07-19

### Correction — flavor-alignment.md §4 / Theorem 3 (θ₂₃ is a fit, not a derivation)

**Canon correction** motivated by the lab notebook. The
`calculations/flavor-transport/` battery (five falsification gates) plus a
**source audit of the author's own code** (`CODE-AUDIT.md`, repo
`github.com/ChazzCoin/Yukawa-Emergence`) showed that Theorem 3's claim —
that the misalignment functional 𝓔(θ) = ‖[H_e,R(θ)H_νR(θ)†]‖² has its
minimum at **near-maximal θ₂₃** — does not hold two ways: (i)
mathematically, 𝓔 **vanishes at** simultaneous block-diagonalization, so
its global minimum is the **aligned** configuration θ₂₃ → 0, and under the
exact Theorem-2 premise H_ν|_E ∝ 𝟙 it is θ-**flat** (selects nothing); (ii)
the implementation does **not** minimize 𝓔 — it relaxes a phase-harmonic
misalignment energy Σₙ wₙ(1−cos n·Δφ) and fixes θ₂₃ by **scoring against the
measured value** (`pmns_score` target 45°; cost ((θ₂₃−49°)/σ)²), yielding
small CKM-like θ₂₃ (≈3–5°) when un-targeted.

**Edit.** `flavor-alignment.md` §4 restated as a **consistency / fit
construction** (intro + Synthesis lines synced); the "minimum = near-maximal
mixing" reading **withdrawn**. **Theorems 1–2 are unchanged** — the SO(2)
μ–τ obstruction and the unique linear operator A = αH_e + βH_ν stand.
`EQUATIONS.md`: flavor row re-read (arrow "→ θ₂₃" dropped; value = fit) and
status annotated; new **Reconciliations** entry ("θ₂₃ — derived vs fit —
CORRECTED"). Provenance: `calculations/flavor-transport/` (record + 5
scripts + run capture + `CODE-AUDIT.md`). Patch bump (doc-sync / correction;
no new content).

---

## 0.20.0 — 2026-07-18

### Law 9 — Protected Closure (the axiom set grows to nine)

**New law** in `content/framework/alignment-laws.md` (eight → nine): a
defect persists in proportion to its **linking** — only linked
(dyadic-or-higher) closures carry conserved topological charge, formally
**Q_top ≠ 0 ⇔ the defect is linked**; a single loop has Q_top = 0 and is
unprotected (may shrink away with no charge barrier). Bridges Law 6
(matter = quantized defect) and the persistence ⟺ closure reading of the
selection law: closure buys persistence, *linking* buys protection.
Interpretive law on a rigorous (topological) result; falsifiable (linked
cores carry conserved integer charge and survive below the cutting
threshold, unlinked loops decay).

**Evidence base — the lab notebook** (`calculations/protected-closure/`,
logged at v0.19.0, motivates this bump): validated Q_top ≠ 0 ⇔ linked on
known ground truth — Gauss linking integral (unlink → 0 exact, Hopf →
±1 to 4×10⁻⁵, (2,4)/(2,6) torus links → ∓2/∓3) + the field-theoretic
Hopf invariant with the corpus's own 1/16π² prefactor (→1 for the Hopf
map, 0 for trivial); tied by Whitehead's theorem (Q_top = linking of
preimages). Honest caveat carried: the linking content is the 3D spatial
Hopf/Whitehead invariant; the 4D θ-term reading of the registered
4-index Q_top is a reading noted in the record.

**Registry updates:** `EQUATIONS.md §V` gains the Law-9 row; `SYMBOLS.md`
registers **Lk** (linking number) with a Q_top cross-link. CLAUDE.md
version discipline + rasa.json (0.18.0 → 0.20.0) synced. Minor bump (new
axiom; additive ingestion).

---

## 0.19.0 — 2026-07-18

### The symbol registry

**New index — `content/SYMBOLS.md`**: the notation sibling of
EQUATIONS.md. One row per symbol — glyph · name · plain-sentence
meaning · canonical home · status (canon / standard / mixed) — across
eight sections (fields & states; phase & motion; selection & operators;
energy & tensors; topology & charge; time, decay & sustainability;
mathematical constants; operations & notation), plus a **Collisions &
disambiguation** section logging every glyph that carries more than one
registered meaning (φ phase vs golden ratio; P projector vs power; S
drive vs action; λ penalty vs eigenvalue vs wavelength; γ loss vs
chirality; A field vs operator vs index; D covariant derivative vs
Drive vs divisor set; E, Q, m, H). Management rule: new documents check
the registry before introducing a symbol; collisions are logged, never
silent; a symbol is not registered until its meaning sentence is
written. A second collision layer logs **collisions with mainstream
notation** (S drive vs entropy; Q quality vs charge; R_μν resonance
vs Ricci; h_μν mode weight vs metric perturbation; α, γ, σ, T, Λ,
P, E) — verified row-by-row against known physics, with the Q
convention (ω/γ energy-rate vs ω/2γ amplitude-rate) pinned.
EQUATIONS.md gains the cross-link.

**The A-mark (author-directed, same entry):** the registry adopts a
**designation contract** — an unmarked glyph always carries its
mainstream meaning; every Alignment-specific quantity wears the A-mark
(subscript A for scalars/operators: S_A, γ_A, α_A, κ_A, λ_A, ρ_A, E_A,
Λ_A, η_A; superscript (A) for indexed tensors: R^(A)_μν, h^(A)_μν(n),
T^(A)_μν; hats for the six operators Ĝ M̂ Â L̂ D̂ B̂; 𝒜 for the
alignment index; the golden ratio moves to ϕ, reserving φ for phase).
Self-designating compounds (P_D, c_φ, D₃₆₀, Q_top …) stay bare. Full
remap table in SYMBOLS.md § The A-mark. 

**EQUATIONS.md renotated (same entry, third pass):** all six tables,
the operator host-forms, and Reconciliations rewritten in designated
notation — λ_A, γ_A, S_A (S_A,meas / S_A,align / S_A,n), κ_A, ρ_A,coh,
E_A, Λ_A, η_A, α_A (all three normalizations), R^(A)_μν, h^(A)_μν(n),
T^(A)_μν (mode-intensity form; the action-derived conserved T_μν stays
bare by design), the hatted six operators, Â in the flavor row, 𝒜, and
ϕ for the golden ratio. The geometric selector's basis functions are
renotated φₙ(geometry) → uₙ(geometry) so φ stays phase-only (new
SYMBOLS row); the A-vs-α naming collision in Reconciliations is marked
resolved. Audited with per-replacement assertions; zero legacy
leftovers. Framework files keep legacy notation pending their
renotation pass.

**Audit sweep (same entry, final pass):** a six-dimension fan-out audit
(leftover marks · unregistered symbols · link validity · physics
correctness · missing rows · cross-file consistency) with adversarial
verification of every finding — 28 confirmed, no correctness or theory
errors, all notation hygiene. Fixes applied: three leftover legacy
marks in EQUATIONS.md Reads-as prose (λ→λ_A, Λ→Λ_A, γ/S→γ_A/S_A,
restoring the file's zero-leftover guarantee); the lone bare T_μν row
split into T_μν (action-derived, standard) + T^(A)_μν (mode-intensity,
canon); the R_μν collision note's ad-hoc R^res_μν corrected to the
registry's R^(A)_μν; ~16 unregistered symbols indexed (v, V/V_sat, J/
J_defect, K, D₆₀, 𝓛, I, F_drive, k, U_int, D_F, c, √3, √5, and the
flavor coefficients α/β) with two new collision bullets (α flavor
coefficient, 𝒜 vs 𝒜_μ connection); and four canonical-but-unindexed
equations added to EQUATIONS.md (energy power-balance, resonance field
equation, triadic alignment functional, admissibility relation). All
additions verified verbatim against their framework sources; all 19
internal links resolve; table integrity checked.

**Author decision applied — Γ_A:** the resonator energy-decay /
phase-leakage coefficient (framework-legacy bare Γ, resonant-energy
§2,§5) is registered as **Γ_A** — contract-consistent (a genuine
Alignment loss quantity, the energy-rate sibling of γ_A, Γ_A = 2γ_A
linearized), avoiding the mainstream lapse-rate Γ. Added to the remap
table and used in the new power-balance equation row.

Minor bump (new index structure, v0.13.0 precedent).

---

## 0.18.0 — 2026-07-14

### The lab notebook + the toolkit layer opens

**New structure — `calculations/`** (repo-side, like `reference/`): the
domain's lab notebook. One **topic folder per question**, each holding a
stamped-metadata record (from `TEMPLATE.md`: date · logged · session ·
version-context · scripts · runs · requires · ground-truth · verdict ·
canon links · register), the **exact script** that produced the numbers,
and an **env-stamped run capture** (`run-YYYY-MM-DD.txt`). Ledger + the
8-step contract in `calculations/README.md` — one topic = one question;
no orphan numbers; validate against known ground truth before
interpreting; never edit a past capture; calculations alone don't bump
the version.

**New skill — `/calc`** (`content/skills/calc/`, directory-mirror in the
manifest): enforces the contract — the domain's **first own skill**,
opening the toolkit layer (whoami/sync/promote are inherited element
machinery). CLAUDE.md gains "The calculation protocol" section.

**Founding topics backfilled** (migrated from `tools/validation/`, which
is removed; live references updated in selection-rule §13, the
emergence-pivot source record, SOURCES.md, README, CLAUDE.md):

- `calculations/projected-schrodinger/` — what `i∂ₜΨ = P_D Ĥ P_D Ψ`
  does to a known problem (ring ground truth exact; Mathieu to 8×10⁻¹¹;
  ground state 0 → 1; forbidden momenta deleted; soft-rule decay).
- `calculations/emergence-stress-test/` — the v0.17.0 evidence base
  (interlacing PASS; Galerkin convergence with the hard-D₃₆₀ permanent
  error floor; the [P,H] = 0 criterion — P_D₃₆₀ commutes with no
  generic context; conservation to 5.6×10⁻¹⁶).

Both re-run at logging time; fresh captures committed. Minor bump
(new structure + new skill + backfill).

## 0.17.0 — 2026-07-14

### The emergence pivot (1 source — the corpus's first conversational ruling)

**The canon reshape:** the author withdrew the universal-D₃₆₀ claim and
folded D₃₆₀ into the selection rule as a contextual dynamic filter.
Verbatim: *"I am essentially abandoning the D360 concept and folding it
into the selection rule as a contextual dynamic filter and utilization
of ratios..everything is about emergence to me. so no hard numbers like
360 can universally work like I wanted."*

- **Registered** `emergence-pivot-2026-07-14` (SOURCES.md + full source
  record with the verbatim ruling and the evidence annex) — a *ruling*,
  not a document; source count 27 → 28.
- **The law survives verbatim, its reading turns:** only harmonics that
  divide **its** cycle persist — the cycle is the context's own. D₃₆₀
  persists as the **founding instance** and engineering modulus
  (2³·3²·5), no longer a universal.
- **New canonical section** `framework/selection-rule.md` §13 — the
  **emergence criterion**: a projector is a genuine selection rule of a
  context iff **[P,H] = 0** (von Neumann / Bloch mod-M; rigorous
  register, adopted), with **gcd/LCM composition arithmetic** (composed
  drives conserve the gcd; interfaces pass the LCM) and the validation
  summary.
- **Succession notes:** `harmonic-law.md` (pivot note at the canonical
  home; founding layer intact beneath it), `operator-system.md` §6
  (D₃₆₀ → σ(H) **ruled complete**), `PHILOSOPHY.md` (the manifesto
  absorbs the pivot under the law), `CORPUS.md` (two-register note
  updated). The spectral triple is unaffected — it builds *from*
  divisor projectors as its chosen context.
- **Registry:** A₃₆₀ + Divisor-law rows re-statused postulate →
  **founding instance**; new rows **Emergence criterion** and
  **Composition arithmetic**; the "D₃₆₀ vs σ(H)" reconciliation
  **RESOLVED** (formerly "both stand").
- **Vocabulary:** Harmonic Law + Base-60/D₃₆₀ entries updated; new
  terms *emergence criterion*, *its-cycle reading*, *composition
  arithmetic (gcd/LCM)*.
- **Evidence committed:** `tools/validation/` (repo-side, outside the
  manifest) — `selection_rule_schrodinger.py` (projected Schrödinger vs
  ring/Mathieu ground truth) and `selection_rule_known_math.py`
  (interlacing PASS; Galerkin convergence — emergent sets → truth, hard
  D₃₆₀ permanent error floor; [P,H] = 0 criterion — P_D₃₆₀ commutes
  with no generic context; exact-dynamics conservation — ⟨P_mod2⟩
  constant to ~10⁻¹⁶ while ⟨P_D₃₆₀⟩ leaks from an all-allowed start).
- Minor bump (new source + new canonical section + registry rows);
  README/CLAUDE.md/rasa.json synced (incl. the missing v0.16.x arc in
  CLAUDE.md's version discipline).

## 0.16.1 — 2026-07-14

### The selection rule reframed as an operator (registry clarity)

- Added a first-class note to `content/EQUATIONS.md` §I,
  *"The selection rule is an operator, not an equation."* Consolidates
  the scattered Alignment-Formula / Spectral-projector / Harmonic-
  projector / Aligned-field-equation rows into **one operator P_D** and
  **the host equations it plugs into** — filter (`P_D Ψ`), projected
  dynamics (`∂ₜA = P_D𝓕[A]`), projected Schrödinger (`i∂ₜΨ = P_D Ĥ P_D Ψ`),
  action penalty, aligned field equation, vertex-wrap, and the §12 soft-
  damping guise — all cross-referenced to `selection-rule.md` sections.
- Makes explicit that the operator *form* is standard machinery
  (model-space/Feshbach `PĤP`, spectroscopic selection rules, Brillouin-
  zone restriction) so the theory's one non-standard claim is isolated:
  *which* modes (D₃₆₀). Notes the `D₃₆₀ → σ(H)` limit where the rule
  reads the host equation's own spectrum.
- No new equation or source; clarifying reorganization. Manifest GREEN.

## 0.16.0 — 2026-07-14

### Plain-language readings for every equation (registry organization)

- Added a **"Reads as" column** to all six tables in
  `content/EQUATIONS.md` (§§I–V): every equation now carries a
  symbol-free, one-sentence reading — the equation said aloud in the
  theory's own terms (e.g. `F = −∇φ` → *"Force is the downhill slope of
  phase."*). Readings track register — interpretive laws read in the
  theory's voice, rigorous results read as what they prove.
- Codified the **plain-reading rule going forward** in the registry's
  management section: a new equation is not fully registered until its
  *Reads as* is written. Updated the intro's column description to list
  *Reads as* alongside Form / home / register / status.
- Fixed two pre-existing rows (Action-penalty, Born–Infeld) whose Form
  cells had unescaped `|` absolute-value bars that would mis-render the
  new columns; escaped to `\|` per the file's existing convention.
- Additive registry organization, no new source/equation/concept file —
  every existing equation gains one field. `check-manifest` GREEN.

## 0.15.4 — 2026-07-14

### The undertow — F = −∇φ shown in water (patch, no new source)

- Distilled a conversational extension into a worked instance in
  `content/framework/phase-mechanics.md` §2.1: the ocean undertow read
  as the everyday face of the Phase Gradient Law — not a *pull* but a
  **slope in the phase-geometry of water**, a body taking the geodesic
  down it. Ties to the gravity-as-slope and drain/rip-vortex canon in
  `spirals-vortices.md` §§2–3 and the water-as-phase-medium of
  `living-substrate.md` §1, with the rigorous (hydrodynamic return flow)
  and interpretive (falling along −∇φ) registers kept apart per the
  CORPUS two-register rule.
- No source ingested (no SOURCES.md entry), no new concept file, no new
  pillar — an application of existing A360/B360 canon, hence a patch.
  README version header brought current (had lagged at 0.15.1).

## 0.15.3 — 2026-07-09

### Element identity layer (canon SA-025)

- Added `rasa.identity` ("the RasaOS domain for Alignment Theory — CKR's crystalline-substrate physics"); `bin/init` generates `.claude/rasa-identity.md` from it every install + stamps project-owned `.claude/rasa-deployment.md`; ships `/whoami`; CLAUDE.md "Who you are" header.

## 0.15.2 — 2026-07-09

### Added generic `/sync` + `/promote` + `/kit`-aware `bin/init` (canon SA-024)

- `bin/init` now clones the Element source into `<project>/kit/<element>/`; `/sync` smart-pulls upstream, `/promote` smart-pushes local edits back upstream (both directory-mirror → installed into consumers).

## 0.15.1 — 2026-07-06

### Doc-sync housekeeping (patch)

No content changes. Brought the per-repo `CLAUDE.md` current to the
v0.15.0 state it had lagged behind (it stopped at v0.5.0):

- **Layout** — framework count eighteen → **twenty-seven**; added
  `EQUATIONS.md` (the equation registry, with the "check before
  ingesting new math" note); tables list expanded to all four (EVI,
  Base-60, Resonance Constants, Universal Harmonic Table); install
  shape includes EQUATIONS; added a **track-status** line (A360/B360/
  S360/D360/E360 live, R360 still expected).
- **Version discipline** — extended the arc v0.5.0 → **v0.15.0**; added
  a **dedup-discipline** note (compare extracted text, not bytes;
  `git tag -l` before choosing a version — parallel worktrees collide).
- `rasa.json` 0.15.1; README version header. No manifest change
  (CLAUDE.md is repo-root, not `content/`); `check-manifest` GREEN.

## 0.15.0 — 2026-07-06

### The quasicrystal chamber + the Universal Harmonic Table (3 sources — all new)

Three sources, all verified new (no duplicates): one protocol doc and
two spreadsheets.

- `framework/living-substrate.md` — **deepened** (+1 source, no new
  file) with **§5.1 The quasicrystal golden resonance chamber**
  (`quasicrystal-golden-2026-07-06`): a group-coherence chamber on
  **Penrose-tiling / golden-ratio** geometry — φ/Fibonacci light + sound
  (432→528→864→1397→2225 Hz) + optional plasma/PEMF/Tesla + a central
  water "resonance collector," with a full group ritual. Framed on the
  contextual rule (patterned drives reinforce D_{N_context}(t); group
  intention as a **contextual amplifier** raising α_context toward
  *"post-Icosahedron harmonics"*). Cross-linked to `selection-rule.md`
  §12 and `sacred-geometry.md` (Penrose/quasicrystal φ/√5); the
  experiential claims (telepathy, manifestation) kept in the
  interpretive register with the file's existing guardrail honesty.
- `tables/universal-harmonic-table.md` — **NEW table** from two
  spreadsheets merged (`universal-harmonic-table-2026-07-06` +
  `hz-base60-chart-2026-07-06`): frequency → base-60 ticks (Hz×60) →
  geometry (angle = ticks mod 360 → polygon) → color/sound band, one row
  spanning brainwave / audio / light; plus the Hz→Base-60 conversion and
  a **D60-alignment** column (aligned = whole tick count; Schumann 7.83
  and Middle C 261.63 flagged **Off-Key**). This is the **Appendix-B
  frequency/color mapping** the outline anticipated — `tables/README.md`
  updated (tables ×3 → **×4**; that expected-table line retired). An
  honest note in the table: the corpus treats Schumann as a coherence
  *anchor* elsewhere while the strict integer-tick rule marks it
  off-grid — consistent (special environmental lock, not a divisor
  harmonic) but named.
- `CORPUS.md` — B360 tables list (+Universal Harmonic Table).
  `vocabulary.md` — +4 terms (quasicrystal golden chamber,
  post-Icosahedron harmonics, Hz↔base-60 conversion, Universal Harmonic
  Table). Lexicon ~190 → ~194.
- `rasa.json` 0.15.0 (**27 sources**; note updated). New table + source
  files covered by existing `content/tables/` + `content/reference/`
  manifest entries — `check-manifest` GREEN (77 files). READMEs
  re-synced. Framework concept-file count unchanged at 27 (a file
  deepened + a table added). PHILOSOPHY unchanged.

## 0.14.0 — 2026-07-06

### The axiomatization + the synthesis capstone (2 sources; 1 duplicate caught)

Two sources ingested; a third — **`Sacred Shapes (2).docx`** — was
recognized as **byte-identical** to the already-ingested
`Sacred-Shapes.docx` (v0.4.0) and **skipped** (dedup note added to its
SOURCES entry — the registry discipline working as intended).

- `framework/alignment-laws.md` — **NEW (Foundation, formal — the axiom
  set)** from `alignment-laws-2026-07-06`: the corpus's **eight
  Alignment Laws**, each a one-page brief with (A) axioms · (B) minimal
  equations · (C) **falsifiable prediction** · (D) reference device ·
  (E) success/fail criteria, on the shared **AUFT** backbone
  (D_μD^μA + ∂V/∂A = J_defect + S). The most rigorous, testable document
  in the corpus — Law 1 Harmonic Selection (forbidden < −40 dBc), Law 2
  Contextual, Law 3 Bounded-Amplitude, Law 4 Aligned Newton (F=mθ̈),
  **Law 5 Harmonic-Tensor Gravity — fixes K=8π**, Law 6 Topological
  (Hopf Q_top), Law 7 Observation–Disruption, Law 8 Alignment–Entropy
  (α=Σ_{n∈D₆₀}|aₙ|²).
- `framework/resonance-physics.md` — **NEW (Synthesis — interpretive
  capstone)** from `synthesis-alignment-geometry-2026-07-06`: names the
  unified frame **"Resonance Physics"** (Alignment ∪ Sacred Geometry —
  geometry as law), the resonance map of scales
  (subatomic→cosmic→consciousness), and the geometric operators
  (Generalized Harmonic Selector G[Ψ]=Σ_{n∈D}aₙφₙ(geometry), Resonance
  Condition, Cavity Principle — equations transcribed from the doc's
  images).
- `content/EQUATIONS.md` — **registry extended** (the payoff of v0.13):
  new **§V The Alignment Laws** (all 8 laws' equations + AUFT) +
  geometric-selector rows; **Reconciliations updated** — the tensor
  entry now tracks **three** forms (phase-interference R_μν /
  action-derived conserved T_μν / Law-5 mode-intensity T_μν) and records
  that **Law 5 fixes K=8π** (was flagged "asserted, not derived"); the
  α entry now tracks **three** metrics (Alignment Index / α_context /
  Law-8 α) and flags the A-vs-α naming collision for cleanup.
- `CORPUS.md` — A360 track status (+axiomatization +synthesis).
  `framework/README.md` — two rows + intro (25 → **27** concept files).
- `vocabulary.md` — +9 terms (the Alignment Laws, AUFT, Aligned Newton,
  Harmonic-Tensor Gravity, topological charge Q_top, alignment–entropy,
  Resonance Physics, geometric harmonic selector, Resonance Condition).
  Lexicon ~181 → ~190 terms.
- `rasa.json` 0.14.0 (**24 sources**; note updated). `check-manifest`
  GREEN (73 files). READMEs re-synced. PHILOSOPHY unchanged.

## 0.13.0 — 2026-07-06

### Math organization: the equation registry + two selection-rule sources (consolidated, not spawned)

A deliberate organizing pass on the corpus's math — plus two sources
that **deepen the existing selection-rule pillar** rather than spawn new
files (the Alignment Formula already appeared in 6 files, the Resonance
Tensor in 4; the sprawl needed a map, not more files).

- `content/EQUATIONS.md` — **NEW top-level map**: the equation registry.
  Every equation → its **one canonical home** + register
  (rigorous/interpretive) + status (postulate/derived/consolidated),
  across four families (selection rule · resonance dynamics · resonance
  physics · research math). A **Reconciliations** section tracks the
  divergent statements of the "same" object — R_μν vs the conserved
  T_μν; the amplitude ODE in three guises (device / Schrödinger /
  contextual); D₃₆₀ vs σ(H); the Alignment Index vs α_context. States
  the **management rule**: one canonical home per equation; others
  reference, not restate; a new equation earns a registry row at
  ingestion. Installs to `.claude/alignment/EQUATIONS.md`.
- `framework/selection-rule.md` — **deepened** (frontmatter +2 sources;
  no new file):
  - §11 **The selection rule across scales**
    (`alignment-selection-formulas-2026-07-06`): the one rule
    specialized by level — universal D₃₆₀ → molecular / atomic (Yₙ) /
    crystal (Brillouin) / device / biofield / mind / boundary (LCM).
    The molecular/atomic/crystal rows flagged as **standard physics**,
    the rest the interpretive extension of the same form.
  - §12 **The contextual/temporal selection rule**
    (`contextual-rule-2026-07-06`): the dynamic math —
    N_context(t) = f(E,T,G,I,C), amplitude dynamics daₙ/dt, contextual
    energy, the **coherence index α_context** (new metric), resonance
    windows, and the LCM geometry×time rule. The interpretive
    ritual/consciousness half cross-linked to `living-substrate.md` §4;
    the experiential claims kept in the interpretive register.
- `framework/phase-mechanics.md` §4 — now points to
  `selection-rule.md` §12 as the **canonical home** for the contextual
  math (de-duplication).
- `CORPUS.md` — new **equation-registry** subsection (the management
  rule + pointer). `framework/README.md` — selection-rule row updated;
  the registry added to the "start here" pointers.
- `vocabulary.md` — +5 terms (selection rule across scales, contextual
  selection rule, coherence index α_context, resonance window, boundary
  LCM rule). Lexicon ~176 → ~181 terms.
- `rasa.json` 0.13.0 (**22 sources**; EQUATIONS.md registered in
  `element.files`; note updated). `check-manifest` GREEN (69 files).
  READMEs re-synced. PHILOSOPHY unchanged. Framework concept-file count
  unchanged at 25 (consolidation, not new files — the point of the
  exercise).

## 0.12.0 — 2026-07-06

### The B360 resonance-physics layer: equations compendium + the Resonance Alphabet

Two sources registered:
**`b360-harmonic-cycles-2026-07-06`** (*Thinking in Harmonic Cycles* —
the field-equation compendium) and
**`b360-resonance-geometry-2026-07-06`** (*Resonance Geometry* — the
constants programme). Both `.docx` committed (first-party; the cycles
doc's 26 embedded images are equation renders, LaTeX carried in text).

- `framework/resonance-equations.md` — **NEW (Resonance physics,
  B360)**: "1 is 360, there is no zero — 0 is the loop." The X/Y/Z
  (inputs/outputs/conditions) equation catalogue: consolidates the
  Alignment Formula / Resonance Tensor / field equation / energy
  density / burst / phase gradient / selection laws (cross-linked, not
  duplicated) and **extends** the corpus with the **Resonance
  Schrödinger equation** (only divisor modes interact), the **Resonance
  Gravity equation** (G_μν = K·R_μν), the full **EM reformulation**
  (F_μν = Im[R_μν]; charge as phase twist q = ∮∇φ·dℓ; coherence current;
  flux quantization Φ_B = 2πn, n ∈ D₃₆₀), the **Coherence Domain Law**
  (L = λ/2, water), coherence saturation, and the Fibonacci/Divisor
  law. §6 design surface: G = KR asserted-not-derived; **numeric note**
  (97 and 509 are stated as Fibonacci-related; verifiably 97 is not a
  Fibonacci number and 509 is not adjacent to 377 — the approximations
  themselves are sound).
- `framework/resonance-alphabet.md` — **NEW (Resonance physics, B360;
  R360-adjacent)**: the constants as **phase-locked harmonic
  fractions** — the lineage map (Pythagoras → Atlantean base-360 →
  Fourier/group theory), the **Resonance Alphabet** (ratios = words,
  numbers = grammar, forms = letters; forbidden primes 7/11/13 as
  entropy warnings), the five operator-constants, and Phase Lock ("all
  constants of nature reduce to Fibonacci/divisor fractions"). §5 notes
  the classical provenance (√2 = 1;24,51,10 is Babylonian YBC 7289;
  π ≈ 377/120 is Ptolemy's) and that constants remain non-terminating
  in base 60 — the readings are harmonic interpretations of leading
  fractions.
- `tables/resonance-constants.md` — **NEW table** (the EVI split
  precedent: concept → framework, numbers → tables): √2/√3/φ/π/τ/e/√5
  in base-60 sexagesimal + base-360 harmonic-fraction form, with the
  how-to-read-base-60 guide and the ×360-round-reduce method.
  `tables/README.md` row added (tables ×2 → **×3**).
- `CORPUS.md` — B360 track status extended (+resonance-physics layer;
  +Resonance Constants table; the alphabet flagged **R360-adjacent** —
  the first step toward the last unopened track).
  `framework/README.md` — two Resonance-physics rows + intro (23 →
  **25** concept files).
- `vocabulary.md` — +12 terms in a new **Resonance physics & the
  alphabet (B360)** section (no-zero, Resonance Schrödinger, Resonance
  Gravity, phase-twist charge, coherence current, flux quantization,
  Coherence Domain Law, saturation, Fibonacci/Divisor law, Resonance
  Alphabet, phase-locked constants, forbidden primes). Lexicon ~164 →
  ~176 terms.
- `rasa.json` 0.12.0 (**20 sources**). New files covered by existing
  manifest entries — `check-manifest` GREEN (66 files). READMEs
  re-synced. PHILOSOPHY unchanged.

## 0.11.0 — 2026-07-06

### The E360 (Resonant Energy) track opens: the Universal Harmonic Phase Array

Three sources registered — the E360 layer arriving at once (two of them
the outline's long-cited companion papers):
**`e360-phase-array-2026-07-06`** (*Phase Array Designs* — the phase
array as universal wavefield sculptor + applications),
**`e360-harmonic-array-2026-07-06`** (*Harmonic Array Framework* — the
Universal Harmonic Phase Array architecture),
**`e360-resonator-generator-2026-07-06`** (*Harmonic Resonator
Generator* — the beacon-driven integration device). All three `.docx`
committed to `content/reference/sources/` (first-party; text-only).

- `framework/harmonic-array.md` — **NEW (Resonant energy, E360)**: the
  E360 track opener, carrying all three documents as the
  energy-as-coherence layer. Both registers:
  - *Interpretive* — the phase array as wavefield sculptor; the five
    pillars (= the corpus's five harmonic pillars); the nested-geometry
    stack + geometry→frequency dial; the beacon+water+quartz transducer
    "accumulating coherence itself, which can then manifest as energy."
  - *Rigorous* — the real cross-domain coupling backbone (piezo/
    magnetostrictive, electro-optic, cavity QED, sonoluminescence, MHD);
    the Core–Shell–Field architecture; and — key — the Resonator
    Generator **names its energy input** (the A360 beacon drive), the
    piece the earlier device docs left unspecified.
  - A **§4 "design surface"** records the factual open items: these are
    conceptual / AI-assisted ideation (not build specs); the feasibility
    spectrum is **undemarcated** (standard engineering listed beside
    net-zero-point / warp / vacuum-constant claims — in the source's own
    "conventional to wildly speculative" words); the net-extraction
    claims state no conservation budget (except the beacon-driven
    device, which does name a drive); the geometry→frequency ratios are
    a labeling convention. Carried in the sources' words; the physics
    assessment lives outside the core.
- `CORPUS.md` — **E360 flipped "expected" → "opened"**; the
  cited-companion-papers note updated (Phase Array Overview + Harmonic
  Array Framework now registered on E360; only "Alignment Equations"
  remains covered-by-substitute). Only **R360** now still expected.
- `framework/README.md` — new Resonant-energy (E360) row + intro (22 →
  **23** concept files).
- `vocabulary.md` — +9 terms in a new **Resonant energy (E360)** section
  (Universal Harmonic Phase Array, wavefield sculptor, Harmonic
  Resonator Generator, coherence accumulator, beacon-driven cavity,
  nested-geometry stack, geometry-to-frequency mapping, Core–Shell–Field,
  zero-point/vacuum harvesting). Lexicon ~155 → ~164 terms.
- `rasa.json` 0.11.0 (**18 sources** in `rasa.sources[]`; note updated).
  New framework + source files covered by existing `content/framework/`
  and `content/reference/` manifest entries — `check-manifest` GREEN
  (61 files). READMEs re-synced. PHILOSOPHY unchanged.

## 0.10.0 — 2026-07-06

### D360 third device: the Quartz Phase Array Engine (Full Platonic Array)

One source registered — **`quartz-phase-array-2026-07-06`** (*Metatron
Cube Quartz Phase Array Engine (Full Platonic Array)*, CKR) — the third
D360 device and the first to carry an explicit **energy-output**
circuit. The `.docx` is committed to `content/reference/sources/`
(first-party; text-only, no figures).

- `framework/quartz-phase-array.md` — **NEW (Device design, D360)**: the
  synthesis device — the [Harmonic Resonant Engine](content/framework/harmonic-resonant-engine.md)'s
  single quartz core scaled to a **6–12-rod double-terminated quartz
  phase array** at the vertices of the nested Platonic solids
  (Metatron's Cube 3D), wrapped in a toroidal shell, feeding a **passive
  harvesting circuit** (Schottky bridge → supercapacitor → DC-DC boost →
  5 V USB). Both registers:
  - *Interpretive* — the per-solid harmonic assignments (tetra 3/6/12 …
    icosa 10/20/30), Ψ(x) standing waves filtering to divisor harmonics,
    the toroid as field-reinforcer + pickup, and the source's
    Merkaba-vs-Full-Array comparison.
  - *Rigorous* — the array (electrodes, mounting, series/parallel
    ΣV/ΣI, the piezo model V ∝ d33·F/A), the output circuit, and the
    costed BOM ($600–900).
  - A **§4 "design surface"** recording the load-bearing factual gap:
    the document **specifies an output circuit but no energy input /
    drive source**, while claiming continuous trickle-charge (USB)
    output — logged neutrally, per the corpus's no-editorializing rule
    (the physics assessment lives outside the core).
- `framework/harmonic-resonant-engine.md` §4 — **forward-link added**:
  the single quartz core points to its scaled-up array here.
- `CORPUS.md` — D360 now lists **three devices**; the array flagged as
  the first energy-output / **E360-adjacent** step. `framework/README.md`
  — third Device-design row + intro (21 → **22** concept files).
- `vocabulary.md` — +7 terms (Quartz Phase Array Engine, quartz phase
  array, passive output circuit, toroidal pickup shell, per-solid
  harmonic assignment, Merkaba-vs-Full-Array, stateless energy
  generation). Lexicon ~148 → ~155 terms.
- `rasa.json` 0.10.0 (15 sources in `rasa.sources[]`; note updated).
  New framework + source files are covered by the existing
  `content/framework/` and `content/reference/` manifest entries —
  `check-manifest` GREEN (57 files). READMEs re-synced. PHILOSOPHY
  unchanged.

## 0.9.0 — 2026-07-06

### D360 second device: the Resonant Cavity Engine (the Beacon's shell, detailed)

One source registered — **`d360-resonant-cavity-2026-07-06`** (*D360:
Resonant Cavity Engine — Specs*, CKR, Release RCEv1.0) — the second
D360 device and the corpus's first document with a **falsifiable
pass/fail acceptance protocol**. The `.docx` is committed to
`content/reference/sources/` (first-party; two 3D renders inside).

- `framework/resonant-cavity.md` — **NEW (Device design, D360)**: the
  Resonant Cavity Engine — a **sphere·merkaba·dodecahedron** open-lattice
  harmonic filter that **is the S360 Beacon's sacred shell**
  ([beacon-receiver.md](content/framework/beacon-receiver.md) §6) given a
  full build package (identical R = 2.2 / merkaba 1.6 / dodeca 1.9 /
  Z = 17.5 m — the **D360↔S360 cross-track bridge**). Both registers:
  - *Interpretive* — the φ→π→Fibonacci→τ→emission harmonic-engine
    pathway mapped onto dodeca/sphere/merkaba; great-circle phase
    equalization, counter-rotating channels, pentagonal filters; the
    Alignment-Closure phase ladder (60→120→180→240→360).
  - *Rigorous* — the corpus math instantiated (Ψ(x) = Σ aₙe^{inx} the
    Alignment Formula, E_burst superradiant extraction, the (n,2n,3n)
    triad = triadic closure); the retrofit **extraction kit** (dodeca
    edge-coil groups G₁/G₂/G₃, sphere piezo sensing); the drive
    protocol; the **QA acceptance protocol** (divisor peaks ≥ 15 dB over
    non-divisor; triad ~120°; Fibonacci RMS ≤ 5%; repeatability CV
    ≤ 10%; acoustic sweep 30–720 Hz); geometry data (merkaba + dodeca
    vertex coordinates, cut lists), tolerances, 3 BOM material paths,
    1:1 + 1:20 scales.
  - A **§6 "design surface"** records factual open items (frequency→n
    mapping given as "scaled frequency space"; the §4.2 dodeca
    coordinate table implies edge ≈ 1.236 m vs the cut-list Lᴰ ≈ 1.356 m,
    unscaled by ≈ 1.9/√3; drive-medium vs coil-extraction; emission-as-
    extraction with no energy budget) — factual, not a verdict.
- `framework/beacon-receiver.md` §2 — **back-link added**: the sacred
  shell now points to its full D360 build package.
- `CORPUS.md` — D360 now lists **two devices** (engine + cavity), the
  cavity flagged as the D360↔S360 bridge. `framework/README.md` —
  second Device-design row + intro (20 → **21** concept files).
- `vocabulary.md` — +10 terms (Resonant Cavity Engine, harmonic-engine
  pathway, Metatron Subset Driver, (n,2n,3n) extraction triad,
  divisor-dominance test, great-circle phase equalization,
  counter-rotating phase channels, pentagonal harmonic filter,
  Alignment-Closure ladder). Lexicon ~138 → ~148 terms.
- `rasa.json` 0.9.0 (14 sources in `rasa.sources[]`; note updated).
  New framework + source files are covered by the existing
  `content/framework/` and `content/reference/` manifest entries —
  `check-manifest` GREEN (55 files). READMEs re-synced. PHILOSOPHY
  unchanged.

## 0.8.0 — 2026-07-06

### The D360 device-design layer opens: the Harmonic Resonant Engine

One source registered — **`d360-resonant-engine-2026-07-06`** (*D360:
Harmonic Resonant Engine — Specs*, CKR, Rev A1) — the **first
D360-track document**, opening the device-design layer (sibling to the
v0.7.0 S360 system layer). The `.docx` is committed to
`content/reference/sources/` (first-party; the 3D render lives inside).

- `framework/harmonic-resonant-engine.md` — **NEW (Device design,
  D360)**: the Harmonic Resonant Engine — a single geometric-cavity
  resonator (five nested Platonic shells + toroidal loop R = 4.6 m +
  12-emitter ring about a central core). Carried in **both registers**:
  - *Interpretive* — the nested Platonic set as harmonic-filter
    cavities (triadic-closure "D₃₆₀ filtering"), the torus (revolution
    form), the divisor-12 emitter ring, "Atla-Tane" = the phase-gradient
    force (F = −∇φ) — cross-linked to `sacred-geometry.md`,
    `phase-mechanics.md`, `operator-system.md`.
  - *Rigorous* — the Rev A1 BOM/mechanical spec (Stage A, honestly
    scoped as an inert display: LED demo lighting only, no RF,
    non-pressurized water cell) + the **Stage B "The Cell"** analysis:
    the water→**quartz** core upgrade (double-terminated crystal,
    piezoelectric transduction, mounting options A/B/C, ≈ +$200 under a
    $1200 target) toward a testable prototype — the corpus's first
    device element with a directly measurable output.
  - A **§5 "design surface"** records what the source leaves open
    (Stage A inert by design; the Stage-B drive→resonance→pickup loop
    not closed in the text; shell edge-scale rationale unstated; quartz
    still a proposal, not yet in the BOM) — factual, not a verdict.
- `CORPUS.md` — D360 track status flipped from "expected" to **opened**
  (its first device). `framework/README.md` — new Device-design row +
  intro (19 → **20** concept files; new D360 batch).
- `vocabulary.md` — +10 terms in a new **Device design (D360)** section
  (Harmonic Resonant Engine, Atla-Tane engine, nested Platonic shells,
  geometric-cavity resonator, core/water cell, quartz core,
  double-terminated crystal, piezoelectric transduction, conductive
  mount/bias excitation, 12-emitter ring). Lexicon ~128 → ~138 terms.
- `rasa.json` 0.8.0 (13 sources in `rasa.sources[]`; note updated).
  New framework + source files are covered by the existing
  `content/framework/` and `content/reference/` manifest entries —
  `check-manifest` GREEN (53 files). READMEs re-synced. PHILOSOPHY
  unchanged (the document is a device-design application, not new
  founding theory).

## 0.7.0 — 2026-07-06

### The S360 system-design layer opens: the Harmonic Beacon/Receiver

One source registered — **`s360-beacon-receiver-2025-09-09`** (*S360:
Harmonic Beacon/Receiver — Specs*, CKR, v2.0 hardware draft,
2025-09-09) — the **first S360-track document**. The `.docx` is
committed to `content/reference/sources/` (first-party; the two 3D
Link-Calculator renders live inside it, the source of record).

- `framework/beacon-receiver.md` — **NEW (System design, S360)**: the
  Harmonic Beacon (TX) / Receiver (RX) — a Wardenclyffe-style two-node
  resonant tower system (TX 18 m mast + RX 3 m mast, sited 20 m apart).
  Carried in **both registers** per the two-register rule:
  - *Interpretive* — the geometry as harmonic grammar: the **divisor-12
    motif** (12-toroid crown, 12 helix turns, 12 radials = 360/12), the
    slow-wave helix as spiral, the sacred shell (merkaba + dodecahedron)
    and buried mesh cavity as geometric cavities / Platonic resonators,
    the context torus as revolution form — cross-linked to
    `sacred-geometry.md`, `spirals-vortices.md`, `civilization-grid.md`.
  - *Rigorous* — the full ERS: TX/RX mechanical dimension tables,
    electrical/materials/grounding, requirements (FR/PR), V&V,
    deliverables, change control; plus the **Link-Calculator
    characterization** recorded as source data (λ = 750 m /
    λ/4 = 187.5 m; f = 50 kHz → λ ≈ 5995.85 m; L1 = 7.34 µH,
    L2 = 5.44 µH; R2 = 0.030 Ω, Q2 = 57.5; A_ax = 0.858; **k ≈ 2×10⁻⁵**;
    **η_max ≈ 0.00%**; P_tx = 100 W), connected to the corpus's
    coupling-κ / Alignment-Index framing (`resonant-energy.md` §3, §8).
  - A **§8 "design surface"** records what the ERS leaves open
    (operating frequency not fixed in the body; resonance behaviour
    unspecified/untested; the near-zero reported link coupling; the
    sacred-metal ↔ RF register interaction at the crown) — factual
    design-open items, not a verdict.
- `CORPUS.md` — S360 track status flipped from "expected" to **opened**
  (its first system). `framework/README.md` — new System-design row +
  intro (18 → **19** concept files; new S360 batch).
- `vocabulary.md` — +12 terms in a new **System design (S360)** section
  (Harmonic Beacon/Receiver, Wardenclyffe lineage, crown ring, context
  torus, sacred shell, slow-wave helix, radial ground array,
  subterranean cavity, link coupling k, η_max, axial ratio A_ax).
  Lexicon ~116 → ~128 terms.
- `rasa.json` 0.7.0 (12 sources in `rasa.sources[]`; note updated).
  New framework + source files are covered by the existing
  `content/framework/` and `content/reference/` manifest entries —
  `check-manifest` GREEN (51 files). Root `README.md` re-synced to the
  combined tree (had lagged at 9 sources / eighteen files). PHILOSOPHY
  unchanged (the document is a system-design application, not new
  founding theory).

*(Rebased onto v0.6.0 — the Base-60 Harmonic Table + Hemi-Sync
Frequencies release from a parallel session — so this lands as a clean
v0.5.1 → v0.6.0 → v0.7.0 line.)*

## 0.6.0 — 2026-07-03

### Two sources ingested: Base-60 Harmonic Table (B360) + Hemi-Sync Frequencies (A360 Domain IV)

Two documents brought in per the ingestion protocol — both **already
anticipated** by the corpus map (Appendix B and Domain IV ch. 23).

**`base60-table-2026-07-03` — Base-60 Harmonic Table** (B360; the
book's Appendix B, in literal form):

- `tables/base-60-harmonic-table.md` — **NEW**: the selection rule
  enumerated across one base-60 cycle. All 60 digits, each at angle
  6°×digit, marked allowed (⟺ digit divides 360) or forbidden, with
  symbolic meaning, resonance grade, and generated `n`-gon. Verified:
  the 18 allowed digits = D₃₆₀ ∩ [1,59] (the other six divisors of 360,
  60…360, live beyond one base-60 digit). Primary {1,2,3,4,6,12,24,36}
  / Secondary {5,8,9,10,15,18,20,30,40,45} grades recorded verbatim —
  **the grading criterion is unstated in the source** (flagged, not
  invented; the "5-free" hypothesis fails since 8,9,18 are 5-free yet
  Secondary).
- `tables/README.md` — row added; Appendix-B divisor core marked
  covered. `framework/harmonic-law.md` §2 — cross-link to the table.

**`hemi-sync-2026-07-03` — Hemi-Sync Frequencies** (A360 Domain IV
ch. 23 + Appendix D; the corpus's **first hands-on protocol
document** — AI-assisted working material):

- `framework/living-substrate.md` — §2 expanded into "The biofield and
  brain harmonics": the **D₆₀ menu** (divisors of 60; in-band 1–30 Hz)
  with EEG-band mapping, the **7.83 Hz Schumann Earth-lock** channel
  (+ 3.915/15.66 sub·multiples), and the **γ(w) = A_coh/A_total**
  water-coherence meter (the biological face of the Alignment Index).
  New §5 "Entrainment protocols and the field method": D₆₀-ladder
  protocols + a room/group field method (candidate set = D₃₆₀∩[1,30] +
  7.83; scan → z-score → geometry-lock; cavity-fit f_n ~ n·v/L;
  external forcing S(x)). The document's own wellness guardrails are
  carried verbatim in spirit ("coherence hygiene, not medicine").
- `framework/phase-mechanics.md` §4 — N_context(t) now cites the
  entrainment worked example.

**Corpus + manifest:**

- `CORPUS.md` — track status (A360 gains its first practical document;
  B360 gains the harmonic table) + the Appendix-B/D coverage note.
- `vocabulary.md` — +5 terms (D₆₀; Base-60 Harmonic Table;
  Primary/Secondary resonance; Schumann/Earth-lock; γ(w)); **Neural
  harmonics** and **Hemi-Sync/D₆₀** deepened. ~110 → ~116.
- Source documents committed to `content/reference/sources/`
  (first-party working material): `Base-60-Harmonic-Table.xlsx`,
  `Hemi-Sync-Frequencies.docx`. SOURCES.md +2 entries; rasa.json
  0.5.1 → 0.6.0, +2 `rasa.sources`.
- `bin/check-manifest` GREEN.

Note: "Hemi-Sync" is used colloquially for binaural beats (the mark is
The Monroe Institute's); no third-party content is reproduced.

## 0.5.1 — 2026-07-02

### Doc-sync housekeeping (patch)

No content changes. Brought the repo-level docs current to the
18-file / 9-source state they had lagged behind:

- `README.md` — version/status header (was still describing v0.2.0);
  core table now lists CORPUS.md, the full 18-file framework
  (founding + corpus + formal + research-math layers), `tables/`, the
  two-register rule, and 9 sources.
- `CLAUDE.md` — layout section (thirteen → eighteen concept files;
  research-math layer + two-register pointer); version-discipline
  section now records the full v0.1.0 → v0.5.0 arc.
- `content/README.md` — framework count (thirteen → eighteen).

## 0.5.0 — 2026-07-02

### The research-mathematics layer (B360): operator system + spectral triple + flavor paper

Three sources registered — the corpus's rigorous math arriving:
**`alignment-math-prompt-2026-07-02`** (Alignment-Math GPT Prompt v2 —
an AI-session system prompt in form, the operator axioms in content),
**`flavor-mixing-2026-07-02`** (*On the Limits of Spectral Geometry in
Determining Flavor Mixing* — a formal research paper; repo
`ChazzCoin/Yukawa-Emergence`), **`spectral-triple-notebook-2026-07-02`**
(The Complete Spectral Triple Notebook — dialogue-format working
notebook, recorded as such).

- `framework/operator-system.md` — **NEW**: the Universal Alignment
  System (Alignment-Math v2) — six core operators
  𝒪_univ = {G,M,A,L,D,B}; admissibility (Alignment − Loss − Boundary
  Coherence = Stable Manifestation); the alignment functionals
  (Procrustes/commutator forms) + the Reality Functional
  𝓕 = 𝓔 + λL; the Triadic Closure Law "made mathematically correct"
  (n-sector → n-simplex); the embedding orientation search algorithm;
  spectral selection Ψ = Σ_{n∈σ(H)}aₙe^{iλₙx} with triadic closure
  {λ,2λ,3λ} ⊂ σ(H); **the Master Law: Truth = argmin_R 𝓕(R)** and the
  meta-rule "never mysticism or numerology."
- `framework/spectral-triple.md` — **NEW**: the Alignment Spectral
  Triple — A_geom = Alg(Ĉ₃₆₀,B̂_N,P̂_φ) ⊗ ℂ³, D = Φ̂⊗1 + γ⊗D_F with
  (D_F)_ij = κ^{|nᵢ−nⱼ|}, κ ≈ 0.24, flavor points {1,2,5}; **all ten
  Connes axioms verified (KO-dimension 1)**; inner fluctuations →
  gauge + Higgs ([D_F,A_F]); **emergent SU(3)_A×SU(2)_A×U(1)_A from
  the 2-3-5 divisor lattice** with geometric couplings (g ≈ 0.204;
  divisor-class unification 12:1:6); the complete A-SM Lagrangian +
  extended spectral action; Higgs potential/VEV in closed κ-form;
  hierarchical masses + mixing (θ₁₂ ≈ κ/2, θ₂₃ ~ κ³, θ₁₃ ~ κ⁴) + CP
  phase; RG stability (κ geometric; λ > 0 at UV; Λ ∝ 360/R); the
  chiral ℂ⊕ℍ⊕M₃(ℂ) extension (H_F dim 18); the honest SM-NCG
  comparison table; the publication strategy.
- `framework/flavor-alignment.md` — **NEW**: the flavor-mixing paper —
  Theorem 1 (residual SO(2) orientation obstruction = the geometric
  origin of undetermined θ₂₃), Theorem 2 (A = αH_e + βH_ν is the
  unique minimal NCG-admissible resolver), Theorem 3 (the commutator
  alignment-energy functional has a unique global minimum fixing θ₂₃ —
  near-maximal, within 1σ of NuFIT 5.2); stability results (masses,
  θ₁₂/θ₁₃, CKM, Jarlskog untouched); masses-from-spectra /
  mixing-from-orientation; completion-not-extension of NCG.
- **The two-register rule codified** (CORPUS.md + PHILOSOPHY): the
  corpus itself declares rigorous vs interpretive registers ("a
  reviewer will reject… metaphysical alignment language — these go in
  a separate interpretive appendix, not the main math"). Both canon;
  sessions must not flatten one into the other. Succession notes added
  to `harmonic-law.md` §3 and `selection-rule.md` (D₃₆₀ → σ(H) in v2;
  D₃₆₀ kept load-bearing in the spectral triple).
- `vocabulary.md` — +16 research-math terms (six operators, alignment/
  reality functionals, Master Law, spectral selection, Alignment
  Spectral Triple, divisor projectors, flavor points/κ, A-SM,
  divisor-class unification, orientation obstruction,
  spectra-vs-orientation, two-register rule…). Framework 15 → **18**
  concept files.
- `rasa.json` 0.5.0 (9 sources). `check-manifest` GREEN (46 files).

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

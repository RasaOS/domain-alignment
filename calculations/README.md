# calculations/ — the lab notebook

Every piece of math, numerical work, or scripted calculation done for
this domain gets a **topic folder** here: the record, the exact script,
and the captured run — so any result in the corpus can be traced to the
code and numbers that produced it, and re-run years later.

Repo-side only (not installed to consumers; outside the `content/`
manifest — like `reference/`). The discipline is enforced by the
**`/calc` skill** (`content/skills/calc/SKILL.md`).

```
calculations/
  README.md                 <- this ledger (index + contract)
  TEMPLATE.md               <- copy-me topic record
  requirements.txt          <- shared deps for the suite
  <topic-slug>/
    README.md               <- the record: stamped metadata + narrative
    <script>.py             <- the exact code that produced the numbers
    run-YYYY-MM-DD.txt      <- captured output, env-stamped
```

## The contract (how a calculation gets logged)

1. **One topic = one question.** Name the folder a short kebab-case
   slug of the question (`projected-schrodinger`), not of the method.
2. **Copy `TEMPLATE.md`** to `<topic>/README.md` and fill **every**
   metadata field — date, session, version-context, scripts, runs,
   ground truth, verdict. An unfilled field is a hole in provenance.
3. **Commit the script beside it** — the exact code that produced the
   numbers, runnable as-is (no scratchpad paths, no absolute paths).
4. **Capture the run.** Prepend the env stamp (date · corpus version ·
   session branch · python/numpy/scipy versions · command), save as
   `run-YYYY-MM-DD.txt`, commit it. The record quotes key numbers; the
   capture holds them all.
5. **Validate before interpreting.** A solver must reproduce a *known*
   answer (closed form, scipy special functions, a theorem) before its
   novel numbers mean anything. The record's Ground-truth field says
   what anchored it.
6. **Add the index row** below (newest first).
7. **If the result touches canon** — a new equation, a re-statused row,
   a ruling — follow the normal ingestion protocol (`CLAUDE.md`):
   EQUATIONS.md row, source record if it's a ruling, CHANGELOG, version
   bump. Link record ↔ canon both ways.
8. **Versioning:** a calculation alone does not bump the Element
   version (it is lab provenance, like `reference/`); the canon changes
   it motivates do.

## Index

| Topic | Date | Status | Question | Verdict |
|---|---|---|---|---|
| [flavor-transport](flavor-transport/README.md) | 2026-07-19 | complete | Does the 1-3-7 "transport layer" explain the flavor problem — the bridge triad-open=degenerate=neutrinos, triad-closed=pinned=charged leptons, 7-region=transport seam giving θ₂₃/PMNS/hierarchy? | **BRIDGE FALSIFIED — all five gates fail.** (E) triad-open≠degenerate (r=+0.30 wrong sign; degeneracy tracks non-abelian Aut, r=+0.84, both-ways counterexamples). (F) {1,2,5} is itself triad-OPEN (0/3) and D_F shows no natural μ-τ degeneracy (gaps ≈κ=0.24 — the 2D-∝I block is imposed). (G) the alignment functional does **not** predict near-maximal θ₂₃: literal premise → flat (permits all); any slope → argmin co-diagonalizes → θ₂₃→0 (4000-draw mean 0°), θ* inherited 1:1 from φ_e. **Flagged flavor-alignment.md §4/Thm 3 as internally inconsistent** (argmin = zero mixing, contradicting its "near-maximal" claim) → a code audit of `Yukawa-Emergence` (`CODE-AUDIT.md`) confirmed θ₂₃ is fixed by scoring against the measured 45°/49°, not derived → **§4 corrected in v0.20.1** (fit construction; Thm 1–2 intact). (H) κ-hop mass operator can't make even one PMNS-sized angle (max folded θ₁₃=0.046° vs 8.6°). (I) 7-region is an isomorphic copy of the bulk (f_triad 0.500=0.500); interface is all of D(360), min cut=24 not the mod-9 layer (bypass 2→14). 1-3-7 is a real parallel realm (per triad-first-tests) but **not** a transport layer that explains flavor. |
| [triad-first-tests](triad-first-tests/README.md) | 2026-07-19 | complete | Do the candidate realm triads — 2-3-5, 3-6-9, 1-3-7 — pass first falsifiable tests (structure, conservation, composition, mod-9)? | No triad survives naively; each resolves sharper: 2-3-5 = the enclosing realm (exact su(2) 5-fiber; stable core = exactly D(60)); 3-6-9 = not a realm but the ℤ₉ zero-divisor backbone + the only exactly-conserved mask (as mod-3) + the shared mod-9 interface layer; 1-3-7 = a genuine parallel realm (63; own su(2) 7-fiber; interfaces at D(9), lcm 2520) that the triadic stability law categorically forbids (odd modulus, 0/6). **Canon flags:** [T₂,T₃] = 0 exactly (spectral-triple §4's SU(3)_A seed refuted; closure = su(2)⊕sp(2) dim 13); σ₃ sign flipped. **Code audit (`CODE-AUDIT.md`) corroborates:** the repo never builds T_p or emergent SU(3) — divisor operators are diagonal projectors (commute), flavor algebra is *"commutative … no explicit SU(3) yet,"* only hardcoded Gell-Mann present. **§4 corrected in v0.20.2** (U(1)_A+SU(2)_A derived exactly; SU(3)_A aspirational/not-derived; σ₃ orientation fixed; 12:1:6 couplings flagged conditional; ten axioms untouched). |
| [space-from-triple](space-from-triple/README.md) | 2026-07-19 | complete | Does the divisor-circle spectral triple reconstruct the circle metric, and is the finest length R/360 (= 1/Λ)? | Triple reconstructs the circle (Connes distance = geodesic to 3×10⁻⁸); ds = Φ̂⁻¹ finest quantum = R/360 = 1/Λ, matching the registered Λ ∝ 360/R. **Correction:** R/360 is the line-element *quantum*, not a point-distance floor (band-limited algebra resolves finely; the ∼π/N floor needs the operator-system truncation, not computed). |
| [protected-closure](protected-closure/README.md) | 2026-07-18 | complete | Is Q_top (Law 6's Hopf-type invariant) nonzero only for linked configurations — Q_top ≠ 0 ⟺ at least dyadic? | Confirmed: linking is a quantized integer, 0 for single/unlinked loops, nonzero only when threaded; the Hopf invariant with the corpus 1/16π² prefactor reproduces it. **Motivates the proposed Law of Protected Closure (draft, ingestion pending).** |
| [emergence-stress-test](emergence-stress-test/README.md) | 2026-07-14 | complete | Can the selection-rule projector hold up against known mathematics — and which allowed sets survive? | Machinery PASSes (interlacing, convergence, conservation); hard D₃₆₀ fails every content test; emergent (contextual/symmetry) sets pass. **Evidence for the v0.17.0 emergence pivot.** |
| [projected-schrodinger](projected-schrodinger/README.md) | 2026-07-14 | complete | What does `i∂ₜΨ = P_D Ĥ P_D Ψ` do to a known problem (ring / pendulum)? | Well-defined spectral truncation: ground state lifts 0→1, forbidden momenta deleted, Mathieu levels shift by definite amounts, soft rule decays forbidden modes. |

## Running

```
pip install -r calculations/requirements.txt
python3 calculations/<topic>/<script>.py
```

# Canon proposals from R1 (θ₂₃ obstruction) — for Chazz's ruling

Status: PROPOSALS ONLY. Nothing here has entered `content/framework/`, `content/EQUATIONS.md` or
the corpus ledger (RasaOS/corpus-alignment `data/sources/SOURCES.md`). Chazz rules on each item; the scribe lands only what he rules, quoting him.
Finding of R1: every candidate source of the external operator Q fails criterion (b) — none is oriented by data
other than θ₂₃. Lab trail: `calculations/theta23-*/` on branch `crew/flavor-obstruction-lab`.

## 1. Register paper v2 as a source

`theta23_obstruction_paper.tex` (the no-go draft, "On the Limits of Spectral Geometry in Determining Flavor
Mixing", v2; untracked in the Flavor repo) supersedes the registered v1 docx. Proposal: add a SOURCES.md entry with
the next key per the ingestion protocol and commit the normalized-name source beside it. Its verifier
`verify_theta23_obstruction.py` is already gated in `calculations/theta23-premise-check/` (byte-identical copy;
`run-2026-10-23.txt`, closed forms to < 1e-12). Note from the lab: the verifier's Prop-1 loop never uses t
(vacuous check), recorded in that topic.

## 2. Candidate canon entries (each traces to a committed capture)

**2a. The premise result.** Trace: `calculations/theta23-premise-check/` — `run-2026-10-23.txt`,
`run-2026-10-23-validate.txt`, `run-2026-10-23-crosscheck.txt`, `run-2026-10-23-challenge.txt`.
Proposed wording: "In the data the degenerate plane is not the μ–τ plane: the near-flat pair is the solar pair,
whose free rotation is θ₁₂; the rotations that move θ₂₃ need ν₃ degenerate with a solar state, which ΛCDM
cosmology does not allow."

**2b. The E-restriction of the no-go.** Trace: `calculations/theta23-premise-check/run-2026-10-23-crosscheck.txt`
and `run-2026-10-23-challenge.txt`; `calculations/theta23-harmonic-label/run-2026-10-23-t3.txt` (e-row term);
`calculations/theta23-fourth-direction/run-2026-10-23-t4.txt` (C4 scope).
Proposed wording: "The obstruction and the single-invariant theorem hold for functionals of the pair restricted to
the degenerate plane; on the full three-flavor space the commutator norm carries a second orientation, set by the
electron row."

**2c. Per-candidate fails-(b) results.** Trace, one topic each:
- RG running — `calculations/theta23-rg-running/` (`run-2026-10-23.txt`, `run-2026-10-23-validate.txt`)
- Majorana phase / μ–τ reflection — `calculations/theta23-majorana-phase/` (`run-2026-10-23-t2.txt`,
  `run-2026-10-23-t2-validate.txt`, `run-2026-10-23-eta-jtau.txt`)
- harmonic labels — `calculations/theta23-harmonic-label/` (`run-2026-10-23-t3.txt`, `-t3-validate.txt`,
  `-t3-signed.txt`, `-t3-qnull.txt`, `-t3-jarlskog.txt`)
- harmonic frame — `calculations/theta23-harmonic-frame/` (`run-2026-10-23-t3b.txt`, `-t3b-validate.txt`,
  `-t3b-le.txt`, `-pattern.txt`)
- fourth direction (3+1) — `calculations/theta23-fourth-direction/` (`run-2026-10-23-t4.txt`,
  `-t4-validate.txt`, `-eta.txt`)
Proposed wording: "Scale, Majorana phase, harmonic label, harmonic frame and a fourth direction each can orient the
degenerate plane, but none is oriented by data other than θ₂₃: the orientation always enters as a choice."

## 3. Open canon questions (logged in the records)

1. Which harmonic labels do e, μ, τ carry? (`theta23-harmonic-label`)
2. Does the theory fix a harmonic frame relative to flavor? (`theta23-harmonic-frame`)
3. Does the theory define H_e on a sterile direction (x)? (`theta23-fourth-direction`)
4. Q-η, narrowed: the 3+1 half is closed — η = 2(1 − √(1 − |u4|²))|u4⟩⟨u4| is rank one along u4 and its frame on E
   is the frame already scored (`theta23-fourth-direction/run-2026-10-23-eta.txt`). Remaining: is a rank > 1 seesaw η
   in the relational class?

## 4. From the paper crew: Theorem 2 of v1 is false as stated

`content/framework/flavor-alignment.md` §3 (line 53) distills v1's Theorem 2: uniqueness of A = αH_e + βH_ν.
Counterexample (paper crew): A = H_e² is Hermitian, built from H_e alone, and generically non-degenerate on E. v2
states the class as a definition instead. Trace: the paper crew's audit, not a lab capture — no
`calculations/` topic checks it yet; the lab can add a one-line numerical check on request.
Proposed disposition: restate §3 as v2 does (the linear pencil as the defined class), keeping Theorem 1 intact.

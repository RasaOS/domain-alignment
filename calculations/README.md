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
| [refresh-rate-ladder](refresh-rate-ladder/README.md) | 2026-07-25 | complete | Is every refresh rate a Compton clock ω_C=mc²/ℏ, with the Planck frequency as the ceiling? | Yes: h,c are the converters, MASS the dial; 1/t_P = m_P c²/ℏ = Compton clock of the Planck mass (rel 0.0), the ceiling (ƛ_C=ℓ_P, r_s=2ℓ_P at m_P — the black-hole edge). h,c alone can't make a rate; +mass→per-particle, +G→ceiling. Standard physics assembled; substrate framing is the lens. |
| [loss-vs-proper-time](loss-vs-proper-time/README.md) | 2026-07-24 | complete | With L = energy loss, does loss accumulate ∝ proper time in a dissipative context? | **POSITIVE (weak).** Driven damped resonator: loss linear in cycle count (dL/dN=2πE/Q, matched 2e-5, R²=0.99999) → dτ∝dL contextually, slope context-set. Lossless limit ages at ZERO loss; does NOT resurrect the fundamental claim. Q-factor bookkeeping. Adversarially reviewed (holds). |
| [clock-entropy-bound](clock-entropy-bound/README.md) | 2026-07-24 | complete | Does counting proper time necessarily cost entropy (the dτ∝dL entropy half)? | **NEGATIVE.** TUR math correct (MC to 1.8e-3) but floors clock PRECISION (v²/D), not proper time (entropy/tick σ/v=ln r→0); the coherent Compton clock counts proper time at ZERO entropy. Candidate ruled out; **dτ∝dL entropy half stays OPEN.** Caught by adversarial verify (4 agents). |
| [cl3-1-signature](cl3-1-signature/README.md) | 2026-07-24 | complete | Does promoting the triadic-closure element to a 4th dimension force the Lorentzian signature? | FORCED, given one demand: Cl(3,0) [3D space] = even part of Cl(1,3) [spacetime]; σ_k=γ_kγ0 give Euclidean 3-space ONLY for opposite (Lorentzian) 4D signatures, not Euclidean Cl(4,0). **Derives the 3+1 split; doesn't prove physical spacetime realizes it.** |
| [causal-invariance](causal-invariance/README.md) | 2026-07-24 | complete | Is the selection rule causal-invariant — does the selection projector commute with boosts, not just H? | Only if it selects by a boost-invariant (Casimir) label like m² (leak 0 under boost). Spatial/\|k\| selection (the D₃₆₀ kind) satisfies [P,H]=0 but leaks 0.55 under boost. **[P,H]=0 necessary, not sufficient → strengthen to [P,Poincaré]=0; supports the v0.17.0 pivot.** |
| [compton-clock](compton-clock/README.md) | 2026-07-24 | complete | Is a massive particle a standing wave "ticking" at a harmonic fixed by c, and what is that frequency for real particles? | Rest mass IS an oscillation, f_C = m c²/h — reproduces CODATA Compton wavelengths to ~1e-12; electron clock 1.236e20 Hz, proton 2.269e23 Hz. Standard de Broglie/Dirac; makes the standing-wave picture of matter quantitative. **Consistency ledger, not a differential test.** |
| [trapped-light-mass](trapped-light-mass/README.md) | 2026-07-24 | complete | Does confined / standing-wave light have rest mass, so "fermion = light tied into a standing wave" is SR-consistent? | Yes: two photons at angle θ have invariant mass 2E·sin(θ/2)/c² — 0 co-propagating, 2E/c² counter-propagating (boost-invariant to 1e-14). Standing wave = mass. **Consistency ledger.** |
| [proper-time-as-action](proper-time-as-action/README.md) | 2026-07-24 | complete | Is proper time the accumulated action / internal phase (the dτ ∝ dL anchor)? | Rigorous: dτ ∝ dS_action and dτ ∝ d(internal phase = ω_C τ); photon → 0. NOT shown: dτ ∝ d(entropy) — action is reversible, loss has an arrow. **Pins the rigorous half of dτ∝dL; entropy half still owed.** |
| [relativistic-rocket](relativistic-rocket/README.md) | 2026-07-24 | complete | Under constant thrust, is the approach to c exponential in the traveler's own time? | Yes and exactly: rapidity φ=aτ/c linear, but γ→½e^φ exponential; gap to c ~2e^{-2φ}; 1 g e-folds every 0.969 yr. Standard SR. **Consistency ledger.** |
| [gravitational-clock](gravitational-clock/README.md) | 2026-07-24 | complete | How does "1 hr = 10 yr" near a black hole work, and can you fly out quickly? | Dilation ratio 87,660 = 1.65 m above Sgr A*'s horizon; fly-out at 0.99995c = 5.22 weeks of your life for a 10-yr-destination trip. Proper time = path length. Standard GR/SR. **Consistency ledger.** |
| [planck-refresh-rate](planck-refresh-rate/README.md) | 2026-07-24 | complete | If c = one cell per tick, what refresh rate, and does a fixed position-space tick survive Lorentz bounds? | c = ℓ_P/t_P → 1.855e43 Hz (trivial). Real content is observational: a naive Planck-scale spatial lattice is DISFAVORED by Fermi-LAT LIV bounds → tick must be gauge or mode-space. **Differential-test seam, left open.** |
| [cl3-signature](cl3-signature/README.md) | 2026-07-24 | complete | Does triadic closure of 3 dims (Cl(3,0)) give a 4th element with time-like signature? | EXACT: pseudoscalar I=e1e2e3 has I²=−1 (central); even subalgebra ≅ ℍ (dim 4); cross product = I·wedge. NOT shown: that this −1 IS physical time / explains Lorentzian signature. **Rigorous algebra, exploratory physics.** |
| [emergence-stress-test](emergence-stress-test/README.md) | 2026-07-14 | complete | Can the selection-rule projector hold up against known mathematics — and which allowed sets survive? | Machinery PASSes (interlacing, convergence, conservation); hard D₃₆₀ fails every content test; emergent (contextual/symmetry) sets pass. **Evidence for the v0.17.0 emergence pivot.** |
| [projected-schrodinger](projected-schrodinger/README.md) | 2026-07-14 | complete | What does `i∂ₜΨ = P_D Ĥ P_D Ψ` do to a known problem (ring / pendulum)? | Well-defined spectral truncation: ground state lifts 0→1, forbidden momenta deleted, Mathieu levels shift by definite amounts, soft rule decays forbidden modes. |

## Running

```
pip install -r calculations/requirements.txt
python3 calculations/<topic>/<script>.py
```

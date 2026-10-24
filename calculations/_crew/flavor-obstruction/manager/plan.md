# Manager plan — R1 (cites files/audit.md)

## The question, made testable

The no-go (paper v2, Cor. external) says θ₂₃ is fixed only by a Hermitian Q on E with
(a) Q|_E ∝̸ 𝟙 and (b) Q's eigen-orientation on E fixed by data other than θ₂₃. R1 asks
whether an *extra orientational dimension* — a direction our 3–4-D description
projects out, so two streams read as one until "scaled" apart — supplies such a Q, and
what it then predicts. Each candidate dimension is one lab topic, run ONE AT A TIME
(the person's "one puzzle at a time" rule), each with its own ground-truth gate, a
null/look-elsewhere control, and a verdict that may be "fails, because". A candidate
PASSES only if it meets (a) AND (b) AND yields a number (or a sign, or a discrete set)
that can be scored against NuFIT without using θ₂₃ as input.

## Candidate dimensions (the battery, in order; stop early only on a confirmed pass)

- **D1 scale** — the paper's own continuation: RG running of the Weinberg operator from
  the seesaw scale to M_Z starting from exact μ–τ degeneracy. Does running generate a Q
  meeting (a)/(b)? What orientation, and what sign/size of θ₂₃ − π/4 vs the measured
  splittings? Gate: Antusch et al. analytic RGEs reproduced numerically.
- **D2 Majorana-phase (complex) dimension** — H_ν = m_ν m_ν† erases the Majorana
  phases; test Q built from m_ν itself (CP parities of the degenerate pair, μ–τ
  reflection). Gate: Harrison–Scott θ₂₃ = 45°, δ = ±90° reproduced; Casas et al.
  degenerate-pair results. Report whether (b) holds only under a symmetry, and what the
  observed 4° deviation then is.
- **D3 frequency/harmonic dimension (the framework's own)** — μ and τ carry distinct
  harmonic labels on the cycle under the sub-cycle law V_m = m·ℤ_N (v0.27.0); the
  harmonic phase operator on E as Q. Discrete angle set predicted? Score vs NuFIT with
  a null over random label assignments (mirror-orientation-null's lesson: define the
  observable with the real H_e, H_ν).
- **D4 fourth generation-space direction** — H_ν⁽⁴⁾ nondegenerate on ℂ⁴, compressed to
  ℂ³ (3+1 sterile structure). Does the compression carry an orientation on E fixed by
  the 4th direction's data? Gate: the standard 3+1 parametrization; sterile bounds.
- **D5 spacetime 4-D (Lorentz) dimension** — lift E's Pauli algebra Cl(3,0) to Cl(1,3)
  (cl3-1-signature); can a 4th-signature element (boost/"frequency direction") give a
  *Hermitian* non-inert Q on E with an externally fixed orientation? Expect Hermiticity
  to be the obstacle; prove or refute.
- **D6 rotational/polarization dimension** — E ⊗ D¹ (rotational-dof-selection); a
  polarization-dependent term as Q; oriented by what?

## Premise checks (first, both children)

Before D1: settle numerically whether the obstruction and the single-invariant theorem
survive realistic θ₁₂, θ₁₃ ≠ 0 (E tilted away from the μ–τ plane; functionals of the
full 3×3 pair), and state the quasi-degeneracy vs Δm²₃₁ / cosmology tension with
numbers. If the premise fails, that IS the first finding and reshapes the battery.

## Who does what

- **alignment-domain** (Domain.Alignment, base `origin/claude/4d-emergent-triadic-closure-2ebb98`):
  the premise check and the battery as `calculations/<topic>/` folders per
  `calculations/README.md` + `/calc` (record, exact script, env-stamped run, ground-truth
  gate first, adversarial re-verification); then the canon disposition: register paper
  v2 as a source, update `flavor-alignment.md` / `EQUATIONS.md` only for what the runs
  establish, no editorializing, version bump only if canon changes. Finish = branch.
- **flavor-code** (Flavor repo, branch from main): copy in and commit the untracked
  drafts + verifier; run the verifier (gate); adversarially audit paper v2's proofs,
  especially the single-invariant theorem's scope (2×2 restriction vs 3×3) and the
  E = μ–τ-plane premise; then, as results arrive from the manager, extend
  `verify_theta23_obstruction.py` with the candidate-Q checks and draft the paper's
  constructive section ("what external input fixes θ₂₃": which candidates meet (a)/(b),
  which do not, and why). Finish = branch.

## Standard every number meets

Ground truth before novel numbers; nulls for every angle match; NuFIT values quoted
with version; no number in prose without a committed run capture; "fails" is a
complete answer when it comes with the reason.

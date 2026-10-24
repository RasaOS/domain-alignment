# Manager audit — R1, the flavor paper problem (cross-repo picture)

Written by the manager lead (~585bd9ed45~Domain_Alignment/dos-1), 2026-10-23, from a
read of both repos. Children cite this; their own audits may be short.

## The two repos

1. **Domain.Alignment** (`~585bd9ed45~Domain_Alignment`) — the canon + the lab notebook.
   - `content/framework/flavor-alignment.md` — distillation of paper v1; §4 corrected
     v0.20.1 (Thm 3 is a fit, not a derivation). `content/EQUATIONS.md` row "Flavor
     alignment" (line ~156) + Reconciliations (~344).
   - `content/reference/sources/SOURCES.md` key `flavor-mixing-2026-07-02` registers
     **paper v1 only** (the docx). Paper v2 (below) is NOT registered.
   - `calculations/` — the lab. Topics that bear on flavor: `flavor-transport`
     (5 gates, bridge falsified; Test G: 𝓔's argmin is θ₂₃→0; `CODE-AUDIT.md`: the
     code scores θ₂₃ against 45°/49°), `triad-first-tests` (+ CODE-AUDIT), `yukawa-hierarchy`
     (κ gives ordering only), `coupling-coincidence`, `dirac-selection`.
   - **Canon fork.** `main` is at CHANGELOG 0.24.0. The newest canon is tag **v0.27.0**
     (the sub-cycle correction: allowed set = V_m = m·ℤ_N, not D_N; author ruling
     2026-08-01 "take the sound law") + 6 later commits, all on
     `origin/claude/4d-emergent-triadic-closure-2ebb98`, **unmerged**. That branch also
     holds ~75 lab topics main lacks, several directly relevant:
     `mirror-breaking-engine` (SSB on the frustrated side is real; O(1) asymmetry =
     the mixing-angle scale → orientation sector, not mass sector),
     `mirror-orientation-null` (no clean signal; a well-posed orientation test needs the
     real H_e, H_ν; only the antisymmetric/CP-odd structure is untested),
     `rotational-dof-selection` (orientation sector under-counted; polarization D^l⊗D^1;
     non-abelian compounding; Berry phase), `ncg-framework-map` (NCG's "higher-than-3D
     Hilbert space" is a dim-96 quantum-number labelling, not a spatial axis),
     `spectral-dimension` (dimension = number of distinct primes; an input),
     `kk-tower-selection` (selection on a frequency/KK dimension is scale-free: fixes
     neither R nor N), `extra-dimensional-gravity`, `prime-dimension-ladder`,
     `cl3-1-signature` + `causal-invariance` (4D: Lorentzian signature forced given one
     demand; [P,H]=0 necessary not sufficient).
     **Decision:** children in this repo base on that branch (newest canon), not main.

2. **Flavor** (`/Users/chazzromeo/rAI/Flavor`, origin = `ChazzCoin/Yukawa-Emergence`) —
   the paper + its code. Last commit 2025-12-28 ("restructuring for submission").
   **Untracked, never committed:** `theta23_obstruction_paper.tex` (2026-07-27),
   `verify_theta23_obstruction.py` (2026-07-27), `limitative_draft.tex` (2026-07-07).
   A crew worktree will NOT contain them — the child must copy them in from the main
   checkout and commit them on its crew branch first.

## The paper, two versions

- **v1** (docx, registered): Thm 1 obstruction (SO(2) in the μ–τ plane when H_ν|_E ∝ 𝟙),
  Thm 2 unique linear relational operator A = αH_e + βH_ν, Thm 3 claimed the
  commutator functional's minimizer fixes θ₂₃ (near-maximal). Thm 3 was an overclaim —
  lab Test G + the code audit → canon corrected v0.20.1.
- **v2** (`theta23_obstruction_paper.tex`, the no-go — supersedes v1, incorporates the
  correction): Prop (obstruction); Lemma (A is *inert* on E: A|_E = αH_e|_E + βλ𝟙 →
  selects θ₂₃ = 0); **Thm single-invariant**: any relational functional of
  (H_e|_E, H_ν(θ)|_E) depends on θ only via Tr(H_e H_ν(θ)) = c + ½δ_eδ_ν cos 2(θ+ψ₀);
  Cor aligned points always stationary; **Thm monotone** → exact alignment {0, π/2};
  **Thm commutator-norm** 𝓔 = ½δ_e²δ_ν² sin²2(θ+ψ₀), stationary set frozen
  {0, π/4, π/2}, π/4 a symmetry-forced maximum; **Cor external**: to select an interior
  θ₂₃ one must add a Hermitian Q on E with (a) Q|_E ∝̸ 𝟙 (non-inert) and (b) Q's
  eigen-orientation on E fixed by data other than θ₂₃ (e.g. Δm² splittings, RG running).
  Discussion concedes the physics (near-maximal θ₂₃ ↔ approximate μ–τ symmetry) is
  standard; the geometric sharpening is the claim. Appendix: the verifier reproduces
  every theorem (NumPy only).

## What is established vs open (honest ledger)

Established (computed, logged): the obstruction is real; every relational functional
of the restricted pair lands on {0, π/4, π/2}; the implementation never derived 49°;
set-level triadic arithmetic does not do orientation physics (flavor-transport);
mirror-SSB produces O(1) asymmetry (the mixing scale) but no clean angle.

Open: **what supplies Q.** That is R1. The person's hypothesis: the obstruction is an
orientation problem *beyond* 3–4 dimensions — the physics needs a 4D (or higher)
embedding in which what looks like one stream in 3D resolves into two separate wave
streams at another scale; "frequency feels like dimensionality more than a rate."

## Premise checks the audit must not skip (found in this read; unverified)

- The paper takes E (the degenerate eigenspace of H_ν) to BE the μ–τ flavor plane. In
  the flavor basis, H_ν = U diag(m²) U†; the 2-3 block is ∝ 𝟙 only if ν_e is an exact
  mass eigenstate (θ₁₂ = θ₁₃ = 0) and m₂ = m₃ (Δm²_atm = 0). Then "R(θ) shifts θ₂₃ but
  leaves θ₁₂, θ₁₃" holds trivially and θ₂₃ is not just undetermined but unobservable.
  A right-rotation inside a tilted degenerate eigenspace (θ₁₂, θ₁₃ ≠ 0) changes
  |U_e3|. The children must settle, numerically, whether the obstruction survives
  realistic θ₁₂, θ₁₃ and whether the single-invariant theorem (proved on the 2×2
  restriction) still holds for functionals of the full 3×3 pair (the e-row rotates at
  frequency 1, not 2).
- The physical regime the paper needs (quasi-degenerate m₂ ≈ m₃) sits against
  Δm²₃₁ ≈ 2.5e-3 eV² and the cosmological Σm_ν bound. State the tension with numbers.
- H_ν = m_ν m_ν† erases the Majorana phases. The no-go is proved on the projected
  (Hermitian) data. Whether a Q built from m_ν itself (CP parities of the degenerate
  pair) meets (a)/(b) is exactly the kind of "hidden dimension" R1 asks about — test it,
  do not assume it.

## Ground-truth anchors available (standard, citable)

Harrison–Scott 2002 μ–τ reflection ⇒ θ₂₃ = 45°, δ = ±90°; Grimus–Lavoura 2004;
Casas–Espinosa–Ibarra–Navarro 1999/2000 (RG with degenerate neutrinos; angles depend on
CP parities); Antusch–Kersten–Lindner–Ratz 2003 (analytic RGEs for the angles);
3+1 sterile parametrization; NuFIT 5.x/6.0 values (θ₂₃ ≈ 49° NO, octant undetermined;
δ ≈ 197° NO / 286° IO); Pauli/Cl(3,0) ⊂ Cl(1,3) (cl3-1-signature); Procesi/Sibirskii
invariants of two 2×2 matrices (Tr A, Tr B, Tr A², Tr B², Tr AB).

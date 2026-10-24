---
topic: theta23-majorana-phase
title: "Is a Q built from m_ν itself (the CP parities / Majorana phases that H_ν = m m† erases) a data-fixed orienting operator for the ν₂–ν₃ pair? (R1-T2, candidate D2)"
question: "Under criteria (a)–(e) of R1-plan with E = ν₂–ν₃ lifted to its data value: is a Q built from m_ν itself (CP parities / Majorana phases) non-inert on E, is its orientation fixed by data other than the mixing angles, does it fix the ε-term's eigenframe, does it beat the null of random complex-symmetric m_ν with the measured masses, and what θ₂₃ − 45° / octant / δ_CP follows? — Gate in item #13, question in item #15."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-3, items #13 gate and #15 T2 question / R1-T2)
authors: [CKR (direction), calculator-3 (implemented)]
status: complete
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [majorana_gate.py, majorana_lib.py, t2_question.py, validate-t2-question.py, eta-jtau-map.py]
runs: [run-2026-10-23.txt, run-2026-10-23-t2.txt, run-2026-10-23-t2-validate.txt, run-2026-10-23-eta-jtau.txt]
requires: [python3, numpy, scipy]
ground-truth: [Grimus–Lavoura hep-ph/0305309 (J. Phys. G 30 (2004) 73): Eqs. (3),(10) the BMV / μ–τ-reflection form S m S = m*; Eq. (8) Takagi diagonalization; Eq. (4) |U_μj| = |U_τj|; Eq. (21) s₂₃ = c₂₃; Eq. (22) s₁₃ cos δ = 0; Eq. (13) S U* = U X with X_jj = ±1 (Majorana phase factors η_j ∈ {1, i}); Eqs. (25)–(27) U_e3 = 0 ⇔ r²s* real; converse after Eq. (22). Harrison–Scott hep-ph/0210197 (PLB 547 (2002) 219): Eq. (1) strong μ–τ universality, Eq. (2) form of U, Eq. (6) J = u₁u₂u₃/2, sec. 2 text θ₂₃ = π/4 and δ = ±π/2, footnote 2 (Majorana case more constraining). Casas–Espinosa–Ibarra–Navarro hep-ph/9910420 (NPB 573 (2000) 652): Eq. (14) RGE for M_ν; Eqs. (15),(16),(17)–(20) RGEs for m_i and U with T_ij = ∇_ij Re P̂_ij + i∇_ij⁻¹ Im P̂_ij + iQ̂_ij; Eqs. (125)–(128) degenerate-pair rotation Γ; Eq. (91) / (116) stable form Re(U'*_3i U'_3j) = 0; Eq. (118) the stable relative Majorana phase in the complex case; Eq. (32) approximate invariant; text p. 8 and p. 25–26 on same vs opposite CP parity]
verdict: "Fails as a data-fixed θ₂₃ mechanism. The reason is criterion (b): θ₂₃ = 45° and δ = ±90° come out of the stated μ–τ reflection input, not data. To reach the NuFIT central values, a reflection-odd breaking of relative size ρ ≈ 0.02–0.13 is required (ΛCDM-allowed Σm_ν), and its orientation is free. All four relayed 3σ θ₂₃ ranges contain 45°, and δ = 270° (−90°) lies inside all four 3σ δ ranges while δ = +90° lies outside all four. So exact reflection is 3σ-consistent for one sign of δ in every variant and excluded for the other. The τ-Yukawa direction m → E m E is the only data-fixed odd direction, and η = J_τ, T1's running integral (run-2026-10-23-eta-jtau.txt). Its octant rule sign(η)·sign(Δm²_atm) is T1's +sign(C)·sign(Δm²_atm), checked at the same point. SM leg: the sign is data-fixed (C = −3/2), and it is the sign NO IC24 and IO need, but |J_τ| = 2.8e-5 is 653–3027× short of the required |η|. MSSM leg: the sign is a model input. Even at tan β = 50 (J_τ = 0.0455) it reaches only 2/24 NO IC19 rows, and it has the wrong sign for NO IC24 and IO. Consistency checks, known: Part 1 (m_ν cuts the degenerate pair's u(2) freedom to o(2); θ₂₃ is stationary at opposite CP parity; consistent with Branco–Rebelo–Silva-Marcos 1999 pp. 2–4, the pair case here; CEIN), valid for ν₂–ν₃ only in the cosmology-excluded degenerate limit; and Parts 2, 3b and 4 (Xing–Zhao review). The Part 3a null gives P(octant) = 0.5 by symmetry, so (d) does not apply: reflection predicts no octant. (e): reflection gives δ = ±90° with the sign free; against the NuFIT 6.0 3σ ranges, −90° is inside and +90° outside in all four variants. The reflection fixes neither the sign nor anything beyond its input, so (b) still fails."
canon: [drew from content/framework/flavor-alignment.md §4 (v0.20.1 restatement) via files/R1-plan.md criteria (T2 = D2); no content/ change]
register: rigorous (numerical reproduction of published theorems and RGEs) for the gate, and for T2 Parts 1, 2 and 4 (exact linear algebra on stated inputs); T2 Part 3 (null, probe) is exploratory in its choice of null distribution and probe direction; the T2 test design (E = ν₂–ν₃ lifted, criteria (a)–(e), the null) is the manager's operationalization in R1-plan.md, not canon
---

# Majorana phases / CP parities as the orienting operator for ν₂–ν₃ (R1-T2): gate and question

## Question

R1-plan T2 (candidate D2). H_ν = m m† erases the CP parities and Majorana
phases of the complex-symmetric m_ν. D2 asks whether a Q built from m_ν
itself, carrying that information, supplies the orientation on E = ν₂–ν₃
(lifted) that the no-go leaves free. The full question is in the frontmatter.
Criteria (a)–(e) and E are those of R1-plan "Reshape after T0" and "E for T1..T6".
The written refutation for the question (R1-plan T2) is: no data-fixed orientation, or no win over the
null of random complex-symmetric m_ν with the measured masses.

**This record is the gate only (item #13).** It reproduces the three literature
results the T2 question stands on. The question itself waits for the lead.

## T2 question — written before the run (item #15, 2026-10-23)

Object: Harrison–Scott μ–τ **reflection** on complex-symmetric m_ν, S m S = m* (GL Eq. 10). This is not the μ–τ
permutation of T1. Seed: θ₂₃ = 45°, δ = ±90°, θ₁₃ free at its data value. E = ν₂–ν₃ lifted to data; the
obstruction is its ε → 0 limit, stated as such. Inputs allowed: masses, Δm², θ₁₂, θ₁₃.
NuFIT 6.0 central values (relayed): NO IC19 θ₂₃ 48.5 / δ 177; NO IC24 43.3 / 212; IO IC19 48.6 / 285;
IO IC24 47.9 / 274. Copied from the paper crew's transcription `analysis/data/nufit6_central.csv`
(flavor-paper worktree), which also gives θ₁₂, θ₁₃ and Δm² per variant.

Planned parts (`t2_question.py`, capture `run-2026-10-23-t2.txt`):
1. **(a)–(c), ε → 0.** Degenerate pair m₂ = m₃ on the data U.
   - Count the frame freedom left by H_ν ({G ∈ u(3): [G, D²] = 0}) and by m_ν ({G: GᵀD + DG = 0}), degenerate and lifted.
   - Compute dθ₂₃/dφ along the m_ν-allowed direction as a function of the ν₂–ν₃ relative Majorana phase
     (same CP parity ψ = 0, opposite ψ = π, scan).
   - For a reflection-symmetric m, test whether the m_ν-allowed direction preserves the reflection (commutes with
     X = U†SU*) and whether θ₂₃ stays 45° along it.
   - Same for the solar pair (R2a).
2. **(d) required breaking.** For each variant, m_lightest ∈ {0, 0.001, 0.005, 0.01, 0.02, 0.03, 0.05} eV, and CP
   parities (α₂₁, α₃₁) ∈ {0, π}², plus a continuous minimum over α:
   - ρ = min over flavour rephasings of ‖m − S m* S‖ / (2‖m‖), the size of the reflection-odd part;
   - its orientation: the fractions of ‖odd‖² in Im m_ee, Im m_μτ, (m_μμ − m_ττ*), (m_eμ − m_eτ*);
   - its split: ρ with only θ₂₃ at data (δ kept at the nearer of ±90°) vs only δ at data (θ₂₃ kept at 45°).

   Σm_ν is reported per row.
3. **(d) null, (b) orientation.**
   - Null: reflection-symmetric seed (data masses, θ₁₂, θ₁₃; θ₂₃ = 45°; δ = ±90°; each CP-parity pattern) plus a random
     reflection-odd δm of matched norm (ρ = the required ρ at that point). Measure P(measured octant), P(θ₂₃ inside
     the variant's 3σ range), and the distribution of δ.
   - Data-oriented probe: the one data-fixed reflection-odd direction available, the charged-lepton (τ-Yukawa)
     splitting, δm from m → E m E with E = diag(1, 1, e^{−η}) (the exact constant-P flow validated in gate B), η of
     either sign. Measure the θ₂₃ − 45° sign per CP-parity pattern and the |η| that reaches data θ₂₃.
4. **(e)** Anything scorable without θ₂₃ input: δ = ±90° vs data, and the |m_ee| discrete set from trivial CP
   parities. No 0νββ bound has been relayed, so |m_ee| is listed but not scored.

**Refuted if** (R1-plan T2 + criteria): no data-fixed orientation, i.e. θ₂₃ is fixed only by the stated reflection
input and the deviation needs breaking whose orientation is free; or the required breaking is no better placed than
the matched-norm null (octant ~ 50%); or the only data-fixed direction (τ Yukawa) gives a sign set by a free choice
(sign of η / CP parities).

## Method

`majorana_gate.py` (numpy + scipy, deterministic, rng seed 20261023, exit 1 on any failed check).

- **Takagi.** U^T m U = diag(m), m ≥ 0 (GL Eq. 8; CEIN Eq. 1). The columns are eigenvectors of m†m. Each column is
  rephased so that (U^T m U)_jj is real and positive. The masses are non-degenerate except where B2 and B3 set them.
- **PDG extraction.** U = P_ℓ V(θ₁₂,θ₁₃,θ₂₃,δ) diag(1, e^{iα₂₁/2}, e^{iα₃₁/2}). The angles come from the moduli. δ comes
  from J (sign) and |U_μ1|² (cosine). α₂₁ = 2 arg(U_e2 U_e1*) and α₃₁ = 2[arg(U_e3 U_e1*) + δ]. Both are
  rephasing-invariant (row products).
- **Gate A (GL/HS).** 2000 random BMV matrices (GL Eq. 3: a, b real; r, s complex) are Takagi-diagonalized and every
  listed equation is checked. Further checks: the GL Eqs. (25)–(27) equivalence (500 draws each way); the converse
  (θ₂₃ = 45°, δ = ±90° ⇒ Eq. 4); a Majorana-phase direction test; and a negative control. The direction test builds
  m = U* diag(m) U† from PDG U with given (α₂₁, α₃₁, δ) and minimizes ‖S m′ S − m′*‖ over flavour rephasings m′ = D m D.
  A zero residual means some flavour basis has μ–τ reflection symmetry.
- **Gate B (CEIN).** Eq. (14) with constant P and κ_U has the exact solution M(t) = e^{−κ_U t} Eᵀ M₀ E, E = e^{−Pt}.
  - B1: Eqs. (15) and (16) with T from Eqs. (17)–(20) are checked against central finite differences of Takagi(M(t)).
    Inputs: generic complex M₀, generic complex P, real κ_U.
  - B2: exact degeneracy m₁ = m₂. After an infinitesimal run, the Takagi frame is compared with U₀R₁₂(Γ), Γ from
    Eq. (128).
  - B3: P = κ_τ diag(0,0,1) (Eq. 36), run ε_τ = 10⁻³ (Eq. 44; illustrative size). M₀ is built in CEIN's own convention,
    V^T M V = diag(m̃) (Eq. 6), V from Eq. (4) (θ₁ = 45°, θ₂ = 8.5°, θ₃ = 33.7°). The near-degenerate pair has
    m̃_j = m̃_i (1 + 10⁻⁶) e^{iψ} and the third mass is 0.09. Three variants:
    - B3a: real case δ = 0, ψ = 0 (same CP parity) vs ψ = π (opposite), for the ν₁–ν₂ and ν₂–ν₃ pairs.
    - B3b: δ = 60°, ψ from Eq. (118) vs ψ = π.
    - B3c: non-degenerate control, split 0.3.

    "Stable" is gated as perturbative, ε‖T‖ ≪ 1, with the exact result matching first order: the remainder
    |exact − U₀e^{−εT}| is O((ε‖T‖)²). "Unstable" is gated as ε|T_ij| ≫ 1 with a large jump into the stable form.

## Ground truth & validation

All checks pass (`run-2026-10-23.txt`, exit code 0).

| Check (source, eq.) | Result | Tolerance |
|---|---|---|
| GL (10) S m S = m* on the BMV form | 0 | 1e-14 |
| GL (8) Takagi residual / m₃ | 1.9e-13 | 1e-12 |
| GL (4) / HS (1) max \|\|U_μj\|−\|U_τj\|\| | 1.1e-12 | 1e-10 |
| GL (21) max \|θ₂₃ − 45°\| | 1.7e-12° | 1e-8° |
| GL (22) max \|s₁₃ cos δ\|; max \|\|δ\|−90°\| | 2.3e-12; 1.9e-10° | 1e-9; 1e-6° |
| sign sin δ over 2000 draws | +1: 1018, −1: 982 | both occur |
| GL (13) X = U†SU*: off-diagonal; \|X_jj\| = 1 and real | 1.6e-12; 2.6e-14 | 1e-10 |
| HS (6) \|J\| = u₁u₂u₃/2 | 1.2e-16 | 1e-12 |
| PDG Majorana phases α₂₁, α₃₁ distance to {0, π} | 5.9e-12 rad | 1e-6 |
| GL (25)–(27): r²s* real → min_j \|U_ej\|; r²s* complex → min_j \|U_ej\| | 5.6e-13; 1.6e-3 | <1e-10; >1e-6 |
| converse: θ₂₃=45°, δ=±90° → Eq. (4) | 2.2e-16 | 1e-14 |
| direction: α ∈ {0,π}, δ=±90° → rephased S m S = m* residual (max of 4) | 7.4e-10 | 1e-7 |
| direction: α = π/2 or δ = 0 → residual (min of 3) | 2.1e-2 | >1e-4 |
| CEIN (15) d m/dt vs FD (rel) | 1.5e-9 | 1e-7 |
| CEIN (16)+(18) dU/dt = UT vs FD (rel), real κ_U | 1.5e-8 | 1e-6 |
| CEIN (128) Γ predicts the post-running frame; Re P̂′₁₂ = 0 (127) | 6.8e-13 | 1e-6 |
| B3a same parity: ε\|T_ij\| at Λ (min) | 3.9e2 | >10 |
| B3a same parity: jump in \|U_3i\|,\|U_3j\| (min); Re(U′*₃ᵢU′₃ⱼ) at M_Z (max) | 0.305; 2.5e-4 | >1e-2; <1e-3 |
| B3a same parity: Eq. (32) drift / \|U\|² change | 6.2e-3 | <5e-2 |
| B3a opposite parity: Re(U*₃ᵢU₃ⱼ) at Λ; ε‖T‖; remainder/(ε‖T‖)² | 2.8e-17; 7.5e-4; 1.15 | <1e-9; <5e-2; <5 |
| B3b Eq. (118) solves Eq. (116) | 1.4e-16 | 1e-14 |
| B3b ψ from Eq. (118) (−146.34°): ε‖T‖; remainder/(ε‖T‖)² | 8.5e-4; 0.79 | <5e-2; <5 |
| B3b ψ = π at δ = 60°: ε\|T₁₂\| | 1.3e2 | >10 (not stable) |
| B3c control, split 0.3, ψ ∈ {0, 90°, 180°}: remainder/(ε‖T‖)² (max) | 1.30 | <5 |

**First draft run (not captured; the script was revised before the committed run).** The draft failed five
checks. Every failure was a test-construction error, not a disagreement with the papers:
1. GL (25)–(27) was tested on the heaviest Takagi column. GL's "U_e3" is the column with no e-component, and the
   mass ordering is free. Fixed to min_j |U_ej|.
2. CEIN (16) was tested with complex κ_U. In the SM and MSSM κ_U is real (Eqs. 35, 37). The run shows that a complex
   κ_U adds exactly i Im(κ_U)/2 to T_ii: residual 0.48 as printed, 3.0e-7 with the term. This is reported in B1′ and
   not gated.
3. "Opposite parity is stable" was tested at δ = 60°. CEIN state the opposite-sign stability for the real case. In the
   complex case the stable relative phase is Eq. (118). B3b now tests both: ψ = π at δ = 60° is unstable
   (ε|T₁₂| = 128), and the Eq. (118) phase is stable.
4–5. The control and Eq. (32) checks used fixed 1e-3 bounds with no reference to the expected size (ε∇ ≈ 8e-3).
   They were replaced by the second-order remainder test and the dominance ratio above.

## Key results

The gate reproduces, to round-off:
- **GL/HS.** μ–τ reflection on a complex-symmetric Majorana m_ν gives |U_μj| = |U_τj|, θ₂₃ = 45° exactly, and
  δ = ±90° whenever θ₁₃ ≠ 0. Both signs of δ occur, so the symmetry does not pick the sign. The CP-parity matrix is
  X = diag(±1). In the PDG convention α₂₁, α₃₁ ∈ {0, π}. All 8 sign patterns of X occur: (X₁₁,X₂₂,X₃₃) with
  counts 19 / 365 / 478 / 143 / 143 / 457 / 369 / 26 in the capture. Conversely, nontrivial Majorana phases
  (π/2) or δ = 0 leave no flavour basis with S m S = m*: residual ≥ 2.1e-2.
- **CEIN.** The physical-parameter RGEs hold as printed for real κ_U. For a near-degenerate pair:
  - Same CP parity (real case, ψ = 0): ∇_ij is huge and ε|T_ij| ≈ 4–9 × 10². The pair's mixing jumps to the
    stable form Re(U′*₃ᵢU′₃ⱼ) = 0. In the real case one of U′₃ᵢ, U′₃ⱼ → 0 (0.000270 for ν₁–ν₂, 0.000262 for ν₂–ν₃).
  - Opposite CP parity (ψ = π, real case): Re(U*₃ᵢU₃ⱼ) = 0 already, T stays perturbative, and |U₃ᵢ| moves only at
    O(ε).
  - With δ ≠ 0 the stable relative phase is CEIN Eq. (118) (−146.34° at δ = 60°), not π.

## Interpretation

**What the gate shows.** The solver reproduces the three literature results T2 needs:
- the μ–τ-reflection theorem, including its Majorana-phase content (trivial CP parities);
- the CEIN RGEs;
- CEIN's CP-parity / degenerate-pair stability statement, real and complex.

It can therefore be trusted to compute the T2 quantities: Takagi frames, CP parities, Majorana phases, and the
stability of a near-degenerate pair under a perturbation.

**What it does not show.** Nothing yet about the T2 question. The gate does not test whether a Q built from m_ν is
non-inert on E = ν₂–ν₃ (lifted), whether its orientation is data-fixed, or whether it beats the null.
Specific limits:
- μ–τ reflection fixes θ₂₃ = 45° only when stated as the input symmetry. R1-plan counts that as an input, not as data.
- It leaves the sign of δ free.
- The CEIN degenerate-pair result orients a pair only through a perturbation P, here the τ Yukawa. That is the T1
  mechanism. Its use in T2 has to be stated against criterion (b).
- ε_τ = 10⁻³ and the masses in B3 are illustrative, not data.

## T2: method (item #15)

`t2_question.py` (numpy + scipy, rng seed 20261023, exit 1 on a failed check) imports `majorana_lib.py`.
The lib holds the gate's `takagi`, `pdg_params`, `pdg_U` and `bmv` unchanged, plus `refl_rho`, the
rephasing-minimized reflection-odd fraction ρ = min_D ‖(m′ − S m′* S)/2‖ / ‖m‖ with m′ = D m D (24 BFGS starts).
Throughout, m_ν = U* diag(m) U† (GL Eq. 8).

Inputs, all relayed and not fetched here: the NuFIT 6.0 central values (paper-crew `nufit6_central.csv`); the θ₂₃ 3σ
ranges (as quoted in `theta23-rg-running/README.md`); Σm_ν ≤ 0.12 eV.

- **Part 0** re-runs the GL/HS gate checks on the lib. It also checks that ρ = 0 on randomly rephased BMV matrices
  and ρ > 0 on a generic matrix.
- **Part 1** (ε → 0). Data U is NuFIT NO IC19 at m_lightest = 0.01, with the pair made degenerate at its lower mass.
  - Compute the real dimension of {G ∈ u(3): [G, D²] = 0} (H_ν) and of {G: GᵀD + DG = 0} (m_ν), lifted and degenerate.
  - Compute dθ/dφ along the m_ν-allowed direction as a function of the pair's relative Majorana phase ψ.
  - For the reflection seed (θ₂₃ = 45°, δ = +90°), go to the reflection basis, get X = U†SU*, and test whether the
    m_ν-allowed generator G satisfies XG = GX (reflection preserved). Then scan φ ∈ [0, π].
  - Both pairs: ν₂–ν₃ (E) and ν₁–ν₂ (R2a).
- **Part 2.** For each of the four NuFIT variants and m_lightest ∈ {0, …, 0.05} eV:
  - ρ for each trivial CP-parity pattern (α₂₁, α₃₁) ∈ {0, π}²;
  - ρ_min over continuous α (Nelder–Mead);
  - the orientation fractions of the odd part at ρ_min;
  - ρ_θ23: θ₂₃ at data with δ moved to the nearer of ±90°;
  - ρ_δ: δ at data with θ₂₃ = 45°.

  Two consistency checks are gated: ρ at m_lightest = 0 must not depend on the massless state's phase, and
  ρ_min ≤ min over the patterns.
- **Part 3a** (null). Reflection seed (data masses, θ₁₂, θ₁₃; θ₂₃ = 45°; δ = ±90°; four patterns) plus a random odd
  δm with ‖δm‖ = ρ_min‖m‖: 4000 draws per pattern and sign, at m_lightest ∈ {0, 0.01, 0.03}.
- **Part 3b** (probe). Reflection seed → E m E with E = diag(1, 1, e^{−η}) (the gate-B exact constant-P flow, P = τ
  projector). Report the sign of θ₂₃ − 45° for η = ±10⁻⁴, the η that reaches data θ₂₃ (brentq), δ, θ₁₃ and the
  Δm²₂₁/|Δm²_atm| drift there, and |cos| overlap between the probe's odd part and the data's required odd part.
  For IO the Takagi columns are relabelled to (ν₁, ν₂, ν₃).
- **Part 4.** δ = ±90° vs data; |m_ee| for the four trivial patterns.

**Earlier runs of this script (not captured).**
- Run 1 had two defects. IO angles in Parts 3a/3b were mislabelled: `takagi` sorts masses ascending, so the IO
  columns were (ν₃, ν₁, ν₂). A local minimum in `refl_rho` gave IO m_l = 0 ρ(0,0) = 0.156, against 0.0757 for the
  equivalent ρ(0,π). Fixes: relabel IO columns; 24 starts; the two consistency checks above.
- Run 2 had the η-sign selection in Part 3b inverted when sign(dθ₂₃/dη) < 0, so every IO row read "no η reaches
  data". Fixed.

Parts 0–3a of run 2 and of the captured run 3 are byte-identical (diffed). Only run 3 is committed.

## T2: validation

Part 0: all checks pass (`run-2026-10-23-t2.txt`):
- GL Eq. 4: 2.6e-12; Eq. 21: 3.3e-13°; Eq. 22: 3.0e-12; Eq. 13: 4.6e-12;
- Majorana phases: 2.0e-11;
- ρ on rephased BMV: ≤ 1.2e-8; generic matrix: 0.377.

Part 2 consistency checks: ρ at m_l = 0 is independent of the massless phase to 2.6e-15 relative;
max(ρ_min − min rows) = −9.3e-5.

Part 1's dimension counts have closed forms, and the run reproduces them:
- H_ν, degenerate pair: u(2) ⊕ u(1) = 5 (4 inside the block);
- m_ν, degenerate pair: o(2) = 1;
- lifted: 3 (H_ν phases) and 0 (m_ν).

dθ₂₃/dφ = 0.8414·cos(ψ/2) holds row by row (0.5950 at ψ = 90°). There is no external ground truth for Parts 2–3; their
numbers are exact evaluations on the stated inputs (Parts 2, 4) or sampled (Part 3a: 4000 draws per cell, binomial
s.e. ≈ 0.008 per pattern and ≈ 0.003 per cell).

## T2: key results

**Part 1: what m_ν carries on E at ε → 0** (NO IC19 U, m_l = 0.01). *Consistency check, known:* that a degenerate Majorana pair's angle is unphysical at same CP parity and physical at opposite parity is consistent with Branco–Rebelo–Silva-Marcos, "Degenerate and Quasi Degenerate Majorana Neutrinos", PRL 82 (1999) 683, hep-ph/9810328, pp. 2–4. That paper treats three degenerate neutrinos: with the same CP parity U can be rotated away, and with one opposite parity it cannot. Here it is the pair case. The result is also inside the gate (CEIN Eqs. 91/116). The 4 → 1 count is Σn_k² vs Σn_k(n_k−1)/2. For ν₂–ν₃ the degenerate limit is cosmology-excluded: T0 needs Σm_ν ≥ 0.33 eV, and ΛCDM forces ε₂₃ ≥ 0.61–1.37.

| | lifted | degenerate (in pair block) |
|---|---|---|
| H_ν frame freedom | 3 | 5 (4) |
| m_ν frame freedom | 0 | 1 (1) |

| ψ (ν₂–ν₃ relative Majorana phase) | 0 | 90° | 180° | 270° |
|---|---|---|---|---|
| dθ₂₃/dφ (deg/deg) | +0.8414 | +0.5950 | 0.0000 | −0.5950 |
| dθ₁₃/dφ | −0.5538 | −0.3711 | +0.0290 | +0.4121 |
| solar pair: dθ₁₂/dφ (R2a) | +1.0000 | +0.7071 | 0.0000 | −0.7071 |

The H_ν block directions reach |dθ₂₃/dφ| = 0.8414: that is the obstruction.

Reflection seed, degenerate ν₂–ν₃:

| (α₂₁, α₃₁)/π | X diag | ‖XG − GX‖ | max \|θ₂₃ − 45°\| on φ | θ₁₃ range |
|---|---|---|---|---|
| (0,0), (1,1): same ν₂–ν₃ parity | X₂₂ ≠ X₃₃ | 2.00 | 42.17° | 8.52–33.26° |
| (1,0), (0,1): opposite ν₂–ν₃ parity | X₂₂ = X₃₃ | ≤ 2.3e-9 | 2.1e-14° | 0.067–34.62° |

In the solar pair, θ₂₃ − 45° = 0 along the free direction for every pattern, and θ₁₃ is unmoved (8.52°).

**Part 2: the breaking ρ_min needed to reach the NuFIT central values** (consistency check, known: reflection-breaking size and θ₂₃–δ correlations are reviewed in Xing–Zhao, Rep. Prog. Phys. 79 (2016) 076201, arXiv:1512.04207; ΛCDM-allowed rows; the full table is in the capture). All four relayed 3σ θ₂₃ ranges contain 45°, so ρ is a distance to the central values, not a requirement at 3σ.

| variant | m_l = 0 | 0.01 | 0.03 | α* at 0.01 (/π) | dominant odd structure at 0.01 | ρ_θ23 / ρ_δ at 0.01 |
|---|---|---|---|---|---|---|
| NO IC19 (48.5, 177) | 0.1320 | 0.0728 | 0.0342 | (−0.062, −0.044) | m_μμ − m_ττ* 0.84 | 0.0620 / 0.0398 |
| NO IC24 (43.3, 212) | 0.0953 | 0.0451 | 0.0195 | (+0.695, +0.547) | m_μμ − m_ττ* 0.45, Im m_ee 0.20 | 0.0301 / 0.0896 |
| IO IC19 (48.6, 285) | 0.0623 | 0.0545 | (Σ > 0.12) | (−0.977, −0.943) | m_eμ − m_eτ* 0.67 | 0.0528 / 0.0308 |
| IO IC24 (47.9, 274) | 0.0502 | 0.0410 | (Σ > 0.12) | (−0.010, −0.006) | m_μμ − m_ττ* 0.93 | 0.0425 / 0.0083 |

ρ falls with m_lightest in every variant.

**Part 3a: unmatched norm-null; P(octant) = 0.5 is forced by symmetry (δm → −δm).** Only the norm is matched (ρ_req‖m‖); masses, Δm² and θ₁₂ are not re-fit.
- P(measured octant): 0.497–0.509 over all 12 cells, and 0.477–0.518 per pattern and sign.
- P(θ₂₃ in 3σ): 0.960–1.000.
- P(sign cos δ = data): 0.498–0.507.
- P(|δ − δ_data| ≤ 30°): NO 0.006–0.063, IO 0.266–0.302.

**Part 3b: τ-Yukawa probe** (consistency check, known: radiative breaking of μ–τ reflection with the octant set by the running coefficient and the ordering, review: Xing–Zhao, Rep. Prog. Phys. 79 (2016) 076201, arXiv:1512.04207; research paper: Ye-Ling Zhou, "μ–τ reflection symmetry and radiative corrections", arXiv:1409.8600 (2014), on radiative breaking (θ₂₃ off 45° and δ off ±90° at the EW scale, MSSM numerics), as relayed by the manager. The IO Δm²₂₁ inflation is the known quasi-degenerate IO ν₁–ν₂ instability under τ running). sign(θ₂₃ − 45°) = sign(η) in NO and −sign(η) in IO, for all four patterns, both signs of
δ and all m_l, i.e. sign(η)·sign(Δm²_atm). Values at the η that reaches data θ₂₃:

| variant | \|η\| | drift of Δm²₂₁/\|Δm²_atm\| | δ there | θ₁₃ there | overlap with the required odd part |
|---|---|---|---|---|---|
| NO IC19 | 0.038–0.378 | −0.37 to +0.16, except (0,1) at m_l 0.03: +16.9 | 80.4–192.4° (+90° seeds; −90° seeds mirror) | 8.55–18.08° | 0.09–0.96 |
| NO IC24 | 0.018–0.192 | −0.05 to +0.47, except (0,1) at m_l 0.03: +3.11 | 62.3–91.0° (+90° seeds) | 6.53–8.53° | 0.23–0.74 |
| IO | 0.032–0.377 | +1.89 to +22.6 | 49.2–123.7° (+90° seeds) | 8.62–18.10° | 0.59–0.97 |

**Part 4** (consistency check: δ ≈ −90° in IO is the global-fit statement itself, not a test of D2).
- Distance of the data δ from the nearer of ±90°: NO IC19 87°, NO IC24 58°, IO IC19 15°, IO IC24 4°.
- |m_ee| for the trivial patterns at m_l = 0: NO {0.00150, 0.00371} eV; IO {0.0485, 0.0184} eV (IC19). The full grid
  is in the capture; it is not scored, because no 0νββ bound was relayed.

## T2: interpretation

Criteria (a)–(e), E = ν₂–ν₃ lifted, obstruction = its ε → 0 limit:

- **(a) Non-inert: yes, partly — consistency check, known** (consistent with Branco et al. 1999 pp. 2–4, the pair case; CEIN). It holds only in the
  degenerate limit, which for ν₂–ν₃ is cosmology-excluded. At ε → 0, m_ν leaves 1 of the 4 directions H_ν leaves free on the pair (rigorous;
  closed-form count). Whether that one direction moves θ₂₃ depends on the pair's relative Majorana phase:
  0.8414·cos(ψ/2) deg/deg. At opposite CP parity (ψ = π) θ₂₃ is stationary to first order but θ₁₃ still moves
  (+0.029 deg/deg). At the lifted data point m_ν adds only phases (0 vs 3 directions), with no orientation beyond H_ν.
- **(b) Data-fixed orientation: no.** θ₂₃ = 45° and δ = ±90° appear only with the reflection as a stated input.
  - Reaching the central values takes a reflection-odd breaking of ρ ≈ 0.02–0.13. Its orientation (Part 2 fractions)
    and best CP phases α* change from variant to variant. At 3σ, θ₂₃ = 45° is allowed in all four variants, and δ = −90° is
    allowed while δ = +90° is excluded in all four (see (e)).
  - The one data-fixed odd direction is the τ-Yukawa splitting. **η = J_τ**: T1's κ(M_Z) = E κ(M₁) E has
    E = diag(e^{−J_f}), with J_f = ∫C y_f² dt/16π² over the upward range; gate B's E = e^{−Pt} with P = κ_τ diag(0,0,1)
    is the same flow. J_e and J_μ are dropped (J_μ/J_τ = 3.5e-3; d23 changes by 3.5e-3 relative).
    `eta-jtau-map.py` → `run-2026-10-23-eta-jtau.txt` shows the T2 rule sign(η)·sign(Δm²_atm) equals T1's
    +sign(C)·sign(Δm²_atm). Both seeds were tested (T1 permutation, T2 reflection with all patterns and δ = ±90°),
    NO and IO, with the SM and MSSM tan β = 50 J values. **No sign error in either record.**
  - **SM leg:** the sign is data-fixed (C = −3/2). It is the sign NO IC24 and both IO variants need (56 ΛCDM-allowed
    rows), but |J_τ| = 2.80e-5 is 653–3027× smaller than the smallest |η| they require: 0 of 56 reachable.
  - **MSSM leg:** the sign is a model input (C = +1, η > 0); only NO IC19 needs that sign. At tan β = 50
    (J_τ = 4.55e-2, or up to 4.85e-2 with T1's PART 5 inputs) it reaches 2/24 NO IC19 rows; the required |η| is
    0.038–0.378. NO IC24 and IO: 0 reachable (wrong sign).
  - Its overlap with the required breaking is not uniform (0.09–0.97).
  - In IO it reaches data θ₂₃ only by inflating Δm²₂₁/|Δm²_atm| 2.9–23.6 times.
- **(c) ε-term eigenframe.** Under reflection (input), a same-parity degenerate ν₂–ν₃ pair has its frame fixed
  discretely. An opposite-parity pair keeps a free real rotation along which θ₂₃ = 45° exactly while θ₁₃ is free
  (0.067–34.6°). So with opposite parity the reflection protects θ₂₃ but not the frame; with same parity it fixes the
  frame. Both statements are conditional on the input symmetry.
- **(d) Not applicable.** The Part 3a null is an unmatched norm-null, and its P(octant) = 0.5 is forced by the
  symmetry δm → −δm. The validator's alternative distribution gives the same result, confirming that it carries no
  physical information. Reflection predicts no octant, so there is nothing for the null to test.
- **(e) δ = ±90° with free sign, scored against the 3σ δ ranges.** NuFIT 6.0 Table 1 (arXiv:2410.05380v2 p. 6, as printed; relayed by the manager from the paper crew's re-read) gives δ_CP best fit (+1σ/−1σ) | 3σ: NO IC19 w/o SK-atm 177 (+19/−20) | 96→422 (62); IO IC19 285 (+25/−28) | 201→348; NO IC24 with SK-atm 212 (+26/−41) | 124→364 (4); IO IC24 274 (+22/−25) | 201→335. θ₂₃ = 45° is inside all four θ₂₃ ranges.
  δ = 270° (−90°) is inside all four δ ranges; δ = +90° is outside all four. Exact reflection is therefore 3σ-consistent for
  one sign of δ in every variant and excluded for the other. The reflection fixes neither the sign nor anything beyond its
  input, so (b) still fails. The central values' distances from ±90° (IO 4–15°, NO 58–87°) stay as listed. |m_ee| gives a discrete set per CP-parity pattern (listed, not scored).
- **R2a (solar pair):** the same structure. m_ν leaves 1 of 4, with dθ₁₂/dφ = cos(ψ/2). At ψ = π, θ₁₂ is stationary,
  and the free direction leaves θ₂₃ and θ₁₃ unmoved. The m_ν structure acts on the solar pair at least as strongly as
  on the atmospheric one.

**What this does not show.**
- The δ scoring is a 3σ-interval membership test on relayed Table 1 ranges (not fetched here), not a Δχ² at the
  reflection point.
- ρ is one choice of breaking norm (Frobenius, rephasing-minimized).
- The null's Gaussian distribution on the 6-dimensional odd space is one choice, and P(octant) ≈ 0.5 is forced to
  first order by δm → −δm.
- The τ probe is the constant-coupling flow, not full RG with thresholds.
- Majorana phases beyond the four trivial patterns enter only through Part 1's ψ scan and Part 2's continuous minimum.
- No charged-lepton-sector reflection model (GL sec. 3) was built. The probe stands in for the leading m_μ ≠ m_τ effect.

## T2: independent reproduction (validator-2, item #16)

`validate-t2-question.py` → `run-2026-10-23-t2-validate.txt` (exit 0, every check PASS). The script uses its own
code and imports nothing from `majorana_lib.py`. Comparison values are parsed from `run-2026-10-23-t2.txt`
(28 Part 2 rows, 12 Part 3a cells, 96 Part 3b rows).

**Different route.**
- No Takagi: angles come from the eigenvectors of m†m. δ comes from J together with |U_τ1|² (the calculator
  uses |U_μ1|²). Masses are the square roots of the eigenvalues.
- Part 1 dimensions: SVD rank on a Hermitian basis, compared with the closed forms Σn_k² and Σn_k(n_k−1)/2.
- The m_ν-allowed direction is the explicit real rotation U → U R_pair(φ), with the Majorana phases inside U.
- ρ: a vectorized 32³ phase grid plus a Nelder–Mead polish. The α minimum uses a 24×24 grid plus Nelder–Mead
  (the calculator uses BFGS multistart).
- Part 3a uses a **different null distribution**: isotropic Gaussian in the Frobenius metric on an explicit
  orthonormal basis of the 6-dimensional odd space. It keeps the calculator's norm rule ‖δm‖ = ρ_min‖m‖, with
  2000 draws per pattern × δ sign.
- Part 3b uses my own bisection.
- Part 4 uses the closed form |m_ee| = |c₁₂²c₁₃²m₁ + s₁₂²c₁₃²m₂e^{−iα₂₁} + s₁₃²m₃e^{−i(α₃₁−2δ)}|.

**Results.**
- **Part 1.**
  - Dimension counts are 3/5 (H_ν) and 0/1 (m_ν), equal to the closed forms on both pairs.
  - m_ν is invariant along the rotation (3.5e-18 eV).
  - dθ₂₃/dφ = 0.8414·cos(ψ/2) holds to 1.5e-10 over 12 values of ψ. All three derivatives match the capture's
    4 dp at ψ = 0/90/180/270° (≤4.2e-5). This is after aligning the arbitrary generator orientation (−1 relative
    to the calculator's SVD vector).
  - Ground truth: the solar |dθ₁₂/dφ| at ψ = 0 is 1.0000000001 (V R₁₂(φ) = R₂₃R₁₃R₁₂(θ₁₂+φ)). The cos(ψ/2) law
    on the solar pair holds to 9e-11.
  - The law covers θ₂₃ (and θ₁₂ on the solar pair) only. dθ₁₂ and dθ₁₃ on ν₂–ν₃ do not follow it; for example,
    dθ₁₃ at ψ = 180° is +0.0290. The record claims the law only for θ₂₃, so this is consistent.
  - Reflection-seed scan: same parity gives max |θ₂₃ − 45°| = 42.17° and θ₁₃ 8.520–33.260°. Opposite parity
    gives 1.4e-14° and θ₁₃ 0.067–34.617°. Both are identical to the capture.
- **Part 2.**
  - All 112 trivial-pattern ρ values agree to ≤5.0e-5, i.e. the capture's 4 dp.
  - ρ_min, ρ_θ23 and ρ_δ at m_l = 0, 0.01 and 0.03 agree to ≤4.9e-5 in all 12 cells. My minimiser finds no
    lower ρ_min anywhere (>1e-4).
  - α* agrees except at m_l = 0, where the massless state's phase is unphysical.
- **Part 3a.** The null's norm matching was checked in the code and is as stated: δm is rescaled to
  ρ_min‖m‖ in the seed's reflection basis. Under my alternative distribution, P(measured octant) is
  0.497–0.506 in all 12 cells (capture 0.497–0.509); the maximum |P − 0.5| is 0.006 with s.e. 0.004 per cell.
  P(θ₂₃ in 3σ) is 0.960–1.000 and P(sign cos δ = data) is 0.492–0.503. So "octant at chance" does not depend
  on the choice of Gaussian.
- **Part 3b.** All 96 sign pairs agree, and sign(θ₂₃ − 45°) = sign(η)·sign(Δm²_atm) at every row. η matches to
  ≤4.9e-5 and the drift to ≤5.0e-4. The ranges are:
  - NO IC19: |η| 0.038–0.377; NO IC24: 0.018–0.192; IO: 0.032–0.377.
  - IO drift factor 2.9–23.6. NO IC19's outlier drift is +16.91.
- **Part 4.** At m_l = 0, |m_ee| for NO IC19 is {0.00150, 0.00371} eV and for IO IC19 {0.04847, 0.01835} eV.
  The closed form equals the matrix element to 1e-15.

**Verdict reproduced; no mismatch.** My first runs were not captured. They had two defects of my own: degrees per
radian in the Part 1 finite difference, and the η-sign choice in Part 3b (the same slip the calculator documented
for its run 2). Both are fixed in the committed script. Not independently checked: the NuFIT inputs and the 3σ
ranges (relayed, shared), and the odd-structure fractions (not re-run).

## Canon disposition

None. No `content/` change. The gate draws on `content/framework/flavor-alignment.md` §4 (the v0.20.1 restatement)
through `files/R1-plan.md` and does not touch it.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-majorana-phase/majorana_gate.py      # gate (item #13)
python3 calculations/theta23-majorana-phase/t2_question.py       # T2 question (item #15), ~15 min
python3 calculations/theta23-majorana-phase/validate-t2-question.py   # validator, ~5 min
```

**Record edits (#23, validator-2; adversary-3 challenge `files/R1-T2-challenge.md`, all six items adopted with
manager amendments).**
1. Part 1 and (a) are labelled a known consistency check (Branco et al. 1999; CEIN), valid for ν₂–ν₃ only in the
   cosmology-excluded degenerate limit.
2. "Need ρ" becomes "to reach the central values"; exact-reflection scoring is pending the relay of the δ ranges
   (not fetched).
3. Part 3a is an unmatched norm-null and (d) does not apply.
4. η = J_τ, with no sign disagreement between T1 and T2 (new run `eta-jtau-map.py` / `run-2026-10-23-eta-jtau.txt`,
   exit 0); the τ leg is split SM/MSSM with the reachable-row counts.
5. Parts 2, 3b and 4 are labelled known (Xing–Zhao; Zhou 1409.8600 unverified).
6. The verdict's (e) now reads "δ = ±90° with free sign; not scored".

No earlier capture was edited. The literature citations (Branco et al., Xing–Zhao, Zhou) are carried from the
challenge and were not opened by me.

**Record edits (#24, validator-2; README only, no run).**
1. (e) is scored against the NuFIT 6.0 Table 1 3σ δ ranges as relayed (quoted above): −90° is inside all four ranges
   and +90° outside all four. The verdict line and (b) are updated; this supersedes #23's "pending relay".
2. Citations corrected:
   - Branco–Rebelo–Silva-Marcos treats three degenerate neutrinos, so it is cited as "consistent with, pp. 2–4, pair
     case here".
   - Zhou arXiv:1409.8600 is a research paper on radiative breaking of μ–τ reflection, not a review. The review is
     Xing–Zhao 1512.04207.

   Both are as relayed by the manager (the paper crew's re-read); I did not open them.

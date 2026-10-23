---
topic: theta23-majorana-phase
title: "Is a Q built from m_ν itself (the CP parities / Majorana phases that H_ν = m m† erases) a data-fixed orienting operator for the ν₂–ν₃ pair? (R1-T2, candidate D2)"
question: "Under criteria (a)–(e) of R1-plan with E = ν₂–ν₃ lifted to its data value: is a Q built from m_ν itself (CP parities / Majorana phases) non-inert on E, is its orientation fixed by data other than the mixing angles, does it fix the ε-term's eigenframe, does it beat the null of random complex-symmetric m_ν with the measured masses, and what θ₂₃ − 45° / octant / δ_CP follows? — THIS RECORD HOLDS THE GATE ONLY; the question is not yet run."
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-3, item #13 / R1-T2 gate)
authors: [CKR (direction), calculator-3 (implemented)]
status: ongoing
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [majorana_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [Grimus–Lavoura hep-ph/0305309 (J. Phys. G 30 (2004) 73): Eqs. (3),(10) the BMV / μ–τ-reflection form S m S = m*; Eq. (8) Takagi diagonalization; Eq. (4) |U_μj| = |U_τj|; Eq. (21) s₂₃ = c₂₃; Eq. (22) s₁₃ cos δ = 0; Eq. (13) S U* = U X with X_jj = ±1 (Majorana phase factors η_j ∈ {1, i}); Eqs. (25)–(27) U_e3 = 0 ⇔ r²s* real; converse after Eq. (22). Harrison–Scott hep-ph/0210197 (PLB 547 (2002) 219): Eq. (1) strong μ–τ universality, Eq. (2) form of U, Eq. (6) J = u₁u₂u₃/2, sec. 2 text θ₂₃ = π/4 and δ = ±π/2, footnote 2 (Majorana case more constraining). Casas–Espinosa–Ibarra–Navarro hep-ph/9910420 (NPB 573 (2000) 652): Eq. (14) RGE for M_ν; Eqs. (15),(16),(17)–(20) RGEs for m_i and U with T_ij = ∇_ij Re P̂_ij + i∇_ij⁻¹ Im P̂_ij + iQ̂_ij; Eqs. (125)–(128) degenerate-pair rotation Γ; Eq. (91) / (116) stable form Re(U'*_3i U'_3j) = 0; Eq. (118) the stable relative Majorana phase in the complex case; Eq. (32) approximate invariant; text p. 8 and p. 25–26 on same vs opposite CP parity]
verdict: "Gate passed (every check in run-2026-10-23.txt, exit 0); T2 question pending — not run until the lead opens it."
canon: [drew from content/framework/flavor-alignment.md §4 (v0.20.1 restatement) via files/R1-plan.md criteria (T2 = D2); no content/ change]
register: rigorous (numerical reproduction of published theorems and RGEs) for the gate; the T2 test design (E = ν₂–ν₃ lifted, criteria (a)–(e), the null) is the manager's operationalization in R1-plan.md, not canon
---

# Majorana phases / CP parities as the orienting operator for ν₂–ν₃ (R1-T2) — gate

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

## Canon disposition

None. No `content/` change. The gate draws on `content/framework/flavor-alignment.md` §4 (the v0.20.1 restatement)
through `files/R1-plan.md` and does not touch it.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-majorana-phase/majorana_gate.py
```

---
topic: flavor-survivor-null
title: "How often does a random texture with the survivor's freedom fit as well as P4c-e1-T1?"
question: "Among random-texture analogues of the survivor P4c-e1-T1, with the same 2 continuous parameters, the same rank-1 type-I seesaw form, the same 72 labellings and the same spectrum-consistency + R rule and search, what fraction reaches chi2_4 <= 2.04288, and what family-wise p does that give?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-7, item #25, R1)
authors: [CKR (direction), calculator-7 (Claude)]
status: ongoing
version-context: "v0.27.1 -> none (calculation only)"
scripts: [survivor_null.py]
runs: [run-2026-10-24.txt]
requires: [python3, numpy, scipy]
ground-truth: [pending run]
verdict: "pending run"
canon: [none touched; draws on calculations/flavor-sector-modifications (FIXFORWARD.md Addendum A, run-2026-10-24-fixforward-check.txt)]
register: exploratory
---

# How often does a random texture with the survivor's freedom fit as well as P4c-e1-T1?

**Every configuration here is a modification, not canon.** The survivor is one; the nulls are random.

## Pre-registration (written and committed before any null number was computed)

Before this record was written, only the gates G0–G3 below were run (`--gates-only`). They reproduce known survivor
numbers and time the search. They computed no null-model number.

### The survivor family (from `flavor-sector-modifications`, Addendum A)

- m_ν(r, y) = m_D (𝟙 − y u uᵀ) m_Dᵀ, with m_D = A + r·B and y = sinh t.
- Survivor: A = D_F(κ = 0.24) on points {1, 2, 5}; B = Hr, the real C7 direction (unit Frobenius); u = e₃, the pin on |5⟩.
- U_e = 𝟙, so all 6 charged-lepton row labellings are allowed. Type-I reading: masses are |eig m_ν|.
- Score: the minimum over spectrum-consistent labellings (m1 < m2, with m3 > m2 for NO or m3 < m1 for IO) × {IC24 NO, IO}
  of χ²₄ = χ²_ang + ((R − b_R)/σ_R)².
- Search: r ∈ [−5, 5] × t ∈ [−asinh 1000, asinh 1000], on a 501 × 301 grid. Then Nelder–Mead from the grid best plus 64
  uniform random starts, with xatol 1e-10, fatol 1e-12 and maxiter 4000. This is the χ²₄ half of
  `fixforward_check.scan2_4`.
- Survivor value: τ = 2.04288 (`run-2026-10-24-fixforward-check.txt` :75, :89).

### Null ensembles (fixed here)

- **Null A (generic texture).**
  - A: a random real symmetric matrix, (G + Gᵀ)/2 with G_ij ~ N(0, 1), rescaled to ‖A‖_F = ‖D_F‖_F.
  - B: a random real symmetric matrix with zero diagonal, off-diagonal entries ~ N(0, 1), rescaled to ‖B‖_F = 1. This
    is the same structure and norm as Hr.
  - u: isotropic on the unit sphere, so the "fixed column" m_D u is random.
- **Null B (canon D_F kept).** A = D_F(0.24) exactly; B and u are drawn as in null A. This tests whether the C7
  direction and the |5⟩ pin are special, given D_F.
- **Same freedom.** The same r and t ranges, grid and search apply, and so do the same labellings, consistency rule
  and R term. Because angles and R are scale-invariant, only the ratio of ‖B‖ to ‖A‖ matters, and it is matched.
- **N = 400 models per null.** Fixed, with no early stop. It was chosen from the gate timing: about 74 CPU-s per
  model.
- **Seeds.** `np.random.SeedSequence(20261024 + 2501)` (A) and `(20261024 + 2502)` (B). Each spawns one child per
  model, and each child spawns a draw stream and a search stream.

### Gates (must pass before any null number is read)

- **G0.** m_ν = U diag(m) Uᵀ, built from the NuFIT IC24 best fit (δ = 0) and the bfp splittings, with rows and
  columns scrambled, goes through eigh and the vectorised scorer to give χ²₄ ≈ 0 and D₄ = 0 (NO and IO).
- **G1.** The vectorised scorer equals `fixforward_check.score4` (the committed per-point scorer) on random points of
  the survivor and of null models, to 1e-9 relative.
- **G2.** The survivor point (2.7217475, 1.9408967) gives χ²₄ = 2.04288 (to the 6 printed digits) and D₄ = 0.
- **G3.** The search, run from scratch on the survivor family, rediscovers χ²₄ ≤ τ in at least 1 of 8 seeds. The
  rediscovery rate is printed, because the null's hit rate is "found by this search" and has to be compared on the
  same footing.

### Observables and clauses

- **Primary.** f = k/N, the fraction of null models whose search minimum has χ²₄ ≤ τ. It is reported with a Wilson
  95% interval.
- **Secondary.**
  - The fraction with χ²₄ ≤ τ and D₄ = 0 at that point (the survivor criterion of Addendum A).
  - The fraction with χ²₄ ≤ τ + 4.
  - The quantiles of the null's min χ²₄.
- **Family-wise p.** p_fw = 1 − (1 − f)^T, for T = 11 (the two-parameter configs that reached the angle box), T = 14
  (the two-parameter configs scored in Addendum A) and T = 39 (T_F, all fix-forward configs). It is also given at the
  Wilson ends.
- **Clauses.**
  - p_fw(14) ≥ 0.05: the survivor's fit is **what this freedom generically buys**. It is not evidence for the D_F + C7
    structure.
  - p_fw(14) < 0.05, with the Wilson upper end also below 0.05: the D_F + C7 structure fits better than random
    textures of the same freedom. This is a statement about a modification, not about canon.
  - Otherwise (the interval straddles 0.05): inconclusive at this N.
  - Null B against null A reads off whether keeping D_F alone accounts for any difference.

## Addendum E2: the same test for the E2 survivor (pre-registered 2026-10-25, before any E2 null number)

Requested by the lead on the item (#25): "Extend to the E2 survivor (chi2_4 2.42) too." Written by calculator-8.
Before this addendum was written, only E2 gates were run. The base-search gates are in
`run-2026-10-25-e2-gates-base.txt`; a strong-search gate trial went to `files/` and was not committed. No E2 null
model was scored.

- **E2 survivor.** P4c-e1-E2 from `flavor-sector-modifications` Addendum B. It is the same family (A = D_F(0.24),
  B = Hr, u = e₃) read as a mass² matrix: H_ν = N(y), masses √eig, and points with an eigenvalue below −1e-12·max|eig|
  are disqualified. τ_E2 = 2.42008 at (r, t) = (−0.1282618571, 0.3296647464)
  (`run-2026-10-24-e2-survivor.txt` :17).
- **Same null models.** Null A and null B use the type-I seeds (20263525, 20263526), so null model i here is the same
  (A, B, u) as type-I model i, read under E2. This is a paired design.
- **Why the search changes.** Under E2, the type-I search (`survivor_null.search`) rediscovers the E2 survivor in only
  **1 of 8** seeds (gate E3, `run-2026-10-25-e2-gates-base.txt`). The island is smaller than one grid cell
  (Addendum B). A null fraction found by that search would be biased low, and that bias would favour the survivor.
- **Primary E2 search ("strong").**
  - Domain: the PSD domain t ≤ asinh 1, that is y ≤ 1. By Sylvester's law, with gate E4, every point outside it is
    disqualified under E2, so this is the same freedom.
  - Grid: 501 (r ∈ [−5, 5]) × 301 (t ∈ [−asinh 1000, asinh 1]).
  - Nelder–Mead from the 64 lowest 8-neighbour grid local minima, plus 64 uniform random starts in the domain, with
    the same tolerances as the type-I search.
  - Calibration gate E3 (strong) must rediscover the E2 survivor in ≥ 6 of 8 seeds, or no null number is read.
- **N = 200 per null.** Fixed, with no early stop. It was chosen from timing: about 180 CPU-s per model on a shared
  machine.
- **Gates.**
  - E0: a scrambled NuFIT-bfp mass² matrix gives χ²₄ ≈ 0 and D₄ = 0.
  - E1: the E2 scorer equals `fixforward_check.score4` on the E2 output dict, including finiteness.
  - E2: the E2 survivor point gives 2.42008 and D₄ = 0.
  - E3: rediscovery, as above.
  - E4: PSD ⇔ y ≤ 1 on random points.
- **Observables, family-wise p, T values.** As in the type-I pre-registration, with τ → τ_E2.
- **Clauses.**
  - The type-I clauses apply, with τ_E2.
  - Search incompleteness can only lower f. So p_fw(14) ≥ 0.05 is conclusive ("what this freedom generically buys").
  - p_fw(14) < 0.05 also needs E3 (strong) = 8/8 to be read as "D_F + C7 fits better than random textures".
    Otherwise it is inconclusive.

## Question

## Method

## Ground truth & validation

## Key results

## Interpretation

## Canon disposition

## Equations, read aloud

## Reproduce

```
pip install -r calculations/requirements.txt
python3 -u calculations/flavor-survivor-null/survivor_null.py --n 400 --procs 9
python3 -u calculations/flavor-survivor-null/survivor_null.py --gates-only   # gates only
```

---
topic: flavor-survivor-null
title: "How often does a random texture with the survivor's freedom fit as well as P4c-e1-T1?"
question: "Among random-texture analogues of the survivor P4c-e1-T1, with the same 2 continuous parameters, the same rank-1 type-I seesaw form, the same 72 labellings and the same spectrum-consistency + R rule and search, what fraction reaches chi2_4 <= 2.04288, and what family-wise p does that give?"
date: 2026-10-24
logged: 2026-10-25
session: crew/flavor-fit-emergence-of-b5a3 (calculator-7 pre-registration + run; calculator-8 record + E2 addendum; item #25, R1)
authors: [CKR (direction), calculator-7 (Claude), calculator-8 (Claude)]
status: complete
version-context: "v0.27.1 -> none (calculation only)"
scripts: [survivor_null.py, survivor_null_e2.py]
runs: [run-2026-10-24.txt (interrupted after the gates), run-2026-10-24-full.txt (the pre-registered run), run-2026-10-25-e2-gates-base.txt, run-2026-10-25-e2.txt (E2, stopped after gates E0-E2/E4; not rerun)]
requires: [python3, numpy, scipy]
ground-truth: [G0/E0 scrambled NuFIT-bfp m_nu (and mass^2) matrix -> chi2_4 ~ 0, D4 = 0; G1/E1 vectorised scorer == fixforward_check.score4 (0.0 / 2.4e-14 rel); G2/E2 survivor points re-score 2.042881 / 2.4200824; G3 search rediscovers the type-I survivor 8/8; E4 Sylvester PSD <=> y <= 1, 0 of 2200 mismatches]
verdict: "Type-I: random textures with the survivor's freedom reach chi2_4 <= 2.04288 in 5/400 (null A) and 11/400 (null B, D_F kept); family-wise p over 14 configs 0.16 [0.07, 0.34] and 0.32 [0.20, 0.50], so by the pre-registered clause the survivor's fit is what this freedom generically buys, not evidence for the D_F + C7 structure. E2: no null number exists (run stopped after gates; not rerun by lead decision, the E2 survivor is cosmology-excluded)."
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

## E2 run status (lead decision, 2026-10-25)

E2 null pre-registered (338cd70), run stopped after gates (capture kept unedited), not rerun by lead decision because
the E2 survivor is cosmology-excluded; no E2 null number exists. The capture `run-2026-10-25-e2.txt` ends after gates
E0, E1, E2 and E4 (all PASS); the strong-search calibration E3 and both null ensembles never ran. The cosmology
exclusion is the parent's: Σm 0.159 eV, excluded by DESI ΛCDM and Planck (`flavor-sector-modifications`,
`run-2026-10-24-e2-survivor.txt`). What survives of the extension is one committed fact: the type-I search rediscovers
the E2 survivor in 1 of 8 seeds (`run-2026-10-25-e2-gates-base.txt`), so any future E2 null needs a stronger search.

## Question

Item #25 (R1): the survivor P4c-e1-T1 (χ²₄ 2.04 at 2 dof) came out of a scan of many configurations, each with two
continuous parameters and a free choice of labelling. Is a fit that good special to the D_F + C7 + |5⟩-pin structure, or
does any random texture with the same freedom reach it about as often? The answer gives the honest family-wise p.

## Method

As pre-registered above. For each null model (A, B, u) the χ²₄ search of Addendum A (501 × 301 grid on (r, t), then
Nelder–Mead from the grid best plus 64 random starts) is run under the type-I reading, and the minimum χ²₄ is
recorded. Null A randomises A, B and u; null B keeps A = D_F(0.24) and randomises B and u. N = 400 each, seeds as
stated. `survivor_null.py` imports the parent scorer and model code (`fixforward_check`, `fixforward_modifications`);
it copies nothing.

## Ground truth & validation

All gates pass in both captures (`run-2026-10-24-full.txt` :9–13).

- **G0.** The scrambled NuFIT-bfp m_ν gives χ²₄ ≈ 0 and D₄ = 0 (NO and IO).
- **G1.** The vectorised scorer equals `score4`, with max rel dev 0.00e+00 over 440 points.
- **G2.** The survivor re-scores χ²₄ 2.042881 with D₄ = 0.
- **G3.** The search rediscovers the survivor in 8/8 seeds, so for the survivor itself the search is complete.

## Key results

From `run-2026-10-24-full.txt`. The threshold is τ = 2.04288.

| | null A (random A, B, u) | null B (A = D_F kept) |
|---|---|---|
| hits χ²₄ ≤ τ (primary) | 5/400 = 0.0125, Wilson [0.0054, 0.0289] | 11/400 = 0.0275, Wilson [0.0154, 0.0486] |
| of them with D₄ = 0 | 5/400 | 11/400 |
| χ²₄ ≤ τ + 4 | 18/400 = 0.045 | 31/400 = 0.0775 |
| min χ²₄ quantiles 0/1/5/25/50% | 0.473 / 1.95 / 7.42 / 36.3 / 90.4 | 0.177 / 0.638 / 3.46 / 25.4 / 68.0 |
| p_fw, T = 11 | 0.129 [0.057, 0.276] | 0.264 [0.157, 0.422] |
| p_fw, T = 14 | 0.162 [0.072, 0.337] | 0.323 [0.196, 0.502] |
| p_fw, T = 39 | 0.388 [0.189, 0.682] | 0.663 [0.455, 0.857] |

- No null model had a grid point at or below τ; every hit was found by Nelder–Mead.
- KS test, null A vs null B min χ²₄: statistic 0.11, p 0.0158.

## Interpretation

**What the numbers show.**

- p_fw(14) is 0.162 for null A, with a Wilson interval of [0.072, 0.337]. That is at or above 0.05 across the whole
  interval, and the same holds for null B. The pre-registered clause fires: **the survivor's χ²₄ ≤ 2.04 is what two
  continuous parameters plus a free labelling and ordering choice generically buy.** It is not evidence for the D_F +
  C7 + |5⟩ structure.
- Keeping D_F (null B) gives 11 hits against null A's 5. The KS p is 0.016, so the distributions
  differ. But the C7 direction and the |5⟩ pin are not special given D_F: random B and u reach the survivor's fit in
  2.75% of draws.
- The search finds the survivor 8/8 (G3). If it misses islands in null models, the true f is higher, and so is p_fw. The
  "generic" verdict is therefore robust to search incompleteness.

**What they do not show.**

- Nothing here is about canon. Every configuration is a modification.
- χ²₄ is a Gaussian-σ construction from NuFIT's asymmetric 1σ (parent obj 17), not the NuFIT Δχ² profile.
- The T values count configurations, not every analyst choice made upstream, so p_fw is if anything an underestimate.
- Nothing about the E2 reading: no E2 null number exists (see "E2 run status").

## Canon disposition

None touched. The result bears on the crew's survivor claim in `flavor-sector-modifications` (SURVIVOR.md): the
survivor's fit quality is not evidence for the structure. Whether that record gets a pointer is for the lead.
Calculations alone do not change the version.

## Equations, read aloud

- f = k/N: f (the hit fraction) equals k (the number of null models with χ²₄ ≤ τ) divided by N (the number of null
  models, 400). Here χ²₄ (chi-squared four) is the score on the three angles plus the R pull, and τ (tau) is the
  survivor's value, 2.04288.
- p_fw = 1 − (1 − f)^T: p sub f-w (the family-wise p) equals one minus the quantity one minus f, raised to the power
  T (the number of configurations tried: 11, 14 or 39).
- m_ν = m_D (𝟙 − y u uᵀ) m_Dᵀ: m sub nu (the light-neutrino mass matrix) equals m sub D (the Dirac matrix) times the
  quantity 𝟙 (the identity) minus y (the inverse heavy scale, y = sinh t, sinh of t) times u (the pinned unit vector)
  times u transposed, all times m sub D transposed.
- m_D = A + r·B: m sub D equals A (the base texture) plus r (the first continuous parameter) times B (the direction).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 -u calculations/flavor-survivor-null/survivor_null.py --n 400 --procs 9
python3 -u calculations/flavor-survivor-null/survivor_null.py --gates-only   # gates only
python3 -u calculations/flavor-survivor-null/survivor_null_e2.py --gates-only --procs 9 --search base   # E2 base-search gates
python3 -u calculations/flavor-survivor-null/survivor_null_e2.py --n 200 --procs 9 --search strong   # E2 null (pre-registered, not run)
```

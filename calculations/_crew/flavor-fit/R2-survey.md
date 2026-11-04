# R2 survey (item #29, literature-3): Littlest Seesaw / CSD(n) against our two survivors

Read-only survey. Nothing here is canon, nothing is a new run. Every equation has a read-aloud form.
"Opened" = I read the page (abstract page or PDF pages named); "abstract only" = I read the arXiv abstract
page and not the body; "search only" = I saw it in a search result and did not open it.

## 1. TL;DR

- **Partly answered already.** The LS / CSD(n) definition, closed forms, TM1 sum rule and NuFIT 6.0 fits are
  in the repo (`calculations/theta23-littlest-seesaw/`, gate + scored rerun, validated twice). What the repo
  lacks: the survivors written in LS form, and the published generalisations with their parameter counts.
- **Published bar (opened):** LS benchmark = **2 real parameters**, with n = 3 and η = 2π/3 *fixed by symmetry*
  (S₄ × Z₃ × Z₃′, King 1512.07531). Modular LS = 3 real parameters, n = 1 ± √6 fixed by modular stabilisers
  (2211.00654). "New LS" (tri-direct CP) = 2 real parameters, x = −1/2 and η = −π/2 fixed by S₄ × Z₅ × Z₈ (1906.11414).
- **Our survivors (P4c-e1-T1, P4c-e1-E2)** have 3 continuous parameters each (r, y = 1/M, scale; κ if fitted),
  three heavy states with no texture zero, all-real matrices (J = 0, δ ∈ {0, π}), m₁ ≠ 0. They are not CSD(n):
  the pinned column at the T1 point is ≈ (1, 1.11, 1.12) in the record's (e, μ, τ) order, and there is no
  (0, 1, 1)-type atmospheric column. They are below the LS bar on parameter count and on predictivity.
- Existing results where symmetry/geometry **fixes n or η**: four, listed in §3.5.

## 2. Inside the repo (looked at first)

| Where | What it has | Verdict |
|---|---|---|
| `calculations/README.md:90` | index row for `theta23-littlest-seesaw` | — |
| `calculations/theta23-littlest-seesaw/README.md:4,14` | LS matrix m^ν = m_a (0,1,1)(0,1,1)ᵀ + m_b e^{iη} v vᵀ, v = (1, n, n−2) "normal" or (1, n−2, n) "flipped"; closed forms x, y, z, A, B, t, TM1 cosine sum rule, J formula, all from arXiv:2307.13895 (TeX source) | **done** (definition + gate) |
| same, `:48-61` | gate: m₁ = 0 to 1.5e-14; published n = 3, 1+√6, 2.5 fits reproduced inside the paper's bands | done |
| same, `:78-80` | count: 3 real parameters (m_a, m_b, η) at fixed n; 6 observables | done |
| same, `:183-210` | rerun (#59): n = 3 normal η⁺ χ² 3.63 (IC19) / 3.18 (IC24), θ₂₃ 45.4°, δ 271.7°; 1+√6 flipped 4.03 / 3.84; θ₂₃ not special vs CSD-plane null | done |
| same, `:207` | prior-art list "unverified, not fetched" | **partly; one cite is mislabelled (see §6, item 5)** |
| `calculations/flavor-sector-modifications/SURVIVOR.md:139-165` | T1 point (r, t) = (2.721747463, 1.940896701), 1/M = 3.4107093; masses 0.009622 / 0.012964 / 0.051045 eV, signs (+, +, −), Σm_ν 0.073630 eV, m_β 0.013105, m_ββ 0.009284 eV, δ = 0, θ₂₃ 42.25° | done (predictions) |
| `calculations/flavor-sector-modifications/README.md:415-425` | T1 labelling: e, μ, τ on flavor points \|5⟩, \|1⟩, \|2⟩; χ²₄ 2.04 / 2 dof | done |
| same, `:490-509` | E2 point (r, t) = (−0.1282618571, 0.3296647464), 1/M 0.33566854; labelling e, μ, τ on \|5⟩, \|2⟩, \|1⟩; masses 0.045352 / 0.046169 / 0.0676 eV, Σm_ν 0.159122 eV | done (predictions) |
| same, `:550-552`; `validate_modifications.py:129-133` | m_D = D_F + r H*, H* = (J − 𝟙)/√6, (D_F)_ab = κ^{\|a−b\|} on points (1, 2, 5); N(y) = m_D (𝟙 − y P₅) m_Dᵀ | done (definition) |
| `run-2026-10-24-validate-survivor-2.txt:19,56` | eig N at T1: (−0.532696, 0.10041, 0.13529); at E2: (0.643754, 0.66716, 1.430302) | done |
| any capture | **the effective m_ν matrix and the Dirac columns at the fit points, printed** | **not done** — §2.1 gives hand arithmetic only |
| `content/vocabulary.md` | no seesaw, Majorana, sequential-dominance, TM1 or PMNS rows (grep: only `:62` "crack in the cosmic mirror", the neutrino) | not done |

Verdict: **partly.** LS side done; survivor-in-LS-form and the generalisation table are new below.

### 2.1 Survivors written in LS form (hand arithmetic from the record's formulas; NOT a capture)

My role cannot run code (python refused by the read-only hook), so these are hand evaluations of the README
formulas. A calculator should capture them before any number here is quoted durably (no orphan numbers).

The record's model, both readings:

- **m_D = D_F + r H*, H* = (J − 𝟙)/√6.** m-D (the Dirac mass matrix) equals D-F (the canon finite Dirac operator)
  plus r (the fluctuation strength) times H-star (the democratic Higgs direction), where H-star is J (the all-ones
  3×3 matrix) minus 𝟙 (the identity), over the square root of 6. So H* has 0 on the diagonal and 1/√6 off it.
- **(D_F)_ab = κ^{|a−b|}, a, b ∈ {1, 2, 5}.** The a-b entry of D-F is κ (kappa, the canon coupling, 0.24 here)
  raised to the absolute value of a minus b, where a and b run over the flavor points 1, 2, 5.
- **N(y) = m_D (𝟙 − y P₅) m_Dᵀ = c₁c₁ᵀ + c₂c₂ᵀ + (1 − y) c₅c₅ᵀ.** N of y (the neutrino matrix) equals m-D times
  (the identity minus y, one over M, times P-five, the projector on flavor point 5) times m-D transpose; equivalently
  c-one c-one-transpose plus c-two c-two-transpose plus (one minus y) times c-five c-five-transpose, where c_k (c sub k)
  is the k-th column of m_D. T1 reads N as m_ν (masses |eig|); E2 reads N as m_ν m_ν† (masses √eig).

Written this way, **the survivor is a three-heavy-state seesaw with M_R⁻¹ = diag(1, 1, 1 − y)** (M-R-inverse, the
inverse heavy Majorana matrix, is the diagonal matrix one, one, one minus y), not a two-heavy-state LS.

**T1 point** (r = 2.721747463, y = 3.4107093): r/√6 = 1.111149 (hand). Then m_D (rows and columns on points 1, 2, 5,
symmetric):

```
        |1>        |2>        |5>
|1>   1          1.351149   1.114467
|2>   1.351149   1          1.124973
|5>   1.114467   1.124973   1
```

Weights: 1 on c₁, 1 on c₂, 1 − y = −2.410709 on c₅. Under the record's labelling e, μ, τ = |5⟩, |1⟩, |2⟩, the columns
in (e, μ, τ) row order are:

- pinned c₅ → (1, 1.114467, 1.124973), weight −2.4107
- c₁ → (1.114467, 1, 1.351149), weight +1
- c₂ → (1.124973, 1.351149, 1), weight +1

(The adversary's "(1.11, 1.11, 1)" at `files/R1-adversary.md` obj 33 is the same column in point order 1, 2, 5.)

**E2 point** (r = −0.1282618571, y = 0.33566854): r/√6 = −0.052363 (hand).

```
        |1>         |2>         |5>
|1>   1           0.187637   -0.049045
|2>   0.187637    1          -0.038539
|5>  -0.049045   -0.038539    1
```

Weights 1, 1, 1 − y = 0.664331. Labelling e, μ, τ = |5⟩, |2⟩, |1⟩: pinned c₅ → (1, −0.038539, −0.049045). Here m_D is
near the identity and N is quasi-degenerate (eig 0.644, 0.667, 1.430, captured), so large angles come from small
off-diagonals splitting near-degenerate levels. That is a different mechanism from LS (hierarchical, m₁ = 0).

**Structural comparison with LS** (from the definitions, not new numbers):

| | LS / CSD(n) | P4c-e1-T1 | P4c-e1-E2 |
|---|---|---|---|
| heavy states | 2 | 3 (diag 1, 1, 1 − y) | 3, read as mass² |
| texture zero | yes, (0, 1, 1) atm column | none | none |
| m₁ | 0 (det m^ν = 0) | 0.009622 eV | 0.045352 eV |
| complex phase | η (all CP violation) | none, J = 0 | none, J = 0 |
| mixing pattern | TM1 (first TB column kept) | not TM1 by construction | not TM1 by construction |
| continuous params | 2 (benchmark) to 4 (n, η free) | 3: r, y, scale (+κ) | 3: r, y, scale (+κ) |
| discrete choices | n, orientation, η branch | pin \|5⟩, U_e = 𝟙, reading, e-row labelling, ordering (≥ 8, adversary obj 32) | same |

Not checked: whether either survivor's |U_e1| equals √(2/3) (TM1). The angles 33.94 / 8.60° could be tested against
the TM1 relation cos θ₁₂ = √(2/3)/cos θ₁₃ by a calculator; I did not do it.

## 3. Outside the repo

### 3.1 LS definition (King, "Littlest Seesaw", arXiv:1512.07531, JHEP 2016) — opened, PDF pp. 1-6, 10-13, 18-20

- [arXiv:1512.07531](https://arxiv.org/abs/1512.07531). Two right-handed neutrinos; Dirac matrix eq. (8)/(20):
  first column (0, e, e), second (a, na, (n−2)a), i.e. couplings ∝ (0, 1, 1) ("atmospheric") and (1, n, n−2) ("solar").
- Eq. (23): **m^ν = m_a (0,1,1)(0,1,1)ᵀ + m_b e^{iη} (1, n, n−2)(1, n, n−2)ᵀ**, with m_a = |e|²/M_atm, m_b = |a|²/M_sol.
  Read aloud: m-nu (the light neutrino mass matrix) equals m-a (the atmospheric mass parameter) times the outer
  product of (0, 1, 1) with itself, plus m-b (the solar mass parameter) times e to the i eta (eta, the one physical
  phase) times the outer product of (1, n, n minus 2) with itself. (Eq. (27) reprints this with a "1" in the
  (3,1) slot; eq. (23) has (n−2). I take (23) as correct; the repo gate used the 2307.13895 form.)
- p. 10: "only four real parameters m_a, m_b, n, η describe the entire neutrino sector". p. 6: n real, two complex
  parameters e, a plus one real n.
- p. 5: det m^ν = 0 with two RH neutrinos, so **m₁ = 0**, normal hierarchy.
- p. 2: CSD(1) gives TB with θ₁₃ = 0 (excluded); CSD(2) θ₁₃ too small; CSD(3) θ₁₃ ≈ 2(√2/3) m₂/m₃ "in broad
  agreement"; CSD(4) "a little too large, unless a third right-handed neutrino is invoked"; CSD(n ≥ 5) excluded.
  Eq. (9): **θ₁₃ ∼ (n − 1)(√2/3)(m₂/m₃)**: theta one-three (the reactor angle) is of order n minus 1, times root
  two over three, times m-two over m-three (the two heavier light masses).
- TM1 sum rules, eqs. (80), (84):
  - **cos θ₁₂ = √(2/3) / c₁₃**: cosine of theta one-two (the solar angle) equals root two-thirds over c-one-three
    (cos θ₁₃).
  - **cos δ = −cot 2θ₂₃ (1 − 5 s₁₃²) / (2√2 s₁₃ √(1 − 3 s₁₃²))**: cosine of delta (the Dirac CP phase) equals minus
    cotangent of two theta two-three, times one minus five s-one-three squared (s₁₃ = sin θ₁₃), over two root two
    times s-one-three times the root of one minus three s-one-three squared. At θ₂₃ = 45° this gives cos δ = 0,
    δ = ±π/2 (p. 20).
- Benchmark, §7 Table 1: n = 3, η = 2π/3, m_a 26.57 meV, m_b 2.684 meV → θ₁₂ 34.3°, θ₁₃ 8.67°, θ₂₃ 45.8°, δ −86.7°,
  m₂ 8.59, m₃ 49.8 meV, m₁ 0, m_ee = m_b = 2.684 meV, β = 71.9° (caption). Global fit compared there is 2015 data.
- p. 3 / abstract: "a benchmark model based on S₄ × Z₃ × Z₃′, which fixes n = 3 and the leptogenesis phase η = 2π/3,
  leaving only two inputs m_a and m_b". "A single Z₃ factor is required to understand η = 2π/3 as a cube root of
  unity". (0, 1, 1) and (1, 3, 1) "preserve residual subgroups of S₄ which are not present in A₄".

### 3.2 Earlier CSD papers

- [King, arXiv:1304.6264](https://arxiv.org/abs/1304.6264), "Minimal predictive see-saw model with normal neutrino
  mass hierarchy" — **abstract only**. Two RH neutrinos, one zero coupling, patterns (0,1,1) with (1,1,3) or (1,3,1);
  A₄ model, "approximate Tri-bimaximal-Cabibbo mixing … δ = ±π/2".
- [Björkeroth, King, arXiv:1412.6996](https://arxiv.org/abs/1412.6996), "Testing constrained sequential dominance
  models of neutrinos" — **abstract only**. CSD(n), n a positive integer; CSD(3) and CSD(4) agree with data, "the
  entire PMNS mixing matrix is governed by a single phase η"; a third RH neutrino limits the lightest mass to ≲ 1 meV.

### 3.3 Generalisations

| Model | Paper (status) | Columns | Fixed by symmetry | Free real params (ν sector) |
|---|---|---|---|---|
| CSD(n), general | 1512.07531 (opened) | (0,1,1), (1, n, n−2) | — | 4: m_a, m_b, n, η (3 at fixed n) |
| LS benchmark CSD(3) | 1512.07531 §14-15 (opened pp. 1-3, §7) | (0,1,1), (1,3,1) | n = 3 and η = 2π/3 by S₄ × Z₃ × Z₃′ | **2**: m_a, m_b |
| CSD(4) | cited in 1512.07531 p. 2, refs [11, 12] (not opened) | (0,1,1), (1,4,2) | — | 3 at fixed n |
| CSD(−1/2) | cited in 2211.00654 p. 2, ref [29] (not opened) | (0,1,−1), (1, −1/2, 5/2) in that convention | — | 3 at fixed n |
| CSD(1 ± √6), Littlest Modular Seesaw | [de Medeiros Varzielas, King, Levy, arXiv:2211.00654](https://arxiv.org/abs/2211.00654), JHEP 02 (2023) 143 (opened pp. 1-6) | (0,1,−1), (1, n, 2−n), n = 1 ± √6 (eqs. 12-15) | n by three S₄ modular stabilisers τ_A, τ_B, τ_C (Table 2); phase β NOT fixed | **3**: m_a, m_b, β (p. 6: "two real parameters … one phase β and a discrete choice of n = 1 ± √6") |
| Tri-direct CP, N₁ case | [Ding, King, Li, arXiv:1807.07538](https://arxiv.org/abs/1807.07538), JHEP 12 (2018) 003 (opened pp. 1-3) | (0,1,−1), (1, 2−x, x), x real enforced by residual CP | residual flavour + CP symmetries fix x and η per variant; explicit model alignments (1, ω², ω) and (1, −7/2, −7/2) (abstract) | 4 general (m_a, m_s, η, x), 2 once x, η fixed |
| New LS | [Chen, Ding, King, Li, arXiv:1906.11414](https://arxiv.org/abs/1906.11414) (opened pp. 1-3, v3) | (0,−1,1), (1, 5/2, −1/2) | x = −1/2 and η = −π/2 by S₄ × Z₅ × Z₈ (v3 abstract) | **2**: m_a, m_s; θ₂₃ second octant |
| Golden LS | [Ding, King, Li, arXiv:1705.05307](https://arxiv.org/abs/1705.05307), NPB 925 (2017) 470 (abstract only) | first column of golden-ratio mixing kept (GR1) | alignments by A₅ remnant symmetries | not read |
| LS sum rules on new data | [Costa, King, arXiv:2307.13895](https://arxiv.org/abs/2307.13895), Universe 9 (2023) 472 (abstract only; repo read its TeX) | n = 2.5, 3, ≈ 3.45 | — | as CSD(n) |
| Fits incl. leptogenesis | [King, Molina Sedgwick, Rowley, arXiv:1808.01005](https://arxiv.org/abs/1808.01005) (abstract only) | LS | — | 4 high-energy params fitted; abstract quotes θ₂₃ = 45° ± 1°, δ = −90° ± 5°, m₁ = 0 |

Also seen in search only (not opened): "A Modular SU(5) Littlest Seesaw" arXiv:2309.15901; "Lepton mixing from the
Δ(96) Modular Littlest Seesaw" arXiv:2607.07865; "New modular fixed point models … JUNO, T2HK and DUNE"
arXiv:2601.09598; "Study of a tri-direct littlest seesaw model at MOMENT" arXiv:1907.01371.

Note on conventions: 1512.07531 uses (1, n, n−2); 2211.00654 and 1906.11414 use (0, 1, −1) with (1, n, 2−n) — a sign
flip on τ (second vector's τ entry and the atmospheric τ entry), stated in 1906.11414 footnote 1. The repo's
"normal / flipped" orientations are a μ↔τ swap, a different thing.

### 3.4 Read-aloud for the generalisation equations

- **m_ν = m_a (0,1,−1)(0,1,−1)ᵀ + m_s e^{iη} (1, 2−x, x)(1, 2−x, x)ᵀ** (1906.11414 eq. 1): m-nu equals m-a times the
  outer product of (0, 1, minus 1) with itself, plus m-s (the solar mass parameter) times e to the i eta times the
  outer product of (1, two minus x, x) with itself; x (the real alignment parameter) plays the role of 2 − n.
- **n = 1 ± √6**: n equals one plus or minus the square root of six (≈ 3.45 or −1.45).

### 3.5 Results where a symmetry / geometry FIXES n or η

1. **n = 3, η = 2π/3**: S₄ × Z₃ × Z₃′ with supersymmetric vacuum alignment; η is a cube root of unity from Z₃
   (1512.07531, abstract and p. 3). 2 free parameters.
2. **n = 1 ± √6**: S₄ modular stabilisers (three moduli at τ_A = −3/2 + i/2, τ_B = 3/2 + i/2 or −1/2 + i/2, τ_C = ω)
   give the modular-form directions (0, −1, 1) and (1, 1 ∓ √6, 1 ± √6) (2211.00654 eqs. 1-3, 12-13). η (their β)
   stays free.
3. **x = −1/2, η = −π/2**: tri-direct CP, S₄ × Z₅ × Z₈ (1906.11414 abstract, v3).
4. **x real** (n not complex): residual CP in the tri-direct approach; the semi-direct approach "was not possible to
   identify any residual CP symmetry for CSD(n)" (1906.11414 p. 2).

In every case the fixing comes from a chosen finite (or modular) group plus chosen vacuum alignments / stabilisers;
the group and alignment choices are themselves discrete inputs.

## 4. Standard counterparts

| Term in the ask | Mainstream counterpart | In `vocabulary.md`? |
|---|---|---|
| spectral triple / D_F | Connes finite spectral triple, finite Dirac operator (Yukawa matrices) | yes (existing rows; not re-checked here) |
| m_D = D_F + rH | Dirac neutrino Yukawa matrix × v | no row |
| N(y) type-I reading | type-I seesaw m_ν = −m_D M_R⁻¹ m_Dᵀ | **no row** |
| P_n pin / y = 1/M | a single heavy Majorana state on one flavor direction; here a 3-state M_R⁻¹ = diag(1,1,1−y) | no row |
| E2 reading | none standard: a mass-squared ansatz, not a derived seesaw | — |
| CSD(n), LS | constrained sequential dominance, Littlest Seesaw | no row |
| TM1 | trimaximal mixing keeping the first tribimaximal column | no row |
| flavor point labelling (e on \|5⟩) | choice of charged-lepton basis / row permutation | no row |

Proposed (not added): rows for *seesaw (type-I)*, *heavy Majorana mass matrix M_R*, *TM1 / tribimaximal*,
*sequential dominance / CSD(n)*. Whether any Alignment term maps onto them is Chazz's call (§6).

## 5. Ground truth a method can be checked against

- 1512.07531 Table 1 (n = 3, η = 2π/3, m_a 26.57, m_b 2.684 meV → 34.3 / 8.67 / 45.8°, δ −86.7°, m₂ 8.59, m₃ 49.8 meV,
  m_ee 2.684 meV). A calculator reproducing this from eq. (23) validates any LS code. (Already reproduced for the
  2307.13895 tables in the repo; this benchmark specifically is not in a capture that I found.)
- TM1 relations (80), (84) — any LS-type fit must satisfy them to machine precision (repo gate: 1.0e-13).
- det m^ν = 0 for any two-column seesaw (repo gate: 1.5e-14).
- Survivor side: eig N captured (`run-2026-10-24-validate-survivor-2.txt:19,56`); a capture of the matrices in §2.1
  must reproduce those eigenvalues.

## 6. Open points only Chazz can settle

1. Is the 3-heavy-state reading M_R⁻¹ = diag(1, 1, 1 − y) (T1) a canon-admissible seesaw at all, and is a negative
   heavy weight (1 − y = −2.41 at T1) allowed? (Repeats adversary obj 34 / Q-list item 6.)
2. Should the crew target the LS bar as stated in §3.3 (2 real parameters, n and η fixed by a symmetry)? If yes, the
   question is whether the canon's flavor points / D_F / ℤ_N context can *supply* a symmetry that fixes the direction
   and the phase — the survivors as built have no complex phase at all, so δ ∉ {0, π} is unreachable without one.
3. Which charged-lepton labelling rule (e on |5⟩ vs other) is canon — both survivors' octant and δ flip with it.
4. Whether vocabulary rows for seesaw / TM1 / CSD belong in the translation table.
5. Repo bookkeeping (not theory): `calculations/theta23-littlest-seesaw/README.md:207` lists arXiv:1808.01005 as
   "LS from S₄ × U(1)". Its title (abstract page, opened) is "Fitting high-energy Littlest Seesaw parameters using
   low-energy neutrino data and leptogenesis". A writer should fix that pointer; I did not edit it.

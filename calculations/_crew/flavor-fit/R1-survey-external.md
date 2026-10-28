# R1 — external survey: the bar for "fewer parameters than any published model" (literature, item #2)

2026-10-24. The web was available. Each source is marked by what I actually opened:
- **OPENED-abs**: I read the arXiv abstract page.
- **OPENED-html**: I read the full-text HTML, through a summarizing fetch, so I saw extracts, not every line.
- **SEARCH**: a search-result snippet only, not opened.
- **REPO**: already established in a committed repo topic or prior crew record, not re-opened here.

Datasets are labelled on every line: NuFIT 6.0 = arXiv:2410.05380; older NuFIT versions are named as such.

## 1. TL;DR

1. **The ask is open.** No published model fits all 20–22 flavor parameters with zero continuous inputs. Every
   zero-parameter pattern that has been tested is excluded: Fritzsch six-zero, all 169 texture-6-zero quark
   matrices, and TBM/GR/BM at leading order.
2. **Lepton bar: 6 real parameters for 12 lepton observables** (Ding–Liu–Yao 2211.04546, fit to NuFIT 5.1, not 6.0).
   A later non-holomorphic A′₅ class uses 5 dimensionless parameters + 2 scales = 7.
3. **Neutrino-only bar: Littlest Seesaw CSD(3)** has 2 real inputs plus discrete choices (n = 3, η fixed). On
   NuFIT 6.0 NO the repo measured χ² 3–4 (REPO `theta23-littlest-seesaw/`).
4. **Quark + lepton bar: 14 real parameters for 22 observables** (2O modular, 2307.14926 / 2409.15823; NuFIT 5.2 +
   GUT-run quark data). A 13-parameter T′+gCP model appears in a search snippet, but I couldn't identify its paper.
5. **Partial-relation bar: Koide.** Zero parameters, one relation, and m_τ predicted from m_e and m_μ to within
   the measurement error.

## 2. Inside the repo

Verdict: **partly.** `~/rAI/Flavor/crew-records/flavor-obstruction-paper/R2-field-survey.md` (72 lines) already
surveys θ₂₃-predictive models:
- LS CSD(n): 3 parameters by that record's count
- A5+gCP (Turner 1507.06224)
- NPPT modular A4/S4
- Kashav–Patel τ = i
- Δ(96) modular LS
- texture-zero octant preferences (Denton et al. 2606.05291)

The repo topics `theta23-littlest-seesaw/`, `theta23-modular-fixed-points/` and `theta23-sum-rules/` score some of
these on NuFIT 6.0 (sum rules on Valencia 2020 grids, as labelled there).

Not in the repo before this file:
- a parameter-count table across quark + lepton models
- Koide, Fritzsch/texture status, GST, Froggatt–Nielsen, and Cabibbo haze
- the 6-parameter lepton record and the 14-parameter unified record

## 3. Outside the repo: the table

Conventions:
- **params** = real continuous inputs, including the modulus τ (2 reals) where present.
- **discrete** = choices the model makes (group, representations, weights, n, η).
- **obs** = observables addressed.
- SM flavor sector: 22 parameters with Majorana ν, 20 if B−L is conserved; 18 had been measured as of that review
  (Feruglio 1503.04071, OPENED-html).
- Lepton block: 12 (3 charged masses, 3 ν masses, 3 angles, δ, 2 Majorana phases).

| Model | Sector | Params (real) | Discrete choices | Obs addressed | Fit quality, dataset | Status | Source |
|---|---|---|---|---|---|---|---|
| Fritzsch 6-zero quark texture | quarks | 0 beyond masses (mixing from mass ratios) | texture | CKM from 6 masses | **excluded**: predicts \|V_cb\| too large | dead | Feruglio 1503.04071 (OPENED-html); Kaundal et al. 1911.08835 |
| All 169 texture-6-zero quark matrices | quarks | 0 beyond masses | texture | CKM | **all ruled out** (some analytically, the rest by CKM data) | dead | Kaundal, Bagai, Ahuja, Gupta, PTEP 2020, [1911.08835](https://arxiv.org/abs/1911.08835) (OPENED-abs) |
| GST relation θ_C ≈ √(m_d/m_s) | quarks | 0 (a relation) | symmetric/Hermitian texture | θ_C | holds approximately; one source says the real-texture limit undershoots \|V_us\| by about ×2 and needs a CP phase. **I did not check this numerically against PDG.** | partial relation | Feruglio 1503.04071 eqs 48-49 (OPENED-html); [2603.00810](https://arxiv.org/abs/2603.00810) (SEARCH) |
| Froggatt–Nielsen U(1) | both | O(1) coefficients **all free** (order-of-magnitude only) | integer charges | hierarchies in powers of ε | not predictive beyond O(1): "undetermined by the U(1)_FN symmetry" | descriptive | Feruglio 1503.04071 (OPENED-html) |
| Anarchy | ν | none fixed (random O(1)) | none | angle statistics | "roughly agrees"; Haar not disfavoured on NuFIT 6.0 (p 0.35–0.49) | statistical | Feruglio 1503.04071 (OPENED-html); REPO `theta23-anarchy/` |
| Cabibbo haze | leptons | λ_C as expansion parameter + bare-mixing choice | bare pattern | PMNS deviations of order λ_C | framework / parametrization, not a fit | descriptive | Datta, Everett, Ramond, PLB 620 (2005) 42, [hep-ph/0503222](https://arxiv.org/abs/hep-ph/0503222) (OPENED-abs); Everett hep-ph/0510256 (SEARCH) |
| Golden ratio A5 (Feruglio–Paris) | ν | 0 for the angles at LO | A5×Z5×Z3, vacuum alignment | tan θ₁₂ = 1/φ, θ₂₃ maximal (45°), θ₁₃ = 0 at LO | **LO excluded by θ₁₃ ≠ 0**; needs corrections (GR sum rules: some excluded at 3σ per Costa–King) | dead at LO | Feruglio, Paris, JHEP 1103:101, [1101.0393](https://arxiv.org/abs/1101.0393) (OPENED-abs); Everett–Stuart [0812.1057](https://arxiv.org/abs/0812.1057) (SEARCH) |
| Koide | charged leptons | 0 | Q = 2/3 assumed | m_τ from m_e, m_μ | predicted m_τ = 1776.969 MeV vs measured 1776.93(09); Q = 0.66666446(508), PDG 2024 | survives (empirical, unexplained) | [Wikipedia: Koide formula](https://en.wikipedia.org/wiki/Koide_formula) (OPENED; numbers as it quotes PDG 2024, primary not opened) |
| Littlest Seesaw CSD(3) | ν | **2** (m_a, m_b) in the benchmark; 4 in general | S4×Z3×Z3′, n = 3, η = 2π/3 fixed by symmetry | 3 angles, δ, 2 masses, m₁ = 0 | original benchmark θ₁₂ 34°, θ₁₃ 8.7°, θ₂₃ 46°, δ −87°; **NuFIT 6.0 NO: χ² 3–4, θ₂₃ 45.4/44.6°** (REPO) | survives | King, JHEP 1602 (2016) 085, [1512.07531](https://arxiv.org/abs/1512.07531) (OPENED-abs); REPO `theta23-littlest-seesaw/` |
| Littlest Modular Seesaw | ν | not stated in the abstract | multiple S4 moduli at stabilizers | angles + ν mass ratio | one snippet says χ² ≈ 1.5–2.6 for 3 dof after RG; θ₂₃ 45 ± 1°, δ −90 ± 5° (**SEARCH-only numbers**) | survives | de Medeiros Varzielas, King, Levy, JHEP 02 (2023) 143, [2211.00654](https://arxiv.org/abs/2211.00654) (OPENED-abs) |
| Feruglio "most economical" modular A4 | leptons | modulus τ (+ scales) | level-3, weights | ν mass ratios, angles, phases | "all the parameters except one within the experimentally allowed range" (data of 2017) | dead as is | Feruglio [1706.08749](https://arxiv.org/abs/1706.08749) (OPENED-abs) |
| Weinberg op. at τ = i (Feruglio Ex. 1) | ν | 0 entering θ₂₃ | τ fixed point | θ₂₃ | θ₂₃ 36.2°/53.8°, outside all NuFIT 6.0 3σ windows | dead | REPO `theta23-modular-fixed-points/` |
| **Minimal modular lepton model** | leptons | **6** (τ = 2 reals, β/α, γ/α, two scales) | modular group/weights | **12 lepton observables** | predicts NO, sin²θ₂₃ = 0.507, δ = 1.343π, Σm = 82.96 meV, m_ββ = 9.25 meV; **NuFIT 5.1 without SK-atm**; no χ² in the main text | survives (vs 5.1; **not re-checked on NuFIT 6.0**) | Ding, Liu, Yao, JHEP 01 (2023) 125, [2211.04546](https://arxiv.org/abs/2211.04546) (OPENED-abs + html) |
| Non-holomorphic A′₅ lepton models | leptons | 5 dimensionless + 2 scales = 7 | Weinberg / type-I seesaw choices | 12 lepton | "6 (4) viable Weinberg, 94 (76) viable seesaw" NO (IO); dataset not shown on the abstract page | survives | Li, Ding, [2509.15183](https://arxiv.org/abs/2509.15183) (OPENED-abs) |
| A4 modular + gCP | leptons / quarks / both | 7 (leptons), 10 (quarks), **16** (unified) | 20 viable lepton models | 12 / 10 / 22 | per abstract | survives | Yao, Lu, Ding, JHEP 05 (2021) 102, [2012.13390](https://arxiv.org/abs/2012.13390) (OPENED-abs) |
| S′₄ modular quarks | quarks | 9–10 including τ | — | quark masses + CKM | per snippet | survives | Liu, Yao, Ding [2006.10722](https://arxiv.org/abs/2006.10722) (SEARCH) |
| **2O modular, unified** | quarks + leptons | **14** including τ | 2O reps/weights | **22** | NuFIT 5.2 leptons + GUT-scale quark data (M_SUSY 10 TeV, tan β 5); χ²_min not seen in the extract; NO only | survives | Ding, Liu, Lu, Weng, [2307.14926](https://arxiv.org/abs/2307.14926) (OPENED-abs + html); correlation study Ding, Lisi, Marrone, Petcov [2409.15823](https://arxiv.org/abs/2409.15823) (OPENED-abs), PoS 481/093 (OPENED) |
| T′ modular + gCP, unified | quarks + leptons | **13** (per snippet) | T′ | 22 | "all observables within 3σ", NO only (snippet) | **unverified, paper not identified** | SEARCH only (snippet citing Ding et al.) |
| A5 + gCP (Turner) | ν | about 1 angle (uncited for this paper) | Gν = Z2×CP, Ge = Z2 | angle–δ correlations | θ₂₃ ranges by case | survives | REPO R2-field-survey.md, [1507.06224](https://arxiv.org/abs/1507.06224) |
| TM1/TM2 sum rules | ν | 1 (+δ) | residual symmetry | cos δ(θ₂₃, θ₁₃) | not special on θ₂₃(δ), **Valencia 2020 grids**; TM2 θ₁₂ +2.7σ on NuFIT 6.0 | survives (TM1), strained (TM2) | REPO `theta23-sum-rules/`; Costa–King [2307.13895](https://arxiv.org/abs/2307.13895) (OPENED-abs) |

Caveat on the modular counts: "6 parameters for 12 observables" includes unmeasured quantities (lightest mass,
Majorana phases, δ only loosely bounded). Measured lepton observables number about 8–9: 3 charged masses or 2
ratios + scale, 2 Δm², 3 angles, and δ weakly. So the real test is roughly **8–9 measured − 6 = 2–3 dof**, plus
predictions for Σm, m_ββ and δ. The modular papers also run RG and fit GUT-scale quark data, which carries
SUSY-threshold assumptions (M_SUSY, tan β) that are not counted as parameters.

## 4. Standard counterparts (for the ask's terms)

Already in `content/vocabulary.md`:
- Yukawa texture (:161)
- spectral triple (:159)
- linear pencil (:153)
- degenerate-eigenspace freedom (:164)

Missing; proposed entries, **not added**:

| Ask's term | Mainstream counterpart |
|---|---|
| "emergence of the Yukawa matrices" | flavor model building: textures / flavor symmetry / modular invariance; in NCG, Yukawas are moduli of the finite Dirac operator D_F |
| "zero free parameters" | a parameter-free texture or mass–mixing relation (Fritzsch, GST, Koide, TBM/GR) |
| "neutrino predictions" | sum rules, mass-ordering prediction, Σm_ν, m_ββ, δ_CP, octant |
| "parameter count" | the χ²/dof of a global fit to NuFIT/PDG, counting continuous reals; discrete choices reported separately |

## 5. Known answers to check a method against

- **NuFIT 6.0** (Esteban et al., JHEP 12 (2024) 216, [2410.05380](https://arxiv.org/abs/2410.05380), OPENED-abs).
  Table 1 central values and ranges are transcribed in `calculations/_crew/flavor-obstruction/manager/nufit6/`
  (IC24-with-SK NO: θ₁₂ 33.68°, θ₁₃ 8.56°, θ₂₃ 43.3°, δ 212°). Per the abstract, the θ₂₃ octant is unresolved and NO
  is consistent with CP conservation at 1σ.
- **Gates already reproduced in the repo:** LS CSD(3) predictions (`theta23-littlest-seesaw/`) and Feruglio τ = i
  mixing (`theta23-modular-fixed-points/`). A new method should reproduce one of these before scoring itself.
- **Ding–Liu–Yao best fit** (2211.04546 eqs 25-26): τ = −0.193773 + 1.08321i, β/α = 1.73048, γ/α = 0.27031,
  αv_d = 244.621 MeV, g²v_u²/Λ = 29.0744 meV → sin²θ₂₃ 0.506956, δ 1.34256π. These are the numbers to reproduce
  before claiming to beat it.
- **Koide:** Q = 2/3 → m_τ 1776.969 MeV (via Wikipedia's PDG 2024 numbers; the primary was not opened).
- **Quark data:** PDG masses/CKM have not been transcribed in the repo yet. That is needed before any quark-side
  claim.

## 6. The benchmark, concretely

To claim "fewer parameters than any published model" with a straight face, a construction must pass one of these
tiers. The thresholds are my reading of the table above, not a published standard.

- **Lepton tier:** ≤ 5 real continuous parameters, scales included, for the 12 lepton parameters. It must fit every
  *measured* lepton observable inside NuFIT 6.0 3σ, with χ²/dof no worse than the 6-parameter record's, and predict
  at least Σm_ν, m_ββ, δ and the ordering.
- **Neutrino-only tier:** ≤ 1 real input plus scale, against LS CSD(3)'s 2. It must fit NuFIT 6.0 with χ² ≲ 3–4
  (LS's value as measured in the repo).
- **Unified tier:** ≤ 12 real parameters for 22 observables (beating 14 verified, and 13 if the T′ claim is real),
  with quark data from PDG and a stated RG/threshold scheme.
- **Relation tier (partial):** a new exact mass–mixing relation with 0 parameters that holds as well as Koide does
  (within measurement error) and isn't a known one.

Fairness rules any comparison needs:
1. Count discrete choices separately and pay a look-elsewhere factor for any that were selected against data. The
   emergence pipeline's 12 integer charges and its χ²-chosen permutation fall here (see R1-survey-internal §2.2c).
2. Score against NuFIT 6.0 (or label the substitute dataset).
3. Use real σ, not the emergence code's σ = 0.2 rad.

## 7. Open points only Chazz can settle

1. Which tier is the target: lepton-only (the triple is lepton-only today), neutrino-only, or unified?
2. Does a discrete choice count against "zero parameters"? The published models don't count theirs, so comparing
   like for like means reporting both counts.
3. Is a partial relation (Koide-type) an acceptable outcome, or only a full fit?

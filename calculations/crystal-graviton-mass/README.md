---
topic: crystal-graviton-mass
title: "How stiff may a crystal substrate coupled to gravity be, given the measured graviton-mass bounds?"
question: "If a crystal substrate's shear modulus μ gives the graviton a mass m_g² = 2μ/M_Pl² (penetration length λ_G = c²/√(16πGμ)), what upper bound on μ do the GWTC-3 propagation bound and the solar-system Yukawa bounds imply, how does it compare with the Planck stiffness 4.63e113 Pa, and which bound applies in regime (a) massive TT graviton vs regime (b) only the static response screened?"
date: 2026-10-27
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-2, item #9, R1)
authors: [CKR (direction), Claude (calculator-2)]
status: complete
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [crystal_graviton_mass.py]
runs: [run-2026-10-27.txt]
requires: [python3, sympy, numpy, scipy]
ground-truth: ["M0 Planck stiffness c⁷/(ħG²) = 4.63e113 Pa (substrate-vacuum-and-lorentz)", "M1 sources' own λ_g–m_g pairs fix λ_g = h/(m_g c) (rel. diff ≤ 2.3e-3; ħ form off by −0.84)", "M2 sympy identities m_g² = 2μ/M_Pl² ⇔ λ_G = c²/√(16πGμ) (residual 0); solid-inflation 4εH²c_T² = 2μ/M_Pl² under c_T² = μ/(ρ+p) (assumption)", "M3 Zaanen steel ≈ a lightyear: 0.582 ly (order check)"]
verdict: "Regime (a) applies (Zaanen eq. 67–72: the propagating TT graviton is massive; fix-forward #17). Read as a shear modulus coupled by m_g² = 2μ/M_Pl², the Planck stiffness 4.63e113 Pa is REFUTED by every bound in both regimes: the shear modulus may be at most 3.62e10 Pa (GWTC-3 v3 propagation, regime a), 8.10e10 Pa (Bernus 2020 Yukawa, 99.7%) or 6.31e7 Pa (Mariani 2023 Yukawa, 99.7%; applies in a and b) — 10^102.2 to 10^105.9 below K_P; μ = K_P would screen gravity beyond λ_G = 2.28e-36 m."
canon: [none touched; draws from calculations/substrate-vacuum-and-lorentz (Planck stiffness K = ρ_P c²) and files/R1-literature-G7-A3.md (crew notes, literature-3 part 2/3)]
register: rigorous (M0–M2 validated; bounds are cited source values) — the m_g² = 2μ/M_Pl² coupling itself is sourced, not derived here
---

# How stiff may a crystal substrate be, given the graviton-mass bounds?

## Question

PRE-REGISTERED 2026-10-27, before any run (commit c1b03a0). Item #9 of R1 (crew
crystal-spacetime). Literature-3 (files/R1-literature-G7-A3.md part 2/3)
sourced three statements that a solid (shear modulus μ) coupled to
gravity gives the graviton a mass:

- Dubovsky hep-th/0409124 eq. 2, p. 10: the coefficient m₂² of
  −(M_Pl²/2) m₂² h_ij h_ij is the mass of the transverse-traceless (TT)
  graviton, and the same m₂ sets the shear stiffness of the Goldstone
  sector (eq. 18–19).
- Solid inflation 1210.0569 eq. 6.8: tensor mass m_h² = 4εH²c_T².
- Zaanen–Balm–Beekman, SciPost Phys. 13, 039 (2022), arXiv 2109.11325:
  gravity is Higgsed in a crystal with penetration depth
  λ_G = c²/√(16πGμ); per the summary only the *static* response is
  Higgsed, propagating waves stay massless (PDF not checked by
  literature-3; flagged there as in tension with solid inflation).

The relation under test, in symbols and read aloud:

- `m_g² = 2μ / M_Pl²` — "m sub g (the graviton mass) squared equals two
  times μ (mu, the shear modulus) divided by M sub Pl (the reduced Planck
  mass) squared", natural units ħ = c = 1, M_Pl² = 1/(8πG).
- `λ_G = c² / √(16πGμ)` — "λ sub G (lambda G, the penetration length)
  equals c (the speed of light) squared divided by the square root of
  sixteen times π (pi) times G (Newton's constant) times μ (mu)", SI.

Two regimes are reported separately:

- **(a) TT graviton massive** (Dubovsky, solid inflation): gravitational
  waves obey the massive dispersion ω² = c²k² + m_g²c⁴/ħ² ("ω (omega,
  angular frequency) squared equals c squared k (wavenumber) squared plus
  m sub g squared c to the fourth over ħ (h-bar) squared"), so the GWTC-3
  propagation bound applies.
- **(b) only the static response screened** (Zaanen claim): the
  Newtonian potential is Yukawa-suppressed, Φ ∝ e^(−r/λ_G)/r ("Φ (phi,
  the potential) is proportional to e to the minus r over λ sub G, over
  r"), propagating waves are massless; only the static (Yukawa)
  solar-system bounds apply.

## Method

One script, `crystal_graviton_mass.py`, sympy for the unit algebra,
scipy.constants (CODATA) for constants. Bounds are entered as cited
source values (below), converted to the reduced Compton length
λ̄ = ħ/(m_g c) (which is what λ_G is: 1/m in natural units) and then to
μ_max = c⁴/(16πG λ̄²). The Planck stiffness K_P = c⁷/(ħG²) is
recomputed from constants and compared; the graviton mass and λ_G that
μ = K_P would imply are reported.

Source values (entered, with units; not computed here):

| Source | Bound | C.L. | Regime |
|---|---|---|---|
| LVK, Tests of GR with GWTC-3, arXiv 2112.06861 **v3** (17 Nov 2025), Sec. VI | m_g ≤ 2.42e-23 eV/c² (43 events) | 90% credible | propagation (a) |
| same, v1 (Dec 2021), superseded by v3 | m_g ≤ 1.27e-23 eV/c² | 90% | recorded only, not used |
| Bernus et al. PRL 123, 161103 (2019), arXiv 1901.04307 | λ_g > 1.83e13 km, m_g < 6.76e-23 eV/c² | 90% | static Yukawa (a, b) |
| Bernus et al. PRD 102, 021501 (2020), arXiv 2006.12304 | λ_g > 3.43e13 km, m_g < 3.62e-23 eV/c² (99.7%); λ_g > 3.93e13 km, m_g < 3.16e-23 eV/c² (90%) | 99.7% / 90% | static Yukawa (a, b) |
| Mariani et al. PRD 108, 024047 (2023), arXiv 2306.07069 | m_g ≤ 1.01e-24 eV/c², λ_g ≥ 1.2248e15 km (122.48e13 km) | 99.7% | static Yukawa (a, b) |

The sources quote λ_g = h/(m_g c) (with h, not ħ); gate M1 checks this
convention from their own number pairs before any conversion to λ̄.

## Ground truth & validation

Gates, written before the run:

- **M0 (Planck stiffness).** K_P = ρ_P c² = c⁷/(ħG²) from CODATA
  reproduces 4.63e113 Pa of substrate-vacuum-and-lorentz (its run
  2026-07-27) to 3 significant figures. Refuted otherwise.
- **M1 (wavelength convention).** For each source quoting both λ_g and
  m_g, h c / (m_g c²) reproduces the quoted λ_g to the quoted rounding
  (relative difference < 1%), and ħ c / (m_g c²) does not. Refuted if
  the ħ form matches instead (then every conversion below uses it).
- **M2 (unit algebra, symbolic).** sympy: with M_Pl² = ħc⁵/(8πG) (an
  energy squared) and μ an energy density in J/m³ converted to natural
  units by (ħc)³, m_g²c⁴ = 2μ(ħc)³/M_Pl² gives ħ/(m_g c) = c²/√(16πGμ)
  identically (residual 0). Also: with εH² = (ρ+p)/(2M_Pl²) (Friedmann,
  ε = −Ḣ/H²) and the relativistic shear speed c_T² = μ/(ρ+p) [assumption
  from literature-3 memory, unsourced — stated, not validated], solid
  inflation's 4εH²c_T² equals 2μ/M_Pl² (residual 0). Refuted if either
  residual is nonzero.
- **M3 (order-of-magnitude check, not a gate on precision).** Zaanen's
  "steel gives about a lightyear": λ_G for μ_steel = 7.93e10 Pa
  (handbook shear modulus of carbon steel, ~79.3 GPa) is within a factor
  10 of 1 ly = 9.4607e15 m. A miss is reported, not fatal (the summary
  wording is second-hand).

## Refutation

The tested proposition: "a crystal substrate with Planck stiffness, read
as its shear modulus and coupled by m_g² = 2μ/M_Pl², is compatible with
the graviton-mass bounds." It **survives** if K_P ≤ μ_max for the bound
of its regime; it is **refuted** if K_P > μ_max. Both regimes reported;
neither outcome pre-judged here.

**Gate outcomes (run-2026-10-27.txt).** M0 PASS: K_P = 4.6329e113 Pa.
M1 PASS: h c/(m_g c²) reproduces every quoted λ_g to |rel| ≤ 2.26e-3; the
ħ form misses by −0.84, so the sources quote λ_g = h/(m_g c) and λ_G
(= ħ/(m_g c)) is 2π (two pi) shorter. M2a/M2b PASS, sympy residual 0
(M2b rests on the stated, unsourced assumption c_T² = μ/(ρ+p)). M3 PASS:
steel 7.93e10 Pa gives λ_G = 5.51e15 m = 0.582 ly.

## Key results

μ_max = c⁴/(16πG λ̄²), λ̄ = ħ/(m_g c) — "μ sub max (the largest allowed
shear modulus) equals c to the fourth over sixteen π G times λ-bar (the
reduced Compton length) squared; λ-bar equals ħ (h-bar) over m sub g times
c."

| Source (C.L.) | Regime | m_g bound [eV/c²] | λ̄ [m] | μ_max [Pa] | log₁₀(K_P/μ_max) |
|---|---|---|---|---|---|
| GWTC-3 v3, 43 events (90%) | (a) | 2.42e-23 | 8.154e15 | 3.621e10 | 103.11 |
| GWTC-3 v1, superseded (90%) | — | 1.27e-23 | 1.554e16 | 9.973e9 | 103.67 |
| Bernus 2019 (90%) | (a), (b) | 6.76e-23 | 2.919e15 | 2.826e11 | 102.21 |
| Bernus 2020 (99.7%) | (a), (b) | 3.62e-23 | 5.451e15 | 8.103e10 | 102.76 |
| Bernus 2020 (90%) | (a), (b) | 3.16e-23 | 6.245e15 | 6.175e10 | 102.88 |
| Mariani 2023 (99.7%) | (a), (b) | 1.01e-24 | 1.954e17 | 6.308e7 | 105.87 |

log₁₀(K_P/μ_max) reads "log base ten of K sub P (the Planck stiffness) over
μ sub max": the number of decades the Planck stiffness sits above the bound.

If μ = K_P: λ_G = 2.2797e-36 m = ℓ_P/√(16π) ("ℓ sub P, the Planck length,
over the square root of sixteen π"), and m_g c² = 8.66e28 eV, above the
reduced Planck energy 2.44e27 eV. Pre-registered refutation test: K_P >
μ_max for every bound in both regimes — **refuted** throughout.

## Interpretation

**What the numbers show (rigorous register, conditional on the sourced
coupling).** If the substrate's stiffness is a shear modulus and the
substrate couples to gravity the way a solid does in Dubovsky / solid
inflation / Zaanen–Balm–Beekman (m_g² = 2μ/M_Pl²), the Planck stiffness is
excluded by factors of 10^102.21 to 10^105.87 (table column), in both regimes:

- Regime (a), TT graviton massive: the binding bound is the strongest of
  propagation and static, here Mariani 2023 (μ ≤ 6.31e7 Pa, 99.7%) if the
  static potential in that theory is Yukawa with the same mass; the
  propagation bound alone gives μ ≤ 3.62e10 Pa (GWTC-3 v3, 90%).
- Regime (b), only static response screened (Zaanen): GW propagation says
  nothing; the Yukawa ephemeris bounds apply, μ ≤ 6.31e7 Pa (Mariani 2023)
  or 8.10e10 Pa (Bernus 2020, the more conservative method).

Either way the allowed shear modulus is at or below that of ordinary steel
(7.93e10 Pa); the Mariani bound (6.31e7 Pa) is below it.

**Which regime applies — settled by source (fix-forward 2026-10-27, item
#17, citing literature-4 #14 part 1/3, Zaanen–Balm–Beekman 2109.11325v2
OPENED-PDF).** Regime **(a)** applies. Zaanen eq. 67 is a mass term for
the *propagating* helicity-±2 graviton,
L_MG = Σ_a c²/(64πG) (ω² − c²q² − m_G²) |h^(2,a)|² ("script L sub MG
equals the sum over the two helicity-two polarisations a of c squared over
sixty-four π G, times ω squared minus c squared q (wavenumber) squared
minus m sub G squared, times the squared magnitude of h two-a"), with
m_G = √(16πGμ/c²) (eq. 68, frequency units) and λ_G = c²/√(16πGμ)
(eq. 69), and the strain correlator has poles at ω = √(c²q² + m_G²)
(eq. 72). What stays massless are the *phonons* (helicity ±1 and 0, which
do not couple to the helicity-2 graviton, eq. 79); "static" in the paper
means gravitons couple only to static shear stress. The earlier summary
reading ("only the static response is Higgsed") was a misreading. Zaanen,
Dubovsky (m₂ = TT mass) and solid inflation agree, so the GWTC-3
propagation bound applies (μ ≤ 3.62e10 Pa, 90%). Zaanen's scope is
linearized and stationary (p. 27). Zaanen's steel check (μ = 1e11 Pa →
λ ≈ 3e15 m ≈ 1 ly, p. 25) is consistent with M3 (7.93e10 Pa → 5.51e15 m).
Regime (b) is kept below as the conditional it was pre-registered as.

**Original text (2026-10-27 run), superseded by the paragraph above:**
**Which regime applies when — not settled here.** The run does not decide
between (a) and (b). Literature-3 records solid inflation (tensor mass
4εH²c_T², a cosmological solid filling FRW) and Zaanen (summary: static
response only, a crystal transparent to GWs) as in tension, with the
Zaanen PDF unchecked. Whether a massive TT mode also gives a Yukawa static
potential depends on Dubovsky's other masses (m₀, m₁, m₃, m₄), not
computed here. The bound in (b) is the static one either way, so the
verdict does not depend on this.

**What the numbers do not show.** (1) That canon's "stiffness" is a shear
modulus: substrate-vacuum-and-lorentz fixes a stiffness *scale* by
dimensional analysis (K = ρc², a bulk-type modulus); a fluid (μ = 0)
carries no graviton mass by this mechanism and is untouched. (2) That the
substrate couples to the metric as a solid on GR (route A2); if the
substrate *is* the metric there is no separate μ to bound. (3) Anything
about helicity content (crystal-substrate-modes). (4) The GWTC-3 bound
used is arXiv v3 (2.42e-23 eV); the widely quoted 1.27e-23 eV is v1 and
superseded by the collaboration — it would only tighten μ_max.

## Canon disposition

None touched. Calculations alone do not change the version. Feeds the
lead / Chazz question (literature-3 flagged it): is canon's "stiffness" a
shear modulus of a solid coupled to the metric? If yes, this topic
excludes a Planck-stiff value; if it is a bulk modulus or the substrate is
the metric itself, this topic does not apply. Draws from
calculations/substrate-vacuum-and-lorentz (K_P).

## Reproduce

```
pip install -r calculations/requirements.txt sympy
cd calculations/crystal-graviton-mass && python3.11 crystal_graviton_mass.py
```

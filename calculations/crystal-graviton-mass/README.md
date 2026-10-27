---
topic: crystal-graviton-mass
title: "How stiff may a crystal substrate coupled to gravity be, given the measured graviton-mass bounds?"
question: "If a crystal substrate's shear modulus μ gives the graviton a mass m_g² = 2μ/M_Pl² (penetration length λ_G = c²/√(16πGμ)), what upper bound on μ do the GWTC-3 propagation bound and the solar-system Yukawa bounds imply, how does it compare with the Planck stiffness 4.63e113 Pa, and which bound applies in regime (a) massive TT graviton vs regime (b) only the static response screened?"
date: 2026-10-27
logged: 2026-10-27
session: crew/crystal-spacetime-elastic-substr-0b38 (calculator-2, item #9, R1)
authors: [CKR (direction), Claude (calculator-2)]
status: ongoing (pre-registered; not yet run)
version-context: "v0.27.1 (lab provenance; no version bump)"
scripts: [crystal_graviton_mass.py]
runs: []
requires: [python3, sympy, numpy, scipy]
ground-truth: [see Ground truth & validation — gates M0-M2 written before the run]
verdict: "(pending run)"
canon: [none touched; draws from calculations/substrate-vacuum-and-lorentz (Planck stiffness K = ρ_P c²) and files/R1-literature-G7-A3.md (crew notes, literature-3 part 2/3)]
register: "(pending run)"
---

# How stiff may a crystal substrate be, given the graviton-mass bounds?

## Question

PRE-REGISTERED 2026-10-27, before any run. Item #9 of R1 (crew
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

## Key results

(pending run)

## Interpretation

(pending run)

## Canon disposition

None. Calculations alone do not change the version. Whether canon's
"stiffness" is a shear modulus at all is a question for Chazz
(literature-3 flagged it), not settled here.

## Reproduce

```
pip install -r calculations/requirements.txt sympy
cd calculations/crystal-graviton-mass && python3.11 crystal_graviton_mass.py
```

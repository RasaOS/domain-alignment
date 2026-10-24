# R1-literature — θ₂₃ obstruction: what is already known

Worktree: crew/flavor-obstruction-lab (base v0.27.0 line). Cross-repo picture is in the manager's
`/Users/chazzromeo/rAI/galt-crews/flavor-obstruction/files/R1-audit.md` and `plan.md`; not redone here.
Paper v2 = `/Users/chazzromeo/rAI/Flavor/theta23_obstruction_paper.tex` (untracked there).

## 1. TL;DR
- Not answered. No topic in `calculations/` tests D1, D2, D4, D5 or D6 as a source of Q on E; D3 is only touched indirectly (mirror-orientation-null).
- The obstruction itself is already in canon (Thm 1–2 kept, Thm 3 withdrawn v0.20.1) and paper v2 states exactly what Q must satisfy (tex:399-410).
- Premise check (E = μ–τ plane; θ₁₂, θ₁₃ ≠ 0; quasi-degeneracy vs Δm²₃₁): nowhere in the repo, and paper v2 proves only on 2×2 (tex:449-452).
- Paper v2 itself names D1 (RG) as its continuation (tex:461-466) and D1's gate refs (Antusch, Casas, Harrison–Scott) are in or near its bib (tex:520).
- I could not read NuFIT 6.0 Table 3 numbers (PDF unextractable); no NuFIT value below is quoted from me.

## 2. Inside the repo
Verdict overall: **not done**; background partly done. Line numbers are in the file named.

**The obstruction and its status**
- `content/framework/flavor-alignment.md:33-51` Thm 1 (SO(2) in E; seesaw "does not lift it", l.48-51); `:53-70` Thm 2 (A=αH_e+βH_ν); `:72-123` Thm 3 corrected: 𝓔 flat on exact premise (l.89-91), argmin θ₂₃→0 with slope (l.92-94); code fixes θ₂₃ by scoring vs 45°/49° (l.100-111).
- `content/EQUATIONS.md:163` flavor row; `:351-367` correction record.
- `calculations/flavor-transport/README.md:128-136` (Test G: flat, then θ₂₃→0, 4000-draw mean 0.000°), `:213-216` its own pointer: near-maximal needs a mechanism landing at the anti-aligned corner; `:209-212` the degenerate block is an assumption, must come from operator symmetry. `CODE-AUDIT.md:19-35` (45°/49° target; un-targeted ≈3–5°, 4.5° at l.29).
- `calculations/flavor-transport/README.md:138-145` Test H: κ-hop operator max folded θ₁₃ = 0.046° vs 8.6° needed.
- `content/tables/sm-parameters.md:104,107,109`: θ₂₃ "relabel, no value derived"; Σmν≲0.12 eV, framework doesn't fix scale or Dirac-vs-Majorana; Majorana phases "wholly unaddressed".

**Per candidate**
- **D1 scale/RG:** no topic. `derive-coupling-rg`, `drive-running-fixed-point` are gauge-coupling RG, not Weinberg-operator running (title-level only; I did not read them). Paper v2 proposes it (tex:461-466) and Cor. external cites RG as example (tex:406-409). Ask adds: the computation.
- **D2 Majorana phase:** no topic. grep for Majorana in calc/content finds only sm-parameters.md:104,109 (unaddressed) and parity-violation.md:102 (sterile, interpretive). Ask adds: everything. Note paper v2 abstract defines H_ν = m_ν m_ν† (tex:68), which erases phases (manager audit l.88).
- **D3 harmonic/frequency:** `sub-cycle-repair-vs-corpus` (README.md:91 index; V_m=mℤ_N subgroup, closed under mixing, real, Aut-invariant; "costs every specific prediction"), `content/framework/selection-rule.md:97-134`. `mirror-orientation-null` (index l.112, README.md:28): no clean signal; divisor θ=78.7° ≠ 49°; Δφ* at 12th percentile of 20k random subsets; rotor→angle map is a free choice; says a well-posed test needs real H_e, H_ν, leaving only the antisymmetric/CP-odd piece. `mirror-breaking-engine` (README.md:18): SSB real, asymmetry O(1) = mixing scale, not mass hierarchy. `multiplicity-amplitude` NEGATIVE (README.md:18). `kk-tower-selection` (index l.161): selection is scale-free, fixes neither R nor N. Ask adds: a Q on E from V_m labels with a random-label null.
- **D4 fourth generation direction (3+1):** no topic. `vocabulary.md:64` mentions sterile neutrinos as "hidden/forbidden alignments", interpretive only; `parity-violation.md:102`. Closest: `ncg-framework-map` (index l.127): framework internal space is ℂ³ (dim 3), NCG's "higher-D Hilbert space" is a dim-96 labelling, not a spatial axis. Ask adds: ℂ⁴ compression test.
- **D5 Lorentz 4D:** `cl3-1-signature` README.md:15: Cl(3,0)=even part of Cl(1,3); 4th direction forced timelike given that demand; does not show physical realization. `causal-invariance` (not read). Nothing on Hermitian Q on E. Ask adds: the lift.
- **D6 rotational/polarization:** `rotational-dof-selection` README.md:20: orientation sector under-counted, D^l⊗D^1, I_h invariants l=6,10,12,15..., non-abelian compounding, Berry phase; "enrichment/gap-map, NOT a prediction"; assumes icosahedral symmetry, which it says is in tension with the commensurate law. Nothing on flavor E. Ask adds: polarization term as Q.
- Dimension-as-input background: `spectral-dimension` README.md:15 (dimension = ω(n), an input); `prime-dimension-ladder` README.md:15; `six-d-embedding-icosahedral` README.md:15; `extra-dimensional-gravity` README.md:15 (N a free parameter, ADD disfavored). None addresses neutrino orientation.
- **Premise check:** not in repo. flavor-transport Test F says the flat 2D μ–τ block "is imposed by hand" (README.md:123-126). `zero-parameter-scorecard` README.md:17,37 uses the θ₂₃ octant band [42°,49°] as hardcoded vintage values; PMNS ordering is a canon-conceded miss.
- Sources ledger: `SOURCES.md:137-151` registers v1 only (NuFIT 5.2). Paper v2 unregistered (as the manager noted).

## 3. Outside the repo
Opened (abstract page only unless noted):
- NuFIT-6.0, Esteban et al., JHEP 12 (2024) 216, arXiv:2410.05380 (https://arxiv.org/abs/2410.05380). Abstract: θ₂₃ octant ambiguity, no clear indication larger or smaller than 45°; δ_CP consistent with CP conservation within 1σ for NO; for IO δ_CP≈270° favored over CP conservation at >3.6σ; with SK atmospheric χ² the fit prefers NO, Δχ²=6.1; 3σ relative precisions ≈13%, 8%, 15%, 6% for θ₁₂, θ₁₃, Δm²₂₁, |Δm²₃ℓ|. Best-fit numbers are in its Table 3; **I could not extract them** (PDF stream unreadable, nu-fit.org refused connection). The audit's "θ₂₃≈49°, δ≈197°/286°, Δm²₃₁≈2.5e-3" are NOT confirmed by me.
- Antusch, Kersten, Lindner, Ratz, "Running neutrino masses, mixings and CP phases: analytical results and phenomenological consequences", Nucl. Phys. B674 (2003) 401, arXiv:hep-ph/0305273 (https://arxiv.org/abs/hep-ph/0305273). Abstract: analytic RG formulae for masses, angles, phases; effect of Dirac and Majorana phases on running. Formulas not read.
- Casas, Espinosa, Ibarra, Navarro, "Naturalness of nearly degenerate neutrinos", Nucl. Phys. B556 (1999) 3, arXiv:hep-ph/9904395 (https://arxiv.org/abs/hep-ph/9904395). Abstract: radiative corrections to nearly-degenerate neutrinos in bimaximal mixing; vacuum solar solution always excluded; see-saw allows large-angle MSW. The "angles depend on CP parities" statement in the manager's audit is NOT in the abstract; I did not verify it. Also not opened: Casas et al. 1999/2000 follow-ups.
- Harrison & Scott, "μ–τ reflection symmetry in lepton mixing and neutrino oscillations", Phys. Lett. B547 (2002) 219, arXiv:hep-ph/0210197 (https://arxiv.org/abs/hep-ph/0210197). Abstract: equal moduli of corresponding μ and τ flavour-eigenstate elements; Dirac case = μ–τ exchange combined with CP. The θ₂₃=45°, δ=±90° consequence is not in the abstract; I did not read the body.
- DESI DR2 results II, arXiv:2503.14738 (https://arxiv.org/abs/2503.14738): quoted in abstract view, Σmν<0.064 eV (ΛCDM) and <0.16 eV (w₀wₐ), DESI+CMB. Planck 2018 not opened (repo cites Σ≲0.12 eV at sm-parameters.md:104).
- 3+1: search only. Reviews listed: arXiv:1609.07803 (Sterile Neutrinos: An Introduction to Experiments), arXiv:2110.02351. Search snippet: IceCube best fit Δm²₄₁=5.0 eV², |U_μ4|²=0.04, |U_τ4|²=0.006 and a ~1.35 eV² point. I did not open these papers; **the current sterile bound is not established by me.**
- Cited by paper v2 bib, not opened by me: Xing–Zhao arXiv:1512.04207; King–Luhn arXiv:1301.1340 (tex:525-531). Paper v2 bib comment says web-verified 2026-07-27 (tex:494).

## 4. Standard counterparts
Already mapped in `content/vocabulary.md`: Alignment operator (v2) → linear pencil of Hermitians (l.153); Crack in the cosmic mirror → neutrino chirality (l.62); Hidden/forbidden alignments → sterile neutrinos/BSM (l.64); Sector projector P̂_m (l.63); Flavor alignment row in EQUATIONS.md:163.
Lacking (proposed, not added):
| Ask term | Standard counterpart |
|---|---|
| E / residual SO(2) in μ–τ plane | residual (flavor) symmetry / degenerate-eigenspace basis ambiguity; μ–τ symmetry |
| Q on E | μ–τ-breaking term in the neutrino mass matrix |
| "other dimension" D1 | RG running (scale) |
| D2 | Majorana phases / CP parities |
| D3 | no standard counterpart; nearest: flavor symmetry with discrete charges (King–Luhn) |
| D4 | 3+1 sterile neutrino, active-sterile mixing U_s4 |
| D5 | Cl(1,3) spacetime algebra; Lorentz/boost generators |
| D6 | internal (spin/polarization) degree of freedom |
| quasi-degenerate pair | quasi-degenerate neutrino spectrum |

## 5. Known answers to check against
- Harrison–Scott μ–τ reflection ⇒ θ₂₃=45°, δ=±90° (consequence as the audit states; not verified in body).
- Paper v2 closed forms: Tr(H_e H_ν(θ)) = 2c_ec_ν+½δ_eδ_ν cos2(θ+ψ₀) (tex:293-297); 𝓔=½δ_e²δ_ν² sin²2(θ+ψ₀) (tex:343-344). The verifier checks them to <1e-14 (tex:481-489); not run by me.
- Exact-degeneracy: 𝓔≡0 (tex:339).
- Internal anchors: flavor-transport Test G (mean 0.000°, none near 45°); framework un-targeted θ₂₃≈3–5° (CODE-AUDIT.md:29).
- NuFIT 6.0 Table 3 values, ordering Δχ²=6.1 for NO with SK; cosmology Σmν <0.064 (DESI+CMB ΛCDM). Σmν ≥ √Δm²₃₁ + √Δm²₂₁ is arithmetic from the table values; the quasi-degeneracy m₂≈m₃ tension needs the table numbers I do not have.
- RG gate: reproduce Antusch et al. analytic formulae numerically (not read).

## 6. Open points only Chazz can settle
- Is E meant to be exactly the μ–τ flavor plane (θ₁₂=θ₁₃=0) or a tilted degenerate eigenspace? The canon text says "exact or approximate" (flavor-alignment.md:36) without saying which.
- Does he accept H_ν=m_νm_ν† (phases erased) as the object, or should D2 use m_ν itself? Canon does not establish Majorana vs Dirac (sm-parameters.md:104,109).
- D3: which labels does μ vs τ carry on the V_m cycle? No canon assigns them (sub-cycle law gives sectors, not flavors). Needs his ruling, not an extrapolation.
- D4/D5/D6 are the framework's own "extra dimension" ideas with no canon definition of the extra direction in flavor space; the definition of "scaled apart" is his.
- Register paper v2 as a source (SOURCES.md has v1 only) once ingestion allows.

Verdict: proceed with changes

Scope: item #11 (objections 1-8, the first wave) and item #15 (objections 9-15, the second wave, plus a review of 1-8 against what was built). Both are review-stage challenges of R1. The computations are sound where they were run. The objections are about registration: what gets presented as a finding, what is already in the literature, and what is unrun but phrased as a wall. Items marked [memory] are mine and not opened; the lead should treat them as leads, not citations.

## 1. QB3 "½∇×v = Lense–Thirring" is the textbook gravitomagnetic field, not a property of the river

Evidence: `calculations/crystal-substrate-modes/run-2026-10-26.txt:56` prints `v_i + g_ti = [0, 0, 0]`. Lowering v with the slice metric (`crystal_substrate_modes.py:297`, `v_lo = h * v_up`) returns exactly −g_ti, the shift covector. QB3 therefore computes ½∇×(g_ti), which is how gravitoelectromagnetism defines the gravitomagnetic field (the vector potential is A_g ∝ g_0i) [memory: MTW §19, Mashhoon's GEM reviews]. At O(a) Kerr is the Lense–Thirring metric, g_tφ = −2J sin²θ/r. Its curl is a dipole field by the same algebra as a magnetic dipole's A_φ, which is why the result holds "at all orders in M": slow-rotation Kerr is exact in M at O(a). The literature-3 note (#8 part 1) gives Hamilton–Lisle eq. 76: the velocity is a pure gradient, so the flat (Doran-Cartesian) curl of v is 0 for every a. The two curls disagree only in which metric lowers the index. The README sentence "frame dragging is present in the river's spatial curl even though the 4-velocity field has zero vorticity" frames a convention as a physical tension.
Cheaper/safer path: re-register QB3 in the record as "reproduces the standard GEM dipole from g_ti (validation)", and drop the "even though…" framing. Do not carry it into a synthesis or a canon proposal as a crystal/river result.

## 2. The "graviton-mass wall" on route A2 is unrun and rests on a [memory] relation, and a sourced paper may contradict it

Evidence: R1-derivation.md:208-229 marks Step 10 "[memory — mapping, NOT yet verified]" and Step 11 "[conjecture]". The m_g² = 2μ/M_Pl² replacement in the literature-3 note #8 part 2 is "hand algebra, unrun", and it uses "relativistic shear μ = c_T²(ρ+p) [memory]". In the same note, Zaanen–Balm–Beekman 2022 (2109.11325, OPENED-SUMMARY) says "only static response is Higgsed… a perfect crystal is transparent to GWs".
Cheaper/safer path: no "wall" language in any synthesis until (a) the Zaanen PDF is opened on the static vs propagating question, and (b) a calculator topic fixes the factor.

## 3. The wall's direction depends on which modulus is Planck-sized, and canon does not say

Evidence: R1-derivation.md:222-226 takes μ ~ the 4.6×10¹¹³ Pa "Planck stiffness", which is an input in `substrate-vacuum-and-lorentz`, not a shear modulus. With μ = ρc² and a cosmological ρ, m_g sits at the Hubble scale.
Cheaper/safer path: state the wall as conditional, and send the modulus/density identification to Chazz.

## 4. Route A1 "closed" is correct but already known, and its scope is linear single-mode

Evidence: crystal-substrate-modes README Interpretation. A vector field carries helicity ≤ 1, a standard representation-theory fact. The run confirms it but tests nothing new.
Cheaper/safer path: add "linear, single-mode" to the verdict scope, and present it as validation of a known no-go.

## 5. §8 G-b and the traceless variant are already in the literature

Evidence: R1-derivation.md:563-583. G-b is the projectable-Hořava extra scalar [memory: Hořava 2009; Blas–Pujolas–Sibiryakov]. For the traceless variant ω ∝ k², literature-3 #8 part 3 has Xu cond-mat/0602443 (ω ~ k²) and Gu–Wen 0907.1203 (ε ~ k³). Afxonidis et al. 2024 (2311.01818) is a Lorentz-covariant dipole-symmetry case that still carries lower-spin extras.
Cheaper/safer path: re-tag these as [mainstream] and have literature open the papers.

## 6. Step 23-25 "only gauge redundancy removes h = 0, ±1" is too strong

Evidence: R1-derivation.md:534-551. It omits (a) Lagrange-multiplier / residual-symmetry phases [memory: Rubakov hep-th/0407104; Dubovsky hep-th/0409124 m₀ = 0 phase], and (b) lattice anisotropy: under a cubic group l = 2 splits into E + T₂, so Schur does not force one common gap. Anisotropy pays instead in direction-dependent speeds.
Cheaper/safer path: reword to "gauge redundancy or a constraint", restricted to isotropic, all-components-dynamical theories.

## 7. River continuity caveat: correct, but known, and it is a statement about the slicing

Evidence: river README.md:15, 164-169, which themselves cite Visser 1998. HL §III.I: the flat background has no observable meaning.
Cheaper/safer path: label it "known (Visser 1998); confirmed" in the synthesis.

## 8. Reproducibility: sympy missing from requirements.txt

Evidence: river README.md:189 and crystal README.md:220.
Cheaper/safer path: add sympy to requirements.txt.

---

# Second wave (item #15)

## Review of 1-8 against what was built

- **1: NOT answered.** `calculations/crystal-substrate-modes/README.md:282-288` still reads "So frame dragging is present in the river's spatial curl even though the 4-velocity field has zero vorticity". The addendum (README:262-264) keeps QB3 "exploratory" and does not say it is the curl of g_ti. This reopens the item that owns crystal-substrate-modes (#6/#12), on objection 1.
- 2: partly answered. `crystal-graviton-mass` ran the numbers but says "Not settled: which regime applies (Zaanen PDF unchecked)" (done note #9). Its M2 gate holds the solid-inflation equivalence "ONLY under unsourced c_T² = μ/(ρ+p)". Still conditional; objection 10 builds on this.
- 3: answered by `crystal-stiffness-split` (a). See 9-10 for what that answer does not cover.
- 4, 7: not visible in the records. Their verdict lines are unchanged. Low priority: synthesis wording.
- **5: partly.** `tensor-substrate-modes/README.md:155` says "I don't know whether the ω ∝ k² result is published", but the crew's own literature note cites Xu cond-mat/0602443 (ω ~ k²). See objection 12.
- **6: NOT answered, and the build contradicts the record's own wording.** `tensor-substrate-modes/README.md:138` says "Gauge redundancy is the only way out". README:116 and 143-145 then remove the scalar by imposing R⁽³⁾ = 0 "by a multiplier" (README:153: "imposed by hand"). That is a constraint, not a gauge redundancy: without time reparametrisation there is no gauge symmetry behind it. The run demonstrates the mechanism objection 6 said was omitted.
- 8: answered in `calculations/requirements.txt` (sympy>=1.12, mpmath>=1.3, commit c01c526). But the stale line "needs sympy (not in requirements.txt)" remains at `crystal-substrate-modes/README.md:312`, `tensor-substrate-modes/README.md:171` and river README:189.

## 9. tensor-substrate-modes: the ω² = −c²k² scalar is the known projectable-Hořava scalar instability, and it hinges on an unstated kinetic-metric choice

Evidence: the method fixes the kinetic term to the Frobenius product Ȧ·Ȧ (README:29-30, "the kinetic metric is the Frobenius product"). In Hořava gravity the kinetic term is KᵢⱼKⁱʲ − λK². Frobenius is the λ = 0 member; GR's DeWitt supermetric is λ = 1. The projectable-Hořava IR scalar has ω² ∝ −(λ−1)/(3λ−1)·c²k² [memory: Koyama–Arroja 2009; Blas–Pujolas–Sibiryakov 2009; Sotiriou review 2010]. At λ = 0 this is exactly −c²k², the run's number. For 1/3 < λ < 1 the sign flips and the mode becomes a ghost instead. README:141 calls the result "the linearized form of GR's conformal-mode sign" and "sharpens Step 25". It is a known result at one value of a free parameter the record does not name.
Cheaper/safer path: in the record, name the kinetic metric as λ = 0, cross-link Hořava, and either scan λ (one extra symbol in the existing script) or drop "sharpens". The conclusion "spatial gauge alone is not enough" survives for every λ [memory]. The novelty claim does not.

## 10. tensor-substrate-modes G4b is mislabelled "Pretko-type" and is a known result

Evidence: R1-derivation.md:578 and the tensor README's interpretation item 4 call the traceless gauge Aᵢⱼ → Aᵢⱼ + ∂ᵢξⱼ + ∂ⱼξᵢ − (2/3)δᵢⱼ∂ₖξₖ "Pretko-type". Literature-3 #8 part 3 records Pretko 1702.07613's gauge as Aᵢⱼ → Aᵢⱼ + ∂ᵢ∂ⱼα: one scalar gauge function, 5 modes including h = 0, ±1. That is a different theory. The traceless vector-gauge case with ω ~ k² is Xu cond-mat/0602443 (abstract, same note) [memory: also Rasmussen–You–Xu 2016]. README:155 "I don't know whether published" is answerable from the crew's own files.
Cheaper/safer path: relabel it "Xu-type (vector-charge, traceless)", cite Xu 2006, and register G4b as a reproduction of a known result.

## 11. crystal-stiffness-split (a) "passes every bound" checks only the graviton-mass bound. A Hubble-mass graviton has a strong-coupling scale, and that is not checked

Evidence: stiffness-split README:15 and 156-160. Literature-3 #8 part 2 (Dubovsky OPENED-PDF) gives the cutoff Λ = (m M_Pl)^½. My hand arithmetic, unrun, do not quote: m_g c² = 3.52×10⁻³³ eV and reduced M_Pl ≈ 2.4×10²⁷ eV give Λ ≈ 3×10⁻³ eV, i.e. ħc/Λ ≈ 70 μm. That sits at the sub-millimetre torsion-balance range. If the phase instead has the Fierz–Pauli-type Λ₃ = (m²M_Pl)^⅓ [memory], ħc/Λ₃ is of order 10³ km, inside the solar system. Either way the effective theory behind eq. 1 stops being valid at a length short enough that "passes all bounds" is not established. README:182-185 lists the scalar-sector and fifth-force checks as not done, but the verdict line does not.
Cheaper/safer path: verdict wording "passes the graviton-mass bounds; strong-coupling scale and fifth-force not checked". A follow-up calc computes Λ for the solid's phase (Dubovsky eq. 2 masses) against Eöt-Wash and lunar-laser-ranging scales.

## 12. stiffness-split (a) is internally inconsistent with the relation that makes eq. 1 match solid inflation

Evidence: `crystal-graviton-mass` M2 (done note #9) says the solid-inflation form equals 2μ/M_Pl² "ONLY under unsourced c_T² = μ/(ρ+p)". Setting c_T = c then gives μ = (ρ+p)c², not ρc². If the substrate's energy is the critical density and behaves like the vacuum (w ≈ −1, so ρ + p ≈ 0), that relation gives μ ≈ 0 for finite c_T. The (a) choice μ = ρ_c c² contradicts the identity it relies on, except for a w ≈ 0 substrate, which would be cold matter, not a vacuum. A cosmological solid with μ ~ ρc² is also Bucher–Spergel "solid dark matter/energy" (1999) [memory], which has its own equation-of-state constraints and is not cited.
Cheaper/safer path: state that (a) assumes ρ + p = ρ_c (w = 0). Ask Chazz whether the substrate's energy is vacuum-like. Cite Bucher–Spergel as the precedent.

## 13. stiffness-split (b) "bulk-stiff, shear-soft" is the superfluid/fluid vacuum that the audit records Chazz as rejecting

Evidence: R1-audit.md:6: "Chazz's stated picture answers open point 1: a solid crystal (shear rigidity), not a superfluid." stiffness-split README:162-165: for every allowed μ, ½ − ν < 10⁻¹⁰³ and c_T ≤ 1.3×10⁻⁴³ m/s. Shear waves effectively do not move, so the medium is a fluid for all observable purposes. README:170-174 then links this to the river model's need for a fluid. The "escape" passes the wall by giving up the shear rigidity that defined the request. c_L = c(1 + …) is also an input, by construction: README:85-87 pre-registers ρ = ρ_P precisely so that K_P = ρ_P c².
Cheaper/safer path: report (b) to Chazz as "the wall forces the crystal to be a fluid (Volovik-type); does the picture survive that?". Do not present it as a crystal that passes, and do not quote c_L = c as an output.

## 14. Q-B addendum: ζ is a tetrad-connection component, so it is frame-dependent, and the T5 "refuted in the stronger direction" refutes an identification, not micropolar physics

Evidence: crystal-substrate-modes README:80-81 and 90. ζ enters ω_km, the connection of Hamilton–Lisle's chosen vierbein (eq. 36, e_m^μ = δ + α_mβ^μ, literature-3 #8 part 1). A local Lorentz rotation of the tetrad changes ω_km, so ζ is not an observable field. HL say the flat background has no observable meaning (README:260-262 repeats this). T5 (README:225, 250-253) then treats w = ζẑ as a material microrotation in flat derivatives and finds the spin-balance system full rank. That shows "ζ in HL's frame is not a micropolar spin field in a steady no-body-couple flow". It does not show anything about κ_v or micropolar media. The smallest singular value, 0.079, is "not a margin I calibrated" (README:259-260). The r^(−3/2) vs r^(−3) comparison with Lense–Thirring (README:249) also compares a gauge-dependent quantity with an observable one.
Cheaper/safer path: re-register T5 as "the HL-frame twist is not a micropolar spin (identification fails)". Drop "κ_v conjecture refuted, stronger" from the commit/verdict summary. Any frame-dragging comparison must go through gauge-invariant quantities (HL eq. 77-79 or gyroscope precession), which the record lists as not run.

## 15. The second wave's headline numbers are conditional on eq. 1, which is "an input, taken as given"

Evidence: stiffness-split README:41-45: eq. 1 is "an input, taken as given"; `crystal-graviton-mass` "Not settled: which regime applies (Zaanen PDF unchecked)". The refutation of a Planck-shear crystal (K_P/μ_max = 10^102-10^106) and the pass of (a) both inherit it. In the Zaanen regime (propagating waves unHiggsed) neither number constrains GW propagation at all.
Cheaper/safer path: one literature read of the Zaanen–Balm–Beekman PDF before the R1 synthesis. Every μ_max and m_g figure carries "if eq. 1 applies to propagating TT waves".

## Blast radius

- No canon touched in any topic. The risk is the R1 synthesis to Chazz. Unfixed, it would report: frame dragging from substrate flow (1); a novel scalar instability (9) and a novel k² graviton (10); a cosmological crystal that "passes every bound" (11, 12); a Planck-bulk crystal that survives (13); a refuted micropolar conjecture (14). Each would be read as a crew result, and canon proposals (EQUATIONS.md:176 Reconciliations, derivation §5/§8.5) would build on them.
- Owners to reopen: crystal-substrate-modes (#6/#12) on 1 and 14; tensor-substrate-modes (#10) on 6, 9 and 10; crystal-stiffness-split (#13) on 11-13; crystal-graviton-mass (#9) on 15.
- Who notices: Chazz at synthesis, and any later audit sweep. The repo has already run five overclaim corrections (v0.20.1-v0.20.5 in CLAUDE.md).

## Assumptions

- That the PG/Doran river velocity and the HL tetrad twist are physical substrate fields. HL say the flat background is unobservable, and ζ is tetrad-dependent.
- That canon's "stiffness" names a shear or bulk modulus at all, and what the substrate's inertia and equation of state are (12, 13).
- That eq. 1 (m_g² = 2μ/M_Pl²) applies to propagating waves (15).
- That the Frobenius kinetic metric is the natural one for a tensor substrate (9).
- That OPENED-SUMMARY sources (Zaanen 2022, Pretko 2017, Xu 2006) say what their summaries say.

## What would change the verdict

- To proceed: wording fixes in four records (1, 6, 9, 10, 13, 14 and the stale requirement lines), plus one literature read (Zaanen PDF, 15). Optionally a λ-scan (9) and a strong-coupling calc (11). None of these is large.
- To stop: if the R1 synthesis or any canon proposal goes out carrying 1, 11 or 13 as stated before they are re-registered.

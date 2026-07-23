# calculations/ — the lab notebook

Every piece of math, numerical work, or scripted calculation done for
this domain gets a **topic folder** here: the record, the exact script,
and the captured run — so any result in the corpus can be traced to the
code and numbers that produced it, and re-run years later.

Repo-side only (not installed to consumers; outside the `content/`
manifest — like `reference/`). The discipline is enforced by the
**`/calc` skill** (`content/skills/calc/SKILL.md`).

```
calculations/
  README.md                 <- this ledger (index + contract)
  TEMPLATE.md               <- copy-me topic record
  requirements.txt          <- shared deps for the suite
  <topic-slug>/
    README.md               <- the record: stamped metadata + narrative
    <script>.py             <- the exact code that produced the numbers
    run-YYYY-MM-DD.txt      <- captured output, env-stamped
```

## The contract (how a calculation gets logged)

1. **One topic = one question.** Name the folder a short kebab-case
   slug of the question (`projected-schrodinger`), not of the method.
2. **Copy `TEMPLATE.md`** to `<topic>/README.md` and fill **every**
   metadata field — date, session, version-context, scripts, runs,
   ground truth, verdict. An unfilled field is a hole in provenance.
3. **Commit the script beside it** — the exact code that produced the
   numbers, runnable as-is (no scratchpad paths, no absolute paths).
4. **Capture the run.** Prepend the env stamp (date · corpus version ·
   session branch · python/numpy/scipy versions · command), save as
   `run-YYYY-MM-DD.txt`, commit it. The record quotes key numbers; the
   capture holds them all.
5. **Validate before interpreting.** A solver must reproduce a *known*
   answer (closed form, scipy special functions, a theorem) before its
   novel numbers mean anything. The record's Ground-truth field says
   what anchored it.
6. **Add the index row** below (newest first).
7. **If the result touches canon** — a new equation, a re-statused row,
   a ruling — follow the normal ingestion protocol (`CLAUDE.md`):
   EQUATIONS.md row, source record if it's a ruling, CHANGELOG, version
   bump. Link record ↔ canon both ways.
8. **Versioning:** a calculation alone does not bump the Element
   version (it is lab provenance, like `reference/`); the canon changes
   it motivates do.

## Index

| Topic | Date | Status | Question | Verdict |
|---|---|---|---|---|
| [dirac-selection](dirac-selection/README.md) | 2026-07-23 | complete | Does the divisor selection live *in* a Dirac operator (its spectrum/commutant), or in the closure of the cycle? | **CLOSURE, not the operator.** A function on Z_N can only have a period dividing N, so realizable periods = exactly the divisors, mult. φ(d) (Σ=N, Gauss) — a topological fact of the closed cycle, discriminating (open line → no selection; random Hermitian → participation 181 vs the generator's 1). spec(D)=sin(2πk/N) is **not** the divisor set, and on the free ring ‖[P_d,S]‖≈2e-15 **but an arbitrary diagonal mask commutes too** → [P,H]=0 singles out nothing there. Independently **corroborates selection-rule.md §13**. **Flags spectral-triple.md §1** (D_geom=Φ̂ is the number operator; divisors are imposed by the projector algebra, trivially-commuting on the free ring — postulated input, not Dirac-derived) → **candidate clarification, surfaced for ruling (no bump).** |
| [flavor-transport](flavor-transport/README.md) | 2026-07-19 | complete | Does the 1-3-7 "transport layer" explain the flavor problem — the bridge triad-open=degenerate=neutrinos, triad-closed=pinned=charged leptons, 7-region=transport seam giving θ₂₃/PMNS/hierarchy? | **BRIDGE FALSIFIED — all five gates fail.** (E) triad-open≠degenerate (r=+0.30 wrong sign; degeneracy tracks non-abelian Aut, r=+0.84, both-ways counterexamples). (F) {1,2,5} is itself triad-OPEN (0/3) and D_F shows no natural μ-τ degeneracy (gaps ≈κ=0.24 — the 2D-∝I block is imposed). (G) the alignment functional does **not** predict near-maximal θ₂₃: literal premise → flat (permits all); any slope → argmin co-diagonalizes → θ₂₃→0 (4000-draw mean 0°), θ* inherited 1:1 from φ_e. **Flagged flavor-alignment.md §4/Thm 3 as internally inconsistent** (argmin = zero mixing, contradicting its "near-maximal" claim) → a code audit of `Yukawa-Emergence` (`CODE-AUDIT.md`) confirmed θ₂₃ is fixed by scoring against the measured 45°/49°, not derived → **§4 corrected in v0.20.1** (fit construction; Thm 1–2 intact). (H) κ-hop mass operator can't make even one PMNS-sized angle (max folded θ₁₃=0.046° vs 8.6°). (I) 7-region is an isomorphic copy of the bulk (f_triad 0.500=0.500); interface is all of D(360), min cut=24 not the mod-9 layer (bypass 2→14). 1-3-7 is a real parallel realm (per triad-first-tests) but **not** a transport layer that explains flavor. |
| [gravity-coupling](gravity-coupling/README.md) | 2026-07-19 | complete | Does Law 5 genuinely *fix* the gravitational coupling K=8π from the harmonic construction, or is 8π matched to GR's Newtonian limit? | **MATCHED, not derived.** Demanding the weak-field limit reproduce Newton *forces* K=8π = 2 (linearized G_tt=2∇²Φ, verified symbolically) × 4π (Poisson); nothing harmonic enters, and 8π=25.13 is no function of \|D₃₆₀\|=24. The corpus offers no independent derivation (`resonance-equations.md §6` even admits "G_μν=K·R_μν is asserted, not derived"). Bonus defect: Law 5 couples to the mode-intensity T^(A), which the corpus's own Reconciliations concedes is **not the conserved tensor** (∇^μT^(A)=0 unestablished) — over-determining the equation. Honest caveat: coupling a harmonic source to Einstein's tensor is still legitimate; only "*fixes/derives* K=8π" overstates a matching. **Canon flag → corrected v0.20.3**: Law 5 / EQUATIONS:168 / SYMBOLS / vocabulary "fixes"→"matches Einstein's 8πG". |
| [yukawa-hierarchy](yukawa-hierarchy/README.md) | 2026-07-19 | complete | Does one coupling κ *derive* the Yukawa mass hierarchy + δ_CP≈−87°, m₃≈0.058 eV, or do the α VEV terms and free phases tune them? | **FIT, not derived (8 free params ≥ 7 outputs).** On {1,2,5} κ=0.24 gives eigenvalues {0.760,1.000,1.241} — O(1), 0.21-decade spread; real leptons span 3.54 decades, so κ supplies ~6% of the hierarchy and the 3 α VEV terms ~94% (3 α + scale fit 3 masses exactly). δ_CP=φ₁₂+φ₂₃−φ₁₃ is a sum of 3 free phases (Monte-Carlo uniform on the circle — −87° a choice); m₃=0.058 eV is an overall-scale fit to √(Δm²_atm). Only the mixing-angle *ordering* (~κ/2,κ³,κ⁴) is a genuine κ-output, and it's CKM-sized (fails PMNS — Test H). Code corroborates (own ratios O(1); δ read off free phases; mixing scored vs measured PDG angles). **Flags §5** as a fit construction → **corrected v0.20.3** (§5 restated as fit/consistency; κ = ordering only). |
| [coupling-coincidence](coupling-coincidence/README.md) | 2026-07-19 | complete | Are κ≈0.24, Cabibbo λ≈0.224, g≈0.204 structurally linked or a coincidence? | **COINCIDENCE.** Three disjoint sectors, no mechanism: g=1/√24=0.204 (integer divisor count), κ≈√(m_μ/m_τ)=0.244 (lepton-mass fit), λ=0.225 (measured quark Cabibbo angle — and the lepton-only 1-generation triple has no quark sector, so λ cannot be an output). Span ≈18% of the mean; a cluster this tight is a ~1-in-10 null event, and the window [0.20,0.245] is dense with 1/√N values (post-hoc selection). **Flags §4** "possibly linked" → **corrected v0.20.3** to "coincidence, not a link". |
| [higgs-traces](higgs-traces/README.md) | 2026-07-19 | complete | Do §5's closed-form Higgs traces Tr(H²), Tr(H⁴) exactly match the actual matrix traces of H=[D_F,A_F] on {1,2,5}? | **Tr(H²) EXACT; Tr(H⁴) triadic term is a genuine ERROR.** Tr(H²)=2[Δ₁₂²κ²+Δ₁₃²κ⁸+Δ₂₃²κ⁶] verified (κ-powers κ^{2·dist}, factor 2). But Tr(H⁴)=½Tr(H²)² for a traceless 3×3 (Cayley-Hamilton) and contains **no** triadic term — the claimed 4\|Δ₁₂Δ₂₃Δ₁₃\|κ⁸ cannot appear in an even (H→−H) trace. The genuine triple product Δ₁₂Δ₁₃Δ₂₃κ⁸ is *cubic*: det(H)=2Δ₁₂Δ₁₃Δ₂₃κ⁸, Tr(H³)=6(…)κ⁸ — wrong trace **and** wrong coefficient (4 vs 6/2). Independently re-derived. **Flags §5** to fix Tr(H⁴) → **corrected v0.20.3** (Tr(H⁴)=½Tr(H²)²; triadic invariant noted as cubic det/Tr(H³)). |
| [conserved-tensor](conserved-tensor/README.md) | 2026-07-19 | complete | Is selection-rule §6's action-derived T_μν genuinely "conserved on-shell" (Noether), and does the fixed P_D penalty break it? | **CONDITIONALLY CONSERVED (near-PASS).** The full-spectrum Noether tensor **is** conserved on-shell — the penalty (λ/2)‖(I−P_D)A‖² = Σ_{n∉D}\|aₙ\|² is an x-independent mass term (forbidden modes get m²+λ), so translation invariance holds and ∂^μT_μν=0 (verified symbolically vs the plain-scalar KG anchor; the projector acts only on the θ-fiber, [P_D,N]=0 — it does **not** break translation invariance). But §6's *allowed-only* truncation (sum over n∈D) is conserved **iff [P_D,H]=0** — the emergence criterion (§13): an unwrapped cross-sector coupling leaks momentum into n∉D that the truncated tensor drops. **Confirms the gravity audit** — this is the genuine Noether/Hilbert tensor (unlike the mode-intensity R^(A)). **Flag §6/EQUATIONS:127** → **corrected v0.20.4** (full tensor confirmed conserved; allowed-only qualified [P_D,H]=0). |
| [born-infeld-saturation](born-infeld-saturation/README.md) | 2026-07-19 | complete | Does §7's Born–Infeld 𝓛_BI genuinely "cap field strength … so amplitudes saturate"? | **PARTIAL / conflation.** Field-strength cap **TRUE** (standard BI: reality of √(1−\|D_μA\|²/Λ⁴) forces \|D_μA\| ≤ Λ²; conjugate momentum diverges at the ceiling — validated vs textbook BI E_max=b). But **amplitude cap FALSE** for the BI kinetic: 𝓛_BI depends only on the gradient (∂𝓛_BI/∂A=0), so a uniform field costs zero BI energy at any \|A\| — the Λ ceiling bounds \|D_μA\|, not \|aₙ\|. Amplitude is V_sat's separate, soft job (own scales μ,A*): it saturates the *energy* (→μ⁴) with a **bounded** restoring force, so \|a\| runs away for a strong enough source — it does NOT reinstate the hard \|aₙ\|≤1 it replaced. Small-field expansion ½\|D_μA\|²+… PASSES. Also §7's "T₀₀ capped" overstates — energy *density* diverges at the ceiling; the *total self-energy* is finite. **Flag §7/EQUATIONS:53** → **corrected v0.20.4** (field-strength cap vs V_sat amplitude split; T₀₀ wording fixed). |
| [triadic-simplex](triadic-simplex/README.md) | 2026-07-19 | complete | Does minimizing the triadic functional E_△ genuinely yield a tetrahedron / n-simplex ("Triadic Closure Law"), or is it pairwise bookkeeping? | **MISCOUNTED + TRUE-BUT-TRIVIAL.** The pairwise functional E_direct is validated (min = Σ(λᵢ↑(H₁)−λᵢ↑(H₂))², the von Neumann / Hoffman–Wielandt bound; analytic minimizer to 2e-16). But "n sectors → n-simplex" is **off by one**: n rotations = n points, pairwise E_ij = edges → the complete graph K_n = 1-skeleton of an **(n−1)-simplex**. So **3 sectors give a triangle (2-simplex), not a tetrahedron** (a 3-simplex needs a 4th vertex E_△ has nowhere; MDS confirms span = n−1 dims). The "simplex" is **trivial bookkeeping** (any n labelled objects with pairwise relations form K_n; the cocycle G_ij G_jk=G_ik holds by definition — no filled-simplex/flat-connection content), not produced by minimization. **What's genuinely real:** cyclic frustration — min E_△ > 0 even for isospectral sectors (three pairwise co-diagonalizations mutually incompatible). **Flag §3/EQUATIONS:150** → **corrected v0.20.4** (K_n/(n−1)-simplex + cyclic frustration; "n-simplex" withdrawn). |
| [triad-first-tests](triad-first-tests/README.md) | 2026-07-19 | complete | Do the candidate realm triads — 2-3-5, 3-6-9, 1-3-7 — pass first falsifiable tests (structure, conservation, composition, mod-9)? | No triad survives naively; each resolves sharper: 2-3-5 = the enclosing realm (exact su(2) 5-fiber; stable core = exactly D(60)); 3-6-9 = not a realm but the ℤ₉ zero-divisor backbone + the only exactly-conserved mask (as mod-3) + the shared mod-9 interface layer; 1-3-7 = a genuine parallel realm (63; own su(2) 7-fiber; interfaces at D(9), lcm 2520) that the triadic stability law categorically forbids (odd modulus, 0/6). **Canon flags:** [T₂,T₃] = 0 exactly (spectral-triple §4's SU(3)_A seed refuted; closure = su(2)⊕sp(2) dim 13); σ₃ sign flipped. **Code audit (`CODE-AUDIT.md`) corroborates:** the repo never builds T_p or emergent SU(3) — divisor operators are diagonal projectors (commute), flavor algebra is *"commutative … no explicit SU(3) yet,"* only hardcoded Gell-Mann present. **§4 corrected in v0.20.2** (U(1)_A+SU(2)_A derived exactly; SU(3)_A aspirational/not-derived; σ₃ orientation fixed; 12:1:6 couplings flagged conditional; ten axioms untouched). |
| [space-from-triple](space-from-triple/README.md) | 2026-07-19 | complete | Does the divisor-circle spectral triple reconstruct the circle metric, and is the finest length R/360 (= 1/Λ)? | Triple reconstructs the circle (Connes distance = geodesic to 3×10⁻⁸); ds = Φ̂⁻¹ finest quantum = R/360 = 1/Λ, matching the registered Λ ∝ 360/R. **Correction:** R/360 is the line-element *quantum*, not a point-distance floor (band-limited algebra resolves finely; the ∼π/N floor needs the operator-system truncation, not computed). |
| [protected-closure](protected-closure/README.md) | 2026-07-18 | complete | Is Q_top (Law 6's Hopf-type invariant) nonzero only for linked configurations — Q_top ≠ 0 ⟺ at least dyadic? | Confirmed: linking is a quantized integer, 0 for single/unlinked loops, nonzero only when threaded; the Hopf invariant with the corpus 1/16π² prefactor reproduces it. **Motivates the proposed Law of Protected Closure (draft, ingestion pending).** |
| [emergence-stress-test](emergence-stress-test/README.md) | 2026-07-14 | complete | Can the selection-rule projector hold up against known mathematics — and which allowed sets survive? | Machinery PASSes (interlacing, convergence, conservation); hard D₃₆₀ fails every content test; emergent (contextual/symmetry) sets pass. **Evidence for the v0.17.0 emergence pivot.** |
| [projected-schrodinger](projected-schrodinger/README.md) | 2026-07-14 | complete | What does `i∂ₜΨ = P_D Ĥ P_D Ψ` do to a known problem (ring / pendulum)? | Well-defined spectral truncation: ground state lifts 0→1, forbidden momenta deleted, Mathieu levels shift by definite amounts, soft rule decays forbidden modes. |

## Running

```
pip install -r calculations/requirements.txt
python3 calculations/<topic>/<script>.py
```

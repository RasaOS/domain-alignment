# R1 — Derivation (item #5, Q-B): the universal structure across scales

> **Part 2 (item #11, at the end of this file) supersedes Part 1 on these points:** layer 4 presented as a finding
> (it is existing canon), 1.4 (vacuous), 1.8 (negative result), 6.1 (the 2.95 number), and the §5 candidate rows (all
> dropped). Part 1 is kept as written, so the review trail stays readable. §7 was run as `calculations/kepler-coulomb-so4/`
> (item #7). P2.5 reviews that record and the other two R1 records against this derivation.

Theorist, crew scale-and-universality-bridge-d25f, 2026-10-25. Read-only. Worktree at e094647.
Inputs: `files/R1-survey-internal.md`, `files/R1-survey-mainstream.md`, `files/R1-audit.md`, and the canon lines cited
below, each of which I re-read at that commit (paths repo-relative).

Step marks: **[theory]** = given by a canon file; **[algebra]** = follows by mathematics from what is stated;
**[mainstream]** = standard physics/mathematics imported as ground truth (not canon); **[proposal]** = a mapping I
suggest between a mainstream structure and a canon term. Proposals are not canon and need Chazz's ruling (§6).
No numbers in this file are new: every number is either a textbook constant or already in a committed run capture.

---

## 1. The statement

The ask: *what stays the same when you move from the atom to the solar system, and how does the theory say it?*

In the theory's own words there are two scale statements, in two registers:

- **Interpretive (canon):** "scale itself is not absolute, but cyclical, spiraling, and forever relative … Anything too
  big cycles back to the small … Anything too small cycles back to the large" (`content/framework/absolute-relativity.md:18-31`);
  "There is no absolute scale — only relationships … Scale is a story, not a fact" (`absolute-relativity.md:45,56`);
  "Time is a spiral of cycles; scale is forever relative" (`content/PHILOSOPHY.md:112`).
- **Rigorous (canon, within one context):** "allowed set V_m = { n : m | n } = m·ℤ_N, one sector per m | N"
  (`content/framework/harmonic-law.md:27`), "V_m is the fixed-point set of translation by N/m, so the sector is
  symmetry-protected" (`content/framework/selection-rule.md:134-135`), composition by gcd/LCM as a theorem
  (`harmonic-law.md:48-49`), and the criterion "a projector P is a genuine selection rule of a context H iff [P, H] = 0"
  (`selection-rule.md:378-386`). Across levels: "at every level of organization a selection rule emerges from that
  level's symmetry; only patterns that fit persist" (`selection-rule.md:309-311`).

What this file derives or checks: six mainstream layers that explain why structure repeats across scales (symmetry,
the action knob, dimensionless groups/RG, scale↔frequency duality, layered decompositions, scale-dependent dimension),
each mapped to the nearest canon term with its register. The one place the mainstream and the canon meet *exactly* is
layer 4 (period ↔ Fourier support on ℤ_N), which is the canon's V_m statement. Everything else is either a canon
silence or a proposal.

---

## 2. Assumptions

| # | Assumption | Stated in |
|---|---|---|
| A1 | Sub-cycle law: in a context of cycle N the sectors are V_m = m·ℤ_N, one per m \| N, d(N) of them | `content/framework/harmonic-law.md:20-58`; `content/EQUATIONS.md:56,63,66` |
| A2 | V_m is the fixed-point set of translation by N/m (surviving field has period N/m) | `content/framework/selection-rule.md:134-135`; `harmonic-law.md:46-48` |
| A3 | Emergence criterion [P, H] = 0 | `selection-rule.md:378-389`; `content/EQUATIONS.md:67` |
| A4 | Composition: V_{m₁} ∩ V_{m₂} = V_{lcm}, V_{m₁} + V_{m₂} = V_{gcd}; drive cos(M₁x)+cos(M₂x) conserves mode number mod gcd | `harmonic-law.md:48-49`; `selection-rule.md:391-401`; `EQUATIONS.md:69` |
| A5 | Gravity reduces to Newton in the weak limit (Poisson), the 8π matched, not derived | `content/framework/alignment-laws.md:112-127` (Law 5) |
| A6 | Force is a phase gradient, F = −∇φ; mass is resistance to phase change | `alignment-laws.md:100-107` (Law 4) |
| A7 | Compton clock ω_C = mc²/ℏ, rigorous · standard; mass is the dial | `content/EQUATIONS.md:195,198` |
| A8 | Scale is relative / cyclical (no equation) | `absolute-relativity.md:15-66`; `PHILOSOPHY.md:90-95,112`; `content/vocabulary.md:77-81` |
| A9 | One selection rule per level; molecular/atomic/crystal rows standard, universal/consciousness rows interpretive | `selection-rule.md:283-311`; `EQUATIONS.md:61` |
| A10 | Planetary scale: "orbital ratios … harmonic spacing, orbital locks" | `content/framework/resonance-physics.md:61` (interpretive) |
| A11 | Lab results (not canon, but committed): the rule is scale-free (`calculations/kk-tower-selection/`, `calculations/can-structure-force-scale/`); no RG flow in the theory (`calculations/derive-coupling-rg/`, `calculations/drive-running-fixed-point/`); dimension is an input, divisor-lattice dimension = ω(n) (`calculations/spectral-dimension/`); φ³ discrete scale ratio (`calculations/defect-gravity-and-transmutation/`) | `calculations/README.md` index |

Nothing in `content/` states a Coulomb law, a Kepler problem, a Bohr spectrum, an RG flow, a wavelet/MRA, Fock space, or
an EFT. Those enter only as **[mainstream]**.

---

## 3. The derivation, layer by layer

### Layer 1 — Symmetry: Kepler and Coulomb share SO(4)

**1.1 [mainstream]** Both problems are one Hamiltonian:

    H = p²/(2m) − k/r

Read aloud: "H (the Hamiltonian, the energy function) equals p (the momentum) squared over two m (mass), minus k (the
force-strength constant) over r (the distance from the centre)." Kepler: k = GMm ("G, Newton's constant, times M, the
central mass, times m"). Hydrogen: k = kₑe² ("k sub e, Coulomb's constant, times e, the elementary charge, squared").

**1.2 [mainstream]** The Laplace–Runge–Lenz vector

    A = p × L − m k r̂

Read aloud: "A (the Laplace–Runge–Lenz vector) equals p cross L (the momentum vector crossed with the angular-momentum
vector), minus m times k times r-hat (the unit vector along the radius)." It satisfies dA/dt = 0 ("the time derivative
of A is zero") **only** for the 1/r potential; quantum mechanically [A, H] = 0 (with A symmetrized).

**1.3 [mainstream]** For E < 0, L and the scaled vector A/√(−2mE) close into so(4) ("the Lie algebra of
rotations in four dimensions"). Its Casimir fixes the bound spectrum (Pauli 1926):

    Eₙ = − m k² / (2 ℏ² n²),   degeneracy n²

Read aloud: "E sub n (the energy of level n) equals minus m k squared over two times ℏ (h-bar, the reduced Planck
constant) squared times n (the principal quantum number) squared; the level has n-squared states."

**1.4 [algebra, applying A3]** The projector Pₙ onto the n-th SO(4) multiplet commutes with H (it is a spectral
projector of H) and with A and L. So by the canon's own criterion [P, H] = 0, **the shell projectors Pₙ are genuine
selection rules of the Kepler/Coulomb context**, and the n²-fold shell is the symmetry-protected sector. This is the
criterion applied, not a new claim: it is the canon's atomic row ("the electron-shell symmetry group (Yₙ its
eigenfunctions)", `selection-rule.md:293`), which canon already tags standard physics (`selection-rule.md:301-305`).
Register: rigorous (standard + algebra).

**1.5 [algebra]** The canon's sectors are subgroups m·ℤ_N of a *cyclic* group. The Kepler sector is an SO(4) irrep, not
a ℤ_N subgroup. So layer 1 is an instance of the criterion (A3), **not** of the sub-cycle law (A1). The bridge
"atom ↔ planet" in mainstream physics is "same symmetry group", which canon expresses only through A3. Whether Chazz
wants the sub-cycle law to cover non-abelian sectors is open (§6 Q3).

**1.6 [mainstream] Closed orbits and commensurability (Bertrand).** For a near-circular orbit under a power-law force
F ∝ r^ν ("F is proportional to r to the nu"), the ratio of the angular frequency to the radial frequency is

    Ω / κ = 1 / √(ν + 3)

Read aloud: "Omega (the orbital angular frequency) over kappa (the radial oscillation frequency) equals one over the
square root of nu plus three." The orbit closes iff Ω/κ is rational. Bertrand's theorem: *every* bounded orbit closes
only for ν = −2 (Kepler, Ω/κ = 1) and ν = 1 (harmonic, Ω/κ = 1/2).

**1.7 [algebra]** If Ω/κ = 1/q, then r(φ) ("r as a function of the orbital angle phi") has period 2π/q, so its Fourier
series in φ has support only on multiples of q, i.e. in q·ℤ. Kepler (q = 1): r(φ) = a(1−e²)/(1 + e cos φ) carries all
harmonics. Harmonic oscillator (q = 2): a centred ellipse, r(φ + π) = r(φ), even harmonics only.

**1.8 [proposal]** Read 1.7 in canon terms: a closed orbit is a *closed cycle*, and the shape of a closed orbit with
Ω/κ = 1/q lives in the multiples-of-q sector — the same arithmetic as V_q (A1, A2), on the circle ℤ instead of ℤ_N.
Bertrand then says the inverse-square law is the q = 1 sector and the spring is the q = 2 sector; no other power law
gives exact closure. This is the closest thing to "orbital locks" (`resonance-physics.md:61`) that has an equation.
It is a proposal: canon never says an orbit is a context or names its cycle (§6 Q4).

### Layer 2 — The one scale knob: action over ℏ

**2.1 [algebra]** Under r → λ²r, t → λ³t ("r goes to lambda squared times r, t goes to lambda cubed times t") with m, k
fixed: velocity → λ^(−1)·v, kinetic and potential energy both → λ^(−2), so the equations of motion are invariant. This
is Kepler's third law,

    T² ∝ a³

Read aloud: "T (the orbital period) squared is proportional to a (the semi-major axis) cubed."

**2.2 [algebra]** The action S = ∫(p·dq − H dt) ("S equals the integral of p dot dq minus H dt") scales as
λ^(−1)·λ² = λ. Classical mechanics is blind to an overall factor in S; quantum mechanics is not, because S enters as
S/ℏ. So ℏ breaks the scaling symmetry, and the one dimensionless knob is

    n ≈ L / ℏ

Read aloud: "n (the quantum number) is approximately L (the angular momentum) over ℏ." Atoms sit at n ~ 1; planets at
n ≫ 1 where levels are a continuum (correspondence). The survey's hand estimate L/ℏ ≈ 2.5 × 10⁷⁴ for Earth is **not**
logged; it must be run before it is quoted.

**2.3 [mainstream]** With (m, k, ℏ) the unique length is a = ℏ²/(mk) ("a, the Bohr radius, equals ℏ squared over m
times k"); with (m, k) alone there is **no** length. That is why atoms have a size and orbits do not.

**2.4 [theory + proposal]** Canon counterpart: the lab's scale-freedom result (A11) — the selection rule fixes
dimensionless ratios and never an absolute scale; selection is identical for R = 1 and R = 1000
(`calculations/kk-tower-selection/`). Proposal: the *weak* reading of "there is no absolute scale — only relationships"
(`absolute-relativity.md:45`) is exactly the mechanical-similarity statement 2.1: without ℏ (or G, or a cutoff) there
is no scale, only ratios. The *strong* reading ("too big cycles back to the small") is not this and has no equation
(§6 Q1).

### Layer 3 — What stays the same: dimensionless groups and fixed points

**3.1 [mainstream]** Buckingham π:

    p = n − k

Read aloud: "p (the number of independent dimensionless groups) equals n (the number of variables) minus k (the rank of
their dimension matrix)." For the quantum Kepler problem, variables (m, k, ℏ, E, r) over (M, L, T) give rank 3, so two
groups: E/(mk²/ℏ²) and r/a. Every hydrogen-like or gravitational atom is the same function of these.

**3.2 [mainstream]** RG: β(g) = ∂g/∂ ln μ ("beta of g equals the partial derivative of the coupling g with respect to the
natural log of mu, the scale"); at a fixed point β(g*) = 0, and systems flowing to the same g* share exponents (e.g. 3D
Ising ν = 0.62997097(12), "nu, the correlation-length exponent").

**3.3 [theory, lab]** Canon has neither. The lab found: the functional is quadratic ⇒ free field ⇒ β = 0
(`calculations/derive-coupling-rg/`); selection is kinematic, d(allowed)/d ln μ = 0 ("the derivative of the allowed set
with respect to log mu is zero") (`calculations/drive-running-fixed-point/`); {G, ℏ, c} is a complete basis over (M,L,T)
with |det| = 2, "scale, not structure" (`calculations/ghc-dimensional-basis/`).

**3.4 [proposal]** The only RG-type object the framework owns is the discrete scale ratio φ³ ("phi, the golden ratio,
cubed", ≈ 4.236) of an Efimov-type limit cycle (`calculations/defect-gravity-and-transmutation/`). In RG language, a
limit cycle is discrete scale invariance x → φ³x ("x maps to phi-cubed times x"), the one mainstream structure in which
"too big cycles back" has a literal meaning: the flow returns to itself after one factor φ³. Its context is the
quasicrystal φ-orbit, not ℤ₃₆₀ (projector-context rule). Whether this is what the tenet means: §6 Q1.

### Layer 4 — Scale ↔ frequency: Pontryagin duality on ℤ_N (the exact meeting point)

**4.1 [mainstream]** The dual of ℤ_N is ℤ_N; characters χ_k(x) = e^{2πikx/N} ("chi sub k of x equals e to the two pi i k x
over N").

**4.2 [algebra]** Let s = N/m. A shift by s multiplies χ_k by e^{2πiks/N} = e^{2πik/m}. This equals 1 iff m | k. Hence,
for any f on ℤ_N,

    f(x + N/m) = f(x) for all x   ⇔   f̂(k) = 0 for all k ∉ m·ℤ_N

Read aloud: "f of x plus N over m equals f of x, for every x, if and only if f-hat of k (the k-th Fourier coefficient)
is zero for every k not in m times ℤ sub N." Equivalently: the annihilator of the subgroup (N/m)·ℤ_N is m·ℤ_N.

**4.3 [theory = 4.2]** This is A1 + A2 exactly: "V_m … the modes invariant under translation by N/m"
(`harmonic-law.md:46-48`), "a surviving field has period N/m" (`EQUATIONS.md:56`). So the canon's sector law *is* the
finite Pontryagin/Poisson statement, and the canon already names its physics (Bloch folding, CDW lock-in, ℤ_N time
crystals, `harmonic-law.md:54-56`). Register: rigorous (algebra; numerically checkable to machine precision — survey
§5.6: N = 12, m = 3, support {0,3,6,9} ⇔ period 4).

**4.4 [mainstream + theory]** The physical scale ↔ frequency map is a dispersion relation ω = ω(k). For rest mass the
canon already carries it: ω_C = mc²/ℏ ("omega sub C, the Compton angular frequency, equals m c squared over ℏ"),
rigorous · standard, "mass the dial" (`EQUATIONS.md:195,198`). For matter waves
ω ≈ mc²/ℏ + ℏk²/(2m) ("omega approximately equals m c squared over ℏ plus ℏ k squared over two m"). The dispersion
relation differs per medium; there is no single universal map from length to frequency. Canon does not state one either.

### Layer 5 — Layering: how many things share one space

**5.1 [algebra, from A1]** Sectors nest by divisibility: V_m ⊆ V_{m'} ⇔ m' | m ("V sub m is contained in V sub m-prime if
and only if m-prime divides m"). A divisor chain 1 | m₁ | m₂ | … | N gives a filtration
V₁ = ℤ_N ⊇ V_{m₁} ⊇ V_{m₂} ⊇ … ⊇ V_N = {0}.

**5.2 [mainstream + algebra] Ramanujan periodic decomposition** (the lead's citation, Vaidyanathan 2014; I did not open
it). ℂ^N splits orthogonally into exact-period subspaces S_q, one per q | N, of dimension φ(q) ("phi of q, Euler's
totient: the number of residues coprime to q"):

    ℂ^N = ⊕_{q|N} S_q ,   V_m (as fields) = ⊕_{q | N/m} S_q ,   Σ_{q | N/m} φ(q) = N/m

Read aloud: "C to the N (all fields on ℤ_N) is the direct sum, over q dividing N, of S sub q (the fields of exact period
q). The sector-m fields are the direct sum over q dividing N over m of S sub q. And the sum, over q dividing N over m, of
phi of q equals N over m." The last identity is Gauss's; it says the dimensions match (sector m has N/m modes,
`harmonic-law.md:52-53`). In Fourier terms S_q is spanned by the frequencies k with N/gcd(k,N) = q ("N over the gcd of k
and N equals q"). Register: rigorous (algebra); numerically checkable.

**5.3 [algebra] Where the MRA analogy breaks.** A wavelet MRA nests spaces by *dilation* (V_j ⊂ V_{j−1}, each the
previous dilated by 2: low-pass, resolution levels). The canon's V_m nest by *translation invariance* (period N/m). V_m
for large m contains high frequencies spaced by m — it is a coarse-*period* space, not a coarse-*resolution* space. So
"sectors = MRA layers" is **false as stated**; "sectors = periodicity layers (Ramanujan)" is exact. The survey's §6 Q5
should be answered with this distinction.

**5.4 [theory]** Sharing one space under nonlinearity: V_m is closed under mode addition, so a pointwise vertex cannot
leave it (`selection-rule.md:127-135`). This is the canon's own answer to "how two things share one space": a sector is
the mode set that self-interaction cannot leak out of. Mainstream counterpart: a conserved quasi-momentum mod m
superselection sector; in Fock space, the states whose total mode number lies in m·ℤ_N. **[proposal]** for the vocab
row; not canon.

**5.5 [mainstream] EFT decoupling.** L_eff = L_{d≤4} + Σᵢ cᵢ Oᵢ / Λ^{dᵢ−4} ("L-eff equals the dimension-at-most-four
Lagrangian plus the sum over i of c sub i times O sub i over Lambda to the d-i minus four"): heavy scale Λ shows up below
it only as (E/Λ)-suppressed corrections. Canon: silent. Lab: KK tower mₙ = |n|/R ("m sub n equals the absolute value of
n over R") with R-independent selection (`calculations/kk-tower-selection/`) — the framework sorts the tower but does
not set Λ = 1/R. Canon's `spectral-triple.md:214` Λ ∝ 360/R has no declared context (§6 Q8).

### Layer 6 — Dimension as scale-dependent

**6.1 [lab]** Divisor-lattice embedding dimension = ω(n) ("omega of n, the number of distinct primes of n"): 360 → 3,
2520 → 4; d_s(360) ≈ 2.95 (`calculations/spectral-dimension/`). Dimension is hard-coded by the choice of N, not
emergent. Canon: silent (no `dimension` vocab row).

**6.2 [mainstream + theory A5] Gauss's law ties the force law to dimension.** In d spatial dimensions the Poisson
potential of a point mass falls as 1/r^{d−2}, so the force is F ∝ r^{−(d−1)}, i.e. ν = −(d−1) in 1.6. Then

    Ω / κ = 1 / √(4 − d)

Read aloud: "Omega over kappa equals one over the square root of four minus d (the number of spatial dimensions)."
d = 3 gives 1 (closed Kepler ellipses); d = 4 gives κ = 0 — circular orbits are marginally stable, any perturbation
destroys them (Ehrenfest 1917, [mainstream, not opened]); d > 4 has no stable orbits. **[algebra]** Since Law 5 reduces
to Poisson (A5), the canon inherits this: *the framework's gravity has closed planetary orbits only if space is
3-dimensional*, and dimension is an input (6.1). So stable/closed orbits are a consequence of the input d = 3, not a
prediction.

**6.3 [mainstream]** Spectral dimension D_S = −2 d log P/d log σ; CDT D_S(∞) = 4.02 ± 0.1, D_S(0) = 1.80 ± 0.25
(AJL 2005, opened by literature). Not in canon; the lab estimator is validated (ring 1.08, 4-torus 4.02).

---

## 4. Register

| Result | Register | Basis |
|---|---|---|
| 1.2–1.3 LRL conservation, SO(4), Eₙ ∝ −1/n² | rigorous · standard (mainstream) | Pauli 1926; to be logged by calculator (§7) |
| 1.4 shell projectors satisfy [Pₙ, H] = 0, so they are selection rules by A3 | rigorous (algebra on canon criterion) | A3 |
| 1.5 Kepler sectors are SO(4) irreps, not ℤ_N subgroups | rigorous (algebra) | — |
| 1.6 Bertrand / Ω/κ = 1/√(ν+3) | rigorous · standard | to be logged (§7) |
| 1.7 Ω/κ = 1/q ⇒ r(φ) supported on q·ℤ | rigorous (algebra) | to be logged (§7) |
| 1.8 closed orbit = a cycle in sector q; "orbital locks" | **interpretive · proposal** | needs Chazz |
| 2.1–2.3 mechanical similarity, S/ℏ the only knob | rigorous · standard | textbook |
| 2.4 weak reading of "no absolute scale" = similarity / scale-freedom | **interpretive · proposal** | A8, A11 |
| 3.1–3.2 Buckingham π, RG universality | rigorous · standard (mainstream, not canon) | — |
| 3.3 no RG in the theory | rigorous (lab, committed) | A11 |
| 3.4 φ³ limit cycle as the formal "cycles back" | **interpretive · proposal** | needs Chazz |
| 4.2–4.3 period N/m ⇔ support in m·ℤ_N = canon V_m | **rigorous (algebra = canon A1/A2)** | checkable to machine precision |
| 4.4 Compton clock as scale↔frequency map | rigorous · standard (canon row 195/198) | — |
| 5.1 sector filtration by divisibility | rigorous (algebra on A1) | — |
| 5.2 Ramanujan decomposition, dims by Gauss identity | rigorous (algebra) | checkable |
| 5.3 sectors ≠ MRA layers; sectors = periodicity layers | rigorous (algebra) | — |
| 5.4 sector = nonlinearly closed superselection sector | rigorous (canon) / counterpart wording is proposal | A1 |
| 5.5 EFT decoupling | mainstream; canon silent | — |
| 6.1 dimension is an input | rigorous (lab) | A11 |
| 6.2 closed stable orbits ⇔ d = 3 given Poisson | rigorous (algebra + mainstream) | checkable |
| Tenet "too big cycles back to the small" | **interpretive · no equation** | A8 |

---

## 5. EQUATIONS.md: rows touched (propose only; no edits)

| Row (line) | Current status | What this work bears / proposed change |
|---|---|---|
| Alignment Formula, sub-cycle form (`EQUATIONS.md:56`) | interpretive · founding instance | The equivalence "Σ over V_m ⇔ period N/m" is rigorous algebra (4.2). Propose: Reads-as or a Reconciliations note citing Pontryagin/annihilator duality as the standard counterpart. Register of the *founding instance* unchanged. |
| Selection across scales (`:61`) | mixed · standard + interpretive | Layer 1.4 gives a worked atomic/Kepler instance of A3. Its home `selection-rule.md:289-299` still writes D_N (stale after v0.27.0, flag only). Possible new "Orbital" row is a proposal pending Q4. |
| Sector projector P̂_m (`:63`) | rigorous · derived "(= P_D)" | The "(= P_D)" parenthetical reads as stale against v0.27.0 (P_D withdrawn). Flag for Chazz. |
| Contextual rule (`:64`), Coherence index (`:65`) | rigorous form / interpretive; rigorous · new metric | Still written with D_{N(t)}; per `selection-rule.md:96-99` read V_m. Flag only. |
| Sector law d(360) = 24 (`:66`) | interpretive · founding instance | Unchanged. 5.2 gives the dimension identity Σ φ(q) = N/m as a checkable companion. |
| Emergence criterion (`:67`) | rigorous · adopted | Layer 1.4: Kepler shell projectors are an instance. No change. |
| Composition arithmetic (`:69`) | rigorous (gcd) / interpretive (LCM) | "boundary set = D_{LCM}" is stale notation vs `harmonic-law.md:49` (V_{lcm}). Flag only. |
| Compton clock (`:195`), Refresh-rate ladder (`:198`) | rigorous · standard | Layer 4.4 uses them as the canon's scale↔frequency map. No change. |
| **Candidate new rows** (only if Chazz adopts) | — | (i) LRL vector / SO(4) as the "same symmetry across scales" instance of A3; (ii) Bertrand closure Ω/κ = 1/√(ν+3) with the q-sector reading (1.8); (iii) Period–support duality on ℤ_N (4.2); (iv) Ramanujan sector decomposition (5.2). (iii)–(iv) are rigorous algebra on existing canon; (i)–(ii) need a ruling that orbits are contexts. |

Also stale, flagged not corrected: `vocabulary.md:90` ("divides the cycle evenly (divisors of 360)"), `vocabulary.md:94`
("divisor-restricted", Σ over D₃₆₀), `resonance-physics.md:65` ("fit the cosmic cycle").

---

## 6. Gaps — questions for Chazz (merged from both surveys' §6 plus this derivation)

1. **"Too big cycles back to the small": which formal reading, if any?** (a) Discrete scale invariance / RG limit cycle
   (the φ³ instance, 3.4); (b) a UV/IR duality R ↔ 1/R; (c) dimensionless-ratio physics only (2.4, already the
   scale-freedom result); (d) interpretive only, no equation intended. Each is a different claim.
2. **"1 is 360 applied to size" (hyper-scale, `absolute-relativity.md:58-62`)**: is scale a context with a cycle? If
   so, what modulus — given that 360 is the ℤ₃₆₀/Base-60 context only (projector-context rule)?
3. **Non-abelian sectors.** The sub-cycle law is stated on ℤ_N. Should the sector notion cover SO(4) shells (1.5), or
   do those stay under the criterion [P,H] = 0 only?
4. **Is a closed orbit a context?** If yes, its cycle is the commensurability Ω/κ = p/q and Bertrand picks q = 1
   (inverse-square) and q = 2 (spring) as the only exact sectors (1.8). Is this what "orbital ratios / orbital locks"
   (`resonance-physics.md:61`) means, or does that row mean resonance between *different* orbits (mean-motion
   resonances), which is a different object?
5. **What "bridge" means.** Shared symmetry (SO(4), mainstream yes), shared spectrum (quantized planetary orbits,
   mainstream no at n ~ 10⁷⁴), or shared selection rule (the canon's claim)? These are different tests.
6. **Layers.** May the sector filtration (5.1, 5.2) be read as the theory's "layers" (Alignment Tree,
   `harmonic-law.md:183-184`)? Note 5.3: they are periodicity layers, not resolution (wavelet) layers.
7. **Dimension.** Is dimension meant to be emergent? Lab: input (ω(n)); 6.2: closed orbits require the input d = 3.
   Which "dimension" does canon mean when it uses the word (embedding, spectral, Hausdorff)?
8. **Λ ∝ 360/R** (`spectral-triple.md:214`) has no declared context — which context's cycle is that 360?
9. **Nottale name collision.** `vocabulary.md:77` says scale relativity has "no direct standard analogue"; Nottale's
   (non-mainstream) program holds that name. Acknowledge in the translation table or not?
10. **Stale notation rulings** (§5 list): D_N / D_{N(t)} / D_{LCM} in `selection-rule.md` §11–12 and EQUATIONS rows
    64, 65, 69; "(= P_D)" on row 63; vocabulary l.90, l.94; "cosmic cycle" at `resonance-physics.md:65`.
11. **Coulomb in canon.** Law 5 gives Newtonian gravity; nothing in `content/` gives the 1/r Coulomb law from the
    substrate (`calculations/charge-coupling-not-dimension/` says charge is a coupling). Is electrostatics meant to be
    derived, or taken as input?

---

## 7. Setup for the calculator

**The one falsifiable question.** For a central force F = −k r̂ / r^{2+ε} ("F equals minus k r-hat over r to the two
plus epsilon"), is the LRL vector conserved at ε = 0 and does its direction precess at the Bertrand rate for ε ≠ 0 —
and does the orbit shape r(φ) live in the multiples-of-q sector exactly when Ω/κ = 1/q?

This validates layers 1 and 6 against ground truth and gives proposal 1.8 its only numerical content. It does **not**
test a canon claim; no canon claim about orbits exists (§6 Q4).

**Runs (all dimensionless: m = k = 1).**
1. ε = 0, eccentricities e ∈ {0.1, 0.5, 0.9}: integrate with a symplectic or high-order adaptive integrator for ≥ 10³
   orbits; log max |A(t) − A(0)|/|A(0)| and the apsidal angle drift per orbit, at two tolerances.
2. ε ∈ {±10⁻³, ±10⁻², 0.1}, e = 0.01 and e = 0.5: measure precession per radial period Δϖ ("delta varpi").
3. ν = 1 (spring) control: r(φ) FFT support.
4. d-scan via ε = d − 3, d ∈ {2.5, 3, 3.5, 3.9}: Ω/κ vs 1/√(4 − d); d = 4 near-circular orbit should not be stable.

**Ground truth.**
- ε = 0: A is exactly conserved; numerical drift must scale with integrator tolerance (shrinks when tolerance shrinks).
  Anything secular that does not shrink is a code bug.
- Near-circular precession per radial period:

      Δϖ = 2π (1/√(1 − ε) − 1) ≈ π ε

  Read aloud: "delta varpi (the advance of the periapsis per radial period) equals two pi times one over the square
  root of one minus epsilon, minus one; approximately pi times epsilon for small epsilon." Positive ε (steeper than
  inverse-square) advances the periapsis.
- Eccentric orbits: no closed form; the ground truth is the independent quadrature of the apsidal angle
  ψ = ∫_{r_min}^{r_max} (L/r²) dr / √(2m(E − V(r)) − L²/r²) ("psi equals the integral from r-min to r-max of L over r
  squared, dr, over the square root of two m times E minus V of r, minus L squared over r squared"), with Δϖ = 2ψ − 2π.
  The ODE result must match the quadrature, not the near-circular formula.
- Spring (ν = 1): FFT of r(φ) has zero weight on odd harmonics to machine precision. Kepler (ε = 0): r(φ) =
  a(1−e²)/(1+e cos φ) has non-zero weight on every harmonic, decaying geometrically as βⁿ with
  β = (1 − √(1−e²))/e ("beta equals one minus the square root of one minus e squared, all over e"; e the eccentricity).
- Optional anchor: GR periapsis advance 6πGM/(c²a(1−e²)) per orbit gives Mercury ≈ 43″/century ("6 pi G M over c squared
  a times one minus e squared"); only if the lead wants a physical-unit check.

**What would refute.**
- Refutes the code (fix before interpreting): secular A drift at ε = 0 that does not shrink with tolerance; Δϖ at
  small ε off the near-circular formula beyond O(e²) corrections; ODE vs quadrature mismatch.
- Refutes proposal 1.8: a closed orbit with Ω/κ = 1/q whose r(φ) has non-zero weight off q·ℤ (beyond machine precision),
  or an exactly closed bounded orbit family for a power law other than ν = −2, 1.
- Refutes 6.2: stable near-circular orbits at d ≥ 4.

**Second, cheap check (rigorous canon content, recommended alongside).** On ℤ_N for N ∈ {12, 60, 360} and every m | N:
(a) random field with DFT support in m·ℤ_N satisfies f(x + N/m) = f(x) to machine precision, and the converse;
(b) the exact-period subspaces S_q have dimension φ(q) and Σ_{q|N/m} φ(q) = N/m; (c) count of sectors = d(N)
(12 → 6, 60 → 12, 360 → 24). Ground truth: 4.2, 5.2, `harmonic-law.md:45-53`. Refuted by any residual above ~10⁻¹².

`done` (Part 1). Open gaps: §6 Q1–Q11 (all for Chazz).

---
---

# Part 2 — Fix-forward (item #11, after the adversary's challenge)

Inputs: `files/R1-adversary.md` (item #8), `calculations/sector-ramanujan-layers/README.md`,
`calculations/dimension-scale-flow/README.md`, `calculations/kepler-coulomb-so4/README.md`,
`calculations/spectral-dimension/README.md:50-51`, at commit 27836fa. Read-only; no numbers run. Where I redid algebra
by hand it is marked **[hand algebra]**.

## P2.1 Objections taken, one by one

**Objection 1: layer 4 is already canon. Accepted.** The equivalence in 4.2 is stated in canon in so many words:
"the modes invariant under translation by N/m" (`harmonic-law.md:46-48`), "V_m is the fixed-point set of translation
by N/m" (`selection-rule.md:134-135`). Canon already names its physics and its status: "a commensurate superstructure —
Bloch folding … It is correct, physically real, and **already known**" (`harmonic-law.md:53-58`). Part 1 §1 calls it
"the one place the mainstream and the canon meet exactly". That is true, but it is not a finding of R1. It is the
v0.27.0 ruling restated. Restated register for 4.2–4.3: **rigorous · standard (existing canon, restated); not new
content.** The same applies to 5.1–5.2. The calculator's `sector-ramanujan-layers/` confirms them numerically. Per
adversary objection 3 (which I also accept), the proof is two lines for every N:

    ord(k) = N / gcd(k, N),   m | k  ⇔  ord(k) | N/m,   hence  V_m = ⊕_{q | N/m} S_q

Read aloud: "ord of k (the order of k in ℤ sub N) equals N over the gcd (greatest common divisor) of k and N. m divides
k if and only if the order of k divides N over m. Hence V sub m equals the direct sum, over q dividing N over m, of S sub
q (the frequencies of order exactly q)." dim S_q = φ(q) ("the dimension of S sub q equals phi of q, Euler's totient")
because ℤ_N has exactly φ(q) elements of order q. **[hand algebra; checked]**: (N/m)·k ≡ 0 (mod N) ⇔ m | k, and
(N/m)·k ≡ 0 (mod N) ⇔ ord(k) | N/m. So that record's run is a code check of an elementary theorem, not a discovery.

**Objection 4: 1.4 is vacuous. Accepted.** Every spectral projector of every H commutes with H. So "[Pₙ, H] = 0,
therefore Pₙ is a selection rule" uses nothing about SO(4), the LRL vector, or the accidental n² degeneracy. The lab
already showed the criterion does not discriminate on its own: on the free ring, [P, H] = 0 "is satisfied by *every*
Fourier-diagonal mask" (`calculations/dirac-selection/`, per the v0.20.5 line in CLAUDE.md). Restated 1.4: **[P, H] = 0
is trivially satisfied by the Kepler shell projectors and cannot tell them from any other spectral decomposition.** The
quantity that does discriminate is [A, H] = 0 ("the commutator of the LRL vector A with H is zero"), and that holds only
for 1/r. It is mainstream, and canon has no counterpart. Register: rigorous · standard (mainstream), with **no canon
content**. Part 1 1.5 stands: the sub-cycle law is abelian and lives on ℤ_N, and it does not reach SO(4).

**Objection 5: 1.8 selects nothing for gravity. Accepted, so 1.8 is withdrawn and recorded as a negative result.**
Kepler has Ω/κ = 1, so q = 1, and r(φ) lies in V₁ = 1·ℤ, which is every harmonic (1.7). That is the whole space, so
there is no selection. The only non-trivial exact Bertrand case is the spring (q = 2), and no canon text concerns the
spring. The proposal also lives on ℤ, not ℤ_N. No context cycle N exists, so the projector-context rule has nothing to
name. Negative result, register **rigorous (algebra)**: *in the sector reading the inverse-square law is the trivial
sector; gravity's closed orbits carry no harmonic selection.* Consequence for "orbital locks"
(`resonance-physics.md:61`): if that row has a formal content, it is not single-orbit closure. The remaining candidate
is resonance between orbits (mean-motion commensurability p:q), which is a different object. Neither Part 1 nor Part 2
derives it; it goes to Chazz (Q2 below).

**Objection 8: drop d_s(360) ≈ 2.95. Accepted.** 2.95 comes from one fixed middle window in
`calculations/spectral-dimension/README.md:50` (and 2.89 for 2160 at `:51`). The crew's later topic
`calculations/dimension-scale-flow/` reads the whole flow. It finds that the divisor lattice of 360 has **no plateau**:
UV bump 2.1374, then d_s = 0.034 at σ = 10 (`dimension-scale-flow/README.md:182,192`). Its interpretation says
"'Its dimension is ω(N)' holds only as the embedding count of `spectral-dimension/`, not as a measured spectral
dimension at any scale". Restated 6.1: **the embedding dimension of the divisor lattice of N is ω(N) (exact,
`spectral-dimension/`). No spectral-dimension plateau exists at any canon modulus (360, 2520, 30030;
`dimension-scale-flow/`). d_s ≈ 2.95 is a fixed-window value, not a dimension, and is not to be quoted.** Since v0.27.0
the divisors index sectors and are not a space (`harmonic-law.md:42-43`), so no canon dynamics diffuses on that lattice
anyway (adversary objection 7; accepted as context).

**Consequences for the rest of Part 1.**
- §5 candidate rows: **all four are dropped.** (i) is vacuous (objection 4). (ii) is a negative result (objection 5).
  (iii) and (iv) restate existing canon (objection 1), so they need at most a vocabulary counterpart, not new rows.
  The `EQUATIONS.md:56` "Reconciliations note" proposal is dropped too: row 56's Reads-as already says "so the field has
  period N/m, a commensurate superstructure".
- §7 calculator spec: it was run (item #7) before the challenge landed, as `calculations/kepler-coulomb-so4/`. It
  re-verifies textbook results with closed forms and tests no canon claim. P2.5 reviews it. No further orbit runs
  unless Chazz rules that orbits are contexts (Q2).
- Layers 2, 3, 5.3, 5.4, 5.5 and 6.2 stand as written. All are mainstream or algebra, and none adds canon content.
- 6.2 stands as a mainstream statement: with Law 5's Poisson limit, closed stable orbits need the input d = 3.
  Register rigorous · standard. It is not a canon prediction (dimension is an input).

## P2.2 The plain answer to R1 (for the lead's report)

The bridge between quantum and astronomical structure is **mainstream physics**. The atom and the solar system share
one Hamiltonian and its SO(4) symmetry (the conserved vector A). Classically the problem has no scale, because
r → λ²r, t → λ³t leaves it unchanged. ℏ breaks that symmetry, so the only knob separating atom from planet is the
dimensionless action S/ℏ ≈ n ("S, the action, over ℏ is about n, the quantum number"). What carries over between scales
in general is the dimensionless groups (Buckingham π) and, near critical points, RG fixed-point exponents.

**Canon has no equation linking the two scales.** Its scale tenet ("too big cycles back to the small",
`absolute-relativity.md:22-31`) is interpretive and has no formal statement. Its rigorous scale content is the
within-context sector ladder V_m with periods N/m. That ladder is the Ramanujan/Bloch-folding structure the canon
already conceded as standard at v0.27.0. Applied to orbits, the sector reading selects nothing for gravity (1.8,
withdrawn). The lab's standing results hold: the rule is scale-free, there is no RG in the theory, and dimension is an
input. The one scale signature the framework could own is the φ³ discrete scale ratio
(`defect-gravity-and-transmutation/`), and whether that is what the tenet means is for Chazz to say.

## P2.3 Hand-off for Chazz: proposed canon edits (none applied)

Patch-class items are doc-sync to v0.27.0 wording. Items marked **ruling** change what a line claims, so they need
Chazz. E11–E13 are lab records, not canon; calculator-4's 27836fa already addressed E12 and E13.

| # | File:line | Current | Proposed | Class | Topic / basis |
|---|---|---|---|---|---|
| E1 | `content/vocabulary.md:87` (The Harmonic Law, counterpart column) | "Mode selection / boundary conditions (loosely); conserved quantities of the context" | add: "subgroup m·ℤ_N of ℤ_N (annihilator duality); commensurate superstructure — Bloch folding, CDW lock-in; exact-period (Ramanujan) subspaces ⊕_{q\|N/m} S_q" | ruling (translation table) · **the Ramanujan clause is conditional**: someone must open the full text of Vaidyanathan 2014 and record the theorem numbers first. Only the bibliographic record has been seen (IEEE TSP 62(16), from p. 4113, per calculator-4). Without that, keep only the Bloch/CDW clause, which canon already names at `harmonic-law.md:54-56`. | `sector-ramanujan-layers/`; adversary obj. 2 |
| E2 | `content/vocabulary.md:94` (The Alignment Formula) | "Ψ(x) = Σ_{n∈D₃₆₀} aₙe^{inx}"; counterpart "Fourier decomposition / wavefunction (divisor-restricted)" | "Ψ(x) = Σ_{n∈V_m} aₙe^{inx}, V_m = m·ℤ_N"; counterpart "Fourier decomposition restricted to a subgroup (period-N/m fields)" | patch (doc-sync to `EQUATIONS.md:56`, which already withdrew the D₃₆₀ form) | v0.27.0 |
| E3 | `content/vocabulary.md:90` (Harmonic) | "A resonance mode that divides the cycle evenly (divisors of 360)"; "(divisor-restricted)" | "A resonance mode in a sector: a multiple of the sub-cycle m (n ∈ V_m)" | ruling (the word "harmonic" is load-bearing in the law's own wording) | v0.27.0 |
| E4 | `content/vocabulary.md:77` (Absolute relativity, counterpart) | "Scale relativity (no direct standard analogue)" | "No mainstream analogue; Nottale's (non-mainstream) 'scale relativity' program shares the name" | ruling | survey-mainstream §4 |
| E5 | `content/EQUATIONS.md:63` (Sector projector P̂_m, status) | "rigorous · derived (= P_D)" | "rigorous · derived (replaces P_D, v0.27.0)", **if** that is what "(= P_D)" means. I don't know the intended reading, so this is a question as well as an edit. | ruling | v0.27.0 |
| E6 | `content/EQUATIONS.md:64,65` (Contextual rule, Coherence index) | Σ over D_{N(t)}; 1/\|D_{N(t)}\| | Σ over V_{m(t)} ⊂ ℤ_{N(t)}; 1/\|V_{m(t)}\| — per `selection-rule.md:96-99` ("read P_m wherever the older P_D appears") | patch | v0.27.0 |
| E7 | `content/EQUATIONS.md:69` (Composition arithmetic) | "boundary set = D_{LCM(N₁,N₂)}" | "boundary: V_{m₁} ∩ V_{m₂} = V_{lcm(m₁,m₂)}" (the theorem at `harmonic-law.md:48-49`) | patch. Note: the canon LCM in `harmonic-law.md:49` composes *sub-cycles* m, while §11's boundary row composes *cycle orders* N₁, N₂. Those are different statements, so whether the row's "interpretive (LCM extension)" tag survives is a ruling. | v0.27.0 |
| E8 | `content/framework/selection-rule.md:289-299` (§11 table) | D_N / D₃₆₀ in every row; Universal row "the cosmic 360-cycle (the postulate)" | V_m notation; Universal row marked withdrawn (v0.17.0) or removed | patch for notation; ruling for the Universal row | v0.17.0, v0.27.0 |
| E9 | `content/framework/selection-rule.md:321-328, 336, 348-350` (§12) | D_{N_context(t)} = divisors of N_context(t) | the sector V_{m(t)} of ℤ_{N_context(t)} | patch | v0.27.0 |
| E10 | `content/framework/resonance-physics.md:65` | "only patterns that fit the cosmic cycle can exist" | "only patterns that fit their context's cycle persist" | ruling (aphorism, voice) | v0.17.0 |
| E11 | `calculations/spectral-dimension/README.md:50-51` (record text, not the run capture) | "(d_s 2.95)", "(d_s 2.89)" with no caveat | add a forward note: "fixed-window value; no plateau exists at 360 or 2160-class moduli — see `dimension-scale-flow/` (360: UV bump 2.1374, d_s = 0.034 at σ = 10). Embedding dimension ω(n) stands." Run captures are not edited. | lab record; calculator's call (still open after 27836fa) | adversary obj. 8 |
| E12 | `calculations/sector-ramanujan-layers/README.md` (record) | Vaidyanathan 2014 in `ground-truth:`; register "rigorous (numerical verification …)" | Vaidyanathan moved out of ground-truth and marked unverified; two-line proof in Interpretation; register "standard (elementary), numerically confirmed" | **done in 27836fa** (calculator-4). Leaves open only the paper's full text, which E1 depends on. | adversary obj. 2, 3 |
| E13 | `calculations/dimension-scale-flow/README.md` (record, 0.0796 constant) | "the same constant … no closed form is claimed" | **done in 27836fa** (run d): in the large-N limit the crossover is **exactly 1/(4π)**. It is a criterion constant, set by the ½ threshold, and is not physics. **Correction to the adversary (obj. 6) and to my own first draft of this row, both of which said "not 1/(4π)":** the Jacobi identity θ(y) = √(π/y)·θ(π²/y) ("theta of y equals the square root of pi over y times theta of pi squared over y") gives d_s(y) + d_s(π²/y) = 1 ("d sub s of y plus d sub s of pi squared over y equals one"). So the threshold ½ falls at the self-dual point y = π. With y = (2π/N)²σ ("y equals two pi over N, squared, times sigma") that is σ/N² = 1/(4π) ("sigma over N squared equals one over four pi"). **[hand algebra; checked]**: from ln θ(y) = ½ ln π − ½ ln y + ln θ(π²/y), d_s(y) = −2y·d ln θ/dy = 1 − d_s(π²/y). The adversary's x* ≈ 3.1411 is the two-mode truncation. Quoting rule: "1/(4π) exactly in the large-N limit, at the d_s = ½ criterion; another threshold gives another constant" (calculator-4: threshold 0.25 gives 0.1056). | lab record | adversary obj. 6; calculator-4 |

**No new EQUATIONS.md rows are proposed.**

## P2.4 Author questions, merged and ranked

Ranked by how much of R1's answer depends on them. This replaces Part 1 §6 (Q-numbers there map as shown).

1. **What does the scale tenet formally claim, if anything?** (Part 1 Q1 + Q5.) "Too big cycles back to the small" can
   be read as (a) discrete scale invariance / an RG limit cycle (the φ³ instance); (b) a UV/IR duality R ↔ 1/R;
   (c) dimensionless-ratio physics only, which is the lab's scale-freedom result and mainstream mechanical similarity;
   or (d) interpretive only, with no equation intended. R1's final answer depends on which.
2. **"Orbital ratios / orbital locks" (`resonance-physics.md:61`): what object is it?** (Part 1 Q4, restated after
   objection 5.) Single-orbit closure is ruled out, because gravity is the trivial sector. Is it mean-motion resonance
   between orbits (p:q period ratios, e.g. Laplace resonances)? Is a planetary system meant to be a context with a
   cycle N? Further orbit calculations run only if the answer is yes.
3. **Hyper-scale: "1 is 360 applied to size" (`absolute-relativity.md:58-62`).** (Part 1 Q2.) Is scale a context with
   a cycle? If so, what modulus, given that 360 is the ℤ₃₆₀/Base-60 context only?
4. **Dimension.** (Part 1 Q7, with the objection-8 caveat.) Is dimension meant to be emergent? The lab finds it is an
   input: the embedding count is ω(N), and no spectral plateau exists at any canon modulus. When canon says
   "dimension", does it mean embedding, spectral, or Hausdorff dimension?
5. **Layers.** (Part 1 Q6.) May the sector ladder (periods N/m, the Ramanujan filtration) be read as the theory's
   "layers" (`harmonic-law.md:183-184`)? Those are periodicity layers, not resolution (wavelet) layers.
6. **Stale-notation doc-sync: one yes/no.** (Part 1 Q10.) This covers E2, E6, E7 (notation part), E8 (notation part)
   and E9 in P2.3. A yes is a patch bump. Separately, rule on E3, E5, E7's LCM tag, E8's Universal row, and E10.
7. **Non-abelian sectors.** (Part 1 Q3.) Should "sector" cover SO(4) shells, or does the sub-cycle law stay
   abelian/ℤ_N? (After objection 4, the criterion alone does not make shells special.)
8. **Coulomb.** (Part 1 Q11.) Is the 1/r electrostatic law meant to be derived from the substrate, or taken as input?
   Law 5 covers gravity only.
9. **Λ ∝ 360/R** (`spectral-triple.md:214`). (Part 1 Q8.) Which context's cycle is that 360?
10. **Nottale name collision** (E4). (Part 1 Q9.) Acknowledge it in the translation table, or leave it out?

## P2.5 Review: the three R1 calculation records against this derivation

| Record | Matches derivation? | Register check | Rows |
|---|---|---|---|
| `kepler-coulomb-so4/` (frontmatter l.14-17) | Yes. G1 LRL drift is integrator error (shrinks 10³× with tolerance), matching §7 ground truth. G2 ODE precession matches the quadrature to ≤ 2e-11 rad and reduces to 2π(1/√(1−ε) − 1) at e = 0.01 (1.6). G3 shows ψ is independent of e only at ν = −2 and ν = 1 (Bertrand). G4 Kepler ratio β to 1.4e-8, spring odd harmonics ≤ 1.3e-14 (1.7). G5 Ω/κ = 1/√(4 − d) to 1.5e-5, and G6 shows d = 4 marginal, d = 4.5 escaping (6.2). G7–G8 give SO(4) n² and Eₙ = −1/(2n²) (1.3). Its fix-forward states 1.4 vacuous and 1.8 negative, as P2.1 does. | "rigorous for the gates; exploratory for the sector reading". This is correct: the gates are textbook, and 1.8 is not canon. Nothing in it may be cited as canon support. | none |
| `sector-ramanujan-layers/` (after 27836fa) | Yes, for 4.2 and 5.2. The validator reproduced it exactly by an integer route. | "standard (elementary), numerically confirmed". This is correct per P2.1. The Vaidyanathan citation is still unverified. | none (E1 conditional) |
| `dimension-scale-flow/` (after 27836fa) | Yes, for restated 6.1: no plateau at 360/2520/30030, and dimension does not track the arithmetic of N. The 1/(4π) closed form is a criterion constant (E13). | rigorous for the gates; the verdict is rescoped to "generic to product graphs". This is correct. | none |

No mismatch, so nothing reopens.

`done` (Part 2). Open gaps: P2.4 Q1–Q10 (all for Chazz). Also open: the full text of Vaidyanathan 2014 has not been
opened (blocks E1's Ramanujan clause); E11 (spectral-dimension 2.95 forward note) has not been applied.

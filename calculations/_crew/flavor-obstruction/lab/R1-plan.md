# R1 plan — flavor-obstruction-lab (Domain.Alignment)

Cites the manager's `flavor-obstruction/files/plan.md` (battery D1..D6, pass criterion) and
`R1-audit.md`; survey = `files/R1-literature.md`. Manager answers to the survey's §6 (message of
R1): compute both readings, no ruling needed to test; D4/D5/D6 test definitions = plan.md's
readings, recorded as the manager's operationalization (not canon). NuFIT 6.0 numbers: Table 1 of
arXiv:2410.05380v2 as relayed by the manager (NO IC19 w/o SK: θ₂₃ 48.5 +0.7/−0.9°, Δm²₂₁ 7.49e-5,
Δm²₃₁ +2.534e-3; NO IC24 w/ SK: θ₂₃ 43.3°, Δm²₃₁ +2.513e-3; IO IC19 θ₂₃ 48.6°, Δm²₃₂ −2.510e-3;
θ₁₃ ≈ 8.5°, θ₁₂ ≈ 33.7°). Cosmology: Planck18+BAO 0.12 eV; DESI DR1+CMB 0.072; DESI DR2+CMB 0.064
(arXiv:2503.14738).

Pass criterion for every candidate (no-go, paper v2 tex:399-410): (a) Q|_E not ∝ 𝟙; (b) Q's
eigen-orientation on E fixed by data other than θ₂₃; (c) yields a number / sign / discrete set
scorable against NuFIT 6.0 without θ₂₃ as input. "Fails, because …" is a complete verdict.

Order: one topic at a time; each topic = calculator → validator (independent route) → adversary
(numbered objections answered) → verdict reported up. Next topic opens only when the previous one
has a verdict.

## T0 `theta23-premise-check` (first)

- **Gate (ground truth first):** run paper v2's verifier `verify_theta23_obstruction.py` unmodified
  and reproduce its closed forms (Tr(H_e H_ν(θ)) = 2c_ec_ν + ½δ_eδ_ν cos2(θ+ψ₀), tex:293-297;
  𝓔 = ½δ_e²δ_ν² sin²2(θ+ψ₀), tex:343-344) to < 1e-12; 𝓔 ≡ 0 at exact degeneracy.
- **Question:** do Prop. obstruction and Thm. single-invariant survive when (R1) E = the μ–τ flavor
  plane exactly, vs (R2) E = the degenerate (near-degenerate) eigenspace of
  H_ν = U diag(m²) U† with NuFIT θ₁₂, θ₁₃; fit the θ-dependence of Tr(H_eH_ν(θ)), Tr(H_e²H_ν(θ)),
  Tr(H_eH_ν(θ)²), ‖[H_e,H_ν(θ)]‖² to harmonics cos kθ, sin kθ (k ≤ 8) and report the spectrum.
- **Data-forced sub-question (manager's hypothesis, tested not assumed):** the near-degenerate pair
  in data is the solar pair (Δm²₂₁/Δm²₃₁ ≈ 0.03), eigenspace ν₃^⊥; check numerically whether
  U → U R₁₂(θ) shifts θ₁₂ and leaves |U_e3|, |U_μ3|, |U_τ3| (hence θ₂₃) unchanged. Quantify what
  m₂ ≈ m₃ requires: Δm²₃₂ vs m_lightest for a target splitting ratio ε = (m₃−m₂)/m̄, the implied
  Σm_ν, compared to the three cosmological bounds.
- **Refutes the premise if:** under R2 the θ-dependence picks up a non-inert harmonic that fixes θ
  without external input, OR the rotation that the obstruction leaves free is not θ₂₃ in data, OR
  m₂ ≈ m₃ is incompatible with Δm²₃₁ and Σm_ν < 0.064 eV at the required ε.
- **Null:** none needed (no angle match claimed); if any angle is matched to NuFIT, add a
  random-H_e/H_ν null.

## T1..T6 = D1..D6 (manager's plan.md, in order; reorder only with a stated reason after T0)

Each: gate as plan.md names it (D1 Antusch et al. analytic RGEs; D2 Harrison–Scott θ₂₃=45°,
δ=±90°, run on m_ν complex symmetric and compared with H_ν = m m†; D3 scan ALL μ/τ label
assignments on V_m = m·ℤ_N — that scan is the null — and report whether any assignment is special;
D4 standard 3+1 parametrization; D5 Cl(1,3) lift, Hermiticity of a non-inert Q on E; D6 E ⊗ D¹
polarization term). The T0 outcome may reshape these (e.g. if E is the solar pair, the question for
each becomes which rotation it fixes); any reshape is written here before the topic runs.

## Canon

- **C0 doc-sync (existing ruling):** `content/vocabulary.md:166` and `content/framework/README.md:46`
  still say the functional "fixes θ₂₃", contradicting v0.20.1. Fix them quoting CKR's 2026-07-19
  ruling in `calculations/flavor-transport/CODE-AUDIT.md:85`; patch bump. Scribe, approach-first.
- **C1 later:** paper v2 source registration and any `flavor-alignment.md` / `EQUATIONS.md` change
  — only after the runs, through the manager, with Chazz's quoted ruling.

## Reshape after T0 (written before T1 runs)

Inputs: T0 calculator verdict (`calculations/theta23-premise-check/`, pending validator + adversary) and the
paper crew's independent audit (`flavor-paper-wt/AUDIT-theta23-paper.md`, captures in its `analysis/`),
relayed by the manager. Both say the free orientation the no-go protects is not "θ₂₃ in isolation":
- E = exact μ–τ flavor plane is not an eigenblock of data-fed H_ν (T0: gap/mean 1.1–1.9; audit: 2-3 block gap
  |Δ|(1−|U_e1|²)).
- Rotating inside a true degenerate eigenspace moves the mixing angles as frame labels (audit: m₂=m₃ moves
  θ₁₂, θ₁₃ and θ₂₃ together; T0: the solar-pair rotation moves θ₁₂ only); m₂≈m₃ costs Σm_ν ≥ 0.33 eV (T0).
- Lifting the degeneracy by ε makes the rotation physical linearly; the object data say must be fixed is the
  eigenframe of the ε-term (the splitting operator) on E.
- Tilted H_e already gives mass-dependent interior stationary points of ‖[H_e,H_ν]‖² and H_eH_νH_e
  (audit (i), (iv)) with no new dimension.

Revised pass criterion for T1..T6 (replaces the earlier one): a candidate Q passes only if
(a) Q|_E is not ∝ 𝟙; (b) Q's eigen-orientation on E is fixed by data other than the mixing angles; (c) it
fixes the eigenframe of the ε-term (the splitting operator on E), not θ₂₃ in isolation; (d) its prediction
beats a NULL of generic tilted H_e / H_ν configurations (same masses, random tilts/phases, matched
functional class) — an interior stationary point is not by itself special; (e) it yields a number / sign /
discrete set scorable against NuFIT 6.0 without the mixing angle being predicted as input. Each topic's
record states which E it uses (R2a solar pair, R2b ν₂–ν₃) and why.

## E for T1..T6 (manager decision on adversary item 4; test design, not canon)

E = the atmospheric pair (ν₂–ν₃) with the degeneracy LIFTED to its data value, i.e. the real data-fed H_ν.
External inputs allowed: masses, Δm², θ₁₂, θ₁₃; outputs: θ₂₃ (and octant), δ where the candidate speaks to
it. Question for each Q: does its eigen-orientation, fixed by those inputs, reproduce the ε-term's eigenframe
on the ν₂–ν₃ pair better than the null of generic tilted H_e/H_ν configurations (criteria (a)–(e) above)?
The obstruction is the ε→0 limit, stated as such. Every record also reports what the same Q does to the solar
pair (R2a); orienting the solar pair and not the atmospheric one is a finding, not a failure.

## T1 = D1 RG scale

Gate: reproduce Antusch–Kersten–Lindner–Ratz 2003 (hep-ph/0305273) analytic one-loop running of θ₂₃
numerically from the Weinberg-operator RGE before any novel number. Question: from μ–τ-symmetric m_ν at the
seesaw scale, does SM (and MSSM, tan β scanned) running to M_Z generate a Q meeting (a)–(e); what sign/size
of θ₂₃ − π/4 follows from the measured splittings and Majorana-phase choices? Null: random μ–τ-breaking
seeds of matched norm at the high scale. Refuted if: |Δθ₂₃| from running is far below the 3σ width at
allowed Σm_ν, or its sign is set by a free choice (phases / tan β) rather than data.

## T2 = D2 Majorana-phase dimension (gate pipelined with T1's challenge; verdict waits for it)

Gate: reproduce Harrison–Scott 2002 (hep-ph/0210197) / Grimus–Lavoura 2004 (hep-ph/0305309): μ–τ
reflection symmetry on complex-symmetric m_ν ⇒ θ₂₃ = 45°, δ = ±90°, |U_μi| = |U_τi|; and the CP-parity /
degenerate-pair results of Casas et al. hep-ph/9910420. Question under (a)–(e): is a Q built from m_ν itself
(the CP parities / Majorana phases that H_ν = m m† erases) non-inert on E = ν₂–ν₃ (lifted); is its orientation
fixed by data other than the mixing angles (a symmetry counts only if stated as the input); does it fix the
ε-term's eigenframe; does it beat the null (random complex-symmetric m_ν with the measured masses); what
number / sign / octant follows, and what are the measured deviation from 45° and δ_CP then. Report the
solar-pair (R2a) effect too.

### T2 refinement (manager, inheriting T1 challenge items 3–4)
The object is Harrison–Scott μ–τ REFLECTION (μ↔τ swap combined with complex conjugation) on m_ν itself, seed
θ₂₃ = 45°, δ = ±90°, θ₁₃ FREE at its data value — not the μ–τ permutation of T1; T1's null is not a reflection
test. Question adds: what do the measured deviation from 45° and δ_CP require of the breaking (size,
orientation), and does a random reflection-odd breaking null reproduce the measured octant as often as a
"predicted" one?

## T3 = D3 harmonic/frequency dimension (gate pipelined with T2's challenge; question waits for it)

Gate: the sub-cycle law's own facts on the v0.27.0 line reproduced — V_m = m·ℤ_N is a subgroup (closed under
mode addition and negation, Aut(ℤ_N)-invariant), gcd/LCM composition of sub-cycles, the key numbers of
`calculations/sub-cycle-repair-vs-corpus`. Question: assign μ and τ distinct harmonic labels on a cycle (ALL
assignments scanned — the scan is the null; no canon assigns them), build the harmonic phase operator on
E = ν₂–ν₃ lifted, defining the observable with the real H_e, H_ν (mirror-orientation-null's lesson), never an
abstract rotor; ask (a)–(e): non-inert; orientation fixed by the labels alone; fixes the ε-term eigenframe;
does any assignment beat the random-label null on the measured octant / NuFIT 3σ window; what discrete angle
set it predicts. A ruling is needed only if one assignment passes.

### T3 question spec (manager ruling, after gate a56d871)
(i) Labels on FLAVOR states only; mass-state labels excluded as circular (Q_E diagonal in the ε-frame by
construction). (ii) No canon assigns lepton harmonics: labels are a free input, so (b) is "fails unless canon
fixes the labels" — stated up front, logged as a question for Chazz. (iii) Linear Φ̂: n_e = 0, only
r = (n_τ−n_e)/(n_μ−n_e) enters; unitary W = exp(2πiΦ̂/N) scanned via its Hermitian parts cos, sin (N enters).
Structural facts verified first (exact algebra + numerical check): Φ̂ = p(H_e); on the exact μ–τ plane
P_E f(H_e) P_E is frame-degenerate, so D3 acts only through the data tilt of E (ν₁'s μ/τ components); a V_m
restriction leaves every r unchanged. (iv) Score (c) by eigenframe alignment on E (real SO(2), one angle mod
90°) between Q_E and the ε-term, reported as implied PDG θ₂₃ (+θ₁₂, θ₁₃ frame labels). Deliverables: r* (and
W-phase) reproducing the data frame per NuFIT variant/ordering; all-assignments null (N ≤ 60, n_μ ≠ n_τ, plus
all m|N sectors): fraction in measured octant and NuFIT 3σ window; is r* at a small-denominator rational or
divisor angle; solar pair (R2a) alongside. T3b (harmonic basis ≠ flavor basis; minimal external-frame rotation
vs Haar null) opens only after T3's challenge closes.

## T3b = D3b harmonic basis ≠ flavor basis (gate now; question after #21 closes)
Q = R diag(n) Rᵀ, R ∈ SO(3) (real case, δ ∈ {0, 180°}), an external frame. Gate (no flavor number): Haar SO(3)
sampling vs the rotation-angle density (1 − cos t)/π on [0, π] (mean 126.47°, median 120°); its 2D compression —
eigenframe angle χ on E of P_E Q P_E for Haar R vs uniform on (−45°, 45°]; R = 1 reproduces T3's r* and χ(r) to
1e-12; T0's fact that a rotation inside E moves θ₁₂, θ₁₃, θ₂₃ as frame labels. Question (pre-registered after the
gate): per r (T3 grid incl. r*), minimal rotation angle of R from the flavor frame aligning Q_E with the ε-frame on
ν₂–ν₃, and jointly with the solar pair; null = Haar R: P(|χ| < 1°) and the minimal-angle distribution; (b) fails
by construction unless canon fixes R (log for Chazz: does the theory fix a harmonic frame relative to flavor?);
(e) = the minimal angle as a number — is it a divisor angle 360/d?
### T3b amendment (manager, after gate 6e6ff74)
Haar rotation-angle median is 132.35° (t − sin t = π/2), not 120° — the spec's error, caught by the gate. r grid =
symmetric residues (both signs), small-denominator set ±2, ±1/2, ±3, ±1/3, ±3/2, ±2/3 and r = −1 (traceless
(0, 1, −1) label). The question runs now (pipelined with #21); if T3's challenge changes χ, rerun with the same script.

## T4 = D4 fourth generation direction (3+1) — gate only now; question from the manager after the gate
Gate (no flavor verdict): (i) 3+1 unitary parametrization (six angles, three Dirac phases, R34 R24 R14 R23 R13 R12)
with |U_e4|² + |U_μ4|² + |U_τ4|² + |U_s4|² = 1; (ii) active block N non-unitary, N N† = 1 − |u4⟩⟨u4|,
u4 = (U_e4, U_μ4, U_τ4), to 1e-12; (iii) SBL limit P(ν_μ→ν_e) = 4|U_e4|²|U_μ4|² sin²(Δm²₄₁L/4E) vs the full
four-flavour formula; (iv) 3+1 global-fit bounds on |U_α4|² at Δm²₄₁ ~ 1 eV² as literature inputs (relayed by the
paper crew; not computed). Expected question object: the correction ∝ m4² P_E|u4⟩⟨u4|P_E to the ε-term on E,
eigenframe along P_E u4, oriented by (U_μ4, U_τ4); null = random u4 inside the published bounds.

### T4 inputs and question (manager)
Gate (iv) literature inputs — from the Flavor worktree analysis/data/sterile_3p1_bounds.csv (b9e5ea0) and the paper
crew's files/R1-literature-T4.md; values came through a summarising web tool, NOT eyeballed in primary tables (say so):
Gariazzo et al. 2017 (PrGlo17) 3σ |U_e4|² 0.011–0.032, |U_μ4|² 0.0016–0.0051, |U_τ4|² < 0.071 at Δm²₄₁ ≈ 1.7 eV²;
Dentler et al. 2018 |U_τ4|² < 0.13 (90%) / 0.17 (99%), |U_μ4|² ≲ 1e-2 (qualitative); IceCube 2024 |U_τ4|² < 0.035–0.057,
|U_μ4|² < 0.053 (90%); Super-K |U_τ4|² < 0.18; KATRIN exclusion only. Null region: PrGlo17 intervals, |U_τ4|² ∈ [0, 0.071],
real case first.
PART A (exact, 4D; ν₂, ν₃ degenerate): (1) Q4 = |ν4⟩⟨ν4| inert on E = span(ν₂,ν₃) (P_E Q4 P_E = 0 to 1e-15) — (a) fails
exactly for any operator of the fourth mass state; (2) rotating columns 2–3 of U4 leaves the fourth column unchanged
while θ₂₃ read from |N_μ3|, |N_τ3| changes and U_s2, U_s3 rotate — frame-label problem persists in 3+1; (3)
H_e(4) = diag(m_e², m_μ², m_τ², x): Tr(H_e(4)H4(θ)) is the single cosine with ψ₀(x, U_s2, U_s3); x undefined, free input
— (b) fails. PART B (consistency check): Q_act = m4² P_E|u4⟩⟨u4|P_E dominates the ε-term 1–30× yet changes no measured
element (active-block frame unobservable); eigenvector P_E u4; alignment ⇔ ⟨ν₂|u4⟩_active = −U_s2* U_s4, so aligned with
ν₃ iff U_s2 = 0 (verify); null fraction of u4 in the region landing in the NuFIT θ₂₃ window. Refutation: D4 alive only if
a 4D operator is non-inert on E and oriented by measured fourth-column elements. Solar pair alongside.
### T4 amendments (manager, from the paper theorist's derivation — paper crew files/R1-theorist-D4.md)
(1) At ε = 0 individual |N_μ3|, |N_τ3| are not measurable: say "the label-level value changes"; frame-independent
objects are P_E, P_1, P_4, |N_a1|, |N_a4|. (2) PART A is exact for the COMPRESSION class (functionals of P_E Q P_E);
full-space functionals (Tr(H_e S H_e S)) carry cos 4 terms with phase from P_E H_e P_⊥ — state the E-restriction as D3.
(3) Closed forms: h = P_E H_e(4) P_E, h_ij = Σ_a a_a N̄_ai N_aj, a = (m_e², m_μ², m_τ², x), D = h₂₂ − h₃₃;
Tr(H_e(4)H_ν(t)) = const + (d/2) Amp cos 2(t + ψ₀), Amp = √(D² + 4 Re(h₂₃)²), ψ₀ = ½ atan2(2 Re h₂₃, D);
D = D0 + x(|s₂|² − |s₃|²), h₂₃ = h0₂₃ + x s̄₂ s₃, s = (N_s2, N_s3); ψ₀ x-independent iff s = 0 or s eigenvector of h0;
sterile content bounded by Σ_α|U_α4|² ≈ 0.01–0.07 — quantify the x-leverage. (4) Checks C1–C5 (C1 single cosine
< 1e-12, no cos 4, ψ₀(x), Amp(x), ψ₀ const at s = 0; C2 polynomials in P_1, P_4 scalar on E < 1e-14, n = 3..6;
C3 N → N diag(1,R,1) keeps columns 1, 4 and P_E to 1e-14; C4 FFT of the full commutator norm and Tr(H_e S H_e S):
cos 4 with phase ≠ ψ₀; C5 random Hermitian η not a function of H_ν compresses non-scalar with its own frame).
(5) Record η (N = (1 − η/2)U, η ~ Y_ν M⁻² Y_ν†) as the one structurally new object; its E-frame needs Y_ν, not supplied;
log for Chazz: "is η in the relational class, and does the theory define H_e on the sterile direction (x)?"; do not
build the seesaw compression. Expectation: D4 fails (a) for mass-state operators, (b) for H_e(4) via free x.

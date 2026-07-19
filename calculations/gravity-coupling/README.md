---
topic: gravity-coupling
title: "Does Law 5 FIX the gravitational coupling K = 8π, or is 8π MATCHED to GR?"
question: "Is K = 8π genuinely derived by the harmonic construction (mode counting |D₃₆₀|=24, the Σ|aₙ|² normalization, an internal consistency/Bianchi condition), or is 8π simply the value matched to General Relativity so the weak-field limit reproduces Newton's law?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (falsification audit — Audit B)]
status: complete
version-context: "v0.20.x (audit; no version bump — findings flagged for author)"
scripts: [weak_field_coupling.py]
runs: [run-2026-07-19.txt]
requires: [python3, sympy]
ground-truth: [linearized GR G_tt = 2∇²Φ (Newtonian-gauge weak-field metric), Poisson ∇²Φ = 4πGρ, Einstein κ = 8πG/c⁴]
verdict: "MATCHED, not derived — 8π is imported from Einstein's equation (2 from linearized G_tt × 4π from Poisson); the harmonic tensor changes only the source, never the curvature↔source proportionality, and the coupled mode-intensity tensor is not the conserved one."
canon: [content/framework/alignment-laws.md Law 5, content/EQUATIONS.md:168 + Reconciliations, content/framework/resonance-equations.md §3, content/framework/selection-rule.md §6]
register: rigorous (symbolic validation)
---

# Does Law 5 FIX K = 8π, or is 8π MATCHED to GR?

## Question

Audit B of the falsification programme. Law 5 (Harmonic-Tensor Gravity,
`alignment-laws.md`) and `EQUATIONS.md:168` assert

> **G_μν = 8π Σ_{n∈D₃₆₀} |aₙ|² h_μν^(n) = 8π·T^(A)_μν**, which *"fixes the
> proportionality constant"* K that Resonance Gravity
> (`resonance-equations.md` §3, G_μν = K·R_μν) left open: **K = 8π**.

Adversarial question: is K = 8π **derived** — does it fall out of the
harmonic structure (24 divisors, the Σ|aₙ|² normalization, a
self-consistency / Bianchi condition) — or is it **matched**, i.e. 8π
inserted so the weak-field limit reproduces Newton? If the only route to
8π is "make it agree with Einstein," then "fixes K = 8π" is a MATCHING
dressed as a derivation.

## Method

Anchor the ground truth in textbook linearized GR **before** reading the
corpus claim. `weak_field_coupling.py` (sympy) does four things:

1. **Ground truth.** Build the standard static weak-field metric
   ds² = −(1+2Φ)dt² + (1−2Φ)δ_ij dxⁱdxʲ, compute Christoffels → Ricci →
   Einstein tensor symbolically, linearize in Φ, and read off G_tt.
2. **Matching.** Set a *generic* coupling G_μν = K·T_μν, take the
   tt-component, feed in the Newtonian target ∇²Φ = 4πGρ, and **solve
   for K**.
3. **Structural test.** Replace the source T_tt = ρ by the harmonic
   T^(A)_tt = Σ|aₙ|²h₀₀ = ρ_eff and re-solve for K; separately, test
   whether any function of |D₃₆₀| = 24 / the mode sum yields 8π.
4. **Bianchi gate.** State the contracted-Bianchi consistency condition
   ∇^μT_μν = 0 and check it against the corpus's own tensor status.

Units G = c = 1 (so 8πG → 8π), signature (−,+,+,+).

## Ground truth & validation

The symbolic Einstein tensor of the weak-field metric reproduces the
textbook result exactly:

> **G_tt = 2 ∇²Φ** (linear order in Φ). `G_tt / (ε·∇²Φ) = 2`, asserted
> in-script.

This is the known linearized-GR identity (e.g. G_00 ≈ 2∇²Φ for the
Newtonian-gauge metric). The solver is validated against it before any
interpretation. Poisson (∇²Φ = 4πGρ) and Einstein's κ = 8πG are the
other two textbook anchors.

## Key results

| Step | Result | Meaning |
|---|---|---|
| Linearized GR | **G_tt = 2∇²Φ** | curvature side carries a hard **2** |
| Generic matching | solve 2∇²Φ = Kρ with ∇²Φ = 4πGρ → **K = 8πG** | Newton **forces** K |
| 8π decomposition | 8π = **2** (lin. G_tt) × **4π** (Poisson) | both factors are GR/Newton, none harmonic |
| Harmonic source | T^(A)_tt = ρ_eff → **K = 8πG unchanged** | swapping T→T^(A) never touches the proportionality |
| Mode counting | \|D₃₆₀\|=24, 2·24=48, 24/3=8, Σ=1170 vs **8π=25.13** | no function of the divisor structure yields 8π |
| Bianchi | G_μν=K·T needs ∇^μT_μν=0 | T^(A) (mode-intensity) is **not** the conserved tensor |

## Interpretation

**Verdict: MATCHED, not DERIVED** (with a second, compounding defect:
the coupled tensor is not the conserved one).

The precise logical reason: the number 8π lives entirely on the
**curvature ↔ source proportionality**, and it is fixed by two facts
both external to Alignment Theory — the coefficient **2** in the
linearized Einstein tensor (G_tt = 2∇²Φ) and the **4π** in Newton's/
Poisson's law (∇²Φ = 4πGρ). Multiply: 8π. The harmonic construction
enters only in **what the source is** — it replaces T_μν by
T^(A)_μν = Σ|aₙ|²h_μν^(n). But replacing the source label leaves the
proportionality solve **identical**: Part 3 re-runs the matching with
the harmonic source ρ_eff and gets K = 8πG again. So the harmonic
machinery is orthogonal to the coefficient. Writing "8π" in front of
T^(A) is transcribing Einstein's constant, not producing it.

Does the corpus offer **any** independent derivation of 8π? **No.**
Reading the whole chain:
- `resonance-equations.md` §3 introduces G_μν = K·R_μν with K "a
  proportionality constant," and §6 states plainly *"G_μν = K·R_μν is
  asserted, not derived — no derivation, units, or value of K is given
  in the source."*
- `alignment-laws.md` Law 5 then writes G_μν = 8π·Σ|aₙ|²h^(n) with **no
  derivation step** — the 8π simply appears, by visual analogy to
  Einstein's G_μν = 8πT_μν.
- `EQUATIONS.md` Reconciliations calls this "fixing" K, but supplies no
  derivation either — it identifies T^(A) as the diagonal (n=m)
  reduction of R_μν and pins K "= 8π" by the same analogy.

So the mode counting (|D₃₆₀| = 24), the Σ|aₙ|² normalization, and the
h_μν^(n) weights play **no role** in producing 8π. The Part-3 numeric
check confirms 8π = 25.13 is not any natural function of 24.

**What it would take to make it a derivation** (not a claim the corpus
makes): the harmonic weights h₀₀^(n) would have to be normalized so that
the T^(A) tt-component reproduces a mass density in physical units, *and*
one would then still have to match Newton — which re-imports the same 2×4π.
There is no self-consistency internal to the mode structure that pins the
coupling; general relativity's Newtonian limit is the sole constraint.

**Bianchi / conservation status (compounding defect).** G_μν = K·T_μν is
mathematically consistent only if ∇^μT_μν = 0, because the contracted
Bianchi identity makes ∇^μG_μν ≡ 0 an identity. The corpus's **conserved,
action-derived** tensor is `selection-rule.md` §6's T_μν (built from the
same 𝓛 as the EOM, "conserved on-shell … clean GR coupling"). The object
Law 5 actually couples — the **mode-intensity** T^(A)_μν = Σ|aₙ|²h_μν^(n)
— is (per `EQUATIONS.md` Reconciliations) the diagonal reduction of the
hand-authored R_μν and is **not** shown to be conserved; the two "agree
only when phases decohere." So Law 5 couples gravity to a tensor not
demonstrated to satisfy ∇^μT^(A)=0. Even the *matched* equation is on
shaky ground: if T^(A) is not conserved, G_μν = 8π·T^(A) is
over-determined (LHS divergence-free identically, RHS not).

**What this does NOT show / honest caveats.** (i) It does **not** show
Alignment gravity is *wrong* — coupling a harmonic source to Einstein's
tensor with κ = 8πG is a legitimate *matter model* on a GR background;
the finding is only that "fixes/derives K = 8π" overstates it — it's a
consistency requirement, exactly as it is in GR itself, where 8π is
likewise not derivable from the tensor structure alone. (ii) It does not
adjudicate whether T^(A) *could* be made conserved under extra
assumptions (phase decoherence); it only records that as-written it is
not the conserved tensor. (iii) The 8π→(2×4π) split assumes G=c=1;
restoring units gives κ = 8πG/c⁴ (the standard Einstein constant),
matching SYMBOLS.md's own note that K's "mainstream counterpart is
Einstein's κ = 8πG/c⁴" — itself an admission the value is Einstein's.

## Canon disposition

**No content edited** (audit-only; per the task, framework/EQUATIONS
changes are flagged for the author, not made). Proposed canon flags:

**Flag A — `alignment-laws.md` Law 5** (and its two echoes at
`alignment-laws.md` Synthesis line and `framework/README.md:29`). The
phrase *"This fixes the proportionality constant … K = 8π"* overclaims.
Proposed replacement/annotation:

> *K = 8π is **matched**, not derived: it is Einstein's constant
> (κ = 8πG/c⁴, G=c=1), fixed by requiring the weak-field limit reproduce
> Newton — 8π = 2 (linearized G_tt = 2∇²Φ) × 4π (Poisson). The harmonic
> tensor supplies the **source** (Σ|aₙ|²h^(n)), not the coupling; nothing
> in |D₃₆₀|=24 or the Σ|aₙ|² normalization produces 8π. Moreover the
> coupled mode-intensity T^(A)_μν is not the conserved, action-derived
> tensor (selection-rule.md §6); the two agree only when phases decohere,
> so ∇^μT^(A)=0 is not established. Audited in
> `calculations/gravity-coupling/`.*

Recommend re-labeling the status line from "**fixes K=8π**" to
"**matches K=8π (Einstein's constant); source is harmonic, coupling is
not derived**."

**Flag B — `EQUATIONS.md`** two spots: row `:168` ("**fixes K=8π**") and
the Reconciliations bullet ("Law 5 **fixes the proportionality
constant** … so K = 8π"). Same correction: change "fixes" → "matches to
GR's Einstein constant (not derived from the harmonic structure)," and
note the Bianchi/conservation caveat is not merely "still open" about
*which* tensor but that the chosen one (T^(A)) is not shown conserved,
which the coupling *requires*. `SYMBOLS.md:163` ("fixed to 8π by Law 5")
and `vocabulary.md:123` ("fixes K = 8π") inherit the same fix.

(These are proposals for CKR — not applied. No version bump: a
calculation alone doesn't bump; the canon correction it motivates would,
via the ingestion protocol.)

## Reproduce

```
pip install sympy
python3 calculations/gravity-coupling/weak_field_coupling.py
```


---

**Resolved (v0.20.3).** Per CKR's go-ahead, `alignment-laws.md` Law 5 was corrected: **"fixes K = 8π" → "matches Einstein's κ = 8πG"** (fixed by the Newtonian limit, not derived; the coupled T^(A) is not the conserved §6 tensor). Synced to `EQUATIONS.md:168` + Reconciliations, `SYMBOLS.md` (K), `vocabulary.md`, and the Law-5 Synthesis line.

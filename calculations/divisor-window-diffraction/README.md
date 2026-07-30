---
topic: divisor-window-diffraction
title: "Does selecting points BY divisibility (the BMP cut-and-project window) recover the finite divisor law D₃₆₀, or — like every model set — a dense pure-point module?"
question: "The cut-and-project bridge reconciles the commensurate 'divide the cycle' pole with the incommensurate φ pole by putting closure in the dual (frequency) space (pure-point Bragg diffraction). But does the framework's LITERAL founding law survive? Test the one scheme whose acceptance is a divisibility/congruence condition — Baake–Moody–Pleasants square-free integers, internal space = inverse limit of the cyclic groups ℤ/p² ('divide the cycle' made the selector). Does its Bragg spectrum equal the finite divisor set D₃₆₀ (24 harmonics), or a dense rational module? Plus a validated Fibonacci baseline: is φ forced by the lattice or selected by the cut, and does irrationality (not divisibility) make the set aperiodic?"
date: 2026-07-30
logged: 2026-07-30
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — "explore the cut-and-project bridge"; "is selection/projection → closure?"), Claude (implementation)]
status: complete
version-context: "v0.20.5. Motivated by the cut-and-project-bridge workflow (wf_42051bf0-bf4, all four lenses BRIDGE-BUT-RELOCATES) — builds the completeness-critic's specified topic (Fibonacci baseline + slope sweep + scale-free + the BMP divisor-window prize + the finite-module-unreachable theorem). Complements fourier-module-selection (which did the φ-route: bright peaks = ℤ[φ] units, divisor overlap 0/24) by doing the DIVISOR-selection route it left uncomputed."
scripts: [fib_cut_project.py, bmp_squarefree_diffraction.py]
runs: [run-2026-07-30.txt]
requires: [python3, numpy]
ground-truth:
  - "Fibonacci model set: gap ratio L/S = φ = 1.6180339887; count ratio #L/#S → φ; L/S word is Sturmian (factor complexity p(w) = w+1)"
  - "square-free integers: density → 6/π² = 0.6079271; consecutive-square-free P(n,n+1 both sf) → ∏_p(1−2/p²) = 0.3226341 (OEIS A065474)"
  - "square-free Bragg amplitude A(1/2) = −2/π² = −0.2026424 (derived: sf-odd density 4/π², sf-even 2/π²) — exact analytic gate"
verdict: "NO — the finite divisor law does not survive; even the divisor-selection window gives a DENSE pure-point module, not D₃₆₀. Escape hatch CLOSED. (1) BASELINE validated (rigorous): the Fibonacci model set reproduces L/S = φ to 9 digits and Sturmian complexity [2,3,4,5,6]; φ is SELECTED by the cut (gap ratio = φ ONLY at the golden slope; 1/√2,1/√3,1/π give aperiodic pure-point sets with OTHER ratios), NOT forced by the lattice; a RATIONAL slope (2/3, 1/2) gives a periodic crystal — so IRRATIONALITY, not divisibility, produces aperiodicity; construction is scale-free (rescale a→3.7a, every ratio invariant). (2) PRIZE (rigorous, all 3 independent gates PASS: density 0.6079266, A(1/2) −0.2026398, consecutive 0.3226274): the BMP square-free set — the ONE scheme whose window literally 'divides the cycle' — has pure-point diffraction on a DENSE set of rationals. Bragg peaks sit at q = 7, 11, 13, 17, 23, 361, 77 … (|A| = 0.013, 0.0051, 0.0036, 0.0021, 0.0012 — 2–3 orders above the ~2×10⁻⁵ irrational-k noise floor), all denominators that do NOT divide 360; the peak count exceeds 24 (10→22→28 for q≤12,60,200) and grows unbounded; irrational k give |A|→0 (pure point). So selecting BY divisibility yields the SAME dense-module signature as the golden route — NOT the finite D₃₆₀. (3) THEOREM (the load-bearing negative): the Bragg support of a model set is π(L*), a rank-n ℤ-module in ℝ; a finitely-generated ℤ-submodule of ℝ is either a discrete LATTICE (commensurate/rational cut ⇒ periodic crystal) or DENSE (irrational cut) — never a finite non-trivial set. Hence the finite 24-element D₃₆₀ is the spectrum only of a periodic crystal (the rational degenerate limit); no aperiodic model set can carry it. CONCLUSION: selection/projection does NOT produce real-space closure and does NOT recover the finite divisor law; what survives cut-and-project is pure-POINTNESS over a dense module — closure relocated to the dual space, never the founding law. Corroborates fourier-module-selection (bright = ℤ[φ] units, the antithesis of D₃₆₀) from the divisor side and closes its open escape hatch."
canon: ["content/framework/selection-rule.md (the divide-the-cycle law tested here — confirmed to be the crystalline/rational degenerate limit, not the spectrum of an aperiodic substrate)", "calculations/fourier-module-selection (φ-route: bright=units, divisor overlap 0/24 — this topic does the divisor-route it left open)", "calculations/quasicrystal-recovery-and-contact (the 360/24 numerology does not survive the switch; only self-similar nesting φⁿΛ does)", "calculations/crystallographic-restriction-quasicrystal + six-d-embedding-icosahedral (the commensurate↔incommensurate fork this bridge was proposed to close)", "calculations/icosahedral-235-selection (the two-{2,3,5}s: φ from the icosahedral AXIS-order 5, distinct from divisors of 360 — respected here)", "memory commensurate-vs-incommensurate-tension + lean-generous-on-interpretive-claims (the over-credit guard that flagged 'closure survives as the Bragg spectrum' as too strong)"]
register: "rigorous (numerical validation). Both scripts pass independent ground-truth gates before any novel number is read: Part 1 the golden-ratio/Sturmian construction, Part 2 three famous square-free constants incl. the exact analytic A(1/2)=−2/π². The dense-vs-finite conclusion is backed by the numerics AND by the elementary ℤ-module theorem (a f.g. ℤ-submodule of ℝ is lattice-or-dense). Adversarially framed: the run also reports window EXTINCTIONS (q=8 → |A|≈5×10⁻⁶) so the spectrum is honestly not 'every rational lights up equally', and the spectrum-density counts are threshold-limited (the unbounded claim rests on the theorem, the numerics only exhibit >24)."
---

# Does the divisor-selection window recover the finite divisor law?

## Question

The [cut-and-project-bridge workflow](../) established (all four lenses,
BRIDGE-BUT-RELOCATES) that cut-and-project reconciles the framework's two poles
— commensurate "divide the cycle" and incommensurate φ — by relocating closure
into the **dual (frequency) space**: a regular model set never closes in
position space but has **pure-point (Bragg) diffraction**. The open worry: does
the framework's *literal* founding law survive that relocation, or only a weaker
shadow?

`fourier-module-selection` already answered the **φ-route**: on the golden
quasicrystal the bright Bragg peaks are the **ℤ[φ] units** (divisibility-trivial)
— overlap with the divisors of 360 is **0/24**, the *antithesis* of the law.
That left one escape hatch, flagged by the workflow's completeness critic as the
"BMP blind spot": the **divisor-selection** route — the Baake–Moody–Pleasants
scheme whose acceptance window is a **divisibility / congruence condition** and
whose internal space is the inverse limit of the cyclic groups ℤ/p² (literally
"divide the cycle" made the selector). If *any* cut-and-project scheme recovers
the finite D₃₆₀, it is this one. This topic computes it.

## Method

**Part 1 (baseline, `fib_cut_project.py`).** Build the Fibonacci model set by the
projection method: keep ℤ² points whose internal projection lands in the
projected unit cell, project the survivors onto a physical line of slope
tan θ = 1/φ. Validate against ground truth, then compute diffraction two ways
(the analytic model-set formula — peaks at k = 2π(h cos θ + h′ sin θ), intensity
= sinc²(k⊥·width/2) — cross-checked by a direct finite-sample
S(k) = |Σ e^{ikx}|²/N). Sweep the slope (1/φ, 1/√2, 1/√3, 1/π, and rational 2/3,
1/2) and rescale the lattice constant.

**Part 2 (the prize, `bmp_squarefree_diffraction.py`).** Generate the square-free
integers to N = 5×10⁶ by sieving out multiples of p². Compute the Bragg
amplitude A(r) = (1/N) Σ_{n≤N, sf} e^{2πi r n} at rationals r = a/q and at
irrationals. Locate the peaks; test whether their denominators are confined to
the divisors of 360; count them; confirm they vanish at irrational k.

## Ground truth & validation

Both scripts reproduce independent known answers **before** any novel number is
read (all PASS):

| Quantity | Computed | Known |
|---|---|---|
| Fibonacci gap ratio L/S | 1.618033989 | φ = 1.618033989 |
| L/S word complexity p(1..5) | [2,3,4,5,6] | Sturmian = w+1 |
| square-free density | 0.6079266 | 6/π² = 0.6079271 |
| Bragg amplitude A(1/2) | −0.2026398 | −2/π² = −0.2026424 |
| consecutive square-free | 0.3226274 | ∏_p(1−2/p²) = 0.3226341 |

## Key results

**φ is selected, not forced (Part 1c).** Gap ratio = φ **only** at the golden
slope; 1/√2, 1/√3, 1/π give aperiodic pure-point sets with different ratios
(1.414, 1.732, 3.142); rational slopes 2/3, 1/2 give **periodic crystals**. So
irrationality — not φ, and not divisibility — produces aperiodicity. Scale-free
confirmed (rescale a→3.7a, every ratio invariant).

**The divisor window gives a dense spectrum (Part 2).** Bragg peaks at
denominators that do **not** divide 360:

| q | divides 360? | \|A(1/q)\| | vs irrational floor (~2×10⁻⁵) |
|---|---|---|---|
| 7 | **NO** | 0.0127 | ×600 |
| 11 | **NO** | 0.0051 | ×250 |
| 13 | **NO** | 0.0036 | ×180 |
| 17 | **NO** | 0.0021 | ×100 |
| 23 | **NO** | 0.0012 | ×60 |
| — irrational k (1/φ, 1/√2, π−3) | — | ≈2×10⁻⁵ | no peak |

Peak count exceeds the finite D₃₆₀ cap of 24 and grows (10 → 22 → 28 for
q ≤ 12, 60, 200). Honest detail: some peaks go **extinct** (q = 8 → \|A\| ≈
5×10⁻⁶) — a real window-extinction effect — so the spectrum is not "every
rational equally," but it is unmistakably **dense and unconfined to the divisors
of 360**.

**The theorem (the load-bearing negative).** The Bragg support of a model set is
π(L*), a rank-n ℤ-module in ℝ. A finitely-generated ℤ-submodule of ℝ is either a
discrete **lattice** (commensurate/rational cut ⇒ periodic crystal) or **dense**
(irrational cut) — never a finite non-trivial set. So the finite 24-element
D₃₆₀ is the spectrum only of a **periodic crystal** (the rational degenerate
limit); **no aperiodic model set can carry it.**

## Interpretation

Direct answer to "is selection/projection → closure?": **no.** Selection/
projection consumes the upstream closure (the periodic lattice) and emits
aperiodicity; closure survives only as **pure-pointness in the dual space** — a
*dense* ℤ-module of Bragg peaks — never as the finite divisor law. And the one
scheme that speaks the law's own language (BMP divisor selection) does exactly
the same thing: dense rational spectrum, not D₃₆₀.

**What this does *not* show (honest caveats).** It does **not** refute the
divisor law on its *own* home: D₃₆₀ is a perfectly good *crystalline* (periodic)
spectrum — it is the rational degenerate limit, exactly as
`fourier-module-selection` concluded ("SUPERSEDED, substrate-conditional"). The
finding is that the *aperiodic/quasicrystal* substrate — the one that carries φ
— cannot also carry the finite divisor law; you get one or the other, not both
in the same scheme (the two-{2,3,5}s fork, now confirmed from the divisor side).
The bridge stays entirely **scale-free** (Part 1d): it reconciles structure,
derives no scale — the scale-freedom wall is untouched. And the spectrum-density
numbers are threshold-limited; the *unbounded* claim rests on the theorem, the
numerics only exhibit >24.

## Contextual note (added 2026-07-30, on CKR's challenge)

CKR flagged that comparing a *quasicrystal's* spectrum against **D₃₆₀** imports
the wrong context: per the emergence pivot (v0.17.0) selection is contextual —
"the cycle is the context's own" — and ℤ₃₆₀'s divisors are the *cyclic/periodic*
context's answer, not the golden context's. He is right. Two clarifications that
leave the verdict intact but fix the framing: **(1)** the load-bearing result is
*finite-vs-dense*, not *360-vs-dense* — by the ℤ-module theorem an aperiodic
model set's Bragg support is dense/infinite against **any** finite cycle (there
is no finite *golden* cycle either; the φ-orbit is φⁿ for all n). So D₃₆₀ was
only a concrete stand-in for "a finite founding instance," and the conclusion is
cycle-agnostic. **(2)** The *contextually correct* object for the golden
quasicrystal is the **ℤ[φ]-unit / φ-inflation orbit**, which is exactly where
`fourier-module-selection` found the **bright** peaks — i.e. the golden context's
selection lives in the **amplitudes** (window-set intensities), not the dense
positions. That is the subject of the follow-on topic
[`window-amplitude-law`](../window-amplitude-law/README.md).

## Canon disposition

No `content/` edit is forced — this **corroborates** existing canon rather than
changing it: it confirms `fourier-module-selection`'s "SUPERSEDED
(substrate-conditional)" verdict from the *divisor* side and closes its open BMP
escape hatch, and it reinforces `quasicrystal-recovery-and-contact` (the 360/24
numerology does not survive the switch). If a canon note is ever wanted, the
honest one-liner is: *"the divide-the-cycle law is the crystalline (rational)
degenerate limit of model-set diffraction; on the aperiodic substrate that
carries φ, only pure-pointness survives, over a dense ℤ-module — not the finite
divisor set."* Left as a flagged option for CKR per the ingestion protocol
(calculations do not edit canon on their own).

## Reproduce

```
python3 calculations/divisor-window-diffraction/fib_cut_project.py
python3 calculations/divisor-window-diffraction/bmp_squarefree_diffraction.py
```

Deterministic, numpy only. Part 1 validates the golden-ratio/Sturmian
construction; Part 2 validates three famous square-free constants (incl. the
exact A(1/2) = −2/π²) before reading the dense-spectrum result.

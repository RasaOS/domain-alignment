---
topic: coupling-coincidence
title: "Is the g ≈ 0.204 / κ ≈ 0.24 / Cabibbo λ ≈ 0.224 neighborhood a real link or a coincidence?"
question: "Are g (from |D₃₆₀|=24), κ (D_F fit to lepton masses), and the Cabibbo angle λ structurally/derivationally linked, or three independent numbers that happen to fall in [0.20, 0.24]?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (falsification audit)]
status: complete
version-context: "v0.20.2 → (no version change; audit confirms existing hedge)"
scripts: [coupling_coincidence.py]
runs: [run-2026-07-19.txt]
requires: [python3, numpy]
ground-truth: [1/√24 = 0.204124 (closed form), #divisors(360) = 24, numpy eigvalsh on diag([2,3]) = {2,3}, PDG 2024 lepton masses + Wolfenstein λ = 0.22501]
verdict: "COINCIDENCE — three different sectors (gauge / lepton-flavor / quark-mixing), three independent origins (an integer count / a mass-ratio fit / a measured input), and NO connecting mechanism in the corpus; a cluster this tight is a ~1-in-6 to 1-in-10 null event before the look-elsewhere effect. Confirms the corpus's own 'coincidence to watch, not a result' hedge."
canon: [content/framework/spectral-triple.md §4 (the "possibly linked" flag — audited, not changed), content/framework/flavor-alignment.md (κ/lepton sector), content/EQUATIONS.md L153 (κ_A row)]
register: rigorous (numerical validation)
---

# The coupling "neighborhood" — link or coincidence?

## Question

`spectral-triple.md` §4 flags "the numerical neighborhood of g ≈ 0.204,
the Cabibbo λ ≈ 0.224, and κ ≈ 0.24 as possibly linked." Audit C asks:
is that a real structural/derivational link (one predicts another via a
mechanism), or three unrelated numbers landing near 0.22?

## Method

Verify each number's stated origin exactly, search the rigorous-register
corpus (`spectral-triple.md`, `flavor-alignment.md`, `EQUATIONS.md`) for
any derivation tying them, then quantify the "neighborhood": the spread,
a Monte-Carlo null probability that three independent O(0.2) numbers
cluster this tight, and a look-elsewhere count of how many simple
divisor-flavored expressions already sit in the window. numpy only;
deterministic RNG seed 20260719.

## Ground truth & validation

Passed before any interpretation: `1/√24 = 0.204124` (closed form, asserted
to 1e-12); number of divisors of 360 `= (3+1)(2+1)(1+1) = 24`; numpy
`eigvalsh(diag([2,3])) = {2,3}`. PDG 2024 inputs: lepton masses
`m_e, m_μ, m_τ = 0.511, 105.658, 1776.86 MeV`; Cabibbo `λ = 0.22501 ± 0.00068`,
`|V_us| = 0.22431`.

## Key results

| Number | Verified origin | Sector | Value | How fixed |
|---|---|---|---|---|
| g | `g⁻² ∝ |D₃₆₀| = 24` ⇒ `g = 1/√24` | gauge coupling | **0.20412** | an **integer** (divisor count) |
| κ | `κ ≈ √(m_μ/m_τ) = √0.05946` | charged-lepton flavor | **0.24385** | **fit** to measured lepton masses |
| λ | Wolfenstein λ = sin θ_C (PDG) | **quark** CKM mixing | **0.22501** | **measured** SM input |

- `g = 1/√24` confirmed to the quoted 0.204 (match < 5e-4).
- κ: `√(m_μ/m_τ) = 0.2439` reproduces the quoted 0.24 to 0.004. (The naïve
  §5 relation `(1−κ)/(1+κ) = m_μ/m_τ` does **not** — it needs κ ≈ 0.45,
  boundary-pinned; the clean fit is the √ of the μ/τ ratio.) κ is a fit to
  lepton masses either way.
- λ is **not produced by the triple at all**: the construction is a
  one-generation *lepton* prototype (3 modes) with **no quark sector**, so
  a Cabibbo angle cannot emerge from it — λ is imported from experiment.
- **Mechanism search: none.** No equation, no gcd/LCM composition, no
  selection-rule bridge connects g, κ, λ. Even the g story is flagged
  *conditional* in §4 (rests on the SU(3)_A seed that §4 itself withdrew
  in v0.20.2). Arithmetic ratios `g/κ=0.837`, `g/λ=0.907`, `κ/λ=1.084`
  are not clean rationals/roots — no number-theoretic bridge either.
- **Spread:** min 0.20412, max 0.24385, span 0.0397 → **17.7 %** of the
  mean; max/min = 1.195 (≈20 % high-to-low).
- **Null model:** three draws from U(0.1, 0.3) cluster within span 0.0397
  with probability **0.10 (~1 in 10)**; from U(0.05, 0.4), **0.036 (~1 in 28)**;
  anchoring λ and asking two others to land within ±span, **0.16 (~1 in 6)**.
- **Look-elsewhere:** in the window [0.20, 0.245], **9** of `1/√N`
  (N = 17…25) land, plus **18** small reduced ratios `k/den`. The window is
  dense with simple divisor-flavored expressions; finding three that
  cluster is expected under post-hoc selection.

## Interpretation

The three numbers live in **three disjoint sectors** and have **three
independent origins**: g is an integer divisor count, κ is a fit to the
muon/tau mass ratio, λ is a measured quark-mixing angle the model never
produces. There is **no mechanism** — in the corpus or number-theoretically
— by which any one predicts another. The cluster is ~18 % wide, and a null
draw reproduces it at the 1-in-6-to-1-in-10 level *before* accounting for
the many simple expressions already sitting near 0.22. The framing is
post-hoc: the three numbers are grouped *because* they are near each other,
not because a derivation places them there.

**Does not show:** this is not evidence *against* any individual origin
(g = 1/√24, κ = √(m_μ/m_τ) each stand on their own terms); it only refutes
the *link* between them. UNRESOLVABLE is not the outcome — the absence of a
mechanism plus the benign null makes COINCIDENCE the positive finding.

**Verdict: COINCIDENCE** (numerical neighborhood, no derivational link).
This confirms — and sharpens — the corpus's own hedge that the neighborhood
is "a coincidence to watch, not a result."

## Canon disposition

No `content/` change made by this audit (per task scope: flag, don't edit).
`spectral-triple.md` §4 already contains the correct hedge
("recorded as a coincidence to watch, not a result"), so the canon is
**not wrong** — only softer than the evidence now warrants. Proposed
tightening for the author (CKR) to apply under the ingestion protocol:

> Replace §4's parenthetical "…is recorded as a coincidence to watch, not
> a result" with: "…is a **coincidence, not a link** (audited
> `calculations/coupling-coincidence/`): the three sit in disjoint sectors
> — gauge (g = 1/√24, an integer count), lepton flavor (κ ≈ √(m_μ/m_τ), a
> mass-ratio fit), and quark mixing (λ = sin θ_C, a measured input the
> lepton-only triple does not produce) — with no mechanism connecting them;
> a cluster this tight (≈18 % span) is a ~1-in-10 null event."

Also worth a one-line note in the same spot that the triple has **no quark
sector**, so λ cannot be an output.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/coupling-coincidence/coupling_coincidence.py
```


---

**Resolved (v0.20.3).** Per CKR's go-ahead, `spectral-triple.md` §4's parenthetical was tightened: **"possibly linked" → "a coincidence, not a link"** (three disjoint sectors, no mechanism; the lepton-only triple has no quark sector so λ can't be an output; ~1-in-10 null).

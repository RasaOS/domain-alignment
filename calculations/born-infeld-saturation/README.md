---
topic: born-infeld-saturation
title: "Does the Born–Infeld kinetic 𝓛_BI genuinely cap field strength AND amplitude, or only the gradient (amplitude being V_sat's job)?"
question: "For 𝓛_BI = Λ_A⁴(1−√(1−|D_μA|²/Λ_A⁴)) + V_sat, does the mechanism cap the field strength |D_μA|, the amplitude |A|/|aₙ|, or both — and which term does which?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.3 (audit only — no ingestion; flags a wording correction for the author)"
scripts: [born_infeld_saturation.py]
runs: [run-2026-07-19.txt]
requires: [python3, sympy, numpy]
ground-truth: ["standard Born–Infeld electrodynamics 𝓛=b²(1−√(1−E²/b²)): reality ⇒ E_max=b (field strength capped); conjugate D=∂𝓛/∂E and energy density u diverge as E→b; point-charge total self-energy finite (∫r²u dr converges, numeric 0.348)", "small-field series √(1−ε)=1−ε/2−ε²/8−… ⇒ leading kinetic ½|D_μA|²"]
verdict: "PARTIAL / conflation. The BI kinetic genuinely caps the FIELD STRENGTH / gradient |D_μA| ≤ Λ_A² (standard BI, correct ½|D_μA|² leading term). It does NOT cap the AMPLITUDE |A|/|aₙ| — the BI kinetic depends only on derivatives, so a uniform static field of any amplitude costs zero BI energy. Amplitude saturation is the SEPARATE V_sat's job (its own scales μ, A*), and V_sat only saturates the potential ENERGY (→μ⁴, flat); its restoring force is bounded (max √(2/e)·μ⁴/A*), so it does not cap |A| and does not reinstate the hard |aₙ|≤1 it replaced."
canon: ["content/framework/selection-rule.md §7 (𝓛_BI, 'caps field strength … so amplitudes saturate') — FLAGGED for wording correction, not edited", "content/EQUATIONS.md:53 (Born–Infeld saturation reads-as) — FLAGGED"]
register: rigorous (symbolic + numerical validation)
---

# Does 𝓛_BI cap field strength AND amplitude, or only the gradient?

## Question

`selection-rule.md` §7 replaces the quadratic kinetic term with a
Born–Infeld kinetic, billed as "the black-hole fix" — dynamical
saturation replacing a postulated `|aₙ| ≤ 1`:

```
𝓛_BI = Λ_A⁴(1 − √(1 − |D_μA|²/Λ_A⁴)) + V_sat,   V_sat = μ⁴(1 − e^{−|A|²/A*²})
```

The reads-as (EQUATIONS.md:53) says it "**caps field strength at a
ceiling Λ_A, so amplitudes saturate** instead of diverging." Register:
`rigorous · derived`. This bundles two claims that need separating:

- **(A) field-strength cap** — is the gradient `|D_μA|` bounded?
- **(B) amplitude cap** — is `|A|` (or `|aₙ|`) bounded?

The Born–Infeld square root constrains **derivatives**, not field
values. So the suspicion is a conflation: BI caps the gradient, while
"amplitudes saturate" (if true at all) is `V_sat`'s doing, with its own
scales `μ, A*` — not `Λ_A`.

## Method

`born_infeld_saturation.py` (sympy + numpy):

1. **Ground truth first** — standard BI electrodynamics
   `𝓛=b²(1−√(1−E²/b²))`: derive `D=∂𝓛/∂E` and the energy density
   `u=DE−𝓛`; show reality ⇒ `E_max=b`; show `D,u` diverge as `E→b` while
   `𝓛→b²`; confirm the finite point-charge self-energy by integrating
   `u(D)` with `D=q/4πr²`.
2. **Corpus form** — series-expand `Λ⁴(1−√(1−y/Λ⁴))` in `y=|D_μA|²`;
   read off the leading kinetic and its normalization.
3. **(A)** reality of the corpus sqrt ⇒ bound on `|D_μA|`; conjugate
   momentum `∂𝓛_BI/∂y`.
4. **(B)** show `∂𝓛_BI/∂A = 0` (A enters only through `D_μA`); a static
   uniform field has `D_μA=0` and zero BI kinetic energy at any `|A|`.
5. **V_sat** — its large-`|A|` limit, the maximum of its restoring force
   `dV_sat/da`, and a numeric scan solving `dV_sat/da = J` to exhibit the
   runaway once `J` exceeds that finite maximum.
6. **T₀₀** — `T₀₀ = 2𝓛′(X)|∂₀A|² − 𝓛` for a uniform time-dependent field;
   test whether the energy *density* is capped.

## Ground truth & validation

**No novel claim read until this passes.** Standard BI reproduced
symbolically and numerically:

- reality ⇒ `E ≤ b`, `E_max = b` (field strength capped);
- `𝓛(E→b) → b²` (bounded) while `D`, `u` diverge — numeric near b=1:
  `E=0.9999 → D=70.7, u=69.7` climbing to +∞;
- point-charge total self-energy **finite**: numeric
  `∫4πr²u dr = 0.348` (b=q=1) — the genuine BI virtue, and it comes from
  the **sourced** `D`, not from a cap on the density.
- series: `Λ⁴(1−√(1−y/Λ⁴)) = ½y + y²/8Λ⁴ + …`, i.e. leading term
  `½|D_μA|²` (correct sign, correct maximal-field structure).

## Key results

| Object | What is bounded? | By what | Verdict |
|---|---|---|---|
| `|D_μA|` (gradient / field strength) | **YES**, `|D_μA|² ≤ Λ_A⁴` (sqrt reality) | the **BI kinetic** (scale Λ_A) | cap real (std BI) |
| conjugate momentum `∂𝓛_BI/∂y = Λ²/(2√(Λ⁴−y))` | no — diverges at ceiling | — | std BI structure |
| `|A|` / `|aₙ|` (amplitude) | **NO** under BI kinetic | — (`∂𝓛_BI/∂A = 0`; uniform field costs 0) | **not capped by BI** |
| `|A|` under `V_sat` | **NO** — `V_sat→μ⁴` flat; force bounded by `√(2/e)·μ⁴/A*` | `V_sat` (scales μ, A*) | soft, not a hard cap |
| potential energy `V_sat` | YES → `μ⁴` | `V_sat` | **energy** saturates, not `|A|` |
| `T₀₀` (energy density) | **NO** — `T₀₀→+∞` as `|D_μA|²→Λ⁴` | — | density not capped |

Numeric runaway (μ=A*=1, `F_max = √(2/e) = 0.858`): solving
`dV_sat/da = J` gives bounded roots for `J = 0.2…0.857` but **no bounded
solution** for `J = 0.90, 1.0` — the amplitude runs away once the drive
exceeds `V_sat`'s finite maximum restoring force.

## Interpretation

**(A) Field strength: genuinely capped.** Exactly standard Born–Infeld.
Reality of `√(1−|D_μA|²/Λ_A⁴)` forces `|D_μA| ≤ Λ_A²`; the leading
expansion is the correct `½|D_μA|²`. The "ceiling Λ_A" is real and caps
the **gradient**.

**(B) Amplitude: NOT capped by the mechanism as stated.** The BI kinetic
is a function of `D_μA` only — `∂𝓛_BI/∂A = 0`. A spatially-uniform static
configuration `A = const` has `D_μA = 0` and therefore **zero** BI
kinetic energy for *any* `|A|`, however large. So the BI kinetic places
no bound on `|A|` or `|aₙ|`. Whatever amplitude behaviour exists is set
by the **separate** `V_sat`, whose scales are `μ, A*` — **not** `Λ_A`.

And `V_sat` is not a hard cap either: it *saturates* (`→ μ⁴`, goes flat),
so its restoring force `dV_sat/da = 2aμ⁴e^{−a²/A*²}/A*²` is **bounded**,
maxing at `a = A*/√2` with value `√(2/e)·μ⁴/A*`. A drive/source exceeding
that finite force sends `|A|` past `A*` with no equilibrium (numeric
runaway above). `V_sat` saturates the **energy contribution** of large
amplitude, not the amplitude itself — so it does **not** reinstate the
hard `|aₙ| ≤ 1` bound it was introduced to replace "dynamically."

**The conflation.** The reads-as "caps field strength at a ceiling Λ_A,
**so** amplitudes saturate" fuses two mechanisms with two scales, joined
by a non-sequitur "so": capping the **gradient** `|D_μA|` (via Λ_A) does
not cause the **amplitude** `|A|` to saturate. Amplitude behaviour is
`V_sat`'s (μ, A*), and there only softly.

**Honest caveats / what this does NOT show.**
- Coupling a bounded-gradient (BI) kinetic to the field is perfectly
  legitimate physics; the field-strength cap is real and correctly
  normalized. Only the *amplitude half* of the reads-as is misattributed.
- The audit takes `𝓛_BI + V_sat` exactly as §7 writes it. If the intended
  claim is only "energy density stays finite," note even that is nuanced:
  the **Lagrangian** is bounded (`→ Λ⁴`, `→ μ⁴`), but the energy
  **density** `T₀₀` diverges as `|D_μA|²→Λ⁴` (shown), exactly as in std BI
  — finiteness there is the **total self-energy** via the sourced
  momentum, not a literal cap on `T₀₀`. So "T₀₀ is capped without
  handwaving" (§7) overstates the density claim.
- Secondary normalization notes (not errors, conventions to flag): the BI
  leading term is `½|D_μA|²`, whereas §4's complex-scalar kinetic is
  `|D_μA|²` (coeff 1) — a factor-2 convention mismatch (the `½` is exact
  for a *real* field). And `𝓛 = 𝓛_BI + V_sat` adds `V_sat` with a `+`
  sign, vs the usual `−V` potential convention — a sign convention to
  confirm.

## Canon disposition

**No `content/` edits made — flagged for the author.** (Per the audit
brief this topic does not touch `calculations/README.md`, `content/**`,
CHANGELOG, or `rasa.json`; the index row is left for the author to add.)

- **`selection-rule.md` §7** and **`EQUATIONS.md:53`** reads-as: propose
  splitting the two claims so the mechanism/scale attribution is honest.
  Suggested wording:

  > **Born–Infeld saturation.** The BI kinetic caps the **field strength
  > / gradient** `|D_μA| ≤ Λ_A²` (reality of the square root; standard
  > Born–Infeld — leading term `½|D_μA|²`). It does **not** bound the
  > field **amplitude** `|A|`: the BI term depends only on derivatives, so
  > a slowly-varying large-amplitude field is unconstrained by it.
  > Amplitude saturation is the job of the **separate** `V_sat` (scales
  > μ, A*), which saturates the potential **energy** (`→ μ⁴`) rather than
  > hard-bounding `|A|` — a soft, bounded restoring force, not a
  > reinstated `|aₙ| ≤ 1`.

  And tighten the §7 T₀₀ line: it is the **total self-energy** that is
  finite (sourced-momentum, as in BI), not the energy **density**, which
  still diverges at the ceiling.

  Register: keep `rigorous`, but the field-strength cap is `derived`
  (standard BI) while the amplitude saturation is a `V_sat`-supplied
  **soft** mechanism — worth labelling distinctly rather than as one
  "derived" cap.

  Author decision needed: is the intent (i) only a field-strength/energy
  cap (then drop "amplitudes saturate" or attribute it to V_sat as soft),
  or (ii) a genuine hard `|aₙ|≤1` (then V_sat as written does not deliver
  it — a different, e.g. steep-wall, potential is required)?

## Reproduce

```
pip install sympy numpy
python3 calculations/born-infeld-saturation/born_infeld_saturation.py
```


---

**Resolved (v0.20.4).** Per CKR's go-ahead, `selection-rule.md` §7 was split into two mechanisms: the **BI kinetic caps the field strength** |D_μA| ≤ Λ² (derived), while **amplitude saturation is V_sat's separate soft job** (no hard |aₙ|≤1); the "T₀₀ capped" line refined (energy density diverges, total self-energy finite). Synced to `EQUATIONS.md:53` + Reconciliations.

---
topic: voynich-minim-contingency
title: "Does the pillar-count depend on the prefix in the Voynichese i-family?"
question: "In the Voynich manuscript's minim groups ([a|o] + i-run + emission n/r/m), is the pillar count independent of the word-prefix (null/autocopy reading), capped per-prefix (unit-promotion / quantity reading), or structurally dependent (address / grammar reading)?"
date: 2026-08-06
logged: 2026-08-06
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [contingency.py]
runs: [run-2026-08-06.txt]
requires: [python3, numpy, scipy]
ground-truth: ["parser unit tests (13 hand-parsed tokens)", "published Takahashi word-frequency anchors daiin=863, aiin=469, dain=211 — reproduced EXACTLY", "manual chi-square ≡ scipy.stats.chi2_contingency to 0.0"]
verdict: "DEPENDENT, doubly structured — independence rejected (V=0.14/0.15, p_perm<5e-4, null max 0.07); the count-4 ceiling is GLOBAL (no per-prefix caps in the n-family → strict unit-promotion unsupported; partial truncation che/sh/k/t≤2 in the r-family); gallows/q-prefixes shift mass 3→2 and that shift is language-mediated (within-prefix A→B drift, qok p=3e-11); bare prefix owns count-4; m-emission is a line-closer (69.8% line-final vs 13.7% base)."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study, sibling of voynich-base60-f57v)
---

# Does the pillar-count depend on the prefix in the Voynichese i-family?

## Question

CKR's codex observation: minim ("pillar") groups run 1–4 strokes, the
last stroke carrying an "emission" (flourish); majority count 3, max 4;
dominant prefix modifiers `8/a/o` (= EVA `d/a/o`). Under the medieval
minim-numeral reading (terminal-j convention, additive `iiij` cap),
three semantics were proposed, each with a distinct statistical
fingerprint in a **prefix × count contingency table**:

- **A. Independence** — prefix and count generated independently →
  supports null/self-citation generation, weakens both semantic readings.
- **B. Unit promotion** — different prefixes (units) impose different
  caps (as 3 scruples = 1 drachm, 8 drachms = 1 ounce suppress high
  counts under small units) → quantity/dosage reading.
- **C. Structured interaction without caps** — count selects cells
  within a prefix-selected register → address/wheel or grammar reading.

These readings were fixed **before** the run (pre-registered in the
script header).

## Method

Landini-Stolfi Interlinear archive release 1.6e6 (IVTFF 1.5, Eva-),
transcriber `;H` = Takeshi Takahashi (the only complete transcription in
the archive): 5,216 loci → **37,843 clean EVA tokens** (183 fragments
excluded; interlinear `!` padding and `<...>` inline markup stripped;
`.`/`,` as word breaks). Page variables `$L` (Currier language) and `$I`
(section) taken from IVTFF page headers.

A pillar group is a word-final match of `(prefix)([ao])(i*)([nrm])`;
count = len(i-run) + 1 (the flourished final stroke is itself a minim —
so `ar`=1, `ain`=2, `aiin`=3, `aiiin`=4), emission = `n|r|m`. 12,475
groups (33.0% of all tokens): n=5,994 · r=5,468 · m=1,013.

Tables: emission × count; prefix (top-12 + OTHER) × count per emission
family, with chi-square (no Yates), Cramér's V, standardized residuals,
a 2,000-shuffle permutation test (seed 360), per-prefix cap
diagnostics, Currier A/B marginals, a within-prefix A-vs-B mediation
check, and a line-final positional check for the m-emission.

**Data provenance:** `LSI_ivtff_0d.txt` mirrored from the v4j library
repo (`raw.githubusercontent.com/mzattera/v4j`, path
`eclipse/io.github.mzattera.v4j/src/main/resources/Transcriptions/`),
sha256 `ab6f89c1…9267f21`, committed here gzipped. Canonical home
voynich.nu (blocked by this session's egress policy; the mirror is
byte-identical to Stolfi's 1998 release per its own header).

## Ground truth & validation

1. **Parser unit tests** — 13 hand-parsed tokens (daiin→(d,a,3,n),
   ar→("",a,1,r), okaiin→(ok,a,3,n), chedy→None, ol→None …): PASS.
2. **Word-frequency anchors** — published Takahashi counts reproduced
   **exactly**: daiin 863/863, aiin 469/469, dain 211/211.
3. **Chi-square implementation** — manual computation ≡
   `scipy.stats.chi2_contingency` to 0.0 on both main tables: PASS.

## Key results

| Quantity | Value |
|---|---|
| Pillar groups / tokens | 12,475 / 37,843 (33.0%) |
| Raw i-runs ≥5 in entire MS | **1** (`oiiiin`) — the `iiij` ceiling is real |
| Emission count-peaks (row %) | **n: 67.0% at 3** · **r: 89.4% at 1** · m: 93.9% at 1 |
| n-family prefix×count | χ²=467.5, dof=48, **V=0.1396**, p_perm<5×10⁻⁴ (null mean 0.044, max 0.074) |
| r-family prefix×count | χ²=259.2, dof=24, **V=0.1539**, p_perm<5×10⁻⁴ |
| n-family caps | max=4 for **every** prefix with n≥30 (no differential caps) |
| r-family caps | che max=1 · sh/k/t max=2 · bare/d/s max=3 (partial truncation) |
| Biggest residuals (n) | qok: +11.9 at count-2 / −10.1 at 3 · d: +8.4 at 3 · **bare: +9.6 at 4** (aiiin is bare) · ch: +7.6 at 1 |
| Currier A vs B (n-family) | A: 80.0% count-3, 14.0% count-2 · B: 60.0% count-3, **36.1% count-2**; lang×count V=0.238 |
| Mediation (within-prefix A→B) | qok 12%→52% count-2 (p=3×10⁻¹¹) · ok 14%→44% (p=2×10⁻⁴) · s 11%→36% (p=9×10⁻⁴) · d 15%→26% (p=3×10⁻⁶) |
| m-emission line-final rate | **69.8%** vs 13.7% base rate (5.1×) — n-emission 11.4% |

## Interpretation

**Independence (A) is rejected** outright: observed V is ~2× the
permutation-null *maximum* in both families. The pillar count carries
information conditioned on the prefix — at the level of this feature,
prefix-blind generation is out.

**Strict unit-promotion (B) is unsupported in the n-family**: the
count-4 ceiling is *global* (every prefix caps at 4, none earlier), so
the n-groups do not behave like quantities under units with different
promotion thresholds. The r-family shows a *partial* cap pattern
(che≤1, sh/k/t≤2 vs bare/d/s≤3) — the only promotion-like signal, worth
noting and not more.

**What survives is C, with structure**: the dependence is not
idiosyncratic cellwise noise but a two-factor system — (i) prefix
*class* (gallows/q-prefixes prefer count 2, `d`/bare prefer 3, bare
monopolizes 4), and (ii) *language/section* (Currier B shifts the same
prefixes from 3 toward 2 — the shift acts within-prefix, so it is not
merely B's different prefix inventory). A count that covaries with both
stem-class and dialect behaves like **morphology or register selection**
— compatible with a cipher-wheel whose slot usage differs by row and by
section, and equally with the "Voynichese word-grammar" family of
models; it is hard to square with fixed dosage tables, whose numbers
should not drift by section within the same unit.

Two side-results quantify last-turn's hypotheses: the **emission split**
is real (n peaks at 3 like a cardinal workhorse `iij`; r peaks hard at 1
like an ordinal/`primo`; and m is positionally a **line-closer** — 69.8%
line-final against a 13.7% base rate, exactly the medieval final-flourish
/ abbreviation behaviour, not letter behaviour). And CKR's observed cap
is confirmed at corpus scale: one 5-run in ~12.5k groups.

**What this does NOT show:** any decipherment; that the counts *are*
numbers; that the wheel reading is correct — only that the count is a
dependent, grammar-like variable with a hard ceiling of 4, and which of
the three pre-registered fingerprints the data does and does not match.

## Canon disposition

None — Voynich lab data (sibling of `voynich-base60-f57v`), outside the
Alignment corpus; no canon files touched, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-minim-contingency/contingency.py
```

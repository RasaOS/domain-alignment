---
topic: wheeler-atomic-radius-table
title: "Are Wheeler’s p97 atomic radii real values, and do they encode a golden-ratio/capacitance pattern?"
question: "The book’s p97 table lists atomic radii (Bi 143, Ti 176, Po 190, Pb 154, Fe 156 pm). Are these real published values, and do they show any golden-ratio or "capacitance" ordering?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [wheeler_atomic_radius_table.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["Clementi (1963) calculated radii (pm): Ti=176, Fe=156, Bi=143, Pb=154 (match Wheeler)", "Po calculated not in that set; empirical ~168–190 (mixed table)", "φ=1.61803"]
verdict: "Real numbers, no pattern. Ti/Fe/Bi/Pb (176/156/143/154) are exactly the Clementi 1963 calculated radii (Po 190 is from an empirical set — mixed table); genuine published data. But no pairwise ratio clusters at φ/1φ and the radii don’t order by Z/mass/"capacitance" (Fe 156 > Pb 154 at Z 26 vs 82)."
canon: ["content/reference/external/wheeler/CLAIMS.md (p97 (book))"]
register: rigorous (closed-form / measured-value gated) — external-source test
---

# Are Wheeler’s p97 atomic radii real values, and do they encode a golden-ratio/capacitance pattern?

## Question

Wheeler’s book (p97) lists a small table of atomic radii — Bi 143, Ti 176,
Po 190, Pb 154, Fe 156 (picometres) — inside a bismuth / magneto-geometry
argument. The book does not state a precise, testable proposition about the
table, so two questions stand in for the claim:

1. Are these numbers **real published values**, or invented for the argument?
2. Do the radii carry any of the structure Wheeler’s framework would imply —
   a **golden-ratio (φ)** relation, or a monotone **"capacitance / mass"**
   ordering?

## Method

Pure-Python (`itertools` + arithmetic; no numpy/scipy, no file I/O).

- **Test 1 — provenance.** Compare Wheeler’s Ti/Fe/Bi/Pb against the
  Clementi/Raimondi/Reinhardt (1963) *calculated* atomic-radius set
  (the ground-truth constants supplied for this run). Handle Po separately:
  its calculated value is not part of that standard set, so test it against
  the empirical/covalent range instead.
- **Test 2 — golden ratio.** Take all 20 ordered pairwise ratios of the five
  radii, report the min/max range, find the ratio closest to φ and to 1/φ,
  and count how many land within 2 % / 5 % / 10 % of either. Also check
  whether φ or 1/φ is even *reachable* given the total radius span.
- **Test 3 — capacitance/mass ordering.** Sort the radii by atomic number Z
  (a definitional element identity, not a measured constant) and test whether
  the sequence is monotone. Note the concrete inversion and the heavy-trio
  order (mass tracks Z across Pb→Bi→Po).

The **GATE** asserts the ground-truth checks only: the four calculated radii
match Clementi exactly, Po lies in the empirical range, and φ·(1/φ)=1.

## Ground truth & validation

- Clementi/Raimondi/Reinhardt (1963) **calculated** radii (pm):
  Ti = 176, Fe = 156, Bi = 143, Pb = 154 — a real published set; all four
  match Wheeler’s table exactly (GATE).
- Po’s **calculated** value is not in that standard set; Po
  empirical/covalent ≈ 168–190 pm, so Wheeler’s "Po 190" comes from a
  different (empirical) source → the table is **MIXED**. Po 190 sits at the
  top of the empirical range (GATE).
- φ = 1.6180339887; 1/φ = 0.6180339887 (φ·(1/φ)=1, GATE).

## Key results

| Test | Measure | Result |
|---|---|---|
| 1 provenance | Ti/Fe/Bi/Pb vs Clementi 1963 (calc) | 4/4 exact MATCH |
| 1 provenance | Po 190 vs empirical 168–190 | in range → table MIXED |
| 2 φ pattern | radius span max/min (190/143) | 1.32867 (< φ = 1.618) |
| 2 φ pattern | closest pairwise ratio to φ | Po/Bi = 1.329 (17.88 % off) |
| 2 φ pattern | closest pairwise ratio to 1/φ | Bi/Po = 0.753 (21.78 % off) |
| 2 φ pattern | ratios within 10 % of φ or 1/φ | 0 / 20 |
| 2 φ pattern | is φ / 1/φ reachable at all? | No (span too small) |
| 3 ordering | radii by Z: 176,156,154,143,190 | non-monotone |
| 3 ordering | Fe (Z=26) vs Pb (Z=82) | 156 > 154 (higher Z, smaller r) |

## Interpretation

The numbers are **genuine published data**, not fabricated: four of the five
are the Clementi (1963) calculated radii to the picometre. That much of the
table survives verification. Po is the tell that it was assembled from more
than one source — its 190 pm is empirical, not the same calculated set — so
the table is internally mixed in provenance.

But the structure Wheeler’s framework would imply is absent. The five radii
occupy a narrow band (143–190 pm), a spread of only 1.329×. That is *smaller*
than φ itself, so **no pairwise ratio can even approach φ** — the nearest gets
within ~18 %, and none within 10 % of φ or 1/φ. There is likewise no
monotone "capacitance / mass" law: sorted by atomic number the radii run
176, 156, 154, 143, 190 — down, then a jump up — and low-Z Fe (156 pm) is
larger than much heavier Pb (154 pm). Heavier is not larger.

**What this does NOT show.** It does not evaluate the physical bismuth /
magneto-geometry argument the table appears inside — only the table’s numbers
and the two simple patterns (φ, monotone size-vs-Z) that a harmonic reading
would predict. Failing to find a φ relation among five radii spanning <1.33×
is nearly guaranteed by the range alone; this is not a strong test that "φ is
absent from atomic structure" in general, only that *this* table does not
encode one. It also does not adjudicate which radius convention (calculated
vs empirical vs covalent vs van der Waals) is "correct" — it only flags that
this table mixes two of them.

## Canon disposition

No CKR-canon change. This is a **third-party-source test** feeding the Wheeler
claims ledger (`content/reference/external/wheeler/CLAIMS.md`, row: p97 (book)):
the p97 atomic-radius table verifies as real published data (Clementi 1963,
with an empirical Po), but the implied golden-ratio / capacitance pattern is
not present. Numbers real; pattern not there.

## Reproduce

```
cd calculations/wheeler-atomic-radius-table
python3 wheeler_atomic_radius_table.py
```

Exit 0 with `GATE ... PASS` confirms the ground-truth checks. The captured
run is `run-2026-07-27.txt`.

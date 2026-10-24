---
topic: phi-power-identities-audit
title: "Golden-ratio identities audit: which of Wheeler’s φ claims are true?"
question: "Wheeler mixes true φ identities with a "85/360=φ³" claim, a reluctance=1/φ³ constant, and digit-sum-9 numerology. Which hold?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [phi_power_identities_audit.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["φ³=4.23607, φ⁻³=0.23607", "φ³−φ⁻³=4, 1+φ³=5+φ⁻³=5.236, φ⁻³+1=1.236 exact", "85/360=0.23611≈φ⁻³ (not φ³)"]
verdict: "Pure identities TRUE; two claims fail: 85/360=0.236 equals φ⁻³ not the φ³ Wheeler labels (off by φ⁶≈17.9); reluctance is dimensionful and cannot be a bare 0.236; and 108/72/54/36/18 "summing to 9" is a base-10 artifact of being multiples of 9."
canon: ["content/reference/external/wheeler/CLAIMS.md (C4/C3)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Golden-ratio identities audit: which of Wheeler’s φ claims are true?

## Question

Ken Wheeler's *Uncovering the Missing Secrets of Magnetism* (3rd ed.,
2014) threads a cluster of golden-ratio (φ) statements through its
magnetism argument. Some are ordinary algebraic identities; others are
physical or arithmetic assertions dressed up in φ. This topic separates
the two. Specifically, ledger rows C4/C3 gather:

- the identities `5 + φ⁻³ = 5.236`, `1/φ³ = 0.236`, `φ⁻³ + 1 = 1.236`;
- the claim that `85/360 = φ³`;
- magnetic reluctance offered as a fixed constant `Λ = 1/φ³`;
- the observation that `108, 72, 54, 36, 18` "all total to 9," presented
  as a property of the magnetic field.

Which of these actually hold, and which are mislabels, category errors,
or numerology?

## Method

Pure-Python, no numpy/scipy, no file I/O. φ is derived from its closed
form `φ = (1 + √5)/2` (a mathematical definition, not an invented
physical constant); `√5` is the only imported constant. Four tests:

1. **Identity check (the gate).** Evaluate `5+φ⁻³` vs `φ³+1`, `φ⁻³+1`,
   `φ³−φ⁻³`, and `1/φ³` vs `φ⁻³` and compare against the exact
   closed-form targets (these follow from `φ² = φ+1`, giving
   `φ³ = 2φ+1`, `φ⁻³ = 2φ−3`, hence `φ³−φ⁻³ = 4` exactly).
2. **`85/360` audit.** Compute `85/360` and measure its distance to
   both `φ⁻³` and `φ³`; report the mislabel factor `φ³/φ⁻³ = φ⁶`.
3. **Reluctance dimensional check.** Track the SI units of magnetic
   reluctance (`mmf/flux = A/Wb = 1/H`) and its geometry/material
   dependence, and compare against a dimensionless number.
4. **Digit-sum artifact check.** Compute the iterated digit sum
   (digital root) of each number in base 10 and base 8, and test the
   equivalence `base-10 digital root = 9 ⇔ divisible by 9`.

The script ends with an `assert` gate on the closed-form identities and
the audit ground-truth values, then prints a VERDICT block.

## Ground truth & validation

- `φ = 1.6180339887…`, `φ³ = 4.2360679775…`, `φ⁻³ = 0.2360679775…`,
  `φ⁶ = 17.9442719…` — all derived from the closed form and matched to
  the supplied ground-truth digits.
- Exact identities: `φ³ − φ⁻³ = 4`; `1+φ³ = 5+φ⁻³ = 5.236068`;
  `φ⁻³ + 1 = 1.236068`; `1/φ³ = φ⁻³`.
- `85/360 = 0.236111…`, which sits `4.3×10⁻⁵` from `φ⁻³` and `4.0` from
  `φ³`.
- Reluctance ground truth: `R_m = mmf/flux`, SI unit `A/Wb = H⁻¹`;
  equivalently `R_m = l/(μA)`, spanning many orders of magnitude with
  geometry and permeability.

The gate asserts all four identities plus the audit facts and passes
(exit 0).

## Key results

| Claim | Result | Value / reason |
|---|---|---|
| `5 + φ⁻³ = φ³ + 1` | TRUE | `= 5.236068` (exact) |
| `φ⁻³ + 1` | TRUE | `= 1.236068` (exact) |
| `φ³ − φ⁻³` | TRUE | `= 4.000000` (exact) |
| `1/φ³ = φ⁻³` | TRUE | `= 0.236068` (definition) |
| `85/360 = φ³` | LABEL WRONG | `85/360 = 0.23611 ≈ φ⁻³`, not `φ³`; off by `φ⁶ ≈ 17.94` |
| `Λ = 1/φ³` (reluctance constant) | DIM ERROR | reluctance is `[1/H]`, geometry/material-dependent; ≠ bare `0.236` |
| `108,72,54,36,18 → 9` | NUMEROLOGY | base-10 digital root 9 ⇔ multiple of 9; fails in base 8 (`3,2,5,1,4`) |

## Interpretation

The four pure φ identities are genuine algebra — they are true for the
reason any golden-ratio power identity is true (`φ² = φ+1`), and their
appearance here is correct. The number `0.236` really is `φ⁻³`, and
`5.236`/`1.236`/`4` really do fall out of φ powers.

The three *physical/arithmetic* claims fail:

- **`85/360 = φ³` is a mislabel.** The value `85/360 = 0.236` is
  `φ⁻³` (to a near-coincidence of `~4×10⁻⁵` — it is not even exactly
  `φ⁻³`), whereas `φ³ = 4.236`. Wheeler attaches the wrong exponent
  sign; the stated equality is off by a factor of `φ⁶ ≈ 17.9`.
- **Reluctance `Λ = 1/φ³` is a category error.** Magnetic reluctance
  carries units `A/Wb = H⁻¹` and varies over many orders of magnitude
  with length, area, and permeability. A dimensionful, geometry-
  dependent quantity cannot equal a fixed dimensionless `0.236`.
- **The digit-sum-to-9 pattern is a base-10 artifact.** Every multiple
  of 9 has base-10 digital root 9 (casting out nines); `108…18` are all
  multiples of 9, so the "pattern" is guaranteed by the decimal numeral
  system and disappears in base 8. It says nothing about magnetism.

**What this does NOT show.** It does not evaluate whether φ is present
in real magnetic phenomena, nor does it test any deeper claim of
Wheeler's book. It only checks these specific numeric statements. A
true identity being true (Test 1) is not evidence *for* the surrounding
physical theory; correct arithmetic embedded in an argument does not
transfer its truth to the argument's physical conclusions. Likewise the
three failures are failures *of these particular claims*, not a proof
that φ is absent from magnetism in general.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the
Wheeler claims ledger row C4/C3
(`content/reference/external/wheeler/CLAIMS.md`), not the Alignment
corpus. The result — "identities true, three applied claims fail" —
is recorded against that row only.

## Reproduce

```
python3 phi_power_identities_audit.py
```

Run from this topic folder. Exit 0 with "GATE PASSED" confirms the
closed-form identities and audit ground-truth all hold. The committed
capture is `run-2026-07-27.txt`.

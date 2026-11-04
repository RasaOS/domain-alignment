---
topic: voynich-bracket-pair
title: "Are o and y a coupled bracket pair, or independent machinery?"
question: "CKR's observation: the circle (o) and the bow-tie (y) are everywhere and seem to start and end things, like brackets. The pair claim goes beyond both glyphs' known slot roles: o-opening and y-closing should be statistically COUPLED — tested within registers (the type system already forces y onto E-words) and at line level (brackets balance)."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [bracket_pair.py]
runs: [run-2026-08-07w.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "OR detectors: planted forced-pair OR≈10⁶, independence synthetic OR=1.01", "line-balance detector on synthetic bracketed lines r=+1.00"]
verdict: "TYPE-MEDIATED MACHINERY, NOT A COUPLED PAIR — B1: the pairing collapses everywhere: overall OR=0.82 (o-initial words are slightly LESS y-final than others), and within registers E=1.13, I=0.73, valueless=0.70 — none near the 1.5 bar. B2: at line level the pair ANTI-balances: partial corr(#o-initial, #y-final | length) = −0.109 vs null −0.039, z=−4.5 — lines rich in o-openings are POORER in y-closings, the opposite of bracket balancing (register segregation: I-flavoured vs E-flavoured lines). B3: the ordering is real but positional — first o precedes last y in 94.3% of both-bearing words; violations are the known line-initial y (4.9%) and o-final (2.9%). B4: the o…y frame is simply the canonical E-instruction silhouette — framed words are address-enriched (0.654 vs 0.512) and the top framed types are okeey/otedy/okedy/oteey/okeedy: o + gallows + e-value + y. CKR's instinct that both glyphs are special machinery is confirmed at every level; their PAIRING is an illusion of the E-template's ubiquity — o serves its slot, y serves its slot, and they never couple."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Are o and y a coupled bracket pair?

## Question

Both glyphs' individual roles were already measured (o: designator /
opener, global machinery; y: the E-closer, final fixity 0.86; on the
f57v ring, o is cell 1 and y cell 15). The bracket-PAIR claim is
stronger: coupling. The confound is the type system — E-words y-close
regardless — so the test stratifies by register, and adds the
line-level balance test real brackets must pass.

## Key results

| Probe | Result |
|---|---|
| B1 pairing | overall **OR=0.82**; within E 1.13 · I 0.73 · valueless 0.70 (bar ≥1.5) — no coupling anywhere |
| B2 line balance | r_partial **−0.109** vs null −0.039 — **z=−4.5**: ANTI-balance |
| B3 ordering | o-before-y 94.3%; y-initial 4.9% (line-initial), o-final 2.9% |
| B4 frame | framed words address-enriched 0.654 vs 0.512; top: okeey, otedy, okedy, oteey, okeedy — the E-template |

## Interpretation

**The pair is an illusion cast by the E-template; the glyphs are
real machinery that never couples.** o-initial words are, if
anything, *less* likely to y-close than other words once you look
across the whole corpus, and inside each register the odds hover at
1. The line-level result actively inverts the bracket prediction:
lines are register-flavoured (I-lines vs E-lines), so o-openings and
y-closings *repel* at line scale (z=−4.5). What CKR was seeing —
truly seeing, everywhere — is the manuscript's most common
instruction silhouette: `o + gallows + e·· + y`, the canonical
E-word. The circle and the bow-tie do start and end that shape; they
just do it as independent stations of the format, each obeying its
own slot, not as a matched pair. One more piece of the machine
confirmed as machinery — and one more reading (delimiter pairs)
retired with a clean measurement.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-bracket-pair/bracket_pair.py
```

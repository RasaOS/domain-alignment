---
topic: voynich-line-boundary
title: "Does the closer handoff cross the line break — sealed records or flowing text?"
question: "The closer handoff syntax is established within lines (emission-syntax, lateral-closers) and the line is a formatted record with typed header/footer slots. Is the line SEALED (handoff dies at the break) or does the sequence grammar FLOW across lines — with a built-in discriminator against dial-drift (does the line's LAST word predict the next line's first word better than the line's SECOND-TO-LAST word)?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [line_boundary.py]
runs: [run-2026-08-07za.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "discriminator validated in BOTH directions before unblinding: planted-FLOW pages fire with ratio 8.97 (>2), planted-STATE pages fire with ratio 0.90 (<1.5), iid twin quiet (z=+0.3)", "detector construction itself caught two of my errors pre-unblinding (parity leakage in the alternating synthetic; raw-MI small-sample bias in page strata — fixed by excess-MI ratio with sd floor)"]
verdict: "ATTENUATED FLOW — the break dampens the handoff ~7× but does not sever it, and what crosses is adjacency syntax, not dial drift. R1 reach curve: the within-line syntax is essentially nearest-neighbour — excess MI 0.169 bits at k=1 (z=+298) collapsing to 0.0073 at k=2 (z=+13.1) and 0.0027 at k=3 (z=+4.0). R2 cross-break: last word → next line's first word z=+2.4 (p_perm=0.008) — in the pre-registered gray zone (2≤z<3); the B-variant (last word → next line's SECOND word, dodging the typed header slot) crosses the bar at z=+3.1. R3 discriminator: excess_last/excess_2nd = 2.10 — above the 1.5 flow bar: the cross-break correlation is carried by the LAST word specifically, the signature of adjacency handoff, not of the drifting dial (which would load both words equally). Magnitudes: the boundary cuts the handoff to 14% of its within-line strength (0.0234 vs 0.169 bits), and the first-word slot suppresses it further (recovered at word 2). Honest verdict between the pre-registered poles: not SEALED (z<2 fails both variants), FLOW met only by the B-variant — the line is a strongly formatted unit that dampens but does not seal the sequence grammar; a thin thread of word-to-word syntax survives every line break."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Does the handoff cross the line break?

## Question

Within lines, every word ends in a typed handoff token that steers
the next word. The line itself is a formatted record (typed
header/footer slots). If the handoff dies at the break, lines are
sealed records; if it survives, the text flows. The dial-drift
confound gets a built-in discriminator: true adjacency handoff loads
the line's *last* word specifically; state drift loads last and
second-to-last equally.

## Key results

| Probe | Result |
|---|---|
| R1 reach (within line) | k=1 excess 0.169 bits (**z=+298**) → k=2 0.0073 (+13.1) → k=3 0.0027 (+4.0) — nearest-neighbour syntax |
| R2 cross-break | last→first **z=+2.4, p=0.008** (gray zone); B-variant last→2nd word **z=+3.1** (header slot dodged) |
| R3 discriminator | excess_last/excess_2nd = **2.10** (> 1.5 flow bar) — adjacency, not dial drift |
| Magnitude | cross-break handoff = **14%** of within-line strength |

Detector notes (part of the record): the planted-FLOW/STATE/iid
triple was validated in both directions before unblinding, and the
construction phase caught two of my own errors — parity leakage in an
alternating synthetic, and raw-MI small-sample bias in page strata
(fixed by comparing excess MI over the permutation null, ratio
floored at one null sd).

## Interpretation

**The line break is a damper, not a wall.** The sequence grammar is
overwhelmingly nearest-neighbour (the reach curve collapses 23× from
k=1 to k=2), and the line boundary cuts even that to a seventh — but
what survives is genuine adjacency syntax: the correlation rides on
the line's last word specifically (ratio 2.10), exactly what a
word-to-word handoff predicts and dial drift does not, and it
re-emerges at the next line's second word once the typed header slot
stops masking it. Neither pre-registered pole is cleanly met and the
record says so: not sealed records, not full prose-like flow — a
strongly formatted line unit through which a thin thread of syntax
continues. For the machine reading: the operator wrote line by line
under a format, but the closer-chain state was not reset at the
margin — whatever the last word handed off, the next line (weakly)
received.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-line-boundary/line_boundary.py
```

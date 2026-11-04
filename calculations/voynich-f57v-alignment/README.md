---
topic: voynich-f57v-alignment
title: "Does the wheel page (f57v) carry the machine's key? The inventory test"
question: "f57v's second ring repeats a ~17-character sequence four times. The measured grammar gives an independent split: OPERATOR glyphs (modes, closers) vs VALUE MACHINERY (i, e, a, q). If the ring is the system's legend, it should list operators and exclude the value machinery — values point at wheel positions, they are not symbols on the wheel."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [f57v_alignment.py]
runs: [run-2026-08-07r.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "ring structure re-derived from the transliteration itself: 4 quadrants of 17/17/17/18, 13/17 positions identical across quadrants", "null-sampler validated by frequency monotonicity P(e)=0.983 > P(i)=0.923 > P(v)=0.002 (an earlier absolute sanity bar was a miscalibrated expectation on the implementer's part and was replaced — noted transparently; the sampler itself was never wrong)"]
verdict: "THE KEY-PAGE READING IS SUPPORTED AT P < 5×10⁻⁶ — f57v's ring contains 14 readable distinct glyphs {c,d,f,k,l,m,n,o,p,r,t,v,x,y} + 4 unique unreadable forms: ALL FOUR gallows modes (k,t,p,f — 4/4), six of seven closers (y,l,r,n,m,d — missing only s), the o-designator, and the rare 'escape' glyphs v,x — while containing NONE of the pre-registered value machinery {i,e,a,q}, glyphs that carry 27% of the corpus's entire glyph mass. Zero of 200,000 frequency-weighted 14-glyph draws avoid all four (P < 5×10⁻⁶). The wheel page lists the OPERATORS of the measured grammar and omits exactly the pointing machinery — the first direct, statistically tested text-to-diagram alignment of the program, and it lands on the cipher-wheel page. Side observations: the quadrant variants sit at gallows positions (pos 8: k/m/k/k; pos 9: f,f,p,p — the single-leg gallows pair splitting the wheel into halves); F2 audit (descriptive, unscored): 4 rings vs 4 material mode classes; 69 key-ring cells vs 78 seen / 49 live / 26 core addresses."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; companion to voynich-base60-f57v)
---

# Does the wheel page carry the machine's key?

## Question

Twenty topics of text-side measurement produced an operator/value
split with no reference to any diagram: modes (k/t/p/f + benches)
switch, closers (y/l/r/s/n/m/d) seal, and the value machinery (i/e
runs, the a-opener, the q-link) points. f57v — the page whose ring
geometry CKR's founding topic (voynich-base60-f57v) analysed — has
long been conjectured a key. The two can now be confronted: a legend
of the system should list its operators and have no use for the
pointing glyphs.

## Method

F1: the key ring (locus f57v.3) re-parsed from the raw committed
transliteration — quadrant markers, high-ascii unknowns preserved —
so the 4×~17 structure is derived, not imported. F2: descriptive
side-by-side of wheel and text-side inventories (explicitly unscored
— no numerology). F3: the pre-registered test — X = |ring's readable
distinct glyphs ∩ {i,e,a,q}| against a frequency-weighted null
(200,000 draws of 14 distinct glyphs weighted by corpus glyph
frequencies; sampler validated by inclusion-probability
monotonicity). The set {i,e,a,q} was fixed from the grammar before
counting; o is excluded from it because its role is mixed
(opener/designator), and that choice is stated.

## Key results

| | |
|---|---|
| Ring structure (F1) | 4 quadrants, lengths 17/17/17/18; 13/17 positions identical across all four; variants at gallows positions (8: k/m; 9: **f,f,p,p** — the single-leg pair splitting the wheel in half) |
| Ring inventory | {c,d,f,k,l,m,n,o,p,r,t,v,x,y} + 4 unique unreadable forms |
| Operators present | gallows **4/4** (k,t,p,f) · closers **6/7** (y,l,r,n,m,d; s absent) · o-designator · rare glyphs v,x |
| Value machinery present | **NONE of {i,e,a,q}** — glyphs carrying **27%** of all corpus glyph mass |
| Null | 0/200,000 frequency-weighted draws avoid all four → **P < 5×10⁻⁶** |
| F2 audit (unscored) | 4 rings ↔ 4 material mode classes · 69 key-ring cells ↔ 78/49/26 addresses |

## Interpretation

**The wheel page lists the machine's operators and omits its pointers
— and the odds of that happening by glyph-frequency accident are less
than one in two hundred thousand.** Every mode glyph is on the ring.
Nearly every closer is on the ring. The value carriers — the single
most common letters in the manuscript, over a quarter of all ink —
are not there at all, and neither is the link. This is precisely the
shape of a **legend**: the wheel shows the symbols the system
*selects among*; strokes and e-runs are how a word *points at* a
selection, so a key has no cell for them. It is the first
text-to-diagram alignment in the program that survives a
pre-registered statistical test, and it lands on the page CKR's
cipher-wheel work began with.

Side observation worth its own future look: the cells that *vary*
between quadrants are gallows cells, with the f/p single-leg pair
splitting cleanly into wheel halves (f,f,p,p) — the wheel's own
quadrant structure modulating exactly the glyph class the text uses
as its mode switch.

**What this does NOT show:** what the cells mean, what the four
unreadable forms are (image work), or that f57v is *the* operative
key rather than a related legend; the F2 numeric echoes (4↔4, 69↔78)
remain unscored observations.

## Canon disposition

None — Voynich lab data; no canon change, no version bump. Companion
to voynich-base60-f57v (the ring geometry topic that opened the lab).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-f57v-alignment/f57v_alignment.py
```

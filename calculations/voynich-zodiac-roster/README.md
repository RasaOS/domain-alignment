---
topic: voynich-zodiac-roster
title: "Is the zodiac label roster a calendar cycle, a cast of names, or generated?"
question: "The zodiac rings share a recurring name-stock across signs. Three pre-registered readings: ROSTER-CYCLE (recurring names positionally aligned across rings — day-numbers/stations), CAST (recurrence without positional discipline), SEQUENTIAL-FORM (neighbours share form — ordinal naming)."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [zodiac_roster.py]
runs: [run-2026-08-07j.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "circular-distance and similarity identities", "1,000-fold within-page position-shuffle nulls"]
verdict: "CAST WITH GENERATIVE MORPHOLOGY — the calendar-cycle reading is DEAD: recurring names show no positional alignment across rings (mean circular distance 0.264 vs shuffle-null 0.249, z=+1.1 — chance; both ≥4-shared page pairs at 0.22–0.25 ≈ uniform 0.25). What Z4 found instead: the names are GENERATED — 26 stem families, 24 spanning multiple signs, in clean paradigms (ota-→{otal,otam,otar}; oka-→{okal,okam,okar}; okala-→{okalal,okalam,okalar}; okeo-→{okeod,okeol,okeos}) — stem × a tiny closed suffix set {l,m,r,s,y,d} which is exactly the grammar's closer inventory: the labels inflect with the format's own terminator system. Mild sequential clustering (adjacent-label similarity z=+2.0) is real but secondary. The roster is systematically derived designations (base × ending) recurring at arbitrary ring positions — inflected variants of base names, not weekdays, not stations."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Is the zodiac roster a calendar cycle, a cast, or generated?

## Question

voynich-label-lexicon found ~30 distinctly-named figures per sign with
40 name-types recurring across signs. Calendrical rosters have a
positional signature (day 5 of every month bears the same name);
casts of names recur freely; ordinal naming makes neighbours share
form. Readings pre-registered in the script header. Stated caveat:
transcription order serves as ring order (Stolfi transcribed labels
circularly; multi-ring pages concatenate outer→inner), so position is
transcription-sequence position normalized per page.

## Method

All label loci on $I=Z pages: 364 tokens across 12 pages (19–47 per
page — multi-ring pages inflate counts above the 30-figure lore). Z2:
mean circular distance between cross-page occurrences of recurring
multi-character types (40 types, 100 pairs) vs 1,000 within-page
position shuffles. Z3: per-pair agreement for pages sharing ≥4 types.
Z4: recurring-vs-singleton format profiles; stem families (word minus
final unit, ≥2 variants). Z5: adjacent-label Levenshtein similarity
vs within-page shuffle.

## Key results

| Test | Result |
|---|---|
| Z2 positional alignment | obs 0.2644 vs null 0.2494±0.0143 — **z=+1.1, chance** (aligned roster would give obs ≪ 0.25) |
| Z3 page pairs (≥4 shared) | f70v2~f72r2: 0.247 · f72v3~f73r: 0.223 — ≈ uniform |
| Z4 stem families | **26 families, 24 spanning ≥2 signs**: ota-→{otal,otam,otar} (6 pages) · oka-→{okal,okam,okar} · okala-→{okalal,okalam,okalar} · okeo-→{okeod,okeol,okeos} · okee-→{okees,okeey} |
| Z4 profiles | recurring: len 4.45, o-init 0.68 · singleton: len 5.89, o-init 0.65 — recurring names are the *shorter, base* forms |
| Z5 sequential | adjacent similarity 0.2904 vs 0.2739±0.0082 — z=+2.0, weakly positive |

## Interpretation

**The calendar-cycle reading dies**: if the recurring names were
day-numbers, weekday cycles, or lunar stations, the same name would
occupy the same angular slot across rings — the measured positions
are indistinguishable from uniform.

**What replaces it is stronger than the cast reading**: the roster is
*generated*. Two dozen stem families in clean paradigms — a base name
crossed with a one-unit suffix drawn from a tiny closed set {l, m, r,
s, y, d} — and that suffix set is precisely the grammar's closer
inventory (voynich-role-tests). The figures are named the way the
format ends its words: **stem × terminator**, systematically, across
signs. The closest period analogues are inflected designation systems
(Latin ordinal/case endings on a shared base; systematic star
designations) rather than name-lists. The weak Z5 signal (neighbours
slightly similar) suggests derived variants are sometimes placed near
each other, but the generative morphology — not sequence — carries
the structure.

Combined with the self-reference null and the o-designator: labels
are o-fronted, q-stripped, closer-inflected *generated designations*.
Whether the generation encodes anything (index, attribute, or nothing
but the system's own morphology) is the open question; what is closed
is that the zodiac roster is not a calendar and not arbitrary.

**What this does NOT show:** referents; whether suffix choice encodes
an attribute of the drawn figure (the one remaining testable hook:
suffix vs figure iconography — requires image annotations not in this
transliteration).

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-zodiac-roster/zodiac_roster.py
```

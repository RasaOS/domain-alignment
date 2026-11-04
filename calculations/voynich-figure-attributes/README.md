---
topic: voynich-figure-attributes
title: "The iconographic annotation: suffix × drawn-figure attributes (staged; blocked on scans)"
question: "Does the label suffix encode an attribute of the drawn figure (tub/standing, nude/clothed, star/no-star)? The last surviving contextual reading after every spatial null."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: "ongoing — pipeline validated; BLOCKED on zodiac page scans (unreachable under this session's egress policy; supplied user-side)"
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [make_cropsheets.py, attribute_test.py]
runs: [run-2026-08-07n.txt]
requires: [python3, numpy, pillow]
ground-truth: ["pipeline self-test on a synthetic page: 29/29 crops centred on their coordinate targets — PASS", "test criteria pre-registered and committed BEFORE any annotation exists"]
verdict: "STAGED, NOT YET RUN — the annotation pipeline is built and validated (coordinate-frame registration by ink-bbox fit, per-figure crops from the committed voynichese label coordinates, contact sheets, annotations.csv template) and the suffix×attribute test is pre-registered with the same criteria that killed the radius lead (pooled p<0.01 AND majority page-consistency; ≥100 rows on ≥6 pages required to run at all). Image access is the sole blocker: voynich.nu, Beinecke, Wikimedia, and archive.org are all outside this session's egress policy, no GitHub mirror of the scans was found (ls-remote + search sweep), and the HF MCP cannot move binaries. Next action is user-side: drop the 12 zodiac scans into scans/ (f70v1…f73v, any resolution, full-page upright), then make_cropsheets.py → fill annotations.csv → attribute_test.py."
canon: []
register: exploratory (pipeline rigorous & validated; test pre-registered; awaiting data)
---

# The iconographic annotation (staged)

## Question

After fourteen Voynich topics, the suffix system shows no positional
or radial correlate — the suffix-attribute hypothesis survives only in
its iconographic form: does the name's suffix track what the drawn
figure *looks like* (in a tub vs standing, nude vs clothed, holding a
star)? This is the first question in the program that cannot be
answered from the transliteration; it needs the drawings.

## Status and the blocker

Everything runnable without images is built, validated, and committed:

1. **make_cropsheets.py** — registers the committed voynichese label
   coordinates onto any full-page scan (scale+offset fit of the
   coordinate cloud's bbox to the scan's ink bbox), cuts one generous
   crop per label (the figure at that label), and emits per-page
   contact sheets plus an `annotations.csv` template (page, idx, word,
   suffix, tub, nude, star). **Self-test PASS**: on a synthesized page
   with ink blobs at the true coordinate positions, 29/29 crops
   contain their blob at centre.
2. **attribute_test.py** — the pre-registered test, committed while
   `annotations.csv` is still empty so the criteria cannot drift:
   per-attribute suffix×attribute stratified per page (5,000
   within-page shuffles), pooled L1 + per-suffix z, REAL only if
   p<0.01 AND the leading suffix's direction holds on a majority of
   pages; refuses to run under 100 rows / 6 pages. Value-type (E/I) ×
   attribute reported alongside.

**The blocker, documented in the run capture**: every scan source is
outside this session's egress policy (voynich.nu, Beinecke digital
collections, Wikimedia, archive.org → CONNECT 403), no GitHub mirror
of the page scans exists to clone, and the HF MCP transfers text only.

## To resume (user-side, ~minutes)

Download the 12 zodiac pages from the Beinecke digital collections or
voynich.nu (any resolution, full page, upright), name them
`f70v1.jpg f70v2.jpg f71r.jpg f71v.jpg f72r1.jpg f72r2.jpg f72r3.jpg
f72v1.jpg f72v2.jpg f72v3.jpg f73r.jpg f73v.jpg`, place in `scans/`
(git-ignored is fine), then:

```
python3 make_cropsheets.py     # crops + contact sheets + template
# annotate tub/nude/star as 1/0 in annotations.csv (crop captions
# carry idx + word; ~360 figures, coarse attributes, ~1-2 h)
python3 attribute_test.py      # pre-registered verdict
```

The annotation can be done by CKR, by Claude reading the contact
sheets in-session, or both (double-annotation of a subsample would
give an agreement rate — recommended).

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

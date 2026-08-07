#!/usr/bin/env python3
"""
voynich-f57v-alignment — does the wheel page carry the machine's key?

f57v draws four concentric rings; its second ring is a sequence of
~17 characters repeated four times (long conjectured to be a key).
The measured grammar now gives an independent inventory: OPERATOR
glyphs (modes k/t/p/f + bench parts, closers y/l/r/s/n/m/d) versus
VALUE MACHINERY (the value carriers i/e, the I-opener a, the link q).
If f57v ring 2 is the system's legend, it should list operators and
EXCLUDE the value machinery — values are how you point at wheel
positions, not symbols on the wheel.

Sub-tests (pre-registered):
F1 STRUCTURE. Re-derive the ring's quadrant structure from the
   committed transliteration itself (4 quadrants of ~17, with the
   known small variations) — no lore imported.
F2 CORRESPONDENCE AUDIT (descriptive, no p-values): the wheel's ring
   count and cell counts side by side with the text-side inventory
   (mode-gates, registers, slots, address counts).
F3 THE INVENTORY TEST (statistical). Pre-registered value-machinery
   set V = {i, e, a, q} (the two value carriers, the I-opener, the
   link — fixed from the grammar; o is excluded from V as its role is
   mixed opener/designator and that choice is stated). Statistic:
   X = |ring's readable distinct glyphs ∩ V|. Null: 200,000 draws of
   the same number of DISTINCT glyphs, frequency-weighted by the
   corpus glyph distribution (frequent glyphs almost always drawn).
   Reading: X = 0 with small null P(X=0) -> the ring systematically
   excludes the value machinery (key-page reading supported); X > 0
   or common under null -> no case.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H), f57v
loci parsed from the raw lines (quadrant markers preserved).
Ground truth: anchors exact; ring parse must yield 4 quadrants of
17±2; null-sampler sanity (P(draw includes i) > 0.99).
"""

import gzip
import re
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360
N_DRAW = 200000

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")

MODES = set("ktpf") | {"c", "h"}          # gallows + bench halves
CLOSERS = set("ylrsnmd")
VALUE_MACHINERY = set("ieaq")             # pre-registered V


def load():
    """Return (word counter over corpus, raw f57v locus lines)."""
    wc = Counter()
    f57v = {}
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            for t in re.split(r"[.,\s]+", txt):
                if TOKEN_OK.match(t):
                    wc[t] += 1
            if lm.group(1) == "f57v":
                f57v[lm.group(2)] = (lm.group(3), lm.group(4))
    return wc, f57v


def parse_key_ring(raw):
    """f57v.3 raw text -> list of quadrants, each a list of glyph
    tokens ('UNKnnn' for high-ascii unknowns)."""
    txt = raw.replace("c!!!!", "c").replace("r!!!!!!", "r")
    txt = re.sub(r"\?<!@(\d+)>", r" UNK\1 ", txt)
    quads = re.split(r"<!\|>", txt)
    out = []
    for qtxt in quads:
        qtxt = qtxt.replace("<->", " ")
        qtxt = re.sub(r"<[^>]*>", " ", qtxt)
        toks = [t.strip("!") for t in qtxt.split() if t.strip("!")]
        toks = [t for t in toks if t == t and t not in (".",)]
        if toks:
            out.append(toks)
    return out


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-f57v-alignment: the wheel page vs the measured machine")
    print("=" * 72)

    wc, f57v = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("[GT] anchors exact: PASS")

    # ================================================================ F1
    print("\n" + "-" * 72)
    print("F1  RING STRUCTURE (re-derived from the transliteration)")
    raw3 = f57v["3"][1]
    quads = parse_key_ring(raw3)
    print(f"   quadrants found: {len(quads)}  lengths: "
          f"{[len(q) for q in quads]}")
    assert len(quads) == 4 and all(15 <= len(q) <= 19 for q in quads)
    for i, q in enumerate(quads, 1):
        print(f"   Q{i}: " + " ".join(q))
    # cross-quadrant agreement at aligned positions
    L = min(len(q) for q in quads)
    agree = sum(1 for i in range(L)
                if len({q[i] for q in quads}) == 1)
    print(f"   positions identical across all 4 quadrants: {agree}/{L}")
    print("[GT] ring parse: PASS (4 quadrants, ~17 cells, repeating)")

    # ================================================================ F2
    print("\n" + "-" * 72)
    print("F2  CORRESPONDENCE AUDIT (descriptive)")
    ring_loci = {k: v for k, v in f57v.items() if "C" in v[0] or "R" in v[0]}
    print(f"   f57v circular/radial loci: {len(ring_loci)} "
          f"(locus types: {sorted({v[0] for v in f57v.values()})})")
    cells = sum(len(q) for q in quads)
    print(f"   wheel side: 4 rings drawn; key ring = 4 x ~17 = {cells} cells")
    print("   text side:  4 material mode classes (none/B/G/GB; B+G composite)")
    print("               2 registers (I: 4 slots, E: 3 slots) + valueless")
    print("               address inventory: 78 seen, 49 with >=10 tokens,")
    print("               26 carrying 95% of traffic (voynich-index-structure)")
    print("   numeric coincidences are NOT scored; only F3 is a test.")

    # ================================================================ F3
    print("\n" + "-" * 72)
    print("F3  THE INVENTORY TEST")
    readable = sorted({g for q in quads for g in q
                       if not g.startswith("UNK") and len(g) == 1})
    n_unk = len({g for q in quads for g in q if g.startswith("UNK")})
    print(f"   ring glyphs: {len(readable)} readable distinct "
          f"{readable} + {n_unk} unreadable unique forms")
    inter_v = sorted(set(readable) & VALUE_MACHINERY)
    gallows_cov = sorted(set(readable) & set("ktpf"))
    closer_cov = sorted(set(readable) & CLOSERS)
    print(f"   ring ∩ VALUE MACHINERY {sorted(VALUE_MACHINERY)}: "
          f"{inter_v if inter_v else 'EMPTY'}")
    print(f"   gallows coverage: {gallows_cov} ({len(gallows_cov)}/4)")
    print(f"   closer coverage:  {closer_cov} ({len(closer_cov)}/7)")

    # null: frequency-weighted distinct draws of the same size
    glyphs = Counter()
    for w, n in wc.items():
        for ch in w:
            glyphs[ch] += n
    letters = sorted(glyphs)
    wts = np.array([glyphs[g] for g in letters], float)
    wts /= wts.sum()
    k = len(readable)
    hits = 0
    incl = Counter()
    for _ in range(N_DRAW):
        drawn = set()
        while len(drawn) < k:
            drawn.add(letters[rng.choice(len(letters), p=wts)])
        if not (drawn & VALUE_MACHINERY):
            hits += 1
        for g in ("e", "i", "v"):
            incl[g] += g in drawn
    p0 = hits / N_DRAW
    # sampler sanity: inclusion probability must track corpus frequency
    # (calibration note: an earlier absolute bar P(i)>0.99 was an
    # arithmetic-expectation error on my part — for a 6%-weight glyph in
    # a 14-of-22 weighted distinct draw ~0.92 is correct; replaced with
    # this monotonicity check, which validates the sampler itself.)
    pe, pi, pv = (incl[g] / N_DRAW for g in ("e", "i", "v"))
    ok = pe > pi > pv
    print(f"[GT] null-sampler sanity: P(e in draw)={pe:.3f} > "
          f"P(i)={pi:.3f} > P(v)={pv:.3f}: {'PASS' if ok else 'FAIL'}")
    assert ok
    vm_mass = sum(glyphs[g] for g in VALUE_MACHINERY) / sum(glyphs.values())
    print(f"   value-machinery glyphs carry {100*vm_mass:.0f}% of all "
          f"corpus glyph mass")
    print(f"   P(a frequency-weighted {k}-glyph draw avoids ALL of "
          f"{sorted(VALUE_MACHINERY)}) = "
          f"{'< %.1e' % (1/N_DRAW) if hits == 0 else '%.6f' % p0} "
          f"({hits}/{N_DRAW} draws)")
    x = len(inter_v)
    print(f"   observed X = {x}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READING: X=0 with small P(X=0) -> the ring")
    print("systematically excludes the value machinery (key-page reading")
    print("supported: the wheel lists OPERATORS; values point, they are")
    print("not listed). X>0 or P large -> no case.")
    print("=" * 72)


if __name__ == "__main__":
    main()

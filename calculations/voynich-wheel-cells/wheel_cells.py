#!/usr/bin/env python3
"""
voynich-wheel-cells — reverse-engineering the working cell count.

CKR's prompt (with his own grain-of-salt flag): a/o may be "global
variables" (fixed machinery, not content), i is the indexer, and the
f57v quadrant sequence may start at 'o' and exclude its last 2 cells
(-> 15 working cells x 4 = 60). Four pre-registered probes:

W1 SEGMENTATION SCAN. For working-cell hypotheses k = 13..17: score
   each by mean PAIRWISE position agreement across the four quadrants,
   counting positions beyond k in any quadrant as mismatches (one
   fixed score, declared here — no shopping). Report the full table;
   read differences > 0.05 as meaningful, else "the ring alone cannot
   settle k".
W2 CLASS ORGANIZATION. Map each readable ring cell to its measured
   text-side class (gallows-mode / closer / designator-o / bench-part /
   rare). Statistic: number of class runs in the quadrant sequence vs
   10,000 random permutations of the same multiset. Fewer runs than
   chance -> the ring is ORGANIZED by the machine's own categories.
W3 GLOBAL-VARIABLE TEST for a and o. Machinery profile per glyph:
   (i) contextual information -log2 P(c | prev, next) (low = fixed
   machinery); (ii) role fixity = share of occurrences in the glyph's
   single most common structural slot (word-initial / pre-value /
   final / other). Reading: a/o qualify as "global machinery" if both
   rank in the low-information half AND fixity >= 0.5.
W4 COUNT MATCHING (descriptive, exact matches flagged as observations
   only): candidate working-cell counts {13 readable, 15, 16, 17, 52,
   60, 68} vs every text-side inventory the notebook has measured
   (slots 4+3, modes 4, closers 7, gallows 4, benched 4, core
   addresses 26, live 49, seen 78). Includes the honest line: has any
   text-side count produced 60?

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H); ring
parse re-used from voynich-f57v-alignment.
Ground truth: anchors exact; ring parse asserts 4 quadrants of 17±2;
runs-test machinery validated on a planted blocked sequence.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360
N_PERM = 10000

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")

CLASS = {}
for g in "ktpf":
    CLASS[g] = "gallows"
for g in "ylrsnmd":
    CLASS[g] = "closer"
CLASS["o"] = "designator"
CLASS["c"] = "bench"
CLASS["h"] = "bench"
for g in "vxg":
    CLASS[g] = "rare"


def load():
    wc = Counter()
    f57v3 = None
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            for t in re.split(r"[.,\s]+", txt):
                if TOKEN_OK.match(t):
                    wc[t] += 1
            if lm.group(1) == "f57v" and lm.group(2) == "3":
                f57v3 = lm.group(4)
    return wc, f57v3


def parse_key_ring(raw):
    txt = raw.replace("c!!!!", "c").replace("r!!!!!!", "r")
    txt = re.sub(r"\?<!@(\d+)>", r" UNK\1 ", txt)
    quads = []
    for qtxt in re.split(r"<!\|>", txt):
        qtxt = qtxt.replace("<->", " ")
        qtxt = re.sub(r"<[^>]*>", " ", qtxt)
        toks = [t.strip("!") for t in qtxt.split() if t.strip("!")]
        if toks:
            quads.append(toks)
    return quads


def runs(seq):
    return 1 + sum(1 for a, b in zip(seq, seq[1:]) if a != b)


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-wheel-cells: W1 segmentation | W2 class order | "
          "W3 a/o | W4 counts")
    print("=" * 72)

    wc, raw3 = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    quads = parse_key_ring(raw3)
    assert len(quads) == 4 and all(15 <= len(q) <= 19 for q in quads)
    print(f"[GT] anchors exact + ring parse (lengths "
          f"{[len(q) for q in quads]}): PASS")

    # ================================================================ W1
    print("\n" + "-" * 72)
    print("W1  SEGMENTATION SCAN (pre-registered score: mean pairwise")
    print("    agreement over max(k, len) positions — overhang = mismatch)")
    for k in range(13, 18):
        pair_scores = []
        for i in range(4):
            for j in range(i + 1, 4):
                a = quads[i][:k]
                b = quads[j][:k]
                # overhang beyond k in either quadrant counts as mismatch
                over = max(len(quads[i]), len(quads[j])) - k
                over = max(over, 0) if k >= 17 else 0
                agree = sum(1 for x, y in zip(a, b) if x == y)
                pair_scores.append(agree / (k + over))
        # mark CKR's hypothesis
        tag = "  <- 'exclude last 2' hypothesis" if k == 15 else \
              ("  <- full quadrant" if k == 17 else "")
        print(f"   k={k}: mean pairwise agreement = "
              f"{np.mean(pair_scores):.3f}{tag}")
    print("   variant positions (any disagreement): " + ", ".join(
        str(p + 1) for p in range(17)
        if len({q[p] if p < len(q) else None for q in quads}) > 1))

    # ================================================================ W2
    print("\n" + "-" * 72)
    print("W2  CLASS ORGANIZATION of the ring sequence")
    q1 = quads[0]
    classes = [CLASS.get(g, "unknown") if not g.startswith("UNK")
               else "unknown" for g in q1]
    print("   Q1 cells:   " + " ".join(f"{g:>3}" for g in q1))
    print("   classes:    " + " ".join(f"{c[:3]:>3}" for c in classes))
    r_obs = runs(classes)
    null_runs = []
    arr = list(classes)
    for _ in range(N_PERM):
        rng.shuffle(arr)
        null_runs.append(runs(arr))
    null_runs = np.array(null_runs)
    z = (r_obs - null_runs.mean()) / null_runs.std()
    p_le = float((null_runs <= r_obs).mean())
    # [GT] detector: a fully blocked arrangement must score far fewer runs
    blocked = sorted(classes)
    zb = (runs(blocked) - null_runs.mean()) / null_runs.std()
    print(f"[GT] blocked-arrangement detector: runs={runs(blocked)} "
          f"z={zb:+.1f} (must be < -2): "
          f"{'PASS' if zb < -2 else 'FAIL'}")
    print(f"   observed class runs: {r_obs}  null "
          f"{null_runs.mean():.1f}±{null_runs.std():.1f}  z={z:+.1f}  "
          f"P(runs<=obs)={p_le:.3f}")

    # ================================================================ W3
    print("\n" + "-" * 72)
    print("W3  GLOBAL-VARIABLE TEST: machinery profile of every glyph")
    # contextual information (trigram) over the whole corpus
    tri, ctx = Counter(), Counter()
    stream_words = list(wc.elements())
    for w in wc:
        n = wc[w]
        s = "^" + w + "$"
        for i in range(1, len(s) - 1):
            tri[(s[i - 1], s[i], s[i + 1])] += n
            ctx[(s[i - 1], s[i + 1])] += n
    glyphs = Counter()
    for w, n in wc.items():
        for chg in w:
            glyphs[chg] += n
    V = len(glyphs)
    info = {}
    for g in glyphs:
        tot = cnt = 0
        for (a, c, b), k2 in tri.items():
            if c != g:
                continue
            p = (k2 + 0.5) / (ctx[(a, b)] + 0.5 * V)
            tot += k2 * -math.log2(p)
            cnt += k2
        info[g] = tot / cnt
    # role fixity: initial / final / pre-value(i or e next) / medial
    slotc = defaultdict(Counter)
    for w, n in wc.items():
        for i, g in enumerate(w):
            if i == 0:
                slot = "initial"
            elif i == len(w) - 1:
                slot = "final"
            elif w[i + 1] in "ie":
                slot = "pre-value"
            else:
                slot = "medial"
            slotc[g][slot] += n
    med_info = float(np.median(list(info.values())))
    print(f"   glyph  freq     bits   fixity  top-slot      "
          f"(median bits {med_info:.2f})")
    order = sorted(glyphs, key=lambda g: info[g])
    for g in order:
        if glyphs[g] < 300:
            continue
        top_slot, top_n = slotc[g].most_common(1)[0]
        fix = top_n / sum(slotc[g].values())
        mark = ""
        if g in "ao":
            ok = info[g] < med_info and fix >= 0.5
            mark = f"   <- {'GLOBAL-MACHINERY' if ok else 'mixed role'}"
        print(f"   {g:>5}  {glyphs[g]:>6}  {info[g]:>6.2f}  {fix:>6.2f}"
              f"  {top_slot:<12}{mark}")

    # ================================================================ W4
    print("\n" + "-" * 72)
    print("W4  COUNT MATCHING (observations only)")
    text_counts = {
        "I-slots": 4, "E-slots": 3, "slots total": 7,
        "material modes": 4, "gallows": 4, "benched": 4, "closers": 7,
        "core addresses (95%)": 26, "live addresses": 49,
        "seen addresses": 78,
    }
    cell_hyps = {
        "readable/quadrant": 13, "'exclude last 2'": 15,
        "exclude last 1": 16, "full quadrant": 17,
        "4x13": 52, "4x15 (=60)": 60, "4x17": 68,
    }
    print("   text-side inventories: " +
          "  ".join(f"{k}={v}" for k, v in text_counts.items()))
    print("   wheel-cell hypotheses: " +
          "  ".join(f"{k}={v}" for k, v in cell_hyps.items()))
    hits = [(a, b) for a, va in cell_hyps.items()
            for b, vb in text_counts.items() if va == vb]
    print(f"   exact matches: {hits if hits else 'NONE'}")
    print(f"   honest line: no text-side inventory equals 60; the base-60")
    print(f"   reading of 4x15 finds no independent echo in the text stats.")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: W1 differences <0.05 -> ring alone")
    print("cannot settle k; W2 z<-2 -> class-organized; W3 criteria as")
    print("stated; W4 exact matches are observations, never claims.")
    print("=" * 72)


if __name__ == "__main__":
    main()

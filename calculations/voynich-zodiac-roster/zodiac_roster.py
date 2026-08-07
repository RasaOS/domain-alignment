#!/usr/bin/env python3
"""
voynich-zodiac-roster — is the zodiac label roster a calendar cycle?

voynich-label-lexicon found the zodiac rings carry ~30 distinctly-named
figures per sign with a name-stock recurring across signs (otal x5,
am/oky/ar x4). Calendrical rosters (day numbers, lunar stations,
weekday cycles) have a signature: the SAME name sits at the SAME
position of every ring. Personal-name casts recur without positional
discipline. Ordinal naming (prima, secunda, ...) makes NEIGHBOURS
share form. Three pre-registered readings:

  ROSTER-CYCLE   : recurring names positionally aligned across rings
                   (Z2 circular distance << uniform 0.25; Z3 page-pair
                   agreement) -> fixed calendar-like cycle.
  CAST           : recurrence with positions at chance -> shared
                   name-stock freely assigned.
  SEQUENTIAL-FORM: adjacent labels share form (Z5 above shuffle) ->
                   ordinal/derived naming around the ring.

Sub-tests:
Z1 counts per zodiac page (the 15/30 split structure of the signs).
Z2 positional alignment of recurring names: normalized circular
   distance between occurrences of the same type on different pages,
   vs a within-page position-shuffle null (1,000x).
Z3 page-pair position agreement for pages sharing >=4 types.
Z4 recurring vs singleton label formats; stem families (word minus
   final unit) spanning pages.
Z5 adjacent-label form similarity around the ring vs shuffle.

Caveat, stated: transcription order is used as ring order (Stolfi
transcribed labels circularly; pages with several rings are
concatenated outer->inner), so Z2/Z3/Z5 read POSITION only as
transcription-sequence position normalized per page.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; circular-distance identities; shuffle
nulls throughout.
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
N_PERM = 1000

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")


def segment(word):
    units, i = [], 0
    while i < len(word):
        if word[i:i + 3] in BENCHED:
            units.append(word[i:i + 3]); i += 3
        elif word[i:i + 2] in BENCH:
            units.append(word[i:i + 2]); i += 2
        elif word[i] in "ei":
            j = i
            while j < len(word) and word[j] == word[i]:
                j += 1
            units.append(word[i:j]); i = j
        else:
            units.append(word[i]); i += 1
    return units


def lev(a, b):
    if a == b:
        return 0
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                         prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[n]


def sim(a, b):
    return 1.0 - lev(a, b) / max(len(a), len(b))


def cdist(p1, p2):
    """Circular distance between normalized positions in [0,1)."""
    d = abs(p1 - p2)
    return min(d, 1 - d)


def load_zodiac():
    cur_page, cur_vars = None, {}
    rings = defaultdict(list)
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur_page, cur_vars = pm.group(1), dict(VAR_RE.findall(pm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if toks and len(loc) >= 2 and loc[1] == "L" \
                    and cur_vars.get("I") == "Z":
                rings[cur_page].extend(toks)
    return rings, wc


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-zodiac-roster: cycle vs cast vs sequential naming")
    print("=" * 72)

    assert abs(cdist(0.1, 0.9) - 0.2) < 1e-12 and cdist(0.3, 0.3) == 0.0
    assert sim("otal", "otal") == 1.0 and abs(sim("otal", "otaly") - 0.8) < 1e-9
    rings, wc = load_zodiac()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("[GT] circular-distance + similarity identities + anchors: PASS")

    # ================================================================ Z1
    print("\nZ1  LABELS PER ZODIAC PAGE")
    for pg in sorted(rings, key=lambda p: (len(p), p)):
        ws = rings[pg]
        print(f"   {pg:<8} {len(ws):>3} labels  "
              f"({len(set(ws))} distinct)")
    total = sum(len(v) for v in rings.values())
    print(f"   total {total} tokens on {len(rings)} pages")

    # positions normalized per page
    pos = defaultdict(list)  # word -> [(page, normpos)]
    for pg, ws in rings.items():
        n = len(ws)
        for i, w in enumerate(ws):
            pos[w].append((pg, (i + 0.5) / n))

    # ================================================================ Z2
    print("\n" + "-" * 72)
    print("Z2  POSITIONAL ALIGNMENT OF RECURRING NAMES")
    rec = {w: v for w, v in pos.items()
           if len({pg for pg, _ in v}) >= 2 and len(w) >= 2}
    pairs = []
    for w, occ in rec.items():
        for i in range(len(occ)):
            for j in range(i + 1, len(occ)):
                if occ[i][0] != occ[j][0]:
                    pairs.append(cdist(occ[i][1], occ[j][1]))
    obs = float(np.mean(pairs))
    nulls = []
    for _ in range(N_PERM):
        # shuffle label order within each page, recompute the statistic
        pos_n = defaultdict(list)
        for pg, ws in rings.items():
            perm = rng.permutation(len(ws))
            n = len(ws)
            for i, k in enumerate(perm):
                pos_n[ws[k]].append((pg, (i + 0.5) / n))
        d = []
        for w in rec:
            occ = pos_n[w]
            for i in range(len(occ)):
                for j in range(i + 1, len(occ)):
                    if occ[i][0] != occ[j][0]:
                        d.append(cdist(occ[i][1], occ[j][1]))
        nulls.append(np.mean(d))
    nulls = np.array(nulls)
    z = (obs - nulls.mean()) / nulls.std()
    print(f"recurring multi-page types (len>=2): {len(rec)}  "
          f"cross-page occurrence pairs: {len(pairs)}")
    print(f"mean circular position distance: obs={obs:.4f}  "
          f"null={nulls.mean():.4f}±{nulls.std():.4f}  z={z:+.1f}")
    print(f"(uniform-random expectation 0.25; aligned roster -> obs << null)")
    close = sorted(((w, occ) for w, occ in rec.items()
                    if len(occ) >= 2), key=lambda kv: min(
        cdist(a[1], b[1]) for i, a in enumerate(kv[1])
        for b in kv[1][i + 1:] if a[0] != b[0]) if any(
        a[0] != b[0] for i, a in enumerate(kv[1]) for b in kv[1][i + 1:])
        else 1)[:6]
    for w, occ in close:
        s = "  ".join(f"{pg}@{p:.2f}" for pg, p in occ)
        print(f"   {w:<8} {s}")

    # ================================================================ Z3
    print("\n" + "-" * 72)
    print("Z3  PAGE-PAIR POSITION AGREEMENT (pages sharing >=4 types)")
    pgs = sorted(rings)
    any_pair = False
    for i in range(len(pgs)):
        for j in range(i + 1, len(pgs)):
            a, b = pgs[i], pgs[j]
            sa = {w: p for w, occ in pos.items() for pg, p in occ if pg == a}
            sb = {w: p for w, occ in pos.items() for pg, p in occ if pg == b}
            shared = [w for w in sa if w in sb and len(w) >= 2]
            if len(shared) < 4:
                continue
            any_pair = True
            d = np.mean([cdist(sa[w], sb[w]) for w in shared])
            print(f"   {a} ~ {b}: shared={len(shared)}  mean cdist={d:.3f}")
    if not any_pair:
        print("   no page pair shares >=4 multi-char types")

    # ================================================================ Z4
    print("\n" + "-" * 72)
    print("Z4  RECURRING vs SINGLETON FORMAT; STEM FAMILIES")
    rec_ws = [w for w, occ in pos.items()
              if len({pg for pg, _ in occ}) >= 2 and len(w) >= 2]
    sing_ws = [w for w, occ in pos.items()
               if len(occ) == 1 and len(w) >= 2]
    def prof(ws):
        return (np.mean([len(w) for w in ws]),
                np.mean([w[0] == "o" for w in ws]),
                np.mean([w[-1] == "y" for w in ws]))
    lr, orr, yr = prof(rec_ws)
    ls, ors, ys = prof(sing_ws)
    print(f"   recurring ({len(rec_ws)}): len={lr:.2f} o-init={orr:.2f} "
          f"y-final={yr:.2f}")
    print(f"   singleton ({len(sing_ws)}): len={ls:.2f} o-init={ors:.2f} "
          f"y-final={ys:.2f}")
    stems = defaultdict(set)
    for pg, ws in rings.items():
        for w in ws:
            u = segment(w)
            if len(u) >= 2:
                stems["".join(u[:-1])].add((w, pg))
    fam = {s: v for s, v in stems.items()
           if len({w for w, _ in v}) >= 2 and len(s) >= 2}
    multi_pg = {s: v for s, v in fam.items()
                if len({pg for _, pg in v}) >= 2}
    print(f"   stem families (>=2 variants): {len(fam)}; spanning >=2 pages: "
          f"{len(multi_pg)}")
    for s, v in sorted(multi_pg.items(), key=lambda kv: -len(kv[1]))[:6]:
        print(f"      {s}-: {sorted({w for w, _ in v})} on "
              f"{sorted({pg for _, pg in v})}")

    # ================================================================ Z5
    print("\n" + "-" * 72)
    print("Z5  ADJACENT-LABEL FORM SIMILARITY (sequential naming)")
    adj = [sim(ws[i], ws[i + 1]) for ws in rings.values()
           for i in range(len(ws) - 1)]
    obs5 = float(np.mean(adj))
    nulls5 = []
    for _ in range(N_PERM):
        vals = []
        for ws in rings.values():
            sh = [ws[k] for k in rng.permutation(len(ws))]
            vals.extend(sim(sh[i], sh[i + 1]) for i in range(len(sh) - 1))
        nulls5.append(np.mean(vals))
    nulls5 = np.array(nulls5)
    z5 = (obs5 - nulls5.mean()) / nulls5.std()
    print(f"   mean adjacent similarity: obs={obs5:.4f}  "
          f"null={nulls5.mean():.4f}±{nulls5.std():.4f}  z={z5:+.1f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: Z2/Z3 aligned -> ROSTER-CYCLE;")
    print("recurrence w/o alignment -> CAST; Z5 above shuffle -> SEQUENTIAL.")
    print("=" * 72)


if __name__ == "__main__":
    main()

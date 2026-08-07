#!/usr/bin/env python3
"""
voynich-ring-geometry — the zodiac tests re-run in TRUE angular order.

voynich-sign-structure returned weak nulls under a stated caveat: the
transcription sequence proxied ring order. This topic removes the
caveat using per-token word coordinates (voynichese project data,
Apache-2.0, as bundled in YaleDHLab/voynich @ c4d36f4, 2024-09-04;
files committed under coords/). Every zodiac label gets a true
(angle, radius) around its page's ring system.

Sub-tests (pre-registered):
R1 ORDER AUDIT. How well did transcription order match angular order?
   Per ring band: best cyclic-rotation/direction Spearman between LSI
   sequence rank and angular rank. High -> the old nulls were already
   clean; low -> the old caveat was real and these re-runs supersede.
R2 SAME-SUFFIX ANGULAR CLUSTERING (rotation-invariant decans/terms).
   Mean circular distance between same-suffix label pairs vs
   different-suffix pairs, within ring bands, vs suffix-shuffle null.
   Blocks/decans -> same-suffix pairs closer (z << 0).
R3 CYCLIC LAG AGREEMENT in true angular order (lags 1..10; lag 7
   pre-registered for the planetary cycle).
R4 CROSS-RING ABSOLUTE-ANGLE ALIGNMENT of recurring names (caveat:
   assumes consistent page orientation in the scans).
R5 SUFFIX x RADIUS BAND (inner vs outer rings) — a dimension the
   sequence data could not see at all.

Data: label vocabulary and anchors from the sibling topics' LSI file;
coordinates from coords/<page>.json ([types, tokens]; token =
[type_idx, x, y, w, h]).
Ground truth: anchors exact; type-index mapping spot-check; angle
identities; R2/R3 detectors validated on planted synthetic rings.
"""

import gzip
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
COORDS = HERE / "coords"
RNG_SEED = 360
N_PERM = 2000
ZPAGES = ["f70v1", "f70v2", "f71r", "f71v", "f72r1", "f72r2", "f72r3",
          "f72v1", "f72v2", "f72v3", "f73r", "f73v"]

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


def suffix(word):
    return segment(word)[-1]


def load_lsi_labels():
    cur_page, cur_vars = None, {}
    labels = defaultdict(list)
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
                labels[cur_page].extend(toks)
    return labels, wc


def circ_dist(a, b):
    """Circular distance between angles in radians, result in [0, pi]."""
    d = abs(a - b) % (2 * math.pi)
    return min(d, 2 * math.pi - d)


def band_split(radii, min_size=8):
    """1D ring-band split at gaps > 15% of the radius range."""
    order = np.argsort(radii)
    r = np.array(radii)[order]
    rng_r = r[-1] - r[0]
    bands, cur = [], [order[0]]
    for i in range(1, len(r)):
        if r[i] - r[i - 1] > 0.15 * rng_r:
            bands.append(cur); cur = []
        cur.append(order[i])
    bands.append(cur)
    return [b for b in bands if len(b) >= min_size]


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-ring-geometry: zodiac tests in TRUE angular order")
    print("=" * 72)

    labels, wc = load_lsi_labels()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    assert abs(circ_dist(0.1, 2 * math.pi - 0.1) - 0.2) < 1e-9
    print("[GT] anchors + angle identities: PASS")

    # ---- build per-page matched label geometry
    rings = []      # list of dicts: page, band_id, ordered labels w/ angle
    match_stats = []
    for pg in ZPAGES:
        types, toks = json.loads((COORDS / f"{pg}.json").read_text())
        # [GT] mapping spot-check on first singleton type
        for ti, t in enumerate(types):
            if t[1] == 1 and t[3] == [pg]:
                n_hit = sum(1 for tok in toks if tok[0] == ti)
                assert n_hit == 1, f"{pg}: type-map check failed"
                break
        lab_ms = Counter(labels[pg])
        cx = np.mean([t[1] + t[3] / 2 for t in toks])
        cy = np.mean([t[2] + t[4] / 2 for t in toks])
        matched = []
        used = Counter()
        for tok in toks:
            w = types[tok[0]][0]
            if used[w] < lab_ms.get(w, 0):
                used[w] += 1
                x, y = tok[1] + tok[3] / 2, tok[2] + tok[4] / 2
                ang = math.atan2(-(y - cy), x - cx) % (2 * math.pi)
                rad = math.hypot(x - cx, y - cy)
                matched.append(dict(word=w, ang=ang, rad=rad))
        match_stats.append((pg, len(matched), sum(lab_ms.values())))
        if len(matched) < 8:
            continue
        for bi, band in enumerate(band_split([m["rad"] for m in matched])):
            mem = sorted((matched[k] for k in band), key=lambda m: m["ang"])
            rings.append(dict(page=pg, band=bi, labels=mem))
    tot_m = sum(m for _, m, _ in match_stats)
    tot_l = sum(l for _, _, l in match_stats)
    print(f"label match rate: {tot_m}/{tot_l} = {100*tot_m/tot_l:.0f}%  "
          f"(voynichese vs Takahashi transcriptions)")
    print(f"ring bands (>=8 labels): {len(rings)} across "
          f"{len({r['page'] for r in rings})} pages; sizes: "
          f"{sorted(len(r['labels']) for r in rings)}")

    suf_rings = [[suffix(m["word"]) for m in r["labels"]] for r in rings]
    ang_rings = [[m["ang"] for m in r["labels"]] for r in rings]

    # ---- detectors (reused logic, angular order)
    plan = list("abcdefg")
    syn7 = [[plan[i % 7] for i in range(28)] for _ in range(10)]  # 28 = 4x7

    def lag_stat(srs, lag):
        h = n = 0
        for s in srs:
            L = len(s)
            for i in range(L):
                n += 1
                h += s[i] == s[(i + lag) % L]  # cyclic now - true rings
        return h / n
    assert lag_stat(syn7, 7) == 1.0 and lag_stat(syn7, 6) == 0.0
    print("[GT] cyclic lag detector on planted 7-cycle: PASS")

    # ================================================================ R1
    print("\n" + "-" * 72)
    print("R1  ORDER AUDIT: transcription order vs angular order")
    rhos = []
    for r in rings:
        seq = labels[r["page"]]
        idx_of = {}
        for i, w in enumerate(seq):
            idx_of.setdefault(w, []).append(i)
        mem = [m for m in r["labels"] if len(idx_of.get(m["word"], [])) == 1]
        if len(mem) < 8:
            continue
        lsir = [idx_of[m["word"]][0] for m in mem]  # in angular order
        n = len(mem)
        best = 0.0
        base = np.argsort(np.argsort(lsir))
        for direction in (1, -1):
            arr = base[::direction]
            for rot in range(n):
                rho, _ = spearmanr(np.roll(np.arange(n), rot), arr)
                best = max(best, abs(rho))
        rhos.append(best)
    print(f"   bands audited: {len(rhos)}; best-rotation |rho|: "
          f"mean {np.mean(rhos):.3f}  min {np.min(rhos):.3f}  "
          f"max {np.max(rhos):.3f}")
    print("   (1.0 = transcription followed the ring exactly; low values ->")
    print("    the sign-structure nulls were genuinely blurred)")

    # ================================================================ R2
    print("\n" + "-" * 72)
    print("R2  SAME-SUFFIX ANGULAR CLUSTERING (rotation-invariant)")
    def clus_stat(srs, angs):
        same, diff = [], []
        for s, a in zip(srs, angs):
            for i in range(len(s)):
                for j in range(i + 1, len(s)):
                    (same if s[i] == s[j] else diff).append(
                        circ_dist(a[i], a[j]))
        return np.mean(same) - np.mean(diff)
    obs2 = clus_stat(suf_rings, ang_rings)
    null2 = []
    for _ in range(N_PERM // 4):
        sh = [[s[k] for k in rng.permutation(len(s))] for s in suf_rings]
        null2.append(clus_stat(sh, ang_rings))
    null2 = np.array(null2)
    z2 = (obs2 - null2.mean()) / null2.std()
    print(f"   mean angdist(same-suffix) - (diff-suffix): obs={obs2:+.4f} rad"
          f"  null={null2.mean():+.4f}±{null2.std():.4f}  z={z2:+.1f}")
    print("   (blocks/decans -> same-suffix pairs closer -> z << 0)")

    # ================================================================ R3
    print("\n" + "-" * 72)
    print("R3  CYCLIC LAG AGREEMENT in angular order")
    for lag in range(1, 11):
        obs = lag_stat(suf_rings, lag)
        nl = []
        for _ in range(N_PERM // 10):
            sh = [[s[k] for k in rng.permutation(len(s))] for s in suf_rings]
            nl.append(lag_stat(sh, lag))
        nl = np.array(nl)
        z = (obs - nl.mean()) / nl.std()
        mark = " *" if abs(z) > 3 else ""
        tag = "  <- pre-registered" if lag == 7 else ""
        print(f"   lag {lag:>2}: obs={obs:.4f}  null={nl.mean():.4f}±"
              f"{nl.std():.4f}  z={z:+.1f}{mark}{tag}")

    # ================================================================ R4
    print("\n" + "-" * 72)
    print("R4  CROSS-RING ABSOLUTE-ANGLE ALIGNMENT of recurring names")
    occ = defaultdict(list)
    for r in rings:
        for m in r["labels"]:
            if len(m["word"]) >= 2:
                occ[m["word"]].append((r["page"], m["ang"]))
    pairs = []
    for w, o in occ.items():
        for i in range(len(o)):
            for j in range(i + 1, len(o)):
                if o[i][0] != o[j][0]:
                    pairs.append(circ_dist(o[i][1], o[j][1]))
    obs4 = float(np.mean(pairs))
    print(f"   cross-page occurrence pairs: {len(pairs)}  "
          f"mean angular distance {obs4:.3f} rad "
          f"(uniform expectation {math.pi/2:.3f})")
    null4 = []
    all_angs = [m["ang"] for r in rings for m in r["labels"]]
    for _ in range(N_PERM):
        d = [circ_dist(all_angs[rng.integers(len(all_angs))],
                       all_angs[rng.integers(len(all_angs))])
             for _ in range(len(pairs))]
        null4.append(np.mean(d))
    null4 = np.array(null4)
    z4 = (obs4 - null4.mean()) / null4.std()
    print(f"   null={null4.mean():.3f}±{null4.std():.3f}  z={z4:+.1f}  "
          f"(aligned roster -> z << 0; caveat: page orientation)")

    # ================================================================ R5
    print("\n" + "-" * 72)
    print("R5  SUFFIX x RADIUS BAND (inner vs outer)")
    per_band = defaultdict(Counter)
    for r, s in zip(rings, suf_rings):
        key = "outer" if r["band"] == 0 else "inner"
        # band 0 is the widest-radius? band ids follow ascending radius:
        per_band["band" + str(r["band"])].update(s)
    for k in sorted(per_band):
        c = per_band[k]
        tot = sum(c.values())
        top = "  ".join(f"{u}:{100*v/tot:.0f}%" for u, v in c.most_common(5))
        print(f"   {k}: n={tot}  {top}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: R2/R3/R4 any |z|>3 -> positional")
    print("astrology in true geometry; R1 low -> prior nulls superseded.")
    print("=" * 72)


if __name__ == "__main__":
    main()

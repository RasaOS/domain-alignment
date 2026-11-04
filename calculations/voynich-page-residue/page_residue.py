#!/usr/bin/env python3
"""
voynich-page-residue — the last discriminator: copying or configuration?

voynich-forward-simulation localized everything the machine does not
explain into one substantive residue: the page-vocabulary effect
(real +0.061 vs mechanical ~0.02). Two readings survive:

  LOCAL COPYING      — the scribe re-uses nearby material; repeats of
                       a page's distinctive words should cluster at
                       SHORT line distances, and distinctive
                       vocabulary should bleed onto adjacent pages.
  PAGE-LEVEL SOURCE  — a per-page configuration or per-page content
                       sets the word-stock when the page begins;
                       repeats scatter at the page's base rate, and
                       distinctiveness respects page boundaries.
  (Configuration vs content cannot be separated here — both are
  page-level sources; what this test separates is local copying
  from any page-level source. Stated up front.)

Sub-tests (pre-registered):
R1 REPEAT-DISTANCE. For each page, for every word type occurring >=2
   times (top-20 corpus-global words excluded — the forward test
   showed those are grammar), the mean pairwise LINE distance between
   occurrences, vs 1,000 within-page token shuffles (line lengths
   preserved). Pooled z. Copying -> z << 0; page-level source -> ~0.
R2 DEDUP COLLAPSE. Recompute the forward-simulation page-vocabulary
   metric on the real corpus after deleting every repeated token
   beyond its first occurrence per page. Collapse toward the
   mechanical level -> the residue is REPETITION of tokens; survival
   -> the residue is page-level TYPE CHOICE.
R3 BLEED. Distinctive-type overlap (Jaccard) between page pairs at
   foliation distance 1 vs distance >= 5, same Currier language only,
   vs 1,000 page-order permutations. Copying across page turns ->
   adjacent excess; strict page source -> none.

Ground truth: anchors exact; planted synthetics — a "copying page"
(repeats adjacent) must give R1 z << 0 and a "configuration page"
(same repeat counts, uniform placement) z ~ 0.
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

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")


def load():
    pages, cur, lang = [], None, {}
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur = pm.group(1)
                lang[cur] = dict(VAR_RE.findall(pm.group(2))).get("L", "?")
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if toks and len(loc) >= 2 and loc[1] == "P":
                if not pages or pages[-1][0] != cur:
                    pages.append((cur, []))
                pages[-1][1].append(toks)
    return pages, wc, lang


def repeat_distance_z(page_lines, globals_set, rng, n_perm=N_PERM):
    """Observed mean pairwise line-distance of repeated types vs
    within-page shuffles. Returns (obs, null_mean, null_sd, n_pairs)."""
    pos = defaultdict(list)
    for li, toks in enumerate(page_lines):
        for w in toks:
            if w not in globals_set:
                pos[w].append(li)
    pairs = [(a, b) for v in pos.values() if len(v) >= 2
             for i, a in enumerate(v) for b in v[i + 1:]]
    if len(pairs) < 5:
        return None
    obs = float(np.mean([abs(a - b) for a, b in pairs]))
    flat = [w for toks in page_lines for w in toks if w not in globals_set]
    lens = [sum(1 for w in toks if w not in globals_set)
            for toks in page_lines]
    nulls = []
    for _ in range(n_perm):
        perm = rng.permutation(flat)
        pos2 = defaultdict(list)
        k = 0
        for li, ln in enumerate(lens):
            for w in perm[k:k + ln]:
                pos2[w].append(li)
            k += ln
        d = [abs(a - b) for v in pos2.values() if len(v) >= 2
             for i, a in enumerate(v) for b in v[i + 1:]]
        nulls.append(np.mean(d))
    return obs, float(np.mean(nulls)), float(np.std(nulls)), len(pairs)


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
    return 1 - lev(a, b) / max(len(a), len(b))


def pagevocab(pages, rng, n_samp=4000):
    pw = {pg: [w for t in ls for w in t] for pg, ls in pages}
    plist = [p for p in pw if len(pw[p]) > 20]
    def max3(cross):
        vals = []
        for _ in range(n_samp):
            p1 = plist[rng.integers(len(plist))]
            w = pw[p1][rng.integers(len(pw[p1]))]
            p2 = p1
            if cross:
                while p2 == p1:
                    p2 = plist[rng.integers(len(plist))]
            ws = pw[p2]
            cand = [ws[rng.integers(len(ws))] for _ in range(3)]
            vals.append(max(sim(w, c) for c in cand))
        return float(np.mean(vals))
    return max3(False) - max3(True)


def main():
    rng = np.random.default_rng(RNG_SEED)
    pages, wc, lang = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("=" * 72)
    print("voynich-page-residue: copying vs page-level source")
    print("=" * 72)
    print("[GT] anchors exact: PASS")

    globals_set = {w for w, _ in wc.most_common(20)}

    # ---- detectors (base = singletons so planted pairs carry the test)
    uid = [0]
    def fresh():
        uid[0] += 1
        return "u%d" % uid[0]
    base = [[fresh() for _ in range(9)] for _ in range(14)]
    copy_pg = [list(l) for l in base]
    for li in range(0, 12, 2):          # plant adjacent repeats
        tok = "rep%d" % li
        copy_pg[li].append(tok)
        copy_pg[li + 1].append(tok)
    conf_pg = [list(l) for l in base]
    for k in range(6):                   # same counts, uniform placement
        tok = "rep%d" % k
        a, b = rng.choice(14, 2, replace=False)
        conf_pg[a].append(tok)
        conf_pg[b].append(tok)
    rc = repeat_distance_z(copy_pg, set(), rng, 400)
    rf = repeat_distance_z(conf_pg, set(), rng, 400)
    zc = (rc[0] - rc[1]) / rc[2]
    zf = (rf[0] - rf[1]) / rf[2]
    print(f"[GT] detectors: planted-copying z={zc:+.1f} (must be <-2), "
          f"planted-config z={zf:+.1f} (must be within +-2): "
          f"{'PASS' if zc < -2 and abs(zf) < 2 else 'FAIL'}")
    assert zc < -2 and abs(zf) < 2

    # ================================================================ R1
    print("\n" + "-" * 72)
    print("R1  REPEAT-DISTANCE within pages (top-20 global words excluded)")
    zs, weights = [], []
    for pg, ls in pages:
        if len(ls) < 6:
            continue
        r = repeat_distance_z(ls, globals_set, rng, 300)
        if r is None or r[2] == 0:
            continue
        zs.append((r[0] - r[1]) / r[2])
        weights.append(r[3])
    zs, weights = np.array(zs), np.array(weights)
    pooled = float(np.average(zs, weights=weights))
    stouffer = float(zs.sum() / math.sqrt(len(zs)))
    neg = int((zs < 0).sum())
    print(f"   pages tested: {len(zs)}  mean z (pair-weighted): "
          f"{pooled:+.2f}  Stouffer combined z: {stouffer:+.1f}")
    print(f"   pages with z<0 (repeats closer than chance): "
          f"{neg}/{len(zs)}")

    # ================================================================ R2
    print("\n" + "-" * 72)
    print("R2  DEDUP COLLAPSE of the page-vocabulary effect")
    pv_full = pagevocab(pages, np.random.default_rng(RNG_SEED))
    dedup = []
    for pg, ls in pages:
        seen = set()
        nl = []
        for toks in ls:
            keep = []
            for w in toks:
                if w in globals_set or w not in seen:
                    keep.append(w)
                seen.add(w)
            if keep:
                nl.append(keep)
        dedup.append((pg, nl))
    pv_dedup = pagevocab(dedup, np.random.default_rng(RNG_SEED))
    print(f"   page-vocab effect: full={pv_full:+.4f}  "
          f"dedup={pv_dedup:+.4f}  (mechanical level ~+0.02)")
    print(f"   -> {'REPETITION-DRIVEN' if pv_dedup < 0.035 else 'TYPE-CHOICE survives dedup'}")

    # ================================================================ R3
    print("\n" + "-" * 72)
    print("R3  BLEED onto neighbouring pages (same language only)")
    dist_types = {}
    n_corpus = sum(wc.values())
    for pg, ls in pages:
        toks = [w for t in ls for w in t]
        n = len(toks)
        c = Counter(toks)
        dist_types[pg] = {w for w, k in c.items()
                          if k >= 2 and w not in globals_set
                          and (k / n) / (wc[w] / n_corpus) >= 5}
    seq = [pg for pg, _ in pages if len(dist_types.get(pg, ())) >= 3]
    def jac(a, b):
        A, B = dist_types[a], dist_types[b]
        return len(A & B) / max(len(A | B), 1)
    adj, far = [], []
    for i, a in enumerate(seq):
        for j in range(i + 1, len(seq)):
            b = seq[j]
            if lang.get(a) != lang.get(b):
                continue
            d = j - i
            if d == 1:
                adj.append(jac(a, b))
            elif d >= 5:
                far.append(jac(a, b))
    obs = float(np.mean(adj)) - float(np.mean(far))
    nulls = []
    for _ in range(N_PERM):
        perm = list(rng.permutation(seq))
        a2, f2 = [], []
        for i, a in enumerate(perm):
            for j in range(i + 1, len(perm)):
                b = perm[j]
                if lang.get(a) != lang.get(b):
                    continue
                d = j - i
                if d == 1:
                    a2.append(jac(a, b))
                elif d >= 5:
                    f2.append(jac(a, b))
        nulls.append(np.mean(a2) - np.mean(f2))
    nulls = np.array(nulls)
    z3 = (obs - nulls.mean()) / nulls.std()
    print(f"   adjacent-minus-far distinctive overlap: obs={obs:+.4f}  "
          f"null={nulls.mean():+.4f}±{nulls.std():.4f}  z={z3:+.1f}")
    print(f"   (adjacent Jaccard {np.mean(adj):.4f}, n={len(adj)}; "
          f"far {np.mean(far):.4f}, n={len(far)})")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: COPYING = R1 z<<0 and/or R3 z>3;")
    print("PAGE-LEVEL SOURCE = R1 ~0 and R3 ~0. R2 tells whether the")
    print("residue is token repetition or page-level type choice.")
    print("=" * 72)


if __name__ == "__main__":
    main()

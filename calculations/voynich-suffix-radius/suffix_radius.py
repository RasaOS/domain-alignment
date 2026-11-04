#!/usr/bin/env python3
"""
voynich-suffix-radius — is the radial suffix effect real under
per-page stratification?

voynich-ring-geometry's R5 lead: inner rings r/m-rich, outer y-rich
(~2-2.7 sigma, pooled descriptively across pages — vulnerable to
page-composition artifacts). This topic runs the proper test:

S1 STRATIFIED HALVES. Within each zodiac page, matched labels split at
   the page's median radius (balanced strata). Pooled suffix x half
   table; significance by 5,000 within-page suffix shuffles. Per-suffix
   permutation z for y, r, m, l, n, s.
S2 CROSS-PAGE CONSISTENCY. Direction of the y-effect (outer minus
   inner share) per page; sign-consistency binomial.
S3 DOSE-RESPONSE. Mean within-page radius percentile per suffix vs
   shuffle null (continuous, no binning).
S4 TYPE x RADIUS. r/m close I-groups and y closes E-words — so the
   radial effect may be the E/I TYPE SYSTEM expressed spatially. Value
   type (E / I / none) x half, same stratified machinery.

Pre-registered: the R5 lead is REAL if S1 pooled p<0.01 AND S2 shows
majority-consistent direction; otherwise it dies as a pooling
artifact. S4 positive would tie the label morphology to the format's
typed-value system along a spatial/iconographic axis.

Data: LSI labels + voynichese coordinates (committed in
../voynich-ring-geometry/coords/, Apache-2.0, YaleDHLab @ c4d36f4).
Ground truth: anchors exact; detector on planted radial synthetic;
iid synthetic dark.
"""

import gzip
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
COORDS = HERE.parent / "voynich-ring-geometry" / "coords"
RNG_SEED = 360
N_PERM = 5000
ZPAGES = ["f70v1", "f70v2", "f71r", "f71v", "f72r1", "f72r2", "f72r3",
          "f72v1", "f72v2", "f72v3", "f73r", "f73v"]
SUFFIXES = ["y", "r", "m", "l", "n", "s"]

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


def wtype(word):
    u = segment(word)
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    if he and not hi:
        return "E"
    if hi and not he:
        return "I"
    # bare count-1 groups close with n/r/m after a/o -> I-family
    if not he and not hi and len(u) >= 2 and u[-1] in ("n", "r", "m") \
            and u[-2] in ("a", "o"):
        return "I"
    return "none"


def load_labels():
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


def build_strata():
    labels, wc = load_labels()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    strata = []  # per page: list of (suffix, vtype, radius_percentile)
    for pg in ZPAGES:
        types, toks = json.loads((COORDS / f"{pg}.json").read_text())
        lab_ms = Counter(labels[pg])
        cx = np.mean([t[1] + t[3] / 2 for t in toks])
        cy = np.mean([t[2] + t[4] / 2 for t in toks])
        rows = []
        used = Counter()
        for tok in toks:
            w = types[tok[0]][0]
            if used[w] < lab_ms.get(w, 0):
                used[w] += 1
                x, y = tok[1] + tok[3] / 2, tok[2] + tok[4] / 2
                rows.append((w, math.hypot(x - cx, y - cy)))
        if len(rows) < 10:
            continue
        rads = np.array([r for _, r in rows])
        pct = (rads.argsort().argsort() + 0.5) / len(rads)
        strata.append([(segment(w)[-1], wtype(w), p)
                       for (w, _), p in zip(rows, pct)])
    return strata


def pooled_stat(strata, key_fn, keys):
    """Sum over strata of |inner_share - outer_share| weighted by n,
    per key; returns dict key->signed (outer - inner) pooled share diff
    and a scalar L1 statistic."""
    inner = Counter()
    outer = Counter()
    n_in = n_out = 0
    for st in strata:
        for k, vt, p in st:
            key = key_fn(k, vt)
            if key is None:
                continue
            if p < 0.5:
                inner[key] += 1; n_in += 1
            else:
                outer[key] += 1; n_out += 1
    diffs = {k: outer.get(k, 0) / n_out - inner.get(k, 0) / n_in
             for k in keys}
    return diffs, sum(abs(v) for v in diffs.values())


def shuffle_strata(strata, rng):
    out = []
    for st in strata:
        perm = rng.permutation(len(st))
        out.append([(st[k][0], st[k][1], st[i][2])
                    for i, k in enumerate(perm)])
    return out


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-suffix-radius: stratified test of the radial lead")
    print("=" * 72)

    strata = build_strata()
    n_tot = sum(len(s) for s in strata)
    print(f"[GT] anchors exact: PASS; strata: {len(strata)} pages, "
          f"{n_tot} labels")

    # detectors: planted radial effect + iid
    synth = []
    for _ in range(12):
        st = [("y" if p > 0.5 else "r", "E" if p > 0.5 else "I", p)
              for p in (np.arange(30) + 0.5) / 30]
        synth.append(st)
    d, l1 = pooled_stat(synth, lambda s, v: s, ["y", "r"])
    assert d["y"] > 0.9 and d["r"] < -0.9
    iid = [[(SUFFIXES[rng.integers(6)], "E", p)
            for p in (np.arange(30) + 0.5) / 30] for _ in range(12)]
    _, l1_iid = pooled_stat(iid, lambda s, v: s, SUFFIXES)
    print(f"[GT] detectors: planted radial d(y)={d['y']:+.2f} "
          f"d(r)={d['r']:+.2f}; iid L1={l1_iid:.3f} PASS")

    # ================================================================ S1
    print("\n" + "-" * 72)
    print("S1  STRATIFIED SUFFIX x HALF (within-page median split)")
    key_suf = lambda s, v: s if s in SUFFIXES else None
    obs_d, obs_l1 = pooled_stat(strata, key_suf, SUFFIXES)
    null_l1, null_d = [], defaultdict(list)
    for _ in range(N_PERM):
        sh = shuffle_strata(strata, rng)
        dd, ll = pooled_stat(sh, key_suf, SUFFIXES)
        null_l1.append(ll)
        for k, v in dd.items():
            null_d[k].append(v)
    null_l1 = np.array(null_l1)
    p_l1 = float((null_l1 >= obs_l1).mean())
    print(f"   pooled L1 statistic: obs={obs_l1:.4f}  "
          f"null={null_l1.mean():.4f}±{null_l1.std():.4f}  "
          f"p_perm={p_l1:.4f}")
    print(f"   per-suffix (outer share - inner share), permutation z:")
    for k in SUFFIXES:
        nd = np.array(null_d[k])
        z = (obs_d[k] - nd.mean()) / nd.std()
        print(f"      {k}: {obs_d[k]:+.4f}  z={z:+.1f}")

    # ================================================================ S2
    print("\n" + "-" * 72)
    print("S2  CROSS-PAGE CONSISTENCY (direction of the y-effect)")
    signs = []
    for st in strata:
        yi = [1 if s == "y" else 0 for s, _, p in st if p < 0.5]
        yo = [1 if s == "y" else 0 for s, _, p in st if p >= 0.5]
        if yi and yo:
            signs.append(np.mean(yo) - np.mean(yi))
    pos = sum(1 for s in signs if s > 0)
    from math import comb
    n = len(signs)
    p_bin = sum(comb(n, k) for k in range(pos, n + 1)) / 2 ** n
    print(f"   pages with both halves: {n}; outer-y-richer on {pos} "
          f"(binomial one-sided p={p_bin:.3f})")
    print("   per-page y (outer-inner): "
          + "  ".join(f"{s:+.2f}" for s in signs))

    # ================================================================ S3
    print("\n" + "-" * 72)
    print("S3  DOSE-RESPONSE (mean radius percentile per suffix)")
    obs_mean = {}
    for k in SUFFIXES:
        vals = [p for st in strata for s, _, p in st if s == k]
        obs_mean[k] = (np.mean(vals), len(vals))
    null_means = defaultdict(list)
    for _ in range(N_PERM // 5):
        sh = shuffle_strata(strata, rng)
        for k in SUFFIXES:
            vals = [p for st in sh for s, _, p in st if s == k]
            null_means[k].append(np.mean(vals))
    for k in SUFFIXES:
        m, cnt = obs_mean[k]
        nd = np.array(null_means[k])
        z = (m - nd.mean()) / nd.std()
        print(f"   {k}: n={cnt:>3}  mean pct={m:.3f}  z={z:+.1f}")

    # ================================================================ S4
    print("\n" + "-" * 72)
    print("S4  VALUE TYPE x RADIUS (E vs I vs none)")
    key_t = lambda s, v: v
    obs_t, _ = pooled_stat(strata, key_t, ["E", "I", "none"])
    null_t = defaultdict(list)
    for _ in range(N_PERM):
        sh = shuffle_strata(strata, rng)
        dd, _ = pooled_stat(sh, key_t, ["E", "I", "none"])
        for k, v in dd.items():
            null_t[k].append(v)
    for k in ("E", "I", "none"):
        nd = np.array(null_t[k])
        z = (obs_t[k] - nd.mean()) / nd.std()
        print(f"   {k:>5}: (outer-inner)={obs_t[k]:+.4f}  z={z:+.1f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED: lead REAL if S1 p<0.01 AND S2 majority-")
    print("consistent; S4 positive ties label morphology to the E/I type")
    print("system along the radial/iconographic axis.")
    print("=" * 72)


if __name__ == "__main__":
    main()

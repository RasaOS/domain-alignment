#!/usr/bin/env python3
"""
voynich-sign-structure — do the rings carry astrological substructure?

voynich-zodiac-roster killed the civil-calendar reading and found
generative naming (stem x closer-suffix {l,m,r,s,y,d}). The sign-based
astrological reading (degree personifications / monomoiriai) predicts
INTERNAL structure per ring, sign-specific rather than cross-ring:

ZS1 DECANS (3 x 10 degrees). Labels within the same third of a ring
    should agree in suffix more than labels across thirds.
ZS2 PLANETARY 7-CYCLE. If the suffix encodes the degree's planetary
    ruler cycling in Chaldean order, suffix agreement should peak at
    lag 7 around the ring.
ZS3 TERMS (about 5 unequal planet-ruled blocks per sign). Constant-
    suffix RUNS around a ring should be longer / fewer than shuffled
    (block structure), with sign-specific lengths.

Pre-registered readings: any positive (z>3 vs shuffle null with the
synthetic detector validated) -> the suffix system is positional
astrology (decans/planets/terms). All null -> the suffix morphology is
not positional; the attribute-vs-index question stays open. Caveat,
stated: transcription order proxies ring order and multi-ring pages
are concatenated, which BLURS positional structure - positives are
strong evidence, nulls are weak evidence.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H), zodiac
($I=Z) label loci, 364 tokens / 12 pages.
Ground truth: anchors exact; detector validation on synthetic rings -
a planted 7-cycle ring must light ZS2, a planted 3-block ring must
light ZS1/ZS3, an iid ring must stay dark.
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
N_PERM = 2000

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


def load_rings():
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


# ------------------------------------------------------------ statistics

def zs1_stat(suf_rings):
    """P(suffix agree | same third) - P(agree | cross third)."""
    same = diff = same_a = diff_a = 0
    for s in suf_rings:
        n = len(s)
        for i in range(n):
            for j in range(i + 1, n):
                agree = s[i] == s[j]
                if int(3 * i / n) == int(3 * j / n):
                    same += 1; same_a += agree
                else:
                    diff += 1; diff_a += agree
    return same_a / same - diff_a / diff


def zs2_stat(suf_rings, lag):
    """P(suffix_i == suffix_{i+lag}) within rings."""
    hits = n = 0
    for s in suf_rings:
        for i in range(len(s) - lag):
            n += 1
            hits += s[i] == s[i + lag]
    return hits / n if n else float("nan")


def zs3_stat(suf_rings):
    """Total number of maximal constant-suffix runs (fewer = blockier)."""
    runs = 0
    for s in suf_rings:
        runs += 1 + sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])
    return runs


def shuffled(suf_rings, rng):
    return [[s[k] for k in rng.permutation(len(s))] for s in suf_rings]


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-sign-structure: ZS1 decans | ZS2 7-cycle | ZS3 terms")
    print("=" * 72)

    rings, wc = load_rings()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    suf_rings = [[suffix(w) for w in ws] for ws in rings.values()]
    ring_names = list(rings.keys())
    print(f"[GT] anchors exact: PASS; {len(suf_rings)} rings, "
          f"{sum(len(s) for s in suf_rings)} labels")

    # ---- detector validation on synthetic rings
    plan = list("abcdefg")
    syn7 = [[plan[i % 7] for i in range(30)] for _ in range(12)]
    z7 = zs2_stat(syn7, 7)
    z6 = zs2_stat(syn7, 6)
    blocks = [["x"] * 10 + ["y"] * 10 + ["z"] * 10 for _ in range(12)]
    b1 = zs1_stat(blocks)
    iid = [[plan[rng.integers(7)] for _ in range(30)] for _ in range(12)]
    i1, i7 = zs1_stat(iid), zs2_stat(iid, 7)
    ok = z7 == 1.0 and z6 == 0.0 and b1 > 0.5 and abs(i1) < 0.1 and \
        abs(i7 - 1 / 7) < 0.08
    print(f"[GT] detectors: planted 7-cycle lag7={z7:.2f}/lag6={z6:.2f}; "
          f"planted decans ZS1={b1:+.2f}; iid ZS1={i1:+.03f} lag7={i7:.3f} "
          f"{'PASS' if ok else 'FAIL'}")

    # suffix inventory
    inv = Counter(x for s in suf_rings for x in s)
    print(f"\nsuffix inventory: {inv.most_common(10)}")

    # ================================================================ ZS1
    print("\n" + "-" * 72)
    print("ZS1  DECAN BLOCKS (same-third vs cross-third suffix agreement)")
    obs1 = zs1_stat(suf_rings)
    null1 = np.array([zs1_stat(shuffled(suf_rings, rng))
                      for _ in range(N_PERM // 4)])
    z1 = (obs1 - null1.mean()) / null1.std()
    print(f"   obs={obs1:+.4f}  null={null1.mean():+.4f}±{null1.std():.4f}  "
          f"z={z1:+.1f}")

    # ================================================================ ZS2
    print("\n" + "-" * 72)
    print("ZS2  SUFFIX AGREEMENT BY LAG (planetary 7-cycle predicts lag-7 peak)")
    null_band = {}
    for lag in range(1, 11):
        nl = np.array([zs2_stat(shuffled(suf_rings, rng), lag)
                       for _ in range(N_PERM // 10)])
        null_band[lag] = (nl.mean(), nl.std())
    for lag in range(1, 11):
        obs = zs2_stat(suf_rings, lag)
        mu, sd = null_band[lag]
        z = (obs - mu) / sd
        mark = " *" if abs(z) > 3 else ""
        tag = "  <- pre-registered lag" if lag == 7 else ""
        print(f"   lag {lag:>2}: obs={obs:.4f}  null={mu:.4f}±{sd:.4f}  "
              f"z={z:+.1f}{mark}{tag}")

    # ================================================================ ZS3
    print("\n" + "-" * 72)
    print("ZS3  CONSTANT-SUFFIX RUNS (terms predict fewer/longer runs)")
    obs3 = zs3_stat(suf_rings)
    null3 = np.array([zs3_stat(shuffled(suf_rings, rng))
                      for _ in range(N_PERM)])
    z3 = (obs3 - null3.mean()) / null3.std()
    print(f"   total runs: obs={obs3}  null={null3.mean():.1f}±{null3.std():.1f}"
          f"  z={z3:+.1f}  (negative = blockier than chance)")
    # per-ring detail
    print("   per-ring run counts (n labels / n runs / longest run):")
    for name, s in zip(ring_names, suf_rings):
        runs, longest, cur = 1, 1, 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                cur += 1
                longest = max(longest, cur)
            else:
                runs += 1
                cur = 1
        print(f"      {name:<8} {len(s):>3} / {runs:>3} / {longest}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: any |z|>3 positive (with validated")
    print("detectors) -> positional astrology (decans / planets / terms).")
    print("All null -> suffix morphology is not positional; caveat: order")
    print("proxy + ring concatenation blur real structure (nulls are weak).")
    print("=" * 72)


if __name__ == "__main__":
    main()

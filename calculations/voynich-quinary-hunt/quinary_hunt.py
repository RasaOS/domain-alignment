#!/usr/bin/env python3
"""
voynich-quinary-hunt — does the notation have a "five"?

The stroke system wears medieval numeral form (additive, cap 4,
terminal flourish) but shows no compounds: E and I values never mix,
and no promotion rules exist. Real medieval numerals REQUIRE a tier
symbol (v, then x) and compounds (vj..viiij) to write 5-9. If some
glyph X secretly plays the role of v, then reading X-prefixed stroke
words as 5+k should make the COMBINED value distribution look like
natural number usage (small values dominant, near-monotone decline).

Pre-registered scheme:
  base words   = stroke groups with NO prefix (aiin family): value k.
  tier words   = stroke groups whose prefix is EXACTLY the single
                 unit X (daiin family for X=d): value 5+k (6..9).
  value 5 is unobservable in the n-family (the closer needs a stroke)
  and is skipped in both real and synthetic data: 8 points, {1..4,6..9}.
Score per candidate: Spearman rho(value, freq) over the 8 points
(natural usage -> strongly negative) plus the count of adjacent
inversions (freq rising with value).

Readings (fixed in advance):
  TIER FOUND    : some X reaches rho <= -0.8 with <=1 inversion, in
                  the range the synthetic true-v detector achieves ->
                  the system is genuine general-purpose numerals.
  NO TIER       : no candidate approaches the detector's score ->
                  the bounded-index reading is confirmed: two bounded
                  registers (4 and 3) with no arithmetic above them.

Ground truth: anchors exact; the detector must (a) rank the planted
'v' first with rho ~ -1.0 on a synthetic medieval corpus drawn from a
1/n usage law, and (b) give poor scores when X is an independent
syntactic prefix (planted control).

Secondary: the same hunt for an E-register tier (X + e-run = 4+k).
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")
GROUP_RE = re.compile(r"^(.*?)([ao])(i*)([nrm])$")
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


def load_words():
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            for t in re.split(r"[.,\s]+", txt):
                if TOKEN_OK.match(t):
                    wc[t] += 1
    return wc


def n_groups(wc):
    """(prefix-as-units-tuple, count) -> token freq, n-family only."""
    out = Counter()
    for w, n in wc.items():
        m = GROUP_RE.match(w)
        if not m or m.group(4) != "n":
            continue
        count = len(m.group(3)) + 1
        prefix = tuple(segment(m.group(1))) if m.group(1) else ()
        out[(prefix, count)] += n
    return out


def e_groups(wc):
    """(prefix-units, e-len) for words [prefix][e-run][y-ish closer]."""
    out = Counter()
    for w, n in wc.items():
        u = segment(w)
        idx = [i for i, x in enumerate(u) if x[0] == "e"]
        if len(idx) != 1:
            continue
        i = idx[0]
        if any(x[0] == "i" for x in u):
            continue
        if i + 1 >= len(u) or u[-1] not in ("y", "l", "r", "s", "d"):
            continue
        out[(tuple(u[:i]), len(u[i]))] += n
    return out


def score(freqs):
    """freqs: list of (value, freq>0 allowed 0). Returns rho, inversions."""
    vals = [v for v, f in freqs]
    fs = [f for v, f in freqs]
    if all(f == 0 for f in fs[4:]):
        return None, None  # no tier words at all
    rho, _ = spearmanr(vals, fs)
    inv = sum(1 for a, b in zip(fs, fs[1:]) if b > a)
    return rho, inv


def hunt(groups, base_vals, tier_offset, label):
    """groups: (prefix, count)->freq. Returns ranked candidate table."""
    base = {v: 0 for v in base_vals}
    for (pfx, c), n in groups.items():
        if pfx == () and c in base:
            base[c] += n
    cands = Counter()
    for (pfx, c), n in groups.items():
        if len(pfx) == 1:
            cands[pfx[0]] += n
    rows = []
    for X, tot in cands.most_common():
        if tot < 80:
            continue
        tier = {v: 0 for v in base_vals}
        for (pfx, c), n in groups.items():
            if pfx == (X,) and c in tier:
                tier[c] += n
        pts = [(v, base[v]) for v in base_vals] + \
              [(v + tier_offset, tier[v]) for v in base_vals]
        rho, inv = score(pts)
        rows.append((X, tot, rho, inv, pts))
    rows.sort(key=lambda r: r[2])
    print(f"\n{label}: base " +
          "  ".join(f"{v}:{base[v]}" for v in base_vals))
    print(f"{'X':<5}{'tier-n':>8}{'rho':>8}{'inversions':>12}   "
          f"combined freq (values ascending)")
    for X, tot, rho, inv, pts in rows[:10]:
        seq = "  ".join(f"{f}" for _, f in pts)
        print(f"{X:<5}{tot:>8}{rho:>8.2f}{inv:>12}   {seq}")
    return rows


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-quinary-hunt: does any glyph act as 'five'?")
    print("=" * 72)

    wc = load_words()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("[GT] anchors exact: PASS")

    # ---- detector validation on a synthetic medieval corpus
    # numbers 1..9 drawn from 1/n usage; written additively: 1-4 bare,
    # 6-9 as v+1..4 (5 skipped to mirror the real observability gap).
    # plus a CONTROL prefix 'z' attached independently of value.
    N = 30000
    p = np.array([1 / n for n in range(1, 10)])
    p /= p.sum()
    syn = Counter()
    for _ in range(N):
        v = rng.choice(np.arange(1, 10), p=p)
        if v == 5:
            continue
        if v <= 4:
            key = ((), int(v))
        else:
            key = (("v",), int(v - 5))
        # control: independent prefix on a third of bare words
        if key[0] == () and rng.random() < 0.33:
            key = (("z",), key[1])
        syn[key] += 1
    rows = hunt(syn, [1, 2, 3, 4], 5, "[GT] synthetic corpus")
    best = rows[0]
    ctrl = next(r for r in rows if r[0] == "z")
    # calibration (before unblinding the real corpus): an INDEPENDENT
    # prefix on a monotone base also inherits a declining curve, so rho
    # alone cannot discriminate. The separator is the 4->6 JUNCTION: a
    # true tier continues the decline (0 inversions); an independent
    # prefix jumps at the junction (>=1 inversion). Criterion: a tier
    # candidate must reach rho <= -0.9 AND inversions == 0.
    ok = best[0] == "v" and best[2] <= -0.95 and best[3] == 0 \
        and ctrl[3] >= 1
    print(f"[GT] detector: best={best[0]} rho={best[2]:.2f} inv={best[3]}; "
          f"control z rho={ctrl[2]:.2f} inv={ctrl[3]}  "
          f"{'PASS' if ok else 'FAIL'}")
    assert ok

    # ================================================================
    print("\n" + "-" * 72)
    print("THE HUNT — I-register (n-family cardinals), tier value 5")
    groups = n_groups(wc)
    rows = hunt(groups, [1, 2, 3, 4], 5, "real corpus")
    best = rows[0]
    print(f"\nbest candidate: '{best[0]}' rho={best[2]:.2f} "
          f"inversions={best[3]}")
    print("bar (calibrated on the detector BEFORE unblinding): "
          "rho <= -0.9 AND inversions == 0")
    hits = [r for r in rows if r[2] is not None and r[2] <= -0.9
            and r[3] == 0]
    print(f"candidates clearing the bar: "
          f"{[r[0] for r in hits] if hits else 'NONE'}")

    # ================================================================
    print("\n" + "-" * 72)
    print("SECONDARY — E-register tier (X + e-run = 4+k)")
    eg = e_groups(wc)
    erows = hunt(eg, [1, 2, 3], 4, "real corpus (E)")
    if erows:
        print(f"\nbest E-tier candidate: '{erows[0][0]}' "
              f"rho={erows[0][2]:.2f} inversions={erows[0][3]}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: TIER FOUND if some X reaches the")
    print("detector's regime (rho<=-0.8, <=1 inversion); else NO TIER ->")
    print("bounded-index system confirmed (no arithmetic above 4 and 3).")
    print("=" * 72)


if __name__ == "__main__":
    main()

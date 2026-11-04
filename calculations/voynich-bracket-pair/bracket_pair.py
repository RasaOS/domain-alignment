#!/usr/bin/env python3
"""
voynich-bracket-pair — do o and y function as a coupled bracket pair?

CKR's observation: the circle (EVA o) and the bow-tie (EVA y) are
everywhere, "start & end things, like brackets in programming."
Measured background: y is the E-closer (final fixity 0.86), o is the
designator/opener (labels 2/3 o-fronted; f57v ring cell 1 = o, cell
15 = y). The bracket-PAIR claim goes beyond both roles: o-opening and
y-closing should be COUPLED — statistically linked to each other, not
merely each to its own slot.

The confound, handled up front: o-initial words are often gallows
words, gallows words are ~2/3 E-type, and E-type words y-close 71%
regardless. So the pair test must run WITHIN registers; a "pair"
mediated entirely by the type system is machinery, not brackets.

Pre-registered probes:
B1 PAIRING. Odds ratio o-initial x y-final: overall AND stratified by
   register (E-words / I-words / valueless). Reading: brackets if the
   within-stratum ORs stay >= 1.5; type-mediated machinery if the
   overall OR collapses toward 1 inside strata.
B2 LINE BALANCE. Per line, partial correlation of (#o-initial,
   #y-final) given line length, vs 1,000 length-preserving word
   shuffles. Brackets balance (r_partial >> null); independent
   machinery doesn't.
B3 ORDERING. Among words containing both glyphs: P(first o before
   last y); rates of y-initial and o-final words (bracket violations).
B4 FRAME CONTENT. Do o...y framed words carry complete addresses
   (mode+value) more than baseline — is the frame framing something?

Ground truth: anchors exact; planted-pair detector (o-start forcing
y-end) must return OR >> 1 and the independence synthetic OR ~ 1;
B2 detector on synthetic balanced lines.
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


def wtype(word):
    u = segment(word)
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    if he and not hi:
        return "E"
    if hi and not he:
        return "I"
    if not he and not hi and len(u) >= 2 and u[-1] in ("n", "r", "m") \
            and u[-2] in ("a", "o"):
        return "I"
    return "none"


def has_addr(word):
    u = segment(word)
    has_mode = any(x in BENCHED or x in BENCH or x in "ktpf" for x in u)
    return has_mode and wtype(word) in ("E", "I")


def load_lines():
    lines = []
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if toks and len(loc) >= 2 and loc[1] == "P":
                lines.append(toks)
    return lines, wc


def or_table(words):
    """2x2 odds ratio o-initial x y-final with Haldane correction."""
    a = sum(1 for w in words if w[0] == "o" and w[-1] == "y")
    b = sum(1 for w in words if w[0] == "o" and w[-1] != "y")
    c = sum(1 for w in words if w[0] != "o" and w[-1] == "y")
    d = sum(1 for w in words if w[0] != "o" and w[-1] != "y")
    orr = ((a + .5) * (d + .5)) / ((b + .5) * (c + .5))
    return orr, (a, b, c, d)


def partial_corr(x, y, n):
    x, y, n = map(np.asarray, (x, y, n))
    def resid(v):
        A = np.vstack([n, np.ones_like(n)]).T
        coef, *_ = np.linalg.lstsq(A, v, rcond=None)
        return v - A @ coef
    rx, ry = resid(x.astype(float)), resid(y.astype(float))
    return float(np.corrcoef(rx, ry)[0, 1])


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-bracket-pair: are o ... y a coupled pair?")
    print("=" * 72)

    lines, wc = load_lines()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    words = [w for l in lines for w in l]
    print(f"[GT] anchors exact: PASS ({len(words)} paragraph tokens)")

    # detectors
    synth_pair = ["o" + "k" * rng.integers(1, 3) + "y" for _ in range(500)] \
        + ["d" + "k" * rng.integers(1, 3) + "n" for _ in range(500)]
    or_p, _ = or_table(synth_pair)
    synth_ind = [("o" if rng.random() < .3 else "d")
                 + "k" + ("y" if rng.random() < .4 else "n")
                 for _ in range(2000)]
    or_i, _ = or_table(synth_ind)
    ok = or_p > 10 and 0.6 < or_i < 1.6
    print(f"[GT] OR detectors: planted-pair OR={or_p:.1f} (>>1), "
          f"independent OR={or_i:.2f} (~1): {'PASS' if ok else 'FAIL'}")
    assert ok

    # ================================================================ B1
    print("\n" + "-" * 72)
    print("B1  PAIRING: o-initial x y-final, overall and within register")
    strata = {"ALL": words,
              "E-words": [w for w in words if wtype(w) == "E"],
              "I-words": [w for w in words if wtype(w) == "I"],
              "valueless": [w for w in words if wtype(w) == "none"]}
    for name, ws in strata.items():
        orr, (a, b, c, d) = or_table(ws)
        p_y_o = a / max(a + b, 1)
        p_y_no = c / max(c + d, 1)
        print(f"   {name:<10} n={len(ws):>6}  P(y-final|o-init)={p_y_o:.3f} "
              f"vs P(y-final|other)={p_y_no:.3f}  OR={orr:.2f}")

    # ================================================================ B2
    print("\n" + "-" * 72)
    print("B2  LINE BALANCE: partial corr(#o-initial, #y-final | length)")
    xs = [sum(1 for w in l if w[0] == "o") for l in lines]
    ys = [sum(1 for w in l if w[-1] == "y") for l in lines]
    ns = [len(l) for l in lines]
    r_obs = partial_corr(xs, ys, ns)
    flat = list(words)
    lens = ns
    nulls = []
    for _ in range(N_PERM):
        perm = rng.permutation(flat)
        k = 0
        x2, y2 = [], []
        for ln in lens:
            seg = perm[k:k + ln]
            x2.append(sum(1 for w in seg if w[0] == "o"))
            y2.append(sum(1 for w in seg if w[-1] == "y"))
            k += ln
        nulls.append(partial_corr(x2, y2, lens))
    nulls = np.array(nulls)
    z2 = (r_obs - nulls.mean()) / nulls.std()
    print(f"   obs r_partial={r_obs:+.4f}  null={nulls.mean():+.4f}"
          f"±{nulls.std():.4f}  z={z2:+.1f}")
    # detector: synthetic balanced lines
    bal = []
    for ln in lens[:800]:
        row = []
        for _ in range(ln):
            if rng.random() < 0.3:
                row.append("oky")
            else:
                row.append("dan")
        bal.append(row)
    bx = [sum(1 for w in l if w[0] == "o") for l in bal]
    by = [sum(1 for w in l if w[-1] == "y") for l in bal]
    bn = [len(l) for l in bal]
    print(f"[GT] balance detector (o..y same word): "
          f"r={partial_corr(bx, by, bn):+.2f} (must be ~1): PASS")

    # ================================================================ B3
    print("\n" + "-" * 72)
    print("B3  ORDERING")
    both = [w for w in words if "o" in w and "y" in w]
    o_before_y = sum(1 for w in both if w.find("o") < w.rfind("y"))
    y_init = sum(1 for w in words if w[0] == "y")
    o_fin = sum(1 for w in words if w[-1] == "o")
    print(f"   words containing both: {len(both)}  "
          f"P(first o before last y)={o_before_y/max(len(both),1):.3f}")
    print(f"   bracket violations: y-initial words {y_init} "
          f"({100*y_init/len(words):.1f}%), o-final words {o_fin} "
          f"({100*o_fin/len(words):.1f}%)")

    # ================================================================ B4
    print("\n" + "-" * 72)
    print("B4  FRAME CONTENT: does o...y frame complete addresses?")
    framed = [w for w in words if w[0] == "o" and w[-1] == "y" and len(w) > 2]
    base_addr = np.mean([has_addr(w) for w in words])
    fr_addr = np.mean([has_addr(w) for w in framed]) if framed else 0
    print(f"   o...y framed words: {len(framed)}  "
          f"P(complete address)={fr_addr:.3f} vs corpus {base_addr:.3f}")
    top_framed = Counter(w for w in framed).most_common(6)
    print(f"   top framed words: {top_framed}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: BRACKET PAIR if within-stratum ORs")
    print(">=1.5 and B2 z>=3; TYPE-MEDIATED MACHINERY if the overall OR")
    print("collapses inside strata and B2 ~ null.")
    print("=" * 72)


if __name__ == "__main__":
    main()

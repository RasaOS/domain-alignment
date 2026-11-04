#!/usr/bin/env python3
"""
voynich-address-frequencies — do the addresses profile like an alphabet?

voynich-index-structure reconstructed a mode-gated address inventory:
~26 addresses carry 95% of addressed traffic — alphabet-sized. The
obvious (and now earned) question: under the words-as-letters cipher
hypothesis (each word encodes one plaintext letter via its address),
the address stream should carry a period language's letter statistics.

Symbolization: EVERY word maps to (marker, q, register, slot) — with
register 'none' for valueless words — so the whole token stream is
symbolized, not just value-words. Comparison targets: Latin (Vulgate)
and Italian letter statistics derived from real corpora
(reference-stats.json; provenance + sha256 inside).

Pre-registered criteria — the address system is SUBSTITUTION-
COMPATIBLE with language L only if ALL THREE hold:
  C1 sorted-profile fit: total-variation distance between the sorted
     top-21 renormalized frequency curves <= 1.5x the Latin-Italian
     inter-language distance (the within-family scale);
  C2 unigram entropy within 0.3 bits of L's letter entropy;
  C3 lag-1 repeat rate within 2x of L's geminate rate.
Any criterion failing -> INCOMPATIBLE with L. Baselines printed:
Latin-vs-Italian, each vs Zipf(s=1) and uniform, so the distances
have a scale.

Ground truth: anchors exact; entropy/TV identities; reference stats
sanity (Latin top letters are the Vulgate's e,i,t,u,a,s).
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
K = 21  # compared symbols: Italian's effective alphabet size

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


def word_addr(w):
    u = segment(w)
    has_gb = any(x in BENCHED for x in u)
    has_g = any(x in "ktpf" for x in u)
    has_b = any(x in BENCH for x in u)
    marker = ("GB" if has_gb else "B+G" if (has_g and has_b)
              else "G" if has_g else "B" if has_b else "none")
    q = "q" in w
    m = GROUP_RE.match(w)
    e_runs = [len(x) for x in u if x[0] == "e"]
    if m and m.group(4) in "nrm" and not e_runs:
        return (marker, q, "I", min(len(m.group(3)) + 1, 5))
    if e_runs and not any(x[0] == "i" for x in u):
        return (marker, q, "E", min(e_runs[0], 4))
    return (marker, q, "0", 0)


def load_stream():
    stream, wc = [], Counter()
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
            if len(loc) >= 2 and loc[1] == "P":
                stream.extend(word_addr(t) for t in toks)
    return stream, wc


def H(counts):
    n = sum(counts)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def sorted_profile(counter, k):
    v = np.array(sorted(counter.values(), reverse=True)[:k], float)
    return v / v.sum()


def tv(p, q):
    k = min(len(p), len(q))
    return 0.5 * float(np.abs(p[:k] - q[:k]).sum())


def cond_H(stream):
    big = defaultdict(Counter)
    for a, b in zip(stream, stream[1:]):
        big[a][b] += 1
    n = len(stream) - 1
    h = 0.0
    for a, row in big.items():
        tot = sum(row.values())
        h += (tot / n) * H(list(row.values()))
    return h


def main():
    print("=" * 72)
    print("voynich-address-frequencies: addresses vs period alphabets")
    print("=" * 72)

    ref = json.loads((HERE / "reference-stats.json").read_text())
    lat, ita = ref["latin"], ref["italian"]
    top_lat = sorted(lat["unigram"], key=lat["unigram"].get, reverse=True)[:6]
    assert top_lat == list("eituas"), top_lat
    assert abs(H([1, 1, 1, 1]) - 2.0) < 1e-12
    stream, wc = load_stream()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] anchors + entropy identity + Latin sanity (e,i,t,u,a,s): PASS")
    print(f"address stream: {len(stream)} symbolized tokens "
          f"({len(set(stream))} distinct addresses)")

    ac = Counter(stream)
    print(f"top addresses: " + "  ".join(
        f"{'-'.join(str(x) for x in a)}:{n}" for a, n in ac.most_common(6)))

    # profiles
    p_addr = sorted_profile(ac, K)
    p_lat = sorted_profile(Counter(lat["unigram"]), K)
    p_ita = sorted_profile(Counter(ita["unigram"]), K)
    zipf = np.array([1 / r for r in range(1, K + 1)])
    zipf /= zipf.sum()
    unif = np.ones(K) / K

    d_li = tv(p_lat, p_ita)
    print(f"\nC1  SORTED-PROFILE DISTANCES (top-{K}, renormalized, TV)")
    print(f"   Latin vs Italian (scale):   {d_li:.4f}")
    print(f"   addresses vs Latin:         {tv(p_addr, p_lat):.4f}")
    print(f"   addresses vs Italian:       {tv(p_addr, p_ita):.4f}")
    print(f"   addresses vs Zipf(1):       {tv(p_addr, zipf):.4f}")
    print(f"   addresses vs uniform:       {tv(p_addr, unif):.4f}")
    print(f"   Latin vs Zipf / uniform:    {tv(p_lat, zipf):.4f} / "
          f"{tv(p_lat, unif):.4f}")
    print(f"   bar: <= 1.5 x {d_li:.4f} = {1.5*d_li:.4f}")
    print(f"   profile head: addr {np.round(p_addr[:6],3)}")
    print(f"                 lat  {np.round(p_lat[:6],3)}")
    print(f"                 ita  {np.round(p_ita[:6],3)}")

    # entropies
    h_addr = H(list(ac.values()))
    h_lat = H(list(lat["unigram"].values()))
    h_ita = H(list(ita["unigram"].values()))
    print(f"\nC2  UNIGRAM ENTROPY (bits)")
    print(f"   addresses {h_addr:.3f} | Latin {h_lat:.3f} | "
          f"Italian {h_ita:.3f}   (bar: within 0.3)")

    # conditional + repeats
    hc_addr = cond_H(stream)
    rep_addr = np.mean([a == b for a, b in zip(stream, stream[1:])])
    print(f"\nC3  SEQUENCE BEHAVIOUR")
    print(f"   repeat rate: addresses {rep_addr:.4f} | Latin "
          f"{lat['repeat_rate']:.4f} | Italian {ita['repeat_rate']:.4f}"
          f"   (bar: within 2x)")
    print(f"   H(next|prev): addresses {hc_addr:.3f} | Latin "
          f"{lat['h_cond']:.3f} | Italian {ita['h_cond']:.3f}   (reported)")

    print(f"\nVERDICTS (pre-registered: all three criteria must hold)")
    for name, p_l, h_l, r_l in (("Latin", p_lat, h_lat, lat["repeat_rate"]),
                                ("Italian", p_ita, h_ita, ita["repeat_rate"])):
        c1 = tv(p_addr, p_l) <= 1.5 * d_li
        c2 = abs(h_addr - h_l) <= 0.3
        c3 = (rep_addr <= 2 * r_l) and (rep_addr >= r_l / 2)
        verdict = "SUBSTITUTION-COMPATIBLE" if (c1 and c2 and c3) \
            else "INCOMPATIBLE"
        print(f"   {name}: C1={'pass' if c1 else 'FAIL'} "
              f"C2={'pass' if c2 else 'FAIL'} "
              f"C3={'pass' if c3 else 'FAIL'}  -> {verdict}")

    print("\n" + "=" * 72)
    print("Reading: compatibility would license the words-as-letters")
    print("hypothesis for deeper attack; incompatibility closes simple")
    print("substitution at the address level (homophones/nulls excluded")
    print("by construction are noted in the record).")
    print("=" * 72)


if __name__ == "__main__":
    main()

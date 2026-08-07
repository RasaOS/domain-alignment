#!/usr/bin/env python3
"""
voynich-homophone-merge — the guarded attack, run as pre-registered.

voynich-address-frequencies found the homophonic signature (symbol
surplus, language-like head, weak bigrams) and pre-registered the
discipline for any merge attempt: fit on half the corpus, validate
BLIND on the other half, criteria frozen first — because an
unconstrained 78->21 merge search will always "find" language by
overfitting.

Pipeline (all choices declared here, before any real result is seen):
  1. SPLIT. Pages hash-split into fit-half A and validation-half B.
  2. SEARCH (on A only). Greedy agglomeration of the 78 addresses
     into 21 classes by CONTEXT SIMILARITY: repeatedly merge the two
     classes with minimal Jensen-Shannon divergence between their
     (left+right neighbour) class-context profiles. The search never
     touches the validation metric (bigram MI) nor half B.
  3. VALIDATE (on B, once, after the merge is frozen). Bigram mutual
     information MI_B of the merged class stream; conditional entropy;
     sorted unigram TV vs Latin letters; repeat rate.
  4. CONTROLS.
     - POWER: a planted homophonic cipher — Latin-like letter stream
       (bigram Markov chain from the committed latin-bigrams.json,
       same length as the real stream) masked through 78 homophone
       symbols — must come back detected (large validated MI gain);
       otherwise the pipeline has no power at this corpus size and NO
       verdict on the real data is possible.
     - FLOOR: the identical pipeline on the real corpus with words
       shuffled within lines (kills sequential structure, keeps all
       else); its validated MI is what the search can conjure from
       nothing.

Pre-registered verdict (all criteria on half B):
  HOMOPHONIC-LANGUAGE SUPPORTED only if ALL hold:
    C1  MI_B(real merged) - MI_B(shuffle merged) >= 0.20 bits
        (scale: Latin letters carry H1-Hcond ~ 0.47 bits of bigram MI)
    C2  merged conditional entropy in [3.0, 4.0] bits (Latin ~3.5)
    C3  merged sorted-unigram TV vs Latin <= 0.10
    C4  merged repeat rate <= 0.10
  Anything else -> NOT SUPPORTED (and if the power check fails, the
  result is NO VERDICT, not a null).

Data: sibling topic's LSI 1.6e6 interlinear; latin-bigrams.json
(Vulgate, sha256 inside).
Ground truth: anchors exact; MI identities; the POWER control is
itself the pipeline's ground truth.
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
RNG_SEED = 360
K_TARGET = 21

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s")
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


def load_lines():
    lines, cur = [], None
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur = pm.group(1)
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
                lines.append((cur, [word_addr(t) for t in toks]))
    return lines, wc


# --------------------------------------------------------------- stats

def bigram_counts(streams, sym_of):
    C = Counter()
    for s in streams:
        cs = [sym_of(a) for a in s]
        for a, b in zip(cs, cs[1:]):
            C[(a, b)] += 1
    return C


def mi_of(C):
    n = sum(C.values())
    left, right = Counter(), Counter()
    for (a, b), k in C.items():
        left[a] += k
        right[b] += k
    mi = 0.0
    for (a, b), k in C.items():
        p = k / n
        mi += p * math.log2(p / (left[a] / n * right[b] / n))
    return mi


def hcond_of(C):
    n = sum(C.values())
    left = Counter()
    for (a, b), k in C.items():
        left[a] += k
    h = 0.0
    for a in left:
        row = {b: k for (x, b), k in C.items() if x == a}
        tot = sum(row.values())
        h += (tot / n) * -sum((k / tot) * math.log2(k / tot)
                              for k in row.values())
    return h


def jsd(p, q):
    keys = set(p) | set(q)
    P = np.array([p.get(k, 0) for k in keys], float)
    Q = np.array([q.get(k, 0) for k in keys], float)
    P, Q = P / P.sum(), Q / Q.sum()
    M = (P + Q) / 2

    def kl(a, b):
        m = a > 0
        return float((a[m] * np.log2(a[m] / b[m])).sum())
    return 0.5 * kl(P, M) + 0.5 * kl(Q, M)


# --------------------------------------------------------------- search

def context_merge(streams_A, k_target):
    """Greedy JSD context agglomeration on half A. Returns dict
    address -> class id."""
    syms = sorted({a for s in streams_A for a in s})
    cls = {a: i for i, a in enumerate(syms)}

    def profiles():
        prof = defaultdict(Counter)
        for s in streams_A:
            cs = [cls[a] for a in s]
            for i, c in enumerate(cs):
                if i > 0:
                    prof[c]["L%d" % cs[i - 1]] += 1
                if i + 1 < len(cs):
                    prof[c]["R%d" % cs[i + 1]] += 1
        return prof
    while len(set(cls.values())) > k_target:
        prof = profiles()
        ids = sorted(set(cls.values()))
        best, pair = None, None
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                d = jsd(prof[ids[i]], prof[ids[j]])
                if best is None or d < best:
                    best, pair = d, (ids[i], ids[j])
        a, b = pair
        for k in cls:
            if cls[k] == b:
                cls[k] = a
    remap = {c: i for i, c in enumerate(sorted(set(cls.values())))}
    return {k: remap[v] for k, v in cls.items()}


def run_pipeline(lines, rng, label):
    """Split, search on A, validate on B. Returns validated stats."""
    A = [s for pg, s in lines if hash(pg) % 2 == 0]
    B = [s for pg, s in lines if hash(pg) % 2 == 1]
    merge = context_merge(A, K_TARGET)
    sym = lambda a: merge.get(a, -1)
    CB = bigram_counts(B, sym)
    mi = mi_of(CB)
    hc = hcond_of(CB)
    uni = Counter()
    for (a, b), k in CB.items():
        uni[a] += k
    rep = sum(k for (a, b), k in CB.items() if a == b) / sum(CB.values())
    print(f"   {label:<18} MI_B={mi:.3f}  Hcond_B={hc:.3f}  "
          f"repeat_B={rep:.4f}  classes={len(set(merge.values()))}")
    return dict(mi=mi, hc=hc, uni=uni, rep=rep, merge=merge)


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-homophone-merge: the guarded split-half attack")
    print("=" * 72)

    lines, wc = load_lines()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] anchors exact: PASS; {len(lines)} lines, "
          f"{sum(len(s) for s, in [(x,) for _, x in lines])} tokens")

    # MI identities
    Cid = Counter({("x", "x"): 50, ("y", "y"): 50})
    assert abs(mi_of(Cid) - 1.0) < 1e-9
    Cind = Counter({("x", "x"): 25, ("x", "y"): 25,
                    ("y", "x"): 25, ("y", "y"): 25})
    assert abs(mi_of(Cind)) < 1e-9
    print("[GT] MI identities: PASS")

    # Latin reference scales
    ref = json.loads((HERE / "latin-bigrams.json").read_text())
    CL = Counter({(k[0], k[1]): v for k, v in ref["bigrams"].items()})
    mi_lat, hc_lat = mi_of(CL), hcond_of(CL)
    uni_lat = Counter()
    for (a, b), k in CL.items():
        uni_lat[a] += k
    print(f"Latin letter scale: MI={mi_lat:.3f} bits  Hcond={hc_lat:.3f}")

    # ---------------------------------------------------------- POWER
    print("\nPOWER CONTROL — planted homophonic cipher of Latin-chain text")
    n_tok = sum(len(s) for _, s in lines)
    letters = sorted(uni_lat)
    lw = np.array([uni_lat[l] for l in letters], float)
    lw /= lw.sum()
    trans = {}
    for a in letters:
        row = {b: CL.get((a, b), 0) + 0.1 for b in letters}
        tot = sum(row.values())
        trans[a] = (letters, np.array([row[b] / tot for b in letters]))
    # homophone mask: 78 symbols allocated by letter frequency
    alloc = np.maximum(1, np.round(lw * 78).astype(int))
    while alloc.sum() > 78:
        alloc[np.argmax(alloc)] -= 1
    while alloc.sum() < 78:
        alloc[np.argmin(alloc)] += 1
    homos = {}
    sid = 0
    for l, na in zip(letters, alloc):
        homos[l] = list(range(sid, sid + na))
        sid += na
    # generate on the real line scaffold
    planted = []
    state = letters[int(rng.choice(len(letters), p=lw))]
    for pg, s in lines:
        row = []
        for _ in s:
            ks, ps = trans[state]
            state = ks[int(rng.choice(len(ks), p=ps))]
            row.append(("H", False, "P", homos[state][int(
                rng.integers(len(homos[state])))]))
        planted.append((pg, row))
    res_p = run_pipeline(planted, rng, "planted cipher:")

    # shuffled floor for the planted corpus
    pl_sh = []
    for pg, s in planted:
        idx = rng.permutation(len(s))
        pl_sh.append((pg, [s[i] for i in idx]))
    res_ps = run_pipeline(pl_sh, rng, "planted shuffled:")
    power = res_p["mi"] - res_ps["mi"]
    print(f"   POWER = {power:.3f} bits recovered through the mask "
          f"(need >= 0.20 to proceed): "
          f"{'PASS' if power >= 0.20 else 'FAIL - NO VERDICT POSSIBLE'}")

    # ---------------------------------------------------------- REAL
    print("\nTHE REAL CORPUS")
    res_r = run_pipeline(lines, rng, "real:")
    sh_lines = []
    for pg, s in lines:
        idx = rng.permutation(len(s))
        sh_lines.append((pg, [s[i] for i in idx]))
    res_s = run_pipeline(sh_lines, rng, "real shuffled:")
    gain = res_r["mi"] - res_s["mi"]

    # unigram TV vs Latin (sorted, top-21)
    def sortprof(c, k=21):
        v = np.array(sorted(c.values(), reverse=True)[:k], float)
        return v / v.sum()
    tv = 0.5 * float(np.abs(sortprof(res_r["uni"]) -
                            sortprof(uni_lat)).sum())

    print("\n" + "-" * 72)
    print("PRE-REGISTERED VERDICT (all on validation half B)")
    c1 = gain >= 0.20
    c2 = 3.0 <= res_r["hc"] <= 4.0
    c3 = tv <= 0.10
    c4 = res_r["rep"] <= 0.10
    print(f"   C1 MI gain over shuffle: {gain:+.3f} bits "
          f"(bar >=0.20, Latin scale {mi_lat:.2f}) "
          f"{'pass' if c1 else 'FAIL'}")
    print(f"   C2 Hcond in [3.0,4.0]: {res_r['hc']:.3f} "
          f"{'pass' if c2 else 'FAIL'}")
    print(f"   C3 unigram TV vs Latin <=0.10: {tv:.3f} "
          f"{'pass' if c3 else 'FAIL'}")
    print(f"   C4 repeat rate <=0.10: {res_r['rep']:.4f} "
          f"{'pass' if c4 else 'FAIL'}")
    if power < 0.20:
        verdict = "NO VERDICT (power check failed)"
    elif c1 and c2 and c3 and c4:
        verdict = "HOMOPHONIC-LANGUAGE SUPPORTED"
    else:
        verdict = "NOT SUPPORTED"
    print(f"\n   VERDICT: {verdict}")
    print("=" * 72)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
voynich-lateral-closers — is {l, s} (+ shared r, + the y-seal) a second,
parallel typed-closure system?

Background (measured): the emission trio n/r/m is a typed closure
system with handoff syntax (emission-syntax topic: E1b z=+38.7). But
the corpus has a SECOND word-final set: l and s close thousands of
words (ol, chol, dal, qokal; s, os, ches...), r closes both systems
(or/ar are I-keys; chor-type words too), y seals the E-register — and
the zodiac roster found name paradigms built exactly on stem x
{l,m,r,s,y,d}. Question: do the lateral finals {y,l,s,r} form a
parallel closure system — typed, count-co-selecting, layout-dutied,
and continuation-selecting like the emission trio — or are l/s mere
trailing letters?

Pre-registered probes:
L1 TYPING. Final-unit x register (E/I/none) contingency for words
   ending in {y,l,s,r}: Cramér's V + per-closer register profile.
   (n/m are I-locked, y E-heavy; where do l and s sit?)
L2 COUNT CO-SELECTION. Among E-words ending {y,l,s,r}: max e-run
   length (1..3) x final unit — the parallel of n@count-3 / r@count-1.
   Cramér's V + per-closer count profile vs 1,000 label shuffles.
L3 LAYOUT DUTY. Line-final and line-initial enrichment per closer
   (the m parallel: m is 5.8x line-final).
L4 HANDOFF. MI(prev final in {y,l,s,r}; next-word feature), stratified
   by position x prev-register (so register composition cannot carry
   it), vs 1,000 within-stratum shuffles. Primary feature: next first
   unit (top-12 + OTH); secondary: marker, register, q-start.
L5 MINIMAL PAIRS (decisive for the letter itself). Families = words
   identical except the final glyph in {y,l,s,r} (ol/or, chol/chor,
   dal/dar/day, qokal/qokar...). >=2 variants x >=8 pairs; pooled
   MI(final; next-first-unit | family x position) vs shuffles.

Pre-registered readings (fixed before the real run):
  PARALLEL SYSTEM   if L1 V >= 0.15 AND L4 z >= 3 — the lateral finals
                    are typed and steer the continuation.
  ...WITH LETTER-LEVEL SYNTAX if additionally L5 z >= 2.
  TRAILING LETTERS  if L1 V < 0.15 and L4 z < 3.

Ground truth: Takahashi anchors exact (863/469/211); planted-handoff
detector through the exact L4/L5 machinery must fire and its
independence twin stay quiet BEFORE the real data is unblinded.
"""

import gzip
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360
N_PERM = 1000
LATERAL = ("y", "l", "s", "r")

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


def marker(word):
    u = segment(word)
    if any(x in BENCHED for x in u):
        return "GB"
    hb = any(x in BENCH for x in u)
    hg = any(x in ("k", "t", "p", "f") for x in u)
    if hb and hg:
        return "B+G"
    if hb:
        return "B"
    if hg:
        return "G"
    return "none"


def final_unit(word):
    return segment(word)[-1]


def posbucket(i, n):
    if i == 0:
        return "L0"
    if i == 1:
        return "L1"
    if i == n - 2:
        return "PEN"
    return "MID"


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


# ---------------------------------------------------------------- stats core
def code(vals):
    uniq = sorted(set(vals))
    m = {v: i for i, v in enumerate(uniq)}
    return np.array([m[v] for v in vals], dtype=np.int64), len(uniq)


def mi_from_codes(L, nl, F, nf):
    joint = np.bincount(L * nf + F, minlength=nl * nf).reshape(nl, nf).astype(float)
    N = joint.sum()
    if N == 0:
        return 0.0
    p = joint / N
    pl = p.sum(1, keepdims=True)
    pf = p.sum(0, keepdims=True)
    prod = pl @ pf
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / prod[nz])).sum())


def strat_mi(strata, labels, feats, rng, nperm=N_PERM):
    S, _ = code(strata)
    L, nl = code(labels)
    F, nf = code(feats)
    N = len(L)
    idxs = [np.where(S == s)[0] for s in np.unique(S)]

    def total(Larr):
        tot = 0.0
        for idx in idxs:
            tot += len(idx) / N * mi_from_codes(Larr[idx], nl, F[idx], nf)
        return tot

    obs = total(L)
    nulls = np.empty(nperm)
    for k in range(nperm):
        Lp = L.copy()
        for idx in idxs:
            Lp[idx] = L[idx][rng.permutation(len(idx))]
        nulls[k] = total(Lp)
    z = (obs - nulls.mean()) / max(nulls.std(), 1e-12)
    p_perm = (1 + (nulls >= obs).sum()) / (1 + nperm)
    return obs, nulls.mean(), nulls.std(), z, p_perm


def cramers_v(xs, ys):
    X, nx = code(xs)
    Y, ny = code(ys)
    joint = np.bincount(X * ny + Y, minlength=nx * ny).reshape(nx, ny).astype(float)
    N = joint.sum()
    exp = joint.sum(1, keepdims=True) @ joint.sum(0, keepdims=True) / N
    chi2 = ((joint - exp) ** 2 / np.where(exp > 0, exp, 1)).sum()
    return float(np.sqrt(chi2 / (N * (min(nx, ny) - 1))))


# ---------------------------------------------------------------- pairs
def build_pairs(lines):
    """(posbucket, prev_register, final, next_word, prev_word)."""
    out = []
    for l in lines:
        n = len(l)
        for i in range(n - 1):
            prev = l[i]
            f = final_unit(prev)
            if f not in LATERAL:
                continue
            out.append((posbucket(i, n), wtype(prev), f, l[i + 1], prev))
    return out


def bucket_first_units(next_words, top_k=12, vocab=None):
    firsts = [segment(nw)[0] for nw in next_words]
    if vocab is None:
        vocab = set(u for u, _ in Counter(firsts).most_common(top_k))
    return [f if f in vocab else "OTH" for f in firsts], vocab


# ---------------------------------------------------------------- detectors
def detectors(rng):
    # L4 machinery: planted handoff (next depends on prev final) + twin
    for dep in (True, False):
        strata, labels, feats = [], [], []
        for _ in range(4000):
            s = ("MID", "L0")[int(rng.random() < .25)]
            cl = LATERAL[int(rng.integers(0, 4))]
            if dep:
                p = {"y": .7, "l": .1, "s": .4, "r": .4}[cl]
            else:
                p = .4
            strata.append(s + "|E")
            labels.append(cl)
            feats.append("q" if rng.random() < p else "ch")
        obs, mu, sd, z, _ = strat_mi(strata, labels, feats, rng)
        ok = (z > 5) if dep else (abs(z) < 3)
        print(f"[GT] L4 detector ({'planted' if dep else 'independent'}): "
              f"MI={obs:.4f} null={mu:.4f} z={z:+.1f}: "
              f"{'PASS' if ok else 'FAIL'}")
        assert ok
    # L5 machinery: minimal-pair families
    for dep in (True, False):
        strata, labels, feats = [], [], []
        for fam in range(5):
            for _ in range(50):
                for cl in ("l", "r"):
                    p = (.65 if cl == "l" else .2) if dep else .4
                    strata.append(f"fam{fam}|MID")
                    labels.append(cl)
                    feats.append("ok" if rng.random() < p else "da")
        obs, mu, sd, z, _ = strat_mi(strata, labels, feats, rng)
        ok = (z > 5) if dep else (abs(z) < 3)
        print(f"[GT] L5 detector ({'planted' if dep else 'independent'}): "
              f"MI={obs:.4f} null={mu:.4f} z={z:+.1f}: "
              f"{'PASS' if ok else 'FAIL'}")
        assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-lateral-closers: is {y,l,s,r} a second closure system?")
    print("=" * 72)

    lines, wc = load_lines()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    words = [w for l in lines for w in l]
    print(f"[GT] anchors exact: PASS ({len(words)} paragraph tokens)")
    detectors(rng)

    # ============================================================== L1
    print("\n" + "-" * 72)
    print("L1  TYPING: final unit x register (words ending y/l/s/r)")
    lw = [(final_unit(w), wtype(w)) for w in words if final_unit(w) in LATERAL]
    v1 = cramers_v([a for a, _ in lw], [b for _, b in lw])
    print(f"   {len(lw)} lateral-final tokens "
          f"({100*len(lw)/len(words):.1f}% of corpus)   Cramér's V={v1:.3f}")
    print(f"   {'final':<7}{'n':>7}{'P(E)':>8}{'P(I)':>8}{'P(none)':>9}"
          f"   fixity   top words")
    for cl in LATERAL:
        sub = [b for a, b in lw if a == cl]
        nn = len(sub)
        pres = sum(1 for w in words if cl in [u for u in segment(w)])
        fin = sum(1 for w in words if final_unit(w) == cl)
        fx = fin / max(pres, 1)
        top = ", ".join(w for w, _ in Counter(
            w for w in words if final_unit(w) == cl).most_common(3))
        print(f"   {cl:<7}{nn:>7}{sub.count('E')/nn:>8.3f}"
              f"{sub.count('I')/nn:>8.3f}{sub.count('none')/nn:>9.3f}"
              f"{fx:>9.3f}   {top}")

    # ============================================================== L2
    print("\n" + "-" * 72)
    print("L2  COUNT CO-SELECTION: max e-run length x final (E-words)")
    ew = []
    for w in words:
        if wtype(w) == "E" and final_unit(w) in LATERAL:
            runs = [len(u) for u in segment(w) if u[0] == "e"]
            ew.append((final_unit(w), min(max(runs), 3)))
    v2 = cramers_v([a for a, _ in ew], [str(b) for _, b in ew])
    nulls = []
    labs = [a for a, _ in ew]
    cnts = [str(b) for _, b in ew]
    for _ in range(N_PERM):
        perm = rng.permutation(labs)
        nulls.append(cramers_v(list(perm), cnts))
    nulls = np.array(nulls)
    z2 = (v2 - nulls.mean()) / nulls.std()
    print(f"   {len(ew)} typed E-words   V={v2:.3f} vs null "
          f"{nulls.mean():.3f}±{nulls.std():.3f}  z={z2:+.1f}")
    for cl in LATERAL:
        sub = [b for a, b in ew if a == cl]
        if not sub:
            continue
        nn = len(sub)
        prof = "  ".join(f"e{k}:{sub.count(k)/nn:.2f}" for k in (1, 2, 3))
        print(f"   {cl}: n={nn:<6} {prof}")

    # ============================================================== L3
    print("\n" + "-" * 72)
    print("L3  LAYOUT DUTY: line-final / line-initial enrichment")
    base_fin = sum(1 for l in lines for i, _ in enumerate(l)
                   if i == len(l) - 1) / len(words)
    base_ini = len(lines) / len(words)
    for cl in LATERAL:
        tot = fin = ini = 0
        for l in lines:
            for i, w in enumerate(l):
                if final_unit(w) == cl:
                    tot += 1
                    fin += (i == len(l) - 1)
                    ini += (i == 0)
        print(f"   {cl}: line-final {fin/tot:.3f} ({fin/tot/base_fin:.1f}x)"
              f"   line-initial {ini/tot:.3f} ({ini/tot/base_ini:.1f}x)")

    # ============================================================== L4
    print("\n" + "-" * 72)
    print("L4  HANDOFF: MI(prev final; next feature | position x register)")
    pairs = build_pairs(lines)
    cnt = Counter(f for _, _, f, _, _ in pairs)
    print(f"   pairs: {len(pairs)}  finals: "
          + "  ".join(f"{k}={cnt[k]}" for k in LATERAL))
    strata = [f"{s}|{r}" for s, r, _, _, _ in pairs]
    labels = [f for _, _, f, _, _ in pairs]
    nexts = [nw for _, _, _, nw, _ in pairs]
    fu, vocab = bucket_first_units(nexts)
    l4_z = None
    for name, feats in {
        "first-unit (primary)": fu,
        "marker class": [marker(nw) for nw in nexts],
        "register type": [wtype(nw) for nw in nexts],
        "q-start": [nw[0] == "q" for nw in nexts],
    }.items():
        obs, mu, sd, z, pp = strat_mi(strata, labels, feats, rng)
        if "primary" in name:
            l4_z = z
        print(f"   {name:<22} MI={obs:.4f} null={mu:.4f}±{sd:.4f}  z={z:+.1f}")

    # ============================================================== L5
    print("\n" + "-" * 72)
    print("L5  MINIMAL PAIRS: same word, different lateral final")
    fam_pairs = defaultdict(list)
    for s, r, f, nw, pw in pairs:
        if len(pw) >= 2 and pw[-1] in LATERAL and segment(pw)[-1] == pw[-1]:
            fam_pairs[pw[:-1]].append((s, pw[-1], nw))
    kept, fam_kept = [], []
    for fam, plist in sorted(fam_pairs.items()):
        vc = Counter(c for _, c, _ in plist)
        good = [c for c, k in vc.items() if k >= 8]
        if len(good) >= 2:
            fam_kept.append((fam, vc))
            kept.extend((f"{fam}|{s}", c, nw)
                        for s, c, nw in plist if c in good)
    print(f"   families kept (>=2 variants x >=8 pairs): {len(fam_kept)}"
          f"   pooled pairs: {len(kept)}")
    for fam, vc in sorted(fam_kept, key=lambda x: -sum(x[1].values()))[:10]:
        print(f"     {fam}-  " + "  ".join(f"{fam}{c}:{k}"
                                           for c, k in sorted(vc.items())))
    fu_k, _ = bucket_first_units([nw for _, _, nw in kept], vocab=vocab)
    obs, mu, sd, l5_z, l5_p = strat_mi([s for s, _, _ in kept],
                                       [c for _, c, _ in kept], fu_k, rng)
    print(f"   pooled MI(final; next-first-unit | family x position) = "
          f"{obs:.4f}  null={mu:.4f}±{sd:.4f}  z={l5_z:+.1f}  p_perm={l5_p:.4f}")

    # ============================================================== verdict
    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: PARALLEL SYSTEM if L1 V>=0.15 AND L4")
    print("z>=3; +LETTER-LEVEL SYNTAX if L5 z>=2; TRAILING LETTERS if")
    print("L1 V<0.15 and L4 z<3.")
    print(f"   L1 V={v1:.3f}   L2 z={z2:+.1f}   L4 primary z={l4_z:+.1f}"
          f"   L5 z={l5_z:+.1f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

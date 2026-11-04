#!/usr/bin/env python3
"""
voynich-emission-syntax — do the emission closers select the continuation?

Background (measured): the emissions are typed closers — n = the
value-close (peak count-3, position-neutral, fixity 0.99), r = the
shared closer (peak count-1, line-start-leaning), m = the line-closer
(69.8% line-final, 5.8x), y = the E-seal (fixity 0.86). The synthesis
question left open: do they merely CLOSE the key, or do they SELECT
what comes next? If ar-keys and aiin-keys are functionally different
objects, the next-word distribution after an r-close should differ
from after an n-close beyond what position explains.

The confound stack, handled up front:
  (a) position — m is line-final, r line-start-leaning, so the next
      word's position alone predicts features; every test stratifies
      by the previous word's line position (L0 / L1 / MID / PEN).
  (b) register clustering — n/r/m close I-words, y closes E-words,
      and lines are register-flavoured (bracket-pair B2), so a
      y-vs-n difference could be register adjacency, not emission
      syntax. Handled twice: E1b restricts to grammar-matching
      I-family previous words (labels n/r/m only), and E2 goes all
      the way — minimal pairs.
  (c) the word, not the closer — daiin and ar differ in everything.
      E2 holds the ENTIRE previous word constant except the final
      closer letter (families like dain/dair/daim, sharing the core
      'dai'), so any surviving dependence is carried by the emission
      itself.

Pre-registered probes:
E1  STRATIFIED MI. MI(prev-closer; next-word feature) summed over
    position strata, vs 1,000 within-stratum label shuffles. Labels
    {n,r,m,y}; primary feature = next word's first unit (top-12 +
    OTH); secondary: marker class, register type, q-start.
E1b REGISTER-CONTROLLED MI. Same machinery, previous words restricted
    to GROUP_RE-matching I-family forms, labels {n,r,m} — y and the
    E-register removed entirely.
E2  MINIMAL PAIRS (decisive). Families = previous words identical
    except the final closer (key = word minus last char, GROUP_RE
    matches only). Keep families with >=2 variants of >=8 next-pairs
    each; MI(closer; next-first-unit) pooled over family x position
    strata, vs within-stratum shuffles.
E3  PROFILE TABLE (descriptive). Mid-line only: next-word profile per
    closer — q-start, gallows, register, closer echo, top next words.

Pre-registered readings (fixed before the real run):
  EMISSION SYNTAX   if E1b z >= 3 AND E2 z >= 2 — the emission letter
                    itself selects the continuation.
  WORD-DRIVEN       if E1/E1b fire but E2 < 2 — the word conditions
                    its neighbour; the closer adds nothing beyond it.
  COSMETIC          if E1b and E2 both < 2 — position + register
                    explain everything; emissions only close.

Ground truth: Takahashi anchors exact (863/469/211); planted-syntax
detectors (next-word forced by prev closer) must fire through the
exact E1 and E2 machinery and their independence twins must not,
BEFORE the real data is unblinded.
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
    hb3 = any(x in BENCHED for x in u)
    hb = any(x in BENCH for x in u)
    hg = any(x in ("k", "t", "p", "f") for x in u)
    if hb3:
        return "GB"
    if hb and hg:
        return "B+G"
    if hb:
        return "B"
    if hg:
        return "G"
    return "none"


def closer_of(word):
    m = GROUP_RE.match(word)
    if m:
        return m.group(4)
    if word[-1] == "y":
        return "y"
    return None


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


# ---------------------------------------------------------------- MI core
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
    """Position(-and-family)-stratified MI vs within-stratum shuffles."""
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


def jsd(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    p, q = p / p.sum(), q / q.sum()
    m = (p + q) / 2

    def kl(a, b):
        nz = a > 0
        return float((a[nz] * np.log2(a[nz] / b[nz])).sum())

    return 0.5 * kl(p, m) + 0.5 * kl(q, m)


# ---------------------------------------------------------------- pairs
def build_pairs(lines, restrict_group=False, label_set=("n", "r", "m", "y")):
    """(stratum, closer, next_word, prev_word) for in-line neighbours."""
    out = []
    for l in lines:
        n = len(l)
        for i in range(n - 1):
            prev = l[i]
            c = closer_of(prev)
            if c is None or c not in label_set:
                continue
            if restrict_group and not GROUP_RE.match(prev):
                continue
            out.append((posbucket(i, n), c, l[i + 1], prev))
    return out


def bucket_first_units(pairs, top_k=12, vocab=None):
    firsts = [segment(nw)[0] for _, _, nw, _ in pairs]
    if vocab is None:
        vocab = set(u for u, _ in Counter(firsts).most_common(top_k))
    return [f if f in vocab else "OTH" for f in firsts], vocab


# ---------------------------------------------------------------- detectors
def synth_lines(rng, dependent):
    lines = []
    for _ in range(1200):
        ln = []
        for t in range(8):
            if t % 2 == 0:
                ln.append("dain" if rng.random() < .5 else "dair")
            else:
                prev = ln[-1]
                p = (.7 if prev[-1] == "r" else .1) if dependent else .4
                ln.append("qokedy" if rng.random() < p else "chedy")
        lines.append(ln)
    return lines


def run_e1(pairs, feats, rng, label_note=""):
    strata = [s for s, _, _, _ in pairs]
    labels = [c for _, c, _, _ in pairs]
    return strat_mi(strata, labels, feats, rng)


def detector_e1(rng):
    for dep, want in ((True, "fire"), (False, "quiet")):
        lines = synth_lines(rng, dep)
        pairs = build_pairs(lines, label_set=("n", "r"))
        feats = [nw[0] == "q" for _, _, nw, _ in pairs]
        obs, mu, sd, z, _ = run_e1(pairs, feats, rng)
        ok = (z > 5) if dep else (abs(z) < 3)
        print(f"[GT] E1 detector ({'planted' if dep else 'independent'}): "
              f"MI={obs:.4f} null={mu:.4f} z={z:+.1f} "
              f"(must {'fire' if dep else 'stay quiet'}): "
              f"{'PASS' if ok else 'FAIL'}")
        assert ok


def detector_e2(rng):
    for dep in (True, False):
        strata, labels, feats = [], [], []
        for fam in range(5):
            for _ in range(60):
                for cl in ("n", "r"):
                    p = (.7 if cl == "r" else .2) if dep else .4
                    strata.append(f"fam{fam}")
                    labels.append(cl)
                    feats.append("ok" if rng.random() < p else "ch")
        obs, mu, sd, z, _ = strat_mi(strata, labels, feats, rng)
        ok = (z > 5) if dep else (abs(z) < 3)
        print(f"[GT] E2 detector ({'planted' if dep else 'independent'}): "
              f"MI={obs:.4f} null={mu:.4f} z={z:+.1f}: "
              f"{'PASS' if ok else 'FAIL'}")
        assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-emission-syntax: do the closers select the continuation?")
    print("=" * 72)

    lines, wc = load_lines()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] anchors exact: PASS "
          f"({sum(len(l) for l in lines)} paragraph tokens)")
    detector_e1(rng)
    detector_e2(rng)

    # ============================================================== E1
    print("\n" + "-" * 72)
    print("E1  STRATIFIED MI: prev closer {n,r,m,y} x next-word features")
    pairs = build_pairs(lines)
    cnt = Counter(c for _, c, _, _ in pairs)
    strat_cnt = Counter(s for s, _, _, _ in pairs)
    print(f"   pairs: {len(pairs)}  closers: "
          + "  ".join(f"{k}={cnt[k]}" for k in ("n", "r", "m", "y")))
    print(f"   position strata: "
          + "  ".join(f"{k}={strat_cnt[k]}" for k in ("L0", "L1", "MID", "PEN")))

    fu, vocab = bucket_first_units(pairs)
    features = {
        "first-unit (primary)": fu,
        "marker class": [marker(nw) for _, _, nw, _ in pairs],
        "register type": [wtype(nw) for _, _, nw, _ in pairs],
        "q-start": [nw[0] == "q" for _, _, nw, _ in pairs],
    }
    e1_primary_z = None
    for name, feats in features.items():
        obs, mu, sd, z, _ = run_e1(pairs, feats, rng)
        if "primary" in name:
            e1_primary_z = z
        print(f"   {name:<22} MI={obs:.4f} null={mu:.4f}±{sd:.4f}  z={z:+.1f}")

    # ============================================================== E1b
    print("\n" + "-" * 72)
    print("E1b REGISTER-CONTROLLED: I-family prevs only, labels {n,r,m}")
    pairs_b = build_pairs(lines, restrict_group=True, label_set=("n", "r", "m"))
    cnt_b = Counter(c for _, c, _, _ in pairs_b)
    print(f"   pairs: {len(pairs_b)}  closers: "
          + "  ".join(f"{k}={cnt_b[k]}" for k in ("n", "r", "m")))
    fu_b, _ = bucket_first_units(pairs_b, vocab=vocab)
    e1b_z = None
    for name, feats in {
        "first-unit (primary)": fu_b,
        "marker class": [marker(nw) for _, _, nw, _ in pairs_b],
        "register type": [wtype(nw) for _, _, nw, _ in pairs_b],
        "q-start": [nw[0] == "q" for _, _, nw, _ in pairs_b],
    }.items():
        obs, mu, sd, z, _ = run_e1(pairs_b, feats, rng)
        if "primary" in name:
            e1b_z = z
        print(f"   {name:<22} MI={obs:.4f} null={mu:.4f}±{sd:.4f}  z={z:+.1f}")

    # descriptive r-vs-n JSD, mid-line
    mid = [(c, f) for (s, c, _, _), f in zip(pairs_b, fu_b) if s == "MID"]
    fvals = sorted(set(f for _, f in mid))
    dist = {}
    for cl in ("n", "r"):
        v = Counter(f for c, f in mid if c == cl)
        dist[cl] = [v[f] for f in fvals]
    print(f"   descriptive: mid-line JSD(next-first-unit | r vs n) = "
          f"{jsd(dist['n'], dist['r']):.4f} bits "
          f"(n={sum(dist['n'])} vs {sum(dist['r'])})")

    # ============================================================== E2
    print("\n" + "-" * 72)
    print("E2  MINIMAL PAIRS: same word, different closer -> same next?")
    fam_pairs = defaultdict(list)
    for s, c, nw, pw in build_pairs(lines, restrict_group=True,
                                    label_set=("n", "r", "m")):
        fam_pairs[pw[:-1]].append((s, c, nw, pw))
    kept = []
    fam_kept = []
    for fam, plist in sorted(fam_pairs.items()):
        vc = Counter(c for _, c, _, _ in plist)
        good = [c for c, k in vc.items() if k >= 8]
        if len(good) >= 2:
            fam_kept.append((fam, vc))
            kept.extend((f"{fam}|{s}", c, nw, pw)
                        for s, c, nw, pw in plist if c in good)
    print(f"   families kept (>=2 variants x >=8 pairs): {len(fam_kept)}"
          f"   pooled pairs: {len(kept)}")
    for fam, vc in sorted(fam_kept, key=lambda x: -sum(x[1].values()))[:8]:
        print(f"     {fam}-  " + "  ".join(f"{fam}{c}:{k}"
                                           for c, k in sorted(vc.items())))
    fu_k, _ = bucket_first_units(kept, vocab=vocab)
    strata_k = [s for s, _, _, _ in kept]
    labels_k = [c for _, c, _, _ in kept]
    obs, mu, sd, e2_z, e2_p = strat_mi(strata_k, labels_k, fu_k, rng)
    print(f"   pooled MI(closer; next-first-unit | family x position) = "
          f"{obs:.4f}  null={mu:.4f}±{sd:.4f}  z={e2_z:+.1f}  p_perm={e2_p:.4f}")

    # ============================================================== E3
    print("\n" + "-" * 72)
    print("E3  MID-LINE PROFILE per prev closer (descriptive)")
    midp = [p for p in pairs if p[0] == "MID"]
    print(f"   {'closer':<7}{'n':>6}{'P(q-)':>8}{'P(G)':>7}{'P(E)':>7}"
          f"{'P(I)':>7}{'P(echo)':>9}   top next words")
    for cl in ("n", "r", "m", "y"):
        sub = [(nw, pw) for s, c, nw, pw in midp if c == cl]
        if not sub:
            continue
        nn = len(sub)
        pq = sum(nw[0] == "q" for nw, _ in sub) / nn
        pg = sum(marker(nw) in ("G", "GB", "B+G") for nw, _ in sub) / nn
        pe = sum(wtype(nw) == "E" for nw, _ in sub) / nn
        pi = sum(wtype(nw) == "I" for nw, _ in sub) / nn
        echo = sum(closer_of(nw) == cl for nw, _ in sub) / nn
        top = ", ".join(w for w, _ in
                        Counter(nw for nw, _ in sub).most_common(3))
        print(f"   {cl:<7}{nn:>6}{pq:>8.3f}{pg:>7.3f}{pe:>7.3f}"
              f"{pi:>7.3f}{echo:>9.3f}   {top}")

    # ============================================================== verdict
    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: EMISSION SYNTAX if E1b z>=3 AND E2 z>=2;")
    print("WORD-DRIVEN if E1/E1b fire but E2 < 2; COSMETIC if both < 2.")
    print(f"   E1 primary z={e1_primary_z:+.1f}   E1b primary z={e1b_z:+.1f}"
          f"   E2 z={e2_z:+.1f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

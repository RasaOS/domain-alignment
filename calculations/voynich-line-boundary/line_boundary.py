#!/usr/bin/env python3
"""
voynich-line-boundary — does the closer handoff cross the line break?

Background (measured): every word ends in a typed handoff token from
the unified closer alphabet {n,r,m,y,l,s}; within a line, the closer
of word t conditions word t+1 (emission-syntax E1b z=+38.7;
lateral-closers L4 z=+101, minimal pairs z=+21.7). The line itself is
a formatted record (typed header/footer slots: gallows-first 2.8x,
m-final 5.8x). Open question: is the line a SEALED record — the
handoff dying at the break — or does the sequence grammar FLOW across
lines like prose?

The confound, handled with a built-in discriminator: the per-page
dial drifts, so adjacent lines share register flavour. A cross-break
correlation could be state drift, not word-to-word syntax. The
discriminator: if it is true adjacency handoff, the line's LAST word
must predict the next line's first word better than the line's
SECOND-TO-LAST word does; state drift predicts both equally.

Pre-registered probes:
R1 REACH CURVE (within line). MI(closer of word t; first unit of word
   t+k) for k = 1, 2, 3, position-stratified, vs 1,000 within-stratum
   shuffles. Adjacency syntax decays with k; pure state does not.
R2 CROSS-BREAK. Pairs (last word of line i, first word of line i+1)
   within a page; MI(closer; next-first-unit) vs 1,000 within-page
   pairing shuffles. Also B-variant: last word -> SECOND word of the
   next line (dodges the typed header slot).
R3 DISCRIMINATOR. Same pairs, label = closer of the SECOND-TO-LAST
   word of line i. All MI compared as EXCESS over the permutation
   null mean (page strata are small, so raw MI carries a large
   small-sample bias; the null mean measures it exactly). FLOW
   requires excess_last >= 1.5 x excess_2nd-last (denominator floored
   at one null sd to keep the ratio stable near zero); state drift
   predicts a ratio near 1.

Pre-registered readings (fixed before the real run):
  FLOW            if R2 z >= 3 AND excess_last >= 1.5 x excess_2nd.
  STATE SEAM      if R2 z >= 3 but ratio < 1.5 — adjacent lines
                  correlate through the drifting dial, not syntax.
  SEALED RECORDS  if R2 z < 2 (both variants).

Ground truth: Takahashi anchors exact (863/469/211); planted-FLOW
pages (dependence survives the wrap) must fire R2 with ratio > 2, and
planted-STATE pages (drifting mixture, no word-level dependence) must
fire R2 with ratio < 1.5 — the discriminator validated in BOTH
directions before the real data is unblinded; independence twin quiet.
"""

import gzip
import re
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360
N_PERM = 1000
CLOSERS = ("n", "r", "m", "y", "l", "s")

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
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


def closer_of(word):
    f = segment(word)[-1]
    return f if f in CLOSERS else None


def posbucket(i, n):
    if i == 0:
        return "L0"
    if i == 1:
        return "L1"
    if i >= n - 2:
        return "PEN"
    return "MID"


def load_pages():
    """{page: [line, ...]} paragraph lines in order; plus corpus counter."""
    pages = {}
    order = []
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            pg, loc = lm.group(1), lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if toks and len(loc) >= 2 and loc[1] == "P":
                if pg not in pages:
                    pages[pg] = []
                    order.append(pg)
                pages[pg].append(toks)
    return [(pg, pages[pg]) for pg in order], wc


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


def bucket_firsts(next_words, top_k=12, vocab=None):
    firsts = [segment(nw)[0] for nw in next_words]
    if vocab is None:
        vocab = set(u for u, _ in Counter(firsts).most_common(top_k))
    return [f if f in vocab else "OTH" for f in firsts], vocab


# ---------------------------------------------------------------- pair builders
def within_pairs(pages, k):
    out = []
    for _, lines in pages:
        for l in lines:
            n = len(l)
            for i in range(n - k):
                c = closer_of(l[i])
                if c is None:
                    continue
                out.append((posbucket(i, n), c, l[i + k]))
    return out


def cross_pairs(pages, label_word=-1, target_word=0):
    """(page, closer of line i's label_word, line i+1's target_word)."""
    out = []
    for pg, lines in pages:
        for i in range(len(lines) - 1):
            prev, nxt = lines[i], lines[i + 1]
            if len(prev) < abs(label_word) or len(nxt) < target_word + 1:
                continue
            c = closer_of(prev[label_word])
            if c is None:
                continue
            out.append((pg, c, nxt[target_word]))
    return out


def run_set(pairs, rng, vocab=None):
    fu, vocab = bucket_firsts([nw for _, _, nw in pairs], vocab=vocab)
    res = strat_mi([s for s, _, _ in pairs], [c for _, c, _ in pairs],
                   fu, rng)
    return res, vocab


# ---------------------------------------------------------------- detectors
def synth_pages(rng, kind):
    """kind: 'flow' (word-level dependence surviving the wrap),
    'state' (drifting mixture, no word dependence), 'iid'."""
    pages = []
    for pgi in range(150):
        stream = []
        p_state = rng.random()
        for t in range(120):
            p_state = min(1.0, max(0.0, p_state + rng.normal(0, 0.05)))
            if kind == "flow":
                # first-order chain, no positional structure: keys
                # (dain/dair) drawn at random; outputs (qokedy/chedy)
                # depend ONLY on the immediately preceding word's
                # closer (r->.7, n->.1, y->.4) — so the 2nd-last word
                # carries no information past the last one
                if not stream or rng.random() < .5:
                    stream.append("dain" if rng.random() < .5 else "dair")
                else:
                    pr = {"r": .7, "n": .1}.get(stream[-1][-1], .4)
                    stream.append("qokedy" if rng.random() < pr else "chedy")
            elif kind == "state":
                # every word an iid draw from the drifting state mixture:
                # closer (r vs y) AND first unit (d vs ch) both track state,
                # at every position — so last and 2nd-last are equally
                # informative about the next line (ratio ~ 1).
                stream.append("dair" if rng.random() < p_state else "chedy")
            else:
                stream.append(("dain", "dair", "qokedy", "chedy")
                              [int(rng.integers(0, 4))])
        # wrap at 5 (odd) so the flow dependence lands on line breaks of
        # alternating parity rather than always on the dependent word
        lines = [stream[j:j + 5] for j in range(0, 120, 5)]
        pages.append((f"pg{pgi}", lines))
    return pages


def detectors(rng):
    for kind, want in (("flow", "fire+ratio>2"), ("state", "fire+ratio<1.5"),
                       ("iid", "quiet")):
        pages = synth_pages(rng, kind)
        (obs1, mu1, sd1, z1, _), _ = run_set(cross_pairs(pages, -1, 0), rng)
        (obs2, mu2, sd2, z2, _), _ = run_set(cross_pairs(pages, -2, 0), rng)
        ex1, ex2 = obs1 - mu1, obs2 - mu2
        ratio = ex1 / max(ex2, sd2)
        # bar matches the pre-registered reading threshold (z >= 3)
        if kind == "flow":
            ok = z1 > 3 and ratio > 2
        elif kind == "state":
            ok = z1 > 3 and ratio < 1.5
        else:
            ok = abs(z1) < 3
        print(f"[GT] detector '{kind}': cross z={z1:+.1f} "
              f"excess_last={ex1:.4f} excess_2nd={ex2:.4f} "
              f"ratio={ratio:.2f} (want {want}): {'PASS' if ok else 'FAIL'}")
        assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-line-boundary: does the closer handoff cross the break?")
    print("=" * 72)

    pages, wc = load_pages()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    nlines = sum(len(l) for _, l in pages)
    print(f"[GT] anchors exact: PASS ({len(pages)} pages, {nlines} "
          f"paragraph lines)")
    detectors(rng)

    # ============================================================== R1
    print("\n" + "-" * 72)
    print("R1  WITHIN-LINE REACH: MI(closer_t; first-unit_{t+k})")
    vocab = None
    mi_k1_ex = None
    for k in (1, 2, 3):
        pairs = within_pairs(pages, k)
        (obs, mu, sd, z, _), vocab = run_set(pairs, rng, vocab=vocab)
        if k == 1:
            mi_k1_ex = obs - mu
        print(f"   k={k}: pairs={len(pairs):>6}  MI={obs:.4f} "
              f"null={mu:.4f}±{sd:.4f}  excess={obs-mu:.4f}  z={z:+.1f}")

    # ============================================================== R2/R3
    print("\n" + "-" * 72)
    print("R2  CROSS-BREAK + R3 DISCRIMINATOR (null = within-page shuffles)")
    cp_last = cross_pairs(pages, -1, 0)
    (o_last, mu_l, sd_l, z_last, p_last), _ = run_set(cp_last, rng,
                                                      vocab=vocab)
    cnt = Counter(c for _, c, _ in cp_last)
    print(f"   last word -> next-line first: pairs={len(cp_last)}  "
          + "  ".join(f"{k}={cnt[k]}" for k in CLOSERS))
    print(f"      MI={o_last:.4f} null={mu_l:.4f}±{sd_l:.4f}  "
          f"z={z_last:+.1f}  p_perm={p_last:.4f}")
    cp_2nd = cross_pairs(pages, -2, 0)
    (o_2nd, mu_2, sd_2, z_2nd, _), _ = run_set(cp_2nd, rng, vocab=vocab)
    print(f"   2ND-last word -> next-line first: pairs={len(cp_2nd)}  "
          f"MI={o_2nd:.4f} null={mu_2:.4f}±{sd_2:.4f}  z={z_2nd:+.1f}")
    ex_last, ex_2nd = o_last - mu_l, o_2nd - mu_2
    ratio = ex_last / max(ex_2nd, sd_2)
    cp_b = cross_pairs(pages, -1, 1)
    (o_b, mu_b, sd_b, z_b, _), _ = run_set(cp_b, rng, vocab=vocab)
    print(f"   B-variant last -> next-line SECOND word: pairs={len(cp_b)}  "
          f"MI={o_b:.4f} null={mu_b:.4f}±{sd_b:.4f}  z={z_b:+.1f}")
    print(f"   discriminator ratio excess_last/excess_2nd = {ratio:.2f}"
          f"   (excess_last={ex_last:.4f}, excess_2nd={ex_2nd:.4f};"
          f" cross excess vs within-line k=1 excess: "
          f"{ex_last/max(mi_k1_ex,1e-9):.2f}x)")

    # ============================================================== verdict
    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: FLOW if R2 z>=3 AND ratio>=1.5;")
    print("STATE SEAM if R2 z>=3 but ratio<1.5; SEALED RECORDS if R2 z<2")
    print("(both variants).")
    print(f"   R2 z={z_last:+.1f} (B-variant {z_b:+.1f})   ratio={ratio:.2f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

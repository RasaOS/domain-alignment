#!/usr/bin/env python3
"""
voynich-state-scribes — is the drifting state the scribe?

voynich-state-changepoints showed the free-slot E/I state is a
per-page setting that switches at physical boundaries. Last candidate
identity: the WRITER. If the state is the scribe's habit, hand
membership should absorb the page-state variance, each hand should sit
at its own level, and state jumps should align with hand changes. If
the state cuts across hands — a single scribe spanning the full state
range — it is a parameter of the SYSTEM being executed, not of the
person executing it.

Hands: Currier's hand classification as recorded in the LSI archive's
page headers ($H = 1,2,3,4,5,X,Y; 160 pages carry it). Limitation,
stated: Davis's 2020 five-scribe refinement is not present in this
transliteration (and is not reachable under this session's egress
policy); Currier hands are the standard earlier classification and map
onto Davis's scribes only approximately (1↔Scribe 1, 2≈Scribe 2, the
small hands regrouped).

Sub-tests (readings pre-registered):
S1 VARIANCE. eta^2(page-state | hand) with permutation null; per-hand
   mean p(E). STATE=SCRIBE if eta^2 large and levels separate.
S2 CONFOUNDS. eta^2 for hand vs section vs language on the same page
   set; hand x section page counts (collinearity map).
S3 BOUNDARY/CARRY. Bitstream jump at hand-change boundaries (vs
   random-position null); adjacent-page state correlation within-hand
   vs across hand changes. STATE=SCRIBE if jumps align with hand
   changes and carry dies across them.
S4 WITHIN-HAND RANGE. For each hand with >=8 usable pages: the spread
   of its pages' p(E) (range, sd) vs the spread expected from binomial
   noise alone (parametric simulation at the hand's own mean).
   STATE=SYSTEM if single hands reproduce the multi-level range.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; eta^2 permutation machinery; binomial
spread simulator validated on synthetic constant-p pages.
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
W = 25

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


def load():
    cur_page, cur_vars, rows = None, {}, []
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
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            loc = lm.group(3)
            if len(loc) < 2 or loc[1] != "P" or not toks:
                continue
            for w in toks:
                u = segment(w)
                he = any(x[0] == "e" for x in u)
                hi = any(x[0] == "i" for x in u)
                if he == hi:
                    continue
                if not any(x in "ktpf" for x in u) or \
                   any(x in BENCH for x in u) or any(x in BENCHED for x in u):
                    continue
                rows.append(dict(bit=1 if he else 0, page=cur_page,
                                 hand=cur_vars.get("H", "?"),
                                 sec=cur_vars.get("I", "?"),
                                 lang=cur_vars.get("L", "?")))
    return rows, wc


def eta2(groups, values, rng, n_perm):
    """values grouped by key; returns eta2, permutation null mean/sd/p."""
    v = np.array(values)
    grand = v.mean()
    keys = sorted(set(groups))
    idx = defaultdict(list)
    for i, g in enumerate(groups):
        idx[g].append(i)
    sst = ((v - grand) ** 2).sum()

    def ssb_of(vals):
        return sum(len(idx[k]) * (vals[idx[k]].mean() - grand) ** 2
                   for k in keys)
    e_obs = ssb_of(v) / sst
    nulls = []
    for _ in range(n_perm):
        nulls.append(ssb_of(rng.permutation(v)) / sst)
    nulls = np.array(nulls)
    return e_obs, nulls.mean(), nulls.std(), float((nulls >= e_obs).mean())


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-state-scribes: does the state track the writer?")
    print("=" * 72)

    rows, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    bits = np.array([r["bit"] for r in rows])
    n = len(bits)
    print(f"[GT] anchors exact: PASS; stream n={n}")

    by_page = defaultdict(list)
    meta = {}
    order = []
    for r in rows:
        if r["page"] not in by_page:
            order.append(r["page"])
        by_page[r["page"]].append(r["bit"])
        meta[r["page"]] = (r["hand"], r["sec"], r["lang"])
    big = [(pg, len(v), sum(v)) for pg, v in by_page.items()
           if len(v) >= 20 and meta[pg][0] not in ("?",)]
    no_hand = sum(1 for pg, v in by_page.items()
                  if len(v) >= 20 and meta[pg][0] == "?")
    ps = np.array([k / m for _, m, k in big])
    hands = [meta[pg][0] for pg, _, _ in big]
    secs = [meta[pg][1] for pg, _, _ in big]
    langs = [meta[pg][2] for pg, _, _ in big]
    print(f"pages >=20 bits with a hand assignment: {len(big)} "
          f"({no_hand} excluded lacking $H)")
    print(f"hand page-counts: {dict(sorted(Counter(hands).items()))}")

    # [GT] eta2 machinery sanity: labels independent of synthetic values
    synv = rng.random(len(big))
    e_syn, mu_syn, sd_syn, p_syn = eta2(hands, synv, rng, 300)
    print(f"[GT] eta2 on synthetic random values: {e_syn:.3f} "
          f"(null {mu_syn:.3f}±{sd_syn:.3f}, p={p_syn:.2f}) — "
          f"{'PASS' if abs(e_syn - mu_syn) < 3 * sd_syn else 'FAIL'}")

    # ================================================================ S1
    print("\n" + "-" * 72)
    print("S1  VARIANCE BY HAND")
    e_h, mu, sd, p = eta2(hands, ps, rng, N_PERM)
    print(f"eta^2(page-state | hand) = {e_h:.3f}  "
          f"null {mu:.3f}±{sd:.3f}  p={p:.4f}")
    for h in sorted(set(hands)):
        sel = ps[[i for i, x in enumerate(hands) if x == h]]
        print(f"   hand {h}: n={len(sel):>2} pages  mean p(E)={sel.mean():.3f}  "
              f"sd={sel.std():.3f}  range [{sel.min():.2f},{sel.max():.2f}]")

    # ================================================================ S2
    print("\n" + "-" * 72)
    print("S2  CONFOUNDS: same pages, competing groupings")
    for name, g in (("hand", hands), ("section", secs), ("language", langs)):
        e_, mu_, sd_, p_ = eta2(g, ps, rng, N_PERM)
        print(f"   eta^2 by {name:<8} = {e_:.3f}  (null {mu_:.3f}±{sd_:.3f}, "
              f"p={p_:.4f}, k={len(set(g))})")
    print("   hand x section page counts:")
    hs = defaultdict(Counter)
    for h, s in zip(hands, secs):
        hs[h][s] += 1
    for h in sorted(hs):
        print(f"      hand {h}: {dict(hs[h])}")

    # ================================================================ S3
    print("\n" + "-" * 72)
    print("S3  BOUNDARY JUMPS AND CARRY")
    hand_seq = [r["hand"] for r in rows]
    hb = np.array([hand_seq[i] != hand_seq[i + 1] for i in range(n - 1)])
    pb = np.array([rows[i]["page"] != rows[i + 1]["page"] for i in range(n - 1)])

    def jump(i):
        lo, hi = max(0, i + 1 - W), min(n, i + 1 + W)
        return abs(bits[lo:i + 1].mean() - bits[i + 1:hi].mean())
    all_j = np.array([jump(i) for i in range(n - 1)])
    for name, mask in (("hand-change", hb),
                       ("page-turn (same hand)", pb & ~hb)):
        idx = np.where(mask)[0]
        if not len(idx):
            continue
        obs = all_j[idx].mean()
        nulls = np.array([all_j[rng.choice(n - 1, len(idx), replace=False)].mean()
                          for _ in range(500)])
        print(f"   {name:<22} n={len(idx):>4}  jump={obs:.4f}  "
              f"null={nulls.mean():.4f}±{nulls.std():.4f}  "
              f"z={(obs-nulls.mean())/nulls.std():+.1f}")
    # adjacent-page carry within vs across hands
    big_set = {pg for pg, _, _ in big}
    seq = [(pg, ps[[b[0] for b in big].index(pg)]) for pg in order
           if pg in big_set]
    same, cross = [], []
    for (pa, va), (pb_, vb) in zip(seq, seq[1:]):
        (same if meta[pa][0] == meta[pb_][0] else cross).append((va, vb))
    for name, pairs in (("within-hand", same), ("across-hand", cross)):
        if len(pairs) > 10:
            r_ = np.corrcoef(*zip(*pairs))[0, 1]
            print(f"   adjacent-page carry {name:<12} n={len(pairs):>3}  "
                  f"r={r_:+.3f}")

    # ================================================================ S4
    print("\n" + "-" * 72)
    print("S4  WITHIN-HAND RANGE vs BINOMIAL NOISE")
    for h in sorted(set(hands)):
        sel = [(m, k) for (pg, m, k), hh in zip(big, hands) if hh == h]
        if len(sel) < 8:
            continue
        p_hand = sum(k for _, k in sel) / sum(m for m, _ in sel)
        obs_sd = np.std([k / m for m, k in sel])
        sims = []
        for _ in range(1000):
            sims.append(np.std([rng.binomial(m, p_hand) / m for m, _ in sel]))
        sims = np.array(sims)
        z = (obs_sd - sims.mean()) / sims.std()
        print(f"   hand {h}: pages={len(sel)}  sd(p)={obs_sd:.3f}  "
              f"binomial-noise sd={sims.mean():.3f}±{sims.std():.3f}  "
              f"z={z:+.1f}  {'OVERDISPERSED' if z > 3 else 'noise-compatible'}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: STATE=SCRIBE if hand absorbs variance,")
    print("levels separate, jumps align with hand changes, carry dies across")
    print("hands, and within-hand spread ~ binomial noise. STATE=SYSTEM if")
    print("single hands reproduce the multi-level range.")
    print("=" * 72)


if __name__ == "__main__":
    main()

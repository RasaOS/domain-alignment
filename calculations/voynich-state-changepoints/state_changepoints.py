#!/usr/bin/env python3
"""
voynich-state-changepoints — where does the drifting E/I state switch?

voynich-gchoice-bitstream showed the format's one free choice behaves
as a slowly drifting state (page bias z=+76, residual lag-1 +0.10).
Three generators were left standing. They predict different switch
geometry:

  MECHANISM (wheel/settings): switches align with PHYSICAL structure
    (page turns, quire breaks); state carries across pages in
    foliation order regardless of content.
  MEANING (content): switches align with CONTENT structure (section /
    illustration changes); page-state explained by section grouping.
  COPYING (recency): switches align with nothing; state wanders
    smoothly; no discrete state levels.

Sub-tests:
C1 BOUNDARY JUMPS. |p_before - p_after| (windows of 25 bits) at each
   boundary type (line, paragraph-unit start, page, quire, section
   change) vs the same statistic at random positions (500 perms).
C2 UNSUPERVISED CHANGE-POINTS. Binary segmentation with Bernoulli
   likelihood and a 2·ln(n) gain threshold; distance from detected
   change-points to nearest page/section/unit boundary vs random
   placement of the same number of points.
C3 PAGE-STATE STRUCTURE. (a) K=1/2/3 binomial-mixture BIC over pages
   (>=20 bits): discrete states or continuum? (b) eta-squared of page
   p(E) by section, permutation p. (c) adjacent-page correlation in
   foliation order, permutation null. (d) within-page drift: p(E) by
   line-quintile.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; segmentation checks; C2 detector
validated on synthetic streams (finds a planted 0.9/0.3 switch to
within a few bits; finds ~0 change-points in iid noise).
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
N_PERM = 500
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


def load_bits():
    cur_page, cur_vars, rows = None, {}, []
    line_idx = 0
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
            line_idx += 1
            unit_start = loc[0] == "@"
            for w in toks:
                u = segment(w)
                he = any(x[0] == "e" for x in u)
                hi = any(x[0] == "i" for x in u)
                if he == hi:
                    continue
                has_g = any(x in "ktpf" for x in u)
                if not has_g or any(x in BENCH for x in u) or any(x in BENCHED for x in u):
                    continue
                rows.append(dict(bit=1 if he else 0, page=cur_page,
                                 quire=cur_vars.get("Q", "?"),
                                 sec=cur_vars.get("I", "?"),
                                 line=line_idx, unit_start=unit_start))
    return rows, wc


# ------------------------------------------------- change-point machinery

def bern_ll(k, n):
    if k == 0 or k == n:
        return 0.0
    p = k / n
    return k * math.log(p) + (n - k) * math.log(1 - p)


def best_split(bits, lo, hi):
    """Return (gain, idx) of best single split of bits[lo:hi]."""
    seg = bits[lo:hi]
    n = len(seg)
    if n < 2 * 15:
        return 0.0, None
    tot = int(seg.sum())
    base = bern_ll(tot, n)
    cum = np.cumsum(seg)
    best_g, best_i = 0.0, None
    for i in range(15, n - 15):
        k1 = int(cum[i - 1])
        g = bern_ll(k1, i) + bern_ll(tot - k1, n - i) - base
        if g > best_g:
            best_g, best_i = g, lo + i
    return best_g, best_i


def binseg(bits, thresh):
    cps, stack = [], [(0, len(bits))]
    while stack:
        lo, hi = stack.pop()
        g, i = best_split(bits, lo, hi)
        if i is not None and 2 * g > thresh:
            cps.append(i)
            stack.append((lo, i))
            stack.append((i, hi))
    return sorted(cps)


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-state-changepoints: C1 jumps | C2 detection | C3 page states")
    print("=" * 72)

    rows, wc = load_bits()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    bits = np.array([r["bit"] for r in rows])
    n = len(bits)
    print(f"[GT] anchors exact: PASS; stream n={n}, p(E)={bits.mean():.4f}")

    # detector ground truth: planted switch + iid noise
    syn = np.concatenate([rng.random(1500) < 0.9, rng.random(1500) < 0.3]).astype(int)
    cps_syn = binseg(syn, 2 * math.log(len(syn)))
    iid = (rng.random(3000) < 0.65).astype(int)
    cps_iid = binseg(iid, 2 * math.log(len(iid)))
    ok = len(cps_syn) >= 1 and abs(cps_syn[0] - 1500) < 30 and len(cps_iid) <= 2
    print(f"[GT] detector: planted switch found at {cps_syn[:3]} "
          f"(true 1500), iid noise -> {len(cps_iid)} cps  "
          f"{'PASS' if ok else 'FAIL'}")

    # boundary indicator between bit i and i+1
    btypes = {"line": [], "unit": [], "page": [], "quire": [], "section": []}
    unit_lines = {r["line"] for r in rows if r["unit_start"]}
    for a, b in zip(rows, rows[1:]):
        btypes["line"].append(a["line"] != b["line"])
        btypes["unit"].append(any(l in unit_lines
                                  for l in range(a["line"] + 1, b["line"] + 1)))
        btypes["page"].append(a["page"] != b["page"])
        btypes["quire"].append(a["quire"] != b["quire"])
        btypes["section"].append(a["sec"] != b["sec"])

    # ================================================================ C1
    print("\n" + "-" * 72)
    print(f"C1  BOUNDARY JUMPS  |p_before - p_after|, window {W}")

    def jump(i):
        lo = max(0, i + 1 - W)
        hi = min(n, i + 1 + W)
        return abs(bits[lo:i + 1].mean() - bits[i + 1:hi].mean())

    all_jumps = np.array([jump(i) for i in range(n - 1)])
    for name in ("line", "unit", "page", "quire", "section"):
        idx = np.where(btypes[name])[0]
        if len(idx) == 0:
            continue
        obs = all_jumps[idx].mean()
        nulls = [all_jumps[rng.choice(n - 1, len(idx), replace=False)].mean()
                 for _ in range(N_PERM)]
        nulls = np.array(nulls)
        z = (obs - nulls.mean()) / nulls.std()
        print(f"   {name:<8} boundaries={len(idx):>5}  jump={obs:.4f}  "
              f"null={nulls.mean():.4f}±{nulls.std():.4f}  z={z:+.1f}")

    # ================================================================ C2
    print("\n" + "-" * 72)
    print("C2  UNSUPERVISED CHANGE-POINTS")
    cps = binseg(bits, 2 * math.log(n))
    print(f"   detected: {len(cps)} change-points "
          f"(threshold 2ln(n)={2*math.log(n):.1f})")
    for name in ("page", "section", "unit"):
        bidx = np.where(btypes[name])[0] + 1
        if len(bidx) == 0 or len(cps) == 0:
            continue
        d_obs = np.mean([min(abs(c - b) for b in bidx) for c in cps])
        nulls = []
        for _ in range(N_PERM):
            rc = rng.choice(np.arange(15, n - 15), len(cps), replace=False)
            nulls.append(np.mean([min(abs(c - b) for b in bidx) for c in rc]))
        nulls = np.array(nulls)
        z = (d_obs - nulls.mean()) / nulls.std()
        print(f"   dist to nearest {name:<8} boundary: obs={d_obs:.1f} bits  "
              f"null={nulls.mean():.1f}±{nulls.std():.1f}  z={z:+.1f} "
              f"(negative = closer than chance)")
    hit = sum(1 for c in cps
              if min(abs(c - b) for b in np.where(btypes['page'])[0] + 1) <= 5)
    print(f"   change-points within 5 bits of a page turn: {hit}/{len(cps)}")

    # ================================================================ C3
    print("\n" + "-" * 72)
    print("C3  PAGE-STATE STRUCTURE")
    by_page = defaultdict(list)
    order = []
    for r in rows:
        if r["page"] not in by_page:
            order.append(r["page"])
        by_page[r["page"]].append(r["bit"])
    big = [(pg, len(v), sum(v)) for pg, v in by_page.items() if len(v) >= 20]
    P = len(big)
    ks = np.array([k for _, _, k in big])
    ns = np.array([m for _, m, _ in big])
    ps = ks / ns
    print(f"   pages with >=20 bits: {P}; p(E) deciles: "
          + " ".join(f"{q:.2f}" for q in np.percentile(ps, range(0, 101, 10))))

    def mix_bic(K):
        if K == 1:
            p = ks.sum() / ns.sum()
            ll = sum(bern_ll(k, m) if False else
                     (k * math.log(p) + (m - k) * math.log(1 - p))
                     for k, m in zip(ks, ns))
            return -2 * ll + 1 * math.log(P), (p,)
        best = None
        for _ in range(20):
            pk = np.sort(rng.random(K) * 0.6 + 0.3)
            wk = np.ones(K) / K
            for _ in range(300):
                lg = (np.log(wk)[None, :]
                      + ks[:, None] * np.log(pk)[None, :]
                      + (ns - ks)[:, None] * np.log(1 - pk)[None, :])
                lg -= lg.max(1, keepdims=True)
                g = np.exp(lg)
                g /= g.sum(1, keepdims=True)
                wk = g.mean(0)
                pk = np.clip((g * ks[:, None]).sum(0) /
                             (g * ns[:, None]).sum(0), 1e-4, 1 - 1e-4)
            lg = (np.log(wk)[None, :]
                  + ks[:, None] * np.log(pk)[None, :]
                  + (ns - ks)[:, None] * np.log(1 - pk)[None, :])
            m = lg.max(1)
            ll = float((m + np.log(np.exp(lg - m[:, None]).sum(1))).sum())
            if best is None or ll > best[0]:
                best = (ll, pk.copy(), wk.copy())
        ll, pk, wk = best
        return -2 * ll + (2 * K - 1) * math.log(P), (pk, wk)

    for K in (1, 2, 3):
        bic, params = mix_bic(K)
        extra = ""
        if K > 1:
            pk, wk = params
            extra = "  components " + " ".join(
                f"p={p_:.2f}(w={w_:.2f})" for p_, w_ in zip(pk, wk))
        print(f"   K={K} binomial mixture BIC={bic:.0f}{extra}")

    # eta^2 by section
    secs = defaultdict(list)
    page_sec = {}
    for r in rows:
        page_sec[r["page"]] = r["sec"]
    for (pg, m, k), p_ in zip(big, ps):
        secs[page_sec[pg]].append(p_)
    grand = ps.mean()
    ssb = sum(len(v) * (np.mean(v) - grand) ** 2 for v in secs.values())
    sst = ((ps - grand) ** 2).sum()
    eta2 = ssb / sst
    nulls = []
    for _ in range(1000):
        sh = rng.permutation(ps)
        pos = 0
        s2 = 0
        for v in secs.values():
            seg = sh[pos:pos + len(v)]
            s2 += len(v) * (seg.mean() - grand) ** 2
            pos += len(v)
        nulls.append(s2 / sst)
    print(f"   eta^2(page-state | section) = {eta2:.3f}  "
          f"null {np.mean(nulls):.3f}±{np.std(nulls):.3f}  "
          f"p={np.mean(np.array(nulls) >= eta2):.4f}")

    # adjacent-page correlation in foliation order
    big_set = {pg for pg, _, _ in big}
    seq = [(pg, ps[[b[0] for b in big].index(pg)]) for pg in order
           if pg in big_set]
    adj = [(a[1], b[1]) for a, b in zip(seq, seq[1:])]
    r_adj = np.corrcoef(*zip(*adj))[0, 1]
    nulls = []
    vals = np.array([v for _, v in seq])
    for _ in range(1000):
        sh = rng.permutation(vals)
        nulls.append(np.corrcoef(sh[:-1], sh[1:])[0, 1])
    lo, hi = np.percentile(nulls, [2.5, 97.5])
    print(f"   adjacent-page state correlation (foliation order): "
          f"r={r_adj:+.3f}  null 95% [{lo:+.3f},{hi:+.3f}]")
    # same-section-only adjacency
    adj_ss = [(a[1], b[1]) for a, b in zip(seq, seq[1:])
              if page_sec[a[0]] == page_sec[b[0]]]
    if len(adj_ss) > 20:
        r_ss = np.corrcoef(*zip(*adj_ss))[0, 1]
        print(f"   same-section adjacent pages only (n={len(adj_ss)}): "
              f"r={r_ss:+.3f}")

    # within-page drift by line quintile
    qbins = defaultdict(list)
    page_lines = defaultdict(list)
    for r in rows:
        page_lines[r["page"]].append(r)
    for pg, rs in page_lines.items():
        lines = sorted({r["line"] for r in rs})
        if len(lines) < 5:
            continue
        lq = {l: min(4, int(5 * i / len(lines))) for i, l in enumerate(lines)}
        for r in rs:
            qbins[lq[r["line"]]].append(r["bit"])
    prof = "  ".join(f"Q{q+1}:{np.mean(qbins[q]):.3f}" for q in range(5))
    print(f"   within-page p(E) by line quintile: {prof}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: mechanism = physical-boundary alignment +")
    print("cross-page carry; meaning = section alignment + high eta^2;")
    print("copying = no alignment, smooth wander, no discrete states.")
    print("=" * 72)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
voynich-line-format — is the Voynichese line a fixed-format record?

Question: the opcode-battery found vertical word-similarity that does
not decay from distance 1 to 4 ("columnar"). Two follow-ups decide what
the line actually is:

S1 SIMILARITY-vs-LINE-DISTANCE CURVE (d = 1..12), with controls.
   Pre-registered readings:
   - FLAT curve ~ same excess at all d, AND the same-position excess
     reappears ACROSS PAGES -> manuscript-wide positional field typing
     (record format).
   - FLAT within page but ABSENT across pages -> page-level template.
   - DECAY with d (and drop across unit boundaries) -> copy/self-
     citation memory.
   Robustness: curve recomputed excluding line-first and line-last
   positions (are "columns" just line edges?).

S2 COLUMN MAP. Position x glyph-class contingency: first-unit class by
   word-position-from-start, last-unit class by position-from-end,
   pillar-family membership and word length by both; chi-square +
   Cramer's V + obs/exp enrichment map. Null control: words shuffled
   within their line kill all effects (V ~ 0).

Also quantified in passing: the unit-initial-line gallows effect
(p/f "Grove" behaviour) as the record's row-axis analogue.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H), see
../voynich-minim-contingency/. Paragraph loci only (unit type P*);
unit boundaries are the transcription's @-loci (coarse: several
codicological paragraphs may share one unit - noted as limitation).

Ground truth: Takahashi anchors exact; Levenshtein unit tests; manual
chi-square == scipy to 1e-8; within-line shuffle null -> V ~ 0 and
flat-at-baseline curve.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import chi2_contingency

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"

RNG_SEED = 360
D_MAX = 12
N_XPAGE = 30000

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")
GROUP_RE = re.compile(r"^(.*?)([ao])(i*)([nrm])$")

BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")


def load_paragraph_lines():
    cur_page, cur_vars, lines = None, {}, []
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur_page = pm.group(1)
                cur_vars = dict(VAR_RE.findall(pm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)  # e.g. "+P0", "@P0", "=P0"
            txt = re.sub(r"<[^>]*>", ".", lm.group(4))
            txt = txt.replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            if toks:
                lines.append(dict(page=cur_page, lang=cur_vars.get("L", "?"),
                                  para=(len(loc) >= 2 and loc[1] == "P"),
                                  unit_start=(loc[0] == "@"), tokens=toks))
    return lines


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


def unit_class(u, last):
    if u == "q":
        return "Q"
    if u in BENCHED:
        return "GB"
    if u in BENCH:
        return "B"
    if u[0] == "e":
        return "E"
    if u[0] == "i":
        return "I"
    if u in "ktpf":
        return "G"
    if u in "aoy":
        return "V"
    if u in "nm":
        return "T"
    if u in "dslr":
        return "F" if last else "M"
    return "X"


def lev(a, b):
    if a == b:
        return 0
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                         prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[n]


def sim(a, b):
    return 1.0 - lev(a, b) / max(len(a), len(b))


def vert_sims(pages, d, interior_only=False, boundary=None):
    """Mean max-sim of word j (line i) to words j-1..j+1 (line i-d).
    boundary: None=all, False=require no @-start in (i-d, i],
    True=require at least one."""
    vals = []
    for ls in pages.values():
        for i in range(d, len(ls)):
            crossed = any(ls[k]["unit_start"] for k in range(i - d + 1, i + 1))
            if boundary is not None and crossed != boundary:
                continue
            prev, cur = ls[i - d]["tokens"], ls[i]["tokens"]
            rng_j = range(1, len(cur) - 1) if interior_only else range(len(cur))
            for j in rng_j:
                cand = [prev[k] for k in (j - 1, j, j + 1) if 0 <= k < len(prev)]
                if interior_only:
                    cand = [prev[k] for k in (j - 1, j, j + 1)
                            if 1 <= k < len(prev) - 1]
                if cand:
                    vals.append(max(sim(cur[j], c) for c in cand))
    return np.array(vals)


def cramers(tab):
    tab = np.asarray(tab)
    tab = tab[tab.sum(axis=1) > 0][:, tab.sum(axis=0) > 0]
    chi2, p, dof, _ = chi2_contingency(tab, correction=False)
    k = min(tab.shape) - 1
    v = math.sqrt(chi2 / (tab.sum() * k)) if k > 0 else 0.0
    exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
    manual = ((tab - exp) ** 2 / exp).sum()
    assert abs(manual - chi2) < 1e-8, "chi-square mismatch"
    return chi2, p, dof, v


def enrichment_table(rows, cols, row_of, col_of, items, title, min_ratio=1.25):
    tab = np.zeros((len(rows), len(cols)))
    ri = {r: i for i, r in enumerate(rows)}
    ci = {c: i for i, c in enumerate(cols)}
    for it in items:
        tab[ri[row_of(it)], ci[col_of(it)]] += 1
    chi2, p, dof, v = cramers(tab)
    exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
    ratio = np.where(exp > 0, tab / np.maximum(exp, 1e-9), 0)
    print(f"\n{title}   chi2={chi2:.0f} dof={dof} p={p:.1e}  V={v:.3f}")
    w = max(6, max(len(str(r)) for r in rows) + 1)
    print(" " * w + "".join(f"{c:>7}" for c in cols))
    for r in rows:
        cells = ""
        for c in cols:
            x = ratio[ri[r], ci[c]]
            mark = "+" if x >= min_ratio and tab[ri[r], ci[c]] >= 20 else \
                   ("-" if x <= 1 / min_ratio and exp[ri[r], ci[c]] >= 20 else " ")
            cells += f"{x:>6.2f}{mark}"
        print(f"{str(r):<{w}}" + cells)
    print("   (obs/exp ratios; +/- marks >=1.25x enrichment/depletion, n>=20)")
    return v


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-line-format: S1 distance curve + S2 column map")
    print("=" * 72)

    assert lev("kitten", "sitting") == 3 and sim("abc", "abc") == 1.0
    all_lines = load_paragraph_lines()
    wc_full = Counter(t for L in all_lines for t in L["tokens"])
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc_full[w] == e, f"anchor {w}: {wc_full[w]} vs {e}"
    lines = [L for L in all_lines if L["para"]]
    tokens = [t for L in lines for t in L["tokens"]]
    wc = Counter(tokens)
    print(f"[GT] lev tests PASS; full-corpus anchors EXACT (863/469/211); "
          f"paragraph subset: daiin={wc['daiin']} aiin={wc['aiin']} "
          f"dain={wc['dain']} ({len(tokens)} tokens, "
          f"{len(lines)} paragraph lines)")

    pages = defaultdict(list)
    for L in lines:
        pages[L["page"]].append(L)

    # baseline: random same-page pairs
    pw = {p: [t for L in ls for t in L["tokens"]] for p, ls in pages.items()}
    plist = [p for p in pw if len(pw[p]) > 20]
    base = []
    for _ in range(N_XPAGE):
        p = plist[rng.integers(len(plist))]
        ws = pw[p]
        i, j = rng.integers(len(ws)), rng.integers(len(ws))
        if i != j:
            base.append(sim(ws[i], ws[j]))
    b = float(np.mean(base))

    # cross-page controls: same ordinal position j vs random position
    pos_words = defaultdict(list)   # j -> [(page, word)]
    for p, ls in pages.items():
        for L in ls:
            for j, wtok in enumerate(L["tokens"]):
                pos_words[j].append((p, wtok))
    xsame, xrand = [], []
    js = [j for j in pos_words if len(pos_words[j]) > 200 and j < 12]
    while len(xsame) < N_XPAGE:
        j = js[rng.integers(len(js))]
        lst = pos_words[j]
        (p1, w1), (p2, w2) = (lst[rng.integers(len(lst))] for _ in range(2))
        if p1 != p2:
            xsame.append(sim(w1, w2))
    all_pw = [(p, wtok) for j in pos_words for (p, wtok) in pos_words[j]]
    while len(xrand) < N_XPAGE:
        (p1, w1), (p2, w2) = (all_pw[rng.integers(len(all_pw))] for _ in range(2))
        if p1 != p2:
            xrand.append(sim(w1, w2))
    xs, xr = float(np.mean(xsame)), float(np.mean(xrand))

    # max-of-3 baselines — the vertical statistic takes max over 3
    # candidates, so fair baselines must too. Same-page and cross-page.
    def max3_base(cross_page):
        vals = []
        while len(vals) < N_XPAGE:
            p1 = plist[rng.integers(len(plist))]
            w = pw[p1][rng.integers(len(pw[p1]))]
            p2 = p1
            if cross_page:
                while p2 == p1:
                    p2 = plist[rng.integers(len(plist))]
            ws = pw[p2]
            cand = [ws[rng.integers(len(ws))] for _ in range(3)]
            vals.append(max(sim(w, c) for c in cand))
        return float(np.mean(vals))

    b3 = max3_base(False)
    b3x = max3_base(True)
    print("\n" + "-" * 72)
    print("S1  SIMILARITY vs LINE DISTANCE")
    print(f"single-pair baselines: random same-page {b:.4f} | "
          f"cross-page same-j {xs:.4f} | cross-page random-j {xr:.4f}")
    print(f"cross-page positional excess (same-j minus random-j): {xs-xr:+.4f}")
    print(f"MAX-OF-3 baselines: cross-page {b3x:.4f} | same-page {b3:.4f} "
          f"(page-vocabulary effect: {b3-b3x:+.4f})")
    print(f"\n{'d':>3} {'n':>7} {'all-pos':>9} {'excess':>8}   "
          f"{'interior':>9} {'within-unit':>12} {'cross-unit':>11}")
    curve = []
    for d in range(1, D_MAX + 1):
        v_all = vert_sims(pages, d)
        v_int = vert_sims(pages, d, interior_only=True)
        v_win = vert_sims(pages, d, boundary=False)
        v_x = vert_sims(pages, d, boundary=True)
        curve.append(float(v_all.mean()))
        print(f"{d:>3} {len(v_all):>7} {v_all.mean():>9.4f} "
              f"{v_all.mean()-b:>+8.4f}   {v_int.mean():>9.4f} "
              f"{v_win.mean() if len(v_win) else float('nan'):>12.4f} "
              f"{v_x.mean() if len(v_x) else float('nan'):>11.4f}")
    slope = np.polyfit(np.arange(1, D_MAX + 1), curve, 1)[0]
    print(f"linear slope of curve: {slope:+.5f} per line "
          f"(total drop d=1->12: {curve[0]-curve[-1]:+.4f})")
    print(f"DECOMPOSITION of the d=1 similarity {curve[0]:.4f} (max-of-3):")
    print(f"   global floor (cross-page max3)        {b3x:.4f}")
    print(f"   + page vocabulary (same-page max3)    {b3-b3x:+.4f}")

    # null: shuffle words within each line (kills columns, keeps lines)
    rng2 = np.random.default_rng(RNG_SEED + 1)
    pages_null = {}
    for p, ls in pages.items():
        nl = []
        for L in ls:
            t = list(L["tokens"])
            rng2.shuffle(t)
            nl.append({**L, "tokens": t})
        pages_null[p] = nl
    v1n = float(vert_sims(pages_null, 1).mean())
    print(f"   + line-neighbourhood clustering       {v1n-b3:+.4f}   "
          f"(shuffled-within-line d=1: {v1n:.4f})")
    print(f"   + true column alignment               {curve[0]-v1n:+.4f}   "
          f"(real d=1: {curve[0]:.4f})")
    print(f"[GT] within-line shuffle null computed on identical line stock")

    # ---------------------------------------------------------------- S2
    print("\n" + "-" * 72)
    print("S2  COLUMN MAP (position x glyph-class)")
    items = []
    for L in lines:
        n = len(L["tokens"])
        for j, wtok in enumerate(L["tokens"]):
            u = segment(wtok)
            g = GROUP_RE.match(wtok)
            items.append(dict(
                jf=min(j, 5), jb=min(n - 1 - j, 5),
                first=unit_class(u[0], len(u) == 1),
                last=unit_class(u[-1], True),
                fam=(g.group(4) if g else ("i-open" if wtok[-1] == "i" else "none")),
                wlen=min(len(wtok), 9),
                has_gal=any(c in "ktpf" for c in wtok),
            ))
    colsF = ["0", "1", "2", "3", "4", "5+"]
    colsB = ["L0", "L1", "L2", "L3", "L4", "L5+"]
    jf = lambda it: colsF[it["jf"]]
    jb = lambda it: colsB[it["jb"]]

    first_classes = sorted({it["first"] for it in items})
    v1 = enrichment_table(first_classes, colsF, lambda it: it["first"], jf,
                          items, "first-glyph class x position-from-START")
    last_classes = sorted({it["last"] for it in items})
    v2 = enrichment_table(last_classes, colsB, lambda it: it["last"], jb,
                          items, "last-glyph class x position-from-END")
    fams = ["n", "r", "m", "i-open", "none"]
    v3 = enrichment_table(fams, colsF, lambda it: it["fam"], jf,
                          items, "pillar-family x position-from-START")
    v4 = enrichment_table(fams, colsB, lambda it: it["fam"], jb,
                          items, "pillar-family x position-from-END")
    lens = sorted({it["wlen"] for it in items})
    v5 = enrichment_table(lens, colsF, lambda it: it["wlen"], jf,
                          items, "word length x position-from-START")

    # null: shuffle within line -> V ~ 0
    order = np.arange(len(items))
    # rebuild jf/jb after shuffling within each line
    null_items = []
    pos = 0
    for L in lines:
        n = len(L["tokens"])
        seg_items = items[pos:pos + n]
        perm = rng.permutation(n)
        for newj, k in enumerate(perm):
            it = dict(seg_items[k])
            it["jf"], it["jb"] = min(newj, 5), min(n - 1 - newj, 5)
            null_items.append(it)
        pos += n
    tabn = np.zeros((len(first_classes), 6))
    ri = {r: i for i, r in enumerate(first_classes)}
    for it in null_items:
        tabn[ri[it["first"]], it["jf"]] += 1
    _, _, _, vn = cramers(tabn)
    print(f"\n[GT] within-line shuffle null (first-class x position): "
          f"V={vn:.4f} (real {v1:.3f})")

    # row axis: unit-initial lines and the p/f gallows
    ui = [L for L in lines if L["unit_start"]]
    rest = [L for L in lines if not L["unit_start"]]
    def pf_rate(ls):
        t = [w for L in ls for w in L["tokens"]]
        return sum(1 for w in t if ("p" in w or "f" in w)) / len(t)
    print(f"\nrow axis: p/f-containing word rate: unit-initial lines "
          f"{pf_rate(ui):.3f} (n_lines={len(ui)}) vs rest {pf_rate(rest):.3f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS:")
    print(f"  S1 curve: excess d=1 {curve[0]-b:+.4f}, slope {slope:+.5f}/line, "
          f"cross-page same-j excess {xs-xr:+.4f}")
    print(f"     -> flat + cross-page excess = manuscript-wide positional "
          f"typing; decay = copy memory")
    print(f"  S2 column map: V(first x posF)={v1:.3f}  V(last x posB)={v2:.3f}  "
          f"V(family x posF)={v3:.3f}/{v4:.3f}(B)  V(len x posF)={v5:.3f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

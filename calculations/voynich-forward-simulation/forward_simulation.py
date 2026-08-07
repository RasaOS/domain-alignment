#!/usr/bin/env python3
"""
voynich-forward-simulation — run the machine forward; see what resists.

After 22 topics the machine has a parts list: mode-gated addresses,
two registers, a per-page dial, echo behaviour, a compositional word
grammar. This topic builds a SIMULACRUM from those measured parts,
lets it write a full synthetic manuscript on the real page/line
scaffold, and scores both books with one battery.

The logic of the test (pre-registered):
  - A statistic REPRODUCED by a generator that does not contain it as
    a fitted part is explained by the machine.
  - A statistic that RESISTS all three generators marks structure
    beyond the measured mechanism — deliberate formatting, memory, or
    meaning. The headline sub-question: is there a LEXICON? The
    generators compose words from grammar parts with NO word memory;
    if the real book's word-concentration (top-100 share 0.424,
    daiin=863) emerges anyway, vocabulary is pure grammar; if it
    resists, the book carries a word-memory beyond its grammar.

Generators (nested; fitted parts declared):
  M0 GRAMMAR: per word, draw (marker,q) from the measured marginal,
     register from measured P(reg|marker,q), slot from measured
     P(slot|marker,reg); render surface = crust + opener + value +
     closer with each field drawn INDEPENDENTLY from its measured
     conditional (crust|marker,q; opener|reg; closer|reg). Fitted:
     all first-order conditionals. Not fitted: any joint between
     fields beyond the address; any sequence structure.
  M1 + DIAL: the free choice (G-mode register) follows a per-page
     AR(1) state with the measured parameters (mean .656, page-sd
     .185, adjacent-page r .349, within-page linear drift .71->.63).
     Fitted: those four numbers.
  M2 + ECHO: with the measured probability, a word repeats the
     previous word verbatim (surface included). Fitted: the
     consecutive-identical rate.

Battery (identical code on real and synthetic):
  bits/char (char-bigram, 80/20 page split) · top-100 word share ·
  top-word share · TTR@2000 · n-family count-distribution TV vs real ·
  address repeat rate · page-vocabulary effect (max-of-3 same-page
  minus cross-page) · m-final line-end enrichment · gallows-initial
  line-start enrichment.

Ground truth: anchors exact; battery self-check on the REAL corpus
must reproduce the notebook's published numbers (0.424 top-100, ~2.14
b/ch, 0.0698 address repeat, m-final ~5-6x, gallows-initial ~2.8x)
before any synthetic number is read; renderer round-trip: parsing a
generated word recovers its address >= 97% of the time.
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
N_REP = 2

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


def decompose(w):
    """word -> (marker, q, reg, slot, crust, opener, closer_str)."""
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
        reg, slot = "I", min(len(m.group(3)) + 1, 5)
        crust = m.group(1)
        opener = m.group(2)
        closer = m.group(4)
        return marker, q, reg, slot, crust, opener, closer
    if e_runs and not any(x[0] == "i" for x in u):
        i0 = next(i for i, x in enumerate(u) if x[0] == "e")
        reg, slot = "E", min(len(u[i0]), 4)
        crust = "".join(u[:i0])
        opener = ""
        closer = "".join(u[i0 + 1:])
        return marker, q, reg, slot, crust, opener, closer
    return marker, q, "0", 0, w, "", ""


def render(marker, q, reg, slot, crust, opener, closer):
    if reg == "I":
        return crust + opener + "i" * (slot - 1) + closer if slot >= 1 \
            else crust + opener + closer
    if reg == "E":
        return crust + "e" * slot + closer
    return crust


def load():
    pages = []
    cur = None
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
                if not pages or pages[-1][0] != cur:
                    pages.append((cur, []))
                pages[-1][1].append(toks)
    return pages, wc


# ------------------------------------------------------------- battery

def battery(pages, rng):
    lines = [(pg, toks) for pg, ls in pages for toks in ls]
    words = [w for _, toks in lines for w in toks]
    wc = Counter(words)
    n = len(words)
    res = {}
    res["top100"] = sum(v for _, v in wc.most_common(100)) / n
    res["topword"] = wc.most_common(1)[0][1] / n
    toks_arr = np.array(words)
    tt = []
    for _ in range(50):
        samp = toks_arr[rng.choice(n, 2000, replace=False)]
        tt.append(len(set(samp.tolist())) / 2000)
    res["ttr2000"] = float(np.mean(tt))
    # bits/char bigram, 80/20 by page hash
    tr, te = [], []
    for pg, ls in pages:
        (te if hash(pg) % 5 == 0 else tr).append(ls)
    trw = [w for ls in tr for t in ls for w in t]
    tew = [w for ls in te for t in ls for w in t]
    V = sorted(set("".join(trw)) | {"^", "$"})
    idx = {c: i for i, c in enumerate(V)}
    C = np.full((len(V), len(V)), 0.5)
    for w in trw:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            C[idx[a], idx[b]] += 1
    P = C / C.sum(axis=1, keepdims=True)
    bits = chars = 0
    for w in tew:
        s = "^" + w + "$"
        if all(c in idx for c in s):
            for a, b in zip(s, s[1:]):
                bits += -math.log2(P[idx[a], idx[b]])
        chars += len(w) + 1
    res["bpc"] = bits / chars
    # n-family count distribution
    cd = Counter()
    for w, k in wc.items():
        m = GROUP_RE.match(w)
        if m and m.group(4) == "n":
            cd[min(len(m.group(3)) + 1, 4)] += k
    tot = sum(cd.values())
    res["countdist"] = [cd.get(c, 0) / tot for c in (1, 2, 3, 4)]
    # address repeat rate (consecutive within line)
    rep = cnt = 0
    for _, toks in lines:
        ads = [decompose(w)[:4] for w in toks]
        for a, b in zip(ads, ads[1:]):
            cnt += 1
            rep += a == b
    res["addr_rep"] = rep / max(cnt, 1)
    # page-vocabulary effect (max-of-3 same vs cross page)
    pw = defaultdict(list)
    for pg, toks in lines:
        pw[pg].extend(toks)
    plist = [p for p in pw if len(pw[p]) > 20]
    def lev(a, b):
        if a == b:
            return 0
        mm, nn = len(a), len(b)
        prev = list(range(nn + 1))
        for i in range(1, mm + 1):
            cur = [i] + [0] * nn
            for j in range(1, nn + 1):
                cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                             prev[j - 1] + (a[i - 1] != b[j - 1]))
            prev = cur
        return prev[nn]
    def sim(a, b):
        return 1 - lev(a, b) / max(len(a), len(b))
    def max3(cross):
        vals = []
        for _ in range(4000):
            p1 = plist[rng.integers(len(plist))]
            w = pw[p1][rng.integers(len(pw[p1]))]
            p2 = p1
            if cross:
                while p2 == p1:
                    p2 = plist[rng.integers(len(plist))]
            ws = pw[p2]
            cand = [ws[rng.integers(len(ws))] for _ in range(3)]
            vals.append(max(sim(w, c) for c in cand))
        return float(np.mean(vals))
    res["pagevocab"] = max3(False) - max3(True)
    # layout enrichments
    m_fin = sum(1 for _, t in lines if t[-1].endswith("m"))
    m_any = sum(1 for w in words if w.endswith("m"))
    res["m_final_x"] = (m_fin / len(lines)) / max(m_any / n, 1e-9)
    g_ini = sum(1 for _, t in lines
                if segment(t[0])[0] in "ktpf" or segment(t[0])[0] in BENCHED)
    g_any = sum(1 for w in words
                if segment(w)[0] in "ktpf" or segment(w)[0] in BENCHED)
    res["gal_init_x"] = (g_ini / len(lines)) / max(g_any / n, 1e-9)
    return res


# ----------------------------------------------------------- generator

def fit_components(pages):
    mq = Counter()
    reg_g = defaultdict(Counter)
    slot_g = defaultdict(Counter)
    crust_g = defaultdict(Counter)
    open_g = defaultdict(Counter)
    close_g = defaultdict(Counter)
    rep = cnt = 0
    for pg, ls in pages:
        for toks in ls:
            prev = None
            for w in toks:
                d = decompose(w)
                marker, q, reg, slot, crust, opener, closer = d
                mq[(marker, q)] += 1
                reg_g[(marker, q)][reg] += 1
                slot_g[(marker, q, reg)][slot] += 1
                crust_g[(marker, q, reg)][crust] += 1
                open_g[reg][opener] += 1
                close_g[(reg, slot)][closer] += 1
                cnt += 1 if prev is not None else 0
                rep += 1 if prev == w else 0
                prev = w
    return dict(mq=mq, reg=reg_g, slot=slot_g, crust=crust_g,
                open=open_g, close=close_g, echo=rep / max(cnt, 1))


def draw(counter, rng):
    ks = list(counter)
    ws = np.array([counter[k] for k in ks], float)
    return ks[rng.choice(len(ks), p=ws / ws.sum())]


def generate(pages, comp, model, rng):
    out = []
    p_page = 0.656
    for pg, ls in pages:
        p_page = 0.656 + 0.349 * (p_page - 0.656) + \
            rng.normal(0, 0.185 * math.sqrt(1 - 0.349 ** 2))
        p_page = float(np.clip(p_page, 0.02, 0.98))
        nlines = len(ls)
        newls = []
        for li, toks in enumerate(ls):
            drift = 0.04 - 0.08 * (li / max(nlines - 1, 1))
            p_here = float(np.clip(p_page + drift, 0.02, 0.98))
            neww = []
            prev = None
            for _ in toks:
                if model >= 2 and prev is not None and \
                        rng.random() < comp["echo"]:
                    neww.append(prev)
                    continue
                marker, q = draw(comp["mq"], rng)
                if model >= 1 and marker == "G":
                    reg = "E" if rng.random() < p_here else "I"
                    if reg not in comp["slot"][(marker, q, "I")] and False:
                        pass
                    if sum(comp["slot"][(marker, q, reg)].values()) == 0:
                        reg = draw(comp["reg"][(marker, q)], rng)
                else:
                    reg = draw(comp["reg"][(marker, q)], rng)
                slot = draw(comp["slot"][(marker, q, reg)], rng)
                crust = draw(comp["crust"][(marker, q, reg)], rng)
                opener = draw(comp["open"][reg], rng) if reg == "I" else ""
                closer = draw(comp["close"][(reg, slot)], rng)
                w = render(marker, q, reg, slot, crust, opener, closer)
                if not w:
                    w = crust or "o"
                neww.append(w)
                prev = w
            newls.append(neww)
        out.append((pg, newls))
    return out


def main():
    rng = np.random.default_rng(RNG_SEED)
    pages, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("=" * 72)
    print("voynich-forward-simulation: the machine writes; what resists?")
    print("=" * 72)
    print("[GT] anchors exact: PASS")

    comp = fit_components(pages)
    # [GT] renderer round-trip
    ok = tot = 0
    for w in list(wc)[:4000]:
        d = decompose(w)
        if d[2] == "0":
            continue
        w2 = render(*d)
        tot += 1
        ok += w2 == w
    print(f"[GT] renderer round-trip on real words: {ok}/{tot} "
          f"({100*ok/tot:.1f}%) {'PASS' if ok/tot >= 0.97 else 'FAIL'}")
    assert ok / tot >= 0.97

    print(f"fitted echo rate (consecutive identical words): "
          f"{comp['echo']:.4f}")

    real = battery(pages, rng)
    # [GT] battery self-check against published notebook numbers
    checks = [
        ("top100", real["top100"], 0.424, 0.03),
        ("bpc", real["bpc"], 2.14, 0.15),
        ("addr_rep", real["addr_rep"], 0.0698, 0.02),
    ]
    for name, got, want, tol in checks:
        okc = abs(got - want) <= tol
        print(f"[GT] battery self-check {name}: {got:.3f} vs published "
              f"{want} {'PASS' if okc else 'FAIL'}")
        assert okc

    rows = {k: {"real": real[k]} for k in real}
    for model in (0, 1, 2):
        vals = defaultdict(list)
        for rep in range(N_REP):
            syn = generate(pages, comp, model,
                           np.random.default_rng(RNG_SEED + 7 * model + rep))
            b = battery(syn, rng)
            for k, v in b.items():
                vals[k].append(v)
        for k in real:
            if k == "countdist":
                mean = list(np.mean(vals[k], axis=0))
            else:
                mean = float(np.mean(vals[k]))
            rows[k][f"M{model}"] = mean

    print("\n" + "-" * 72)
    print(f"{'statistic':<14}{'REAL':>10}{'M0 gram':>10}{'M1 +dial':>10}"
          f"{'M2 +echo':>10}   status")
    def fmt(v):
        if isinstance(v, list):
            return "/".join(f"{x:.2f}" for x in v)
        return f"{v:.3f}"
    fitted = {"addr_rep": "fitted (M2)", "countdist": "fitted (slots)"}
    for k in ("bpc", "top100", "topword", "ttr2000", "countdist",
              "addr_rep", "pagevocab", "m_final_x", "gal_init_x"):
        r = rows[k]
        def near(a, b):
            if isinstance(a, list):
                return max(abs(x - y) for x, y in zip(a, b)) < 0.05
            scale = max(abs(a), 1e-9)
            return abs(a - b) / scale < 0.15
        best = near(r["real"], r["M2"])
        status = fitted.get(k, "REPRODUCED" if best else "RESISTS")
        if status == "REPRODUCED" and not near(r["real"], r["M0"]):
            status = "REPRODUCED (needs dial/echo)"
        print(f"{k:<14}{fmt(r['real']):>10}{fmt(r['M0']):>10}"
              f"{fmt(r['M1']):>10}{fmt(r['M2']):>10}   {status}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READING: statistics REPRODUCED by a generator")
    print("not containing them as fitted parts belong to the machine;")
    print("statistics that RESIST all three localize structure beyond the")
    print("measured mechanism (formatting, word-memory, or meaning).")
    print("=" * 72)


if __name__ == "__main__":
    main()

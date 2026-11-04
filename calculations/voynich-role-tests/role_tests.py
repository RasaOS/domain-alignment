#!/usr/bin/env python3
"""
voynich-role-tests — do the four OPEN format roles find their symbols?

Following voynich-opcode-battery and voynich-line-format, the edge
roles of a record format (record start/end, block start) are nailed and
the interior roles (opcode field, operand, type tag) are strong. Four
roles remain open. One pre-registered test each:

R1 MODE-SHIFT (gallows). A mode-shifter changes DOWNSTREAM statistics
   persistently; a plain letter conditions only its neighbour.
   Test: JS divergence between unit-class distributions after gallows
   (k,t,p,f) vs after benches (ch,sh), at offsets 1..3 within the word,
   and the next-word first-class distribution. Noise floor: the
   within-family divergences (k vs t; ch vs sh). Reading: mode-shift if
   between-family divergence >> within-family floor AND persists at
   offset >=2 / next word. (Crossbar SPAN is untestable in this
   transliteration - no span encoding; limitation noted.)
R2 NULL/PADDING (y? o? e?). A null carries ~no contextual information
   and is removable: (a) rank glyphs by mean -log2 P(c | prev, next)
   (trigram, add-0.5); (b) delete the lowest-information candidates
   corpus-wide and measure the 90%-shape-inventory and top-100-word
   concentration. Reading: null-like if contextual info is far below
   the glyph average and deletion SHRINKS the template inventory while
   RAISING word-frequency concentration.
R3 TYPED OPERANDS (e-runs vs i-runs). Two value types should be
   near-mutually-exclusive within a word and own disjoint closers.
   Test: 2x2 co-occurrence (odds ratio, chi-square) + final-unit
   distributions of e-only vs i-only words (overlap coefficient).
R4 CONFIG HEADER (page line 1). If line 1 declares the page's
   settings: its words are atypical in FORM (already known: p/f) —
   but is it seed-like (predicts the page vocabulary) or
   metadata-like (less similar than other lines)? Test: per-page
   normalized similarity of line-l words to the rest of the page,
   l = 1..6, with a line-label permutation null.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: full-corpus anchors exact (863/469/211); JSD(P,P)=0 and
JSD bounds; manual chi-square == scipy; segmentation unit tests.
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

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")

BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")


def load():
    cur_page, cur_vars, lines = None, {}, []
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur_page, cur_vars = pm.group(1), dict(VAR_RE.findall(pm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            if toks:
                lines.append(dict(page=cur_page, para=(len(loc) >= 2 and loc[1] == "P"),
                                  tokens=toks))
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


def uclass(u):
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
        return u  # keep vowels distinct - shift effects may be vowel-specific
    if u in "qdslrnm":
        return u
    return "X"


def jsd(p, q):
    """Jensen-Shannon divergence (bits) between two Counters."""
    keys = set(p) | set(q)
    P = np.array([p.get(k, 0) for k in keys], float)
    Q = np.array([q.get(k, 0) for k in keys], float)
    P, Q = P / P.sum(), Q / Q.sum()
    M = (P + Q) / 2

    def kl(a, b):
        m = a > 0
        return float((a[m] * np.log2(a[m] / b[m])).sum())
    return 0.5 * kl(P, M) + 0.5 * kl(Q, M)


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


def chi2_v(tab):
    tab = np.asarray(tab, float)
    tab = tab[tab.sum(1) > 0][:, tab.sum(0) > 0]
    chi2, p, dof, _ = chi2_contingency(tab, correction=False)
    exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
    assert abs(((tab - exp) ** 2 / exp).sum() - chi2) < 1e-8
    k = min(tab.shape) - 1
    return chi2, p, dof, (math.sqrt(chi2 / (tab.sum() * k)) if k else 0.0)


def shape_inventory_90(words_counter, seg_fn):
    shapes = Counter()
    for w, n in words_counter.items():
        shapes[tuple(uclass(u) for u in seg_fn(w))] += n
    total, run, k = sum(shapes.values()), 0, 0
    for _, v in shapes.most_common():
        run += v; k += 1
        if run / total >= 0.9:
            return k
    return k


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-role-tests: R1 shift | R2 null | R3 typing | R4 header")
    print("=" * 72)

    # ground truths
    assert abs(jsd(Counter(a=5, b=5), Counter(a=5, b=5))) < 1e-12
    assert abs(jsd(Counter(a=1), Counter(b=1)) - 1.0) < 1e-12
    assert segment("qokeedy") == ["q", "o", "k", "ee", "d", "y"]
    assert lev("kitten", "sitting") == 3
    lines = load()
    wc = Counter(t for L in lines for t in L["tokens"])
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] jsd/lev/segmentation tests + anchors exact: PASS "
          f"({sum(wc.values())} tokens)")

    para = [L for L in lines if L["para"]]

    # ================================================================ R1
    print("\n" + "-" * 72)
    print("R1  MODE-SHIFT: downstream divergence, gallows vs bench")
    MARKERS = {"k": "G", "t": "G", "p": "G", "f": "G", "ch": "B", "sh": "B"}
    after = defaultdict(lambda: defaultdict(Counter))  # marker -> offset -> Counter
    nextw = defaultdict(Counter)                       # marker-family -> first class
    for L in para:
        toks = L["tokens"]
        for wi, w in enumerate(toks):
            u = segment(w)
            pos = next((i for i, x in enumerate(u) if x in MARKERS), None)
            if pos is None:
                continue
            m = u[pos]
            for off in (1, 2, 3):
                if pos + off < len(u):
                    after[m][off][uclass(u[pos + off])] += 1
            if wi + 1 < len(toks):
                nextw[MARKERS[m]][uclass(segment(toks[wi + 1])[0])] += 1

    for off in (1, 2, 3):
        g = Counter()
        for m in "ktpf":
            g.update(after[m][off])
        bch = Counter()
        for m in BENCH:
            bch.update(after[m][off])
        d_gb = jsd(g, bch)
        d_kt = jsd(after["k"][off], after["t"][off])
        d_chsh = jsd(after["ch"][off], after["sh"][off])
        ng, nb = sum(g.values()), sum(bch.values())
        print(f"offset {off}: JSD(gallows||bench)={d_gb:.4f}  "
              f"floors: k||t={d_kt:.4f} ch||sh={d_chsh:.4f}  "
              f"(n={ng}/{nb})")
    d_next = jsd(nextw["G"], nextw["B"])
    # floor for next-word: ch vs sh next-word distributions
    nx_ch, nx_sh = Counter(), Counter()
    for L in para:
        toks = L["tokens"]
        for wi, w in enumerate(toks[:-1]):
            u = segment(w)
            pos = next((i for i, x in enumerate(u) if x in ("ch", "sh")), None)
            if pos is not None and not any(x in ("k", "t", "p", "f") for x in u):
                (nx_ch if u[pos] == "ch" else nx_sh)[
                    uclass(segment(toks[wi + 1])[0])] += 1
    print(f"next-word first-class: JSD(G-word||B-word)={d_next:.4f}  "
          f"floor ch-word||sh-word={jsd(nx_ch, nx_sh):.4f}")

    # ================================================================ R2
    print("\n" + "-" * 72)
    print("R2  NULL/PADDING: contextual information per glyph")
    tri = Counter()
    ctx = Counter()
    stream_words = [w for L in para for w in L["tokens"]]
    for w in stream_words:
        s = "^" + w + "$"
        for i in range(1, len(s) - 1):
            tri[(s[i - 1], s[i], s[i + 1])] += 1
            ctx[(s[i - 1], s[i + 1])] += 1
    glyphs = Counter(c for w in stream_words for c in w)
    V = len(glyphs)
    info = {}
    for g in glyphs:
        tot_bits = n = 0
        for (a, c, b), k in tri.items():
            if c != g:
                continue
            p = (k + 0.5) / (ctx[(a, b)] + 0.5 * V)
            tot_bits += k * -math.log2(p)
            n += k
        info[g] = tot_bits / n
    mean_info = np.mean(list(info.values()))
    print(f"mean contextual info across glyph types: {mean_info:.3f} bits")
    print("glyph  freq   bits   (sorted ascending - null candidates on top)")
    for g in sorted(info, key=info.get)[:8]:
        print(f"   {g}   {glyphs[g]:>6}  {info[g]:>6.3f}")

    base_inv = shape_inventory_90(wc, segment)
    base_conc = sum(v for _, v in wc.most_common(100)) / sum(wc.values())
    print(f"\nbaseline: 90%-shape-inventory={base_inv}  "
          f"top-100-word concentration={base_conc:.3f}")
    cands = sorted(info, key=info.get)[:2] + ["d"]  # 2 lowest + control
    for g in cands:
        wc2 = Counter()
        for w, n in wc.items():
            w2 = w.replace(g, "")
            if w2:
                wc2[w2] += n
        inv = shape_inventory_90(wc2, segment)
        conc = sum(v for _, v in wc2.most_common(100)) / sum(wc2.values())
        tag = "control" if g == "d" else "candidate"
        print(f"delete '{g}' ({tag}): inventory {base_inv}->{inv}  "
              f"concentration {base_conc:.3f}->{conc:.3f}")

    # ================================================================ R3
    print("\n" + "-" * 72)
    print("R3  TYPED OPERANDS: e-runs vs i-runs")
    tab = np.zeros((2, 2))
    fin_e, fin_i = Counter(), Counter()
    for w, n in wc.items():
        u = segment(w)
        he = any(x[0] == "e" for x in u)
        hi = any(x[0] == "i" for x in u)
        tab[int(he), int(hi)] += n
        if he and not hi:
            fin_e[u[-1]] += n
        if hi and not he:
            fin_i[u[-1]] += n
    (n00, n01), (n10, n11) = tab
    orat = (n11 * n00) / max(n10 * n01, 1)
    chi2, p, dof, v = chi2_v(tab)
    exp11 = tab.sum(1)[1] * tab.sum(0)[1] / tab.sum()
    print(f"co-occurrence: neither={n00:.0f} i-only={n01:.0f} "
          f"e-only={n10:.0f} BOTH={n11:.0f} (expected both={exp11:.0f})")
    print(f"odds ratio={orat:.3f}  chi2={chi2:.0f} p={p:.1e} V={v:.3f}")
    both_ex = [w for w in wc if
               any(x[0] == "e" for x in segment(w)) and
               any(x[0] == "i" for x in segment(w))]
    both_n = sum(wc[w] for w in both_ex)
    top_both = sorted(both_ex, key=lambda w: -wc[w])[:5]
    print(f"words with BOTH: {both_n} tokens; top: "
          f"{[(w, wc[w]) for w in top_both]}")

    def topdist(c, k=6):
        t = sum(c.values())
        return "  ".join(f"{u}:{100*v/t:.0f}%" for u, v in c.most_common(k))
    print(f"final unit, e-only words: {topdist(fin_e)}")
    print(f"final unit, i-only words: {topdist(fin_i)}")
    keys = set(fin_e) | set(fin_i)
    te, ti = sum(fin_e.values()), sum(fin_i.values())
    overlap = sum(min(fin_e.get(k, 0) / te, fin_i.get(k, 0) / ti) for k in keys)
    print(f"closer-set overlap coefficient: {overlap:.3f} "
          f"(0 = fully disjoint closers, 1 = identical)")

    # ================================================================ R4
    print("\n" + "-" * 72)
    print("R4  CONFIG HEADER: is page line 1 seed-like or metadata-like?")
    pages = defaultdict(list)
    for L in para:
        pages[L["page"]].append(L["tokens"])
    LMAX = 6
    prof = defaultdict(list)   # line index -> normalized similarity scores
    raw = defaultdict(list)
    perm_prof = defaultdict(list)
    for pg, ls in pages.items():
        if len(ls) < LMAX + 1:
            continue
        allw = [w for l in ls for w in l]
        scores = []
        for li in range(LMAX):
            rest = [w for lj, l in enumerate(ls) for w in l if lj != li]
            vals = []
            for w in ls[li][:12]:
                cand = [rest[rng.integers(len(rest))] for _ in range(3)]
                vals.append(max(sim(w, c) for c in cand))
            scores.append(float(np.mean(vals)))
        mu = np.mean(scores)
        for li, s in enumerate(scores):
            raw[li].append(s)
            prof[li].append(s - mu)
        pl = rng.permutation(LMAX)
        for li, s in enumerate(scores):
            perm_prof[int(pl[li])].append(s - mu)
    print(f"pages used: {len(prof[0])}")
    print(f"{'line':>5} {'sim-to-page (norm)':>20} {'perm-null':>10}")
    for li in range(LMAX):
        m = np.mean(prof[li])
        se = np.std(prof[li]) / math.sqrt(len(prof[li]))
        print(f"{li+1:>5} {m:>+14.4f}±{se:.4f} {np.mean(perm_prof[li]):>+10.4f}")
    z1 = np.mean(prof[0]) / (np.std(prof[0]) / math.sqrt(len(prof[0])))
    print(f"line-1 z-score vs its own spread: {z1:+.1f}")
    # form atypicality of line 1 (p/f rate as known marker)
    pf1 = pfr = n1 = nr = 0
    for pg, ls in pages.items():
        if len(ls) < 2:
            continue
        for w in ls[0]:
            n1 += 1; pf1 += ("p" in w or "f" in w)
        for l in ls[1:]:
            for w in l:
                nr += 1; pfr += ("p" in w or "f" in w)
    print(f"line-1 p/f-word rate {pf1/n1:.3f} vs rest {pfr/nr:.3f} "
          f"(form atypicality, page-level)")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS (see header). Numbers above decide:")
    print("  R1 shift if between-family JSD >> within-family, persisting")
    print("  R2 null if low-info glyph deletion shrinks inventory + raises conc.")
    print("  R3 typed operands if OR<<1 and closer overlap ~ 0")
    print("  R4 seed-header if line-1 similarity elevated; metadata if depressed")
    print("=" * 72)


if __name__ == "__main__":
    main()

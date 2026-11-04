#!/usr/bin/env python3
"""
voynich-opcode-battery — does Voynichese behave like an instruction format?

Question: does the word/line structure of Voynichese fit an
"instruction" scheme — few fixed field-layouts (opcode class + operand
+ terminator), counter-like operand behaviour, and trace-like line
dependence — better than free-text behaviour?

Four pre-registered sub-tests (readings fixed before the run):

T1 TEMPLATE INVENTORY. Segment words into glyph units, abstract to
   class-sequence "shapes". Instruction-format prediction: a SMALL
   number of shapes covers 90% of tokens, far smaller than the
   within-word unit-shuffle null. Also positional class entropy.
T2 COUNTER STEPPING. For consecutive n-family pillar groups within a
   line: excess of repeat (delta=0) and step (|delta|=1) transitions
   over a permutation null -> operand/counter behaviour.
T3 VERTICAL DEPENDENCE. Mean similarity (1 - normalized Levenshtein)
   of each word to the word(s) directly above (previous line, same
   ordinal position +/-1) vs a random same-page word-pair baseline.
   Trace/copy prediction: vertical >> baseline. Language: ~ baseline.
T4 MODEL BAKE-OFF. Held-out per-character cross-entropy of
   (A) a character bigram model vs (B) a slot-grammar model
   P(word) = P(shape) * prod P(field-content | class). Prediction:
   B beats A on real text; B's margin collapses on unit-shuffled text.

Data: sibling topic's committed LSI 1.6e6 interlinear (transcriber H =
Takahashi), ../voynich-minim-contingency/LSI_ivtff_0d.txt.gz.

Ground truth: Takahashi anchors daiin=863/aiin=469/dain=211 (exact);
Levenshtein unit tests; bigram model recovers log2(V) on synthetic
uniform text to <2%.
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
N_BASE_PAIRS = 20000

# ------------------------------------------------------------ loading

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")


def load_lines():
    """Return list of dicts: page, lang, locus_type, tokens (clean)."""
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
            txt = re.sub(r"<[^>]*>", ".", lm.group(4))
            txt = txt.replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            if toks:
                lines.append(dict(page=cur_page, lang=cur_vars.get("L", "?"),
                                  ltype=lm.group(3), tokens=toks))
    return lines


# ------------------------------------------------- segmentation & shapes

BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")
GALLOWS = set("ktpf")
VOWEL = set("aoy")
DSLR = set("dslr")
TERM = set("nm")


def segment(word):
    """Greedy longest-match segmentation into glyph units."""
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


def classify(units):
    """Class symbol per unit; d/s/l/r are M mid-word, F word-final."""
    out = []
    for k, u in enumerate(units):
        last = (k == len(units) - 1)
        if u == "q":
            c = "Q"
        elif u in BENCHED:
            c = "GB"
        elif u in BENCH:
            c = "B"
        elif u[0] == "e":
            c = "E"
        elif u[0] == "i":
            c = "I"
        elif u in GALLOWS:
            c = "G"
        elif u in VOWEL:
            c = "V"
        elif u in TERM:
            c = "T"
        elif u in DSLR:
            c = "F" if last else "M"
        else:
            c = "X"
        out.append(c)
    return tuple(out)


# ------------------------------------------------------------ utilities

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


def entropy(counter):
    n = sum(counter.values())
    return -sum((v / n) * math.log2(v / n) for v in counter.values() if v)


GROUP_RE = re.compile(r"^(.*?)([ao])(i*)([nrm])$")


# ---------------------------------------------------------------- main

def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-opcode-battery: instruction-format tests T1-T4")
    print("=" * 72)

    # ---- ground truths
    assert lev("kitten", "sitting") == 3 and lev("abc", "abc") == 0
    assert lev("", "abc") == 3
    assert segment("qokeedy") == ["q", "o", "k", "ee", "d", "y"]
    assert segment("cthaiin") == ["cth", "a", "ii", "n"]
    assert classify(["d", "a", "ii", "n"]) == ("M", "V", "I", "T")
    print("[GT] levenshtein + segmentation unit tests: PASS")

    lines = load_lines()
    tokens = [t for L in lines for t in L["tokens"]]
    wc = Counter(tokens)
    anchors = {"daiin": 863, "aiin": 469, "dain": 211}
    for w, e in anchors.items():
        assert wc[w] == e, f"anchor {w}: got {wc[w]} expected {e}"
    print(f"[GT] word anchors exact: PASS   ({len(tokens)} tokens, "
          f"{len(lines)} lines)")

    # synthetic-uniform bigram sanity is checked inside T4 (below).

    # ================================================================ T1
    print("\n" + "-" * 72)
    print("T1  TEMPLATE INVENTORY (shapes = class sequences)")
    segs = {w: segment(w) for w in wc}
    shapes = Counter()
    for w, n in wc.items():
        shapes[classify(segs[w])] += n
    total = sum(shapes.values())

    def coverage_count(shape_counter, q):
        run, k = 0, 0
        for _, v in shape_counter.most_common():
            run += v; k += 1
            if run / total >= q:
                return k
        return k

    n50, n90, n95 = (coverage_count(shapes, q) for q in (0.5, 0.9, 0.95))
    print(f"distinct shapes: {len(shapes)}  | shapes for 50/90/95% coverage: "
          f"{n50}/{n90}/{n95}")
    print("top 10 shapes:")
    for sh, v in shapes.most_common(10):
        ex = [w for w in wc if classify(segs[w]) == sh][:1]
        print(f"   {'-'.join(sh):<18} {v:>6} ({100*v/total:4.1f}%)  e.g. {ex[0]}")

    # null: shuffle units within each word
    null_shapes = Counter()
    for w, n in wc.items():
        u = list(segs[w])
        rng.shuffle(u)
        null_shapes[classify(u)] += n
    n90_null = coverage_count(null_shapes, 0.9)
    print(f"NULL (within-word unit shuffle): distinct {len(null_shapes)}, "
          f"90% coverage needs {n90_null} shapes")
    print(f"T1 metric: real 90%-inventory / null = {n90}/{n90_null} "
          f"= {n90/n90_null:.2f}")

    # positional entropy of classes
    first = Counter(); last = Counter(); mid = Counter()
    for w, n in wc.items():
        cs = classify(segs[w])
        first[cs[0]] += n; last[cs[-1]] += n
        for c in cs[1:-1]:
            mid[c] += n
    print(f"class entropy: first-slot {entropy(first):.2f} bits | "
          f"mid {entropy(mid):.2f} | last-slot {entropy(last):.2f}")

    # ================================================================ T2
    print("\n" + "-" * 72)
    print("T2  COUNTER STEPPING (n-family, within-line consecutive groups)")
    seqs = []       # list of (prefix, count) sequences per line
    for L in lines:
        s = []
        for t in L["tokens"]:
            m = GROUP_RE.match(t)
            if m and m.group(4) == "n":
                s.append((m.group(1), len(m.group(3)) + 1))
        if len(s) >= 2:
            seqs.append(s)
    pairs = [(a, b) for s in seqs for a, b in zip(s, s[1:])]
    deltas = np.array([b[1] - a[1] for a, b in pairs])
    same_pref = np.array([a[0] == b[0] for a, b in pairs])
    n_pairs = len(deltas)
    p0, p1 = float((deltas == 0).mean()), float((abs(deltas) == 1).mean())
    print(f"consecutive n-group pairs in-line: {n_pairs}")
    print(f"observed  P(delta=0)={p0:.4f}  P(|delta|=1)={p1:.4f}  "
          f"P(same-prefix)={float(same_pref.mean()):.4f}")

    # null: permute counts across all group slots (preserve marginal)
    all_counts = np.array([c for s in seqs for _, c in s])
    lens = [len(s) for s in seqs]
    null_p0, null_p1 = [], []
    for _ in range(N_PERM):
        perm = rng.permutation(all_counts)
        d = []
        pos = 0
        for ln in lens:
            seg = perm[pos:pos + ln]
            d.append(np.diff(seg))
            pos += ln
        d = np.concatenate(d)
        null_p0.append((d == 0).mean())
        null_p1.append((abs(d) == 1).mean())
    null_p0, null_p1 = np.array(null_p0), np.array(null_p1)
    z0 = (p0 - null_p0.mean()) / null_p0.std()
    z1 = (p1 - null_p1.mean()) / null_p1.std()
    print(f"null       P(delta=0)={null_p0.mean():.4f}+-{null_p0.std():.4f}  "
          f"P(|delta|=1)={null_p1.mean():.4f}+-{null_p1.std():.4f}")
    print(f"z-scores:  repeat z={z0:+.1f}   step z={z1:+.1f}   "
          f"(p_perm repeat={float((null_p0>=p0).mean()):.4f}, "
          f"step={float((null_p1>=p1).mean()):.4f})")
    sp = deltas[same_pref]
    if len(sp) > 50:
        print(f"same-prefix pairs only (n={len(sp)}): "
              f"P(0)={float((sp==0).mean()):.3f} P(|1|)={float((abs(sp)==1).mean()):.3f}")
    ident = [(a, b) for a, b in pairs if a == b]
    print(f"identical consecutive groups (prefix+count): {len(ident)} "
          f"({100*len(ident)/n_pairs:.1f}% of pairs)")

    # ================================================================ T3
    print("\n" + "-" * 72)
    print("T3  VERTICAL vs HORIZONTAL DEPENDENCE (paragraph text)")
    para = [L for L in lines if "P" in L["ltype"]]
    by_page = defaultdict(list)
    for L in para:
        by_page[L["page"]].append(L["tokens"])
    v_sims, h_sims = [], []
    for page, ls in by_page.items():
        for prev, cur in zip(ls, ls[1:]):
            for j, w in enumerate(cur):
                cand = [prev[k] for k in (j - 1, j, j + 1) if 0 <= k < len(prev)]
                if cand:
                    v_sims.append(max(sim(w, c) for c in cand))
                if j > 0:
                    h_sims.append(sim(w, cur[j - 1]))
    # baseline: random same-page pairs
    flat = [(p, w) for p, ls in by_page.items() for l in ls for w in l]
    base = []
    page_words = defaultdict(list)
    for p, w in flat:
        page_words[p].append(w)
    pages = [p for p in page_words if len(page_words[p]) > 20]
    for _ in range(N_BASE_PAIRS):
        p = pages[rng.integers(len(pages))]
        ws = page_words[p]
        i, j = rng.integers(len(ws)), rng.integers(len(ws))
        if i != j:
            base.append(sim(ws[i], ws[j]))
    # positional control: same ordinal position but 4 lines up — if the
    # vertical effect is columnar/positional style, it survives distance;
    # if it is copying from the PREVIOUS line, it decays.
    d_sims = []
    for page, ls in by_page.items():
        for i in range(4, len(ls)):
            far, cur = ls[i - 4], ls[i]
            for j, w in enumerate(cur):
                cand = [far[k] for k in (j - 1, j, j + 1) if 0 <= k < len(far)]
                if cand:
                    d_sims.append(max(sim(w, c) for c in cand))
    v, h, b, d = map(np.mean, (v_sims, h_sims, base, d_sims))
    sb = np.std(base) / math.sqrt(len(base))
    print(f"mean similarity: word-above {v:.4f} (n={len(v_sims)}) | "
          f"4-lines-above {d:.4f} (n={len(d_sims)}) | "
          f"left-neighbour {h:.4f} (n={len(h_sims)}) | "
          f"random same-page {b:.4f}+-{sb:.4f}")
    print(f"excess over baseline: adjacent-vertical {v-b:+.4f} | "
          f"distant-vertical {d-b:+.4f} | horizontal {h-b:+.4f}")
    idv = np.mean([s == 1.0 for s in v_sims])
    idh = np.mean([s == 1.0 for s in h_sims])
    idb = np.mean([s == 1.0 for s in base])
    print(f"P(identical word): above {idv:.4f} | left {idh:.4f} | "
          f"random {idb:.4f}")

    # ================================================================ T4
    print("\n" + "-" * 72)
    print("T4  MODEL BAKE-OFF (held-out bits/char; 80/20 split by page)")

    def split_pages(all_lines):
        tr, te = [], []
        for L in all_lines:
            (te if (hash(L["page"]) % 5 == 0) else tr).append(L)
        return tr, te

    def bigram_fit(words):
        V = sorted(set("".join(words)) | {"^", "$"})
        idx = {c: i for i, c in enumerate(V)}
        C = np.full((len(V), len(V)), 0.5)
        for w in words:
            s = "^" + w + "$"
            for a, b in zip(s, s[1:]):
                C[idx[a], idx[b]] += 1
        P = C / C.sum(axis=1, keepdims=True)
        return idx, P

    def bigram_bits(words, idx, P):
        bits = chars = 0
        for w in words:
            s = "^" + w + "$"
            ok = all(c in idx for c in s)
            for a, b in zip(s, s[1:]):
                if ok:
                    bits += -math.log2(P[idx[a], idx[b]])
            chars += len(w) + 1
        return bits / chars

    def slot_fit(words):
        shape_c = Counter()
        content = defaultdict(Counter)
        for w in words:
            u = segment(w)
            cs = classify(u)
            shape_c[cs] += 1
            for c, unit in zip(cs, u):
                content[c][unit] += 1
        return shape_c, content

    def slot_bits(words, shape_c, content, oov_bits):
        n_tr = sum(shape_c.values())
        bits = chars = 0
        n_oov = 0
        for w in words:
            u = segment(w)
            cs = classify(u)
            chars += len(w) + 1
            if cs not in shape_c:
                n_oov += 1
                bits += oov_bits * (len(w) + 1)  # priced by fallback bigram
                continue
            b = -math.log2(shape_c[cs] / n_tr)
            for c, unit in zip(cs, u):
                cc = content[c]
                b += -math.log2((cc.get(unit, 0) + 0.5) /
                                (sum(cc.values()) + 0.5 * (len(cc) + 1)))
            bits += b
        return bits / chars, n_oov / len(words)

    def bakeoff(all_lines, label):
        tr_l, te_l = split_pages(all_lines)
        tr = [t for L in tr_l for t in L["tokens"]]
        te = [t for L in te_l for t in L["tokens"]]
        idx, P = bigram_fit(tr)
        bg = bigram_bits(te, idx, P)
        shape_c, content = slot_fit(tr)
        sl, oov = slot_bits(te, shape_c, content, bg)
        n_param_bg = len(idx) ** 2
        n_param_sl = len(shape_c) + sum(len(c) for c in content.values())
        print(f"{label:<22} bigram {bg:.3f} b/ch ({n_param_bg} par) | "
              f"slot {sl:.3f} b/ch ({n_param_sl} par, OOV {oov:.1%}) | "
              f"slot advantage {bg-sl:+.3f}")
        return bg - sl

    # sanity: bigram on uniform synthetic (6-char words over 8 chars).
    # analytic bits/word: 3 (start) + 5*log2(48/5) (interior: P=(5/6)/8)
    # + log2(6) (terminator: P($|c)=1/6), over 7 emissions/word.
    syn_alpha = "abcdefgh"
    syn = ["".join(rng.choice(list(syn_alpha), 6)) for _ in range(4000)]
    idx, P = bigram_fit(syn[:3000])
    got = bigram_bits(syn[3000:], idx, P)
    expect = (3 + 5 * math.log2(48 / 5) + math.log2(6)) / 7
    print(f"[GT] bigram on uniform synthetic: {got:.3f} b/ch "
          f"(analytic {expect:.3f}) "
          f"{'PASS' if abs(got - expect) < 0.05 else 'FAIL'}")

    adv_real = bakeoff(lines, "real corpus:")

    # shuffled-null corpus: units shuffled within words
    null_lines = []
    for L in lines:
        toks = []
        for t in L["tokens"]:
            u = segment(t)
            rng.shuffle(u)
            toks.append("".join(u))
        null_lines.append({**L, "tokens": toks})
    adv_null = bakeoff(null_lines, "unit-shuffled null:")
    print(f"T4 metric: slot-model advantage real {adv_real:+.3f} vs "
          f"shuffled {adv_null:+.3f} b/ch")

    # ---------------------------------------------------------- verdict
    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS:")
    print(f"  T1 format-like if 90%-inventory << null: {n90} vs {n90_null}")
    print(f"  T2 counter-like if repeat/step z >> 0:   z0={z0:+.1f} z1={z1:+.1f}")
    print(f"  T3 trace-like if vertical >> baseline:   {v-b:+.4f} "
          f"(horizontal {h-b:+.4f})")
    print(f"  T4 format-like if slot wins on real, not on shuffled: "
          f"{adv_real:+.3f} vs {adv_null:+.3f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
voynich-label-lexicon — extract the label lexicon against drawn objects.

voynich-semantic-candidates showed labels behave as name-like
designators (TTR 0.73, 85% singletons, q-starved 14x). This topic
EXTRACTS the lexicon: every label word, parsed under the compiled
grammar, mapped to the class of drawn object it attaches to — and runs
four pre-registered tests on it.

Object classes come from the transliteration itself (the drawings are
not inspected): locus subtype (Lf flask/jar, Ls star, Ln nymph, Lz
zodiac figure, Lt tube, Lc container, L0 generic) crossed with the
page section ($I: H herbal, P pharma, S stars/recipes, Z zodiac, B
biological, A astro, C cosmo). The subtype x section survey is printed
so the mapping is auditable.

Tests:
L1 CLASS PROFILES. Per object class: first-glyph distribution, o-initial
   rate, mode/type rates. (Known lore: star labels are o-initial rich —
   quantified here per class.)
L2 CROSS-CLASS REPEATS. Label types attached to more than one object
   class — shared referents or generic vocabulary; itemized.
L3 SELF-REFERENCE. Does a page's running text contain its own labels?
   Rate of label tokens whose word occurs in the SAME page's paragraph
   text, vs permutation nulls (random other page; random other page of
   the same section). Reading: labels-in-text >> null supports "text
   discusses the labeled things"; ~null supports label/text disjunction.
L4 ZODIAC UNIQUENESS. Within each zodiac page's label set: duplicate
   rate (are the ~30 figures per sign distinctly named?), and repeats
   of the same label across different zodiac pages.

Deliverable: label-lexicon.tsv (word, n, classes, pages, parse) —
committed beside this script.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; parser spot-checks; permutation nulls.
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

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")
GALLOWS = set("ktpf")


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


def brief_parse(word):
    """Compact parse string for the lexicon TSV."""
    u = segment(word)
    marker = next((x for x in u if x in BENCHED or x in BENCH or x in GALLOWS),
                  None)
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    vt = "E" if he and not hi else "I" if hi and not he else \
         "EI" if he and hi else "-"
    return f"{'q|' if 'q' in word else ''}{marker or '-'}|{vt}|{u[-1]}"


def load():
    cur_page, cur_vars = None, {}
    labels, para = [], defaultdict(list)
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
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if not toks or len(loc) < 2:
                continue
            sec = cur_vars.get("I", "?")
            if loc[1] == "P":
                para[cur_page].extend(toks)
            elif loc[1] == "L":
                subtype = loc[1:3]
                for t in toks:
                    labels.append(dict(word=t, page=cur_page, sec=sec,
                                       sub=subtype))
    return labels, para, wc


SEC_NAME = {"H": "plant", "P": "pharma", "S": "star", "Z": "zodiac",
            "B": "nymph", "A": "astro", "C": "cosmo", "T": "text"}


def obj_class(sub, sec):
    base = SEC_NAME.get(sec, sec)
    kind = {"Lf": "jar/flask", "Ls": "star", "Ln": "nymph", "Lz": "figure",
            "Lt": "tube", "Lc": "container", "L0": "item"}.get(sub, sub)
    return f"{base}:{kind}"


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-label-lexicon: the label lexicon vs drawn-object classes")
    print("=" * 72)

    assert brief_parse("okaiin") == "k|I|n" and brief_parse("qokeedy") == "q|k|E|y"
    labels, para, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] parse spot-checks + anchors exact: PASS")
    print(f"label tokens: {len(labels)}  types: "
          f"{len(set(l['word'] for l in labels))}")

    # subtype x section survey (auditable mapping)
    print("\nlocus-subtype x section (label tokens):")
    st = defaultdict(Counter)
    for l in labels:
        st[l["sub"]][l["sec"]] += 1
    for sub in sorted(st):
        print(f"   {sub}: {dict(st[sub])}")
    for l in labels:
        l["cls"] = obj_class(l["sub"], l["sec"])

    # ================================================================ L1
    print("\n" + "-" * 72)
    print("L1  CLASS PROFILES (classes with >=40 tokens)")
    by_cls = defaultdict(list)
    for l in labels:
        by_cls[l["cls"]].append(l["word"])
    print(f"{'class':<18}{'n':>5}{'types':>7}{'o-init':>8}{'q':>7}"
          f"{'gallows':>9}{'E':>6}{'I':>6}")
    for cls, ws in sorted(by_cls.items(), key=lambda kv: -len(kv[1])):
        if len(ws) < 40:
            continue
        n = len(ws)
        oi = sum(w[0] == "o" for w in ws) / n
        qr = sum("q" in w for w in ws) / n
        gal = sum(any(c in "ktpf" for c in w) for w in ws) / n
        he = sum(1 for w in ws if "e" in w.replace("ch", "").replace("sh", "")) / n
        hi = sum(1 for w in ws if "i" in w) / n
        print(f"{cls:<18}{n:>5}{len(set(ws)):>7}{oi:>8.2f}{qr:>7.3f}"
              f"{gal:>9.2f}{he:>6.2f}{hi:>6.2f}")
    text_oi = np.mean([w[0] == "o" for ws in para.values() for w in ws])
    print(f"(running-text o-initial rate: {text_oi:.2f})")

    # ================================================================ L2
    print("\n" + "-" * 72)
    print("L2  CROSS-CLASS REPEATED LABELS")
    cls_of = defaultdict(set)
    n_of = Counter()
    pages_of = defaultdict(set)
    for l in labels:
        cls_of[l["word"]].add(l["cls"])
        n_of[l["word"]] += 1
        pages_of[l["word"]].add(l["page"])
    multi = {w: c for w, c in cls_of.items() if len(c) > 1}
    print(f"label types in >1 object class: {len(multi)} "
          f"of {len(cls_of)}")
    for w, c in sorted(multi.items(), key=lambda kv: -n_of[kv[0]])[:10]:
        print(f"   {w:<10} n={n_of[w]:<3} classes: {sorted(c)}")

    # ================================================================ L3
    print("\n" + "-" * 72)
    print("L3  SELF-REFERENCE: does the page text mention its own labels?")
    text_pages = [p for p in para if len(para[p]) >= 30]
    text_sets = {p: set(para[p]) for p in text_pages}
    sec_of_page = {}
    for l in labels:
        sec_of_page[l["page"]] = l["sec"]
    usable = [l for l in labels if l["page"] in text_sets]
    obs = np.mean([l["word"] in text_sets[l["page"]] for l in usable])
    null_any, null_sec = [], []
    for _ in range(N_PERM):
        hits_a = hits_s = n_s = 0
        for l in usable:
            rp = text_pages[rng.integers(len(text_pages))]
            hits_a += l["word"] in text_sets[rp]
            same = [p for p in text_pages
                    if sec_of_page.get(p) == l["sec"] and p != l["page"]]
            if same:
                hits_s += l["word"] in text_sets[same[rng.integers(len(same))]]
                n_s += 1
        null_any.append(hits_a / len(usable))
        null_sec.append(hits_s / max(n_s, 1))
    null_any, null_sec = np.array(null_any), np.array(null_sec)
    print(f"labels with same-page text: {len(usable)}")
    print(f"P(label word occurs in OWN page text) = {obs:.3f}")
    print(f"null (random page)        = {null_any.mean():.3f}±{null_any.std():.3f}"
          f"  z={(obs-null_any.mean())/null_any.std():+.1f}")
    print(f"null (random same-section)= {null_sec.mean():.3f}±{null_sec.std():.3f}"
          f"  z={(obs-null_sec.mean())/null_sec.std():+.1f}")

    # ================================================================ L4
    print("\n" + "-" * 72)
    print("L4  ZODIAC LABEL UNIQUENESS")
    zpages = defaultdict(list)
    for l in labels:
        if l["sec"] == "Z":
            zpages[l["page"]].append(l["word"])
    dup_in = sum(len(ws) - len(set(ws)) for ws in zpages.values())
    tot_z = sum(len(ws) for ws in zpages.values())
    across = Counter(w for ws in zpages.values() for w in set(ws))
    rep_across = {w: c for w, c in across.items() if c > 1}
    print(f"zodiac pages: {len(zpages)}  label tokens: {tot_z}")
    print(f"duplicates WITHIN a page: {dup_in} "
          f"({100*dup_in/max(tot_z,1):.1f}%)")
    print(f"labels repeated ACROSS zodiac pages: {len(rep_across)} types; "
          f"top: {Counter(rep_across).most_common(6)}")

    # ------------------------------------------------- lexicon TSV
    rows = []
    for w in sorted(cls_of, key=lambda x: (-n_of[x], x)):
        rows.append("\t".join([
            w, str(n_of[w]), brief_parse(w),
            ",".join(sorted(cls_of[w])),
            ",".join(sorted(pages_of[w]))]))
    out = HERE / "label-lexicon.tsv"
    out.write_text("word\tn\tparse(q|mode|type|closer)\tobject_classes\tpages\n"
                   + "\n".join(rows) + "\n")
    print(f"\nlexicon written: {out.name} ({len(rows)} entries)")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: L1 class-specific profiles; L2 shared")
    print("referents; L3 text-discusses-labels vs disjunction; L4 distinct")
    print("naming of zodiac figures.")
    print("=" * 72)


if __name__ == "__main__":
    main()

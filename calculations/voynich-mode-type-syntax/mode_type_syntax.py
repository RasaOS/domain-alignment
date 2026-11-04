#!/usr/bin/env python3
"""
voynich-mode-type-syntax — does the mode flag select the operand type?

Following voynich-role-tests (gallows = word-scoped mode-shift; E-runs
vs I-runs = two mutually exclusive typed value fields), the syntax
question: are these independent axes, or does the mode select the type
— and is the Currier A/B dialect shift a shift of the TYPE SYSTEM?

Pre-registered sub-tests:

M1 MODE x TYPE. Marker class (none / B bench / G gallows / GB benched /
   B+G both-separate, x q-flag) against value type (I-only / E-only /
   both / none) over all tokens. Readings: SYNTAX if V >= ~0.3 with
   block structure; ORTHOGONAL if V < 0.1.
M2 TYPE x DIALECT, within-marker. Overall E-share (of typed words) in
   Currier A vs B, by section, and WITHIN each marker class. Readings:
   TYPE-MIGRATION if the same marker class shifts E-share strongly
   A->B (the recompilation signature at the type level);
   VOCABULARY-SWAP if type|marker is stable and only marker inventory
   moves.
M3 ORDERING. Among words with both a marker and a value run: fraction
   with the value strictly AFTER the first marker. Among typed words:
   fraction ending in that type's closer class (E: y/l/r/s/o/d;
   I: n/r/m/l/s — from role-tests) as the LAST unit. Readings:
   SYNTACTIC if marker->value >= ~90% and closer-final >= ~95%.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; segmentation unit tests; manual
chi-square == scipy asserted; type-classification spot checks
(qokeedy=E, daiin=I, chedaiin=both, ol=none).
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

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")


def load_tokens():
    cur_vars, out = {}, []
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur_vars = dict(VAR_RE.findall(pm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            for t in re.split(r"[.,\s]+", txt):
                if TOKEN_OK.match(t):
                    out.append((t, cur_vars.get("L", "?"), cur_vars.get("I", "?")))
    return out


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


def features(word):
    u = segment(word)
    has_gb = any(x in BENCHED for x in u)
    has_g = any(x in "ktpf" for x in u)
    has_b = any(x in BENCH for x in u)
    if has_gb:
        marker = "GB"
    elif has_g and has_b:
        marker = "B+G"
    elif has_g:
        marker = "G"
    elif has_b:
        marker = "B"
    else:
        marker = "none"
    q = "q" in word
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    vtype = "both" if (he and hi) else ("E" if he else ("I" if hi else "none"))
    # ordering: first marker unit index, first value-run index
    mi = next((k for k, x in enumerate(u)
               if x in BENCHED or x in BENCH or x in "ktpf"), None)
    vi = next((k for k, x in enumerate(u) if x[0] in "ei"), None)
    return u, marker, q, vtype, mi, vi


def chi2_v(tab):
    tab = np.asarray(tab, float)
    tab = tab[tab.sum(1) > 0][:, tab.sum(0) > 0]
    chi2, p, dof, _ = chi2_contingency(tab, correction=False)
    exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
    assert abs(((tab - exp) ** 2 / exp).sum() - chi2) < 1e-8
    k = min(tab.shape) - 1
    return chi2, p, dof, (math.sqrt(chi2 / (tab.sum() * k)) if k else 0.0)


def main():
    print("=" * 72)
    print("voynich-mode-type-syntax: M1 mode x type | M2 type x dialect | M3 order")
    print("=" * 72)

    # ground truths
    assert features("qokeedy")[3] == "E" and features("daiin")[3] == "I"
    assert features("chedaiin")[3] == "both" and features("ol")[3] == "none"
    assert features("okaiin")[1] == "G" and features("chedy")[1] == "B"
    assert features("cthaiin")[1] == "GB" and features("cheky")[1] == "B+G"
    toks = load_tokens()
    wc = Counter(t for t, _, _ in toks)
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print(f"[GT] feature spot-checks + anchors exact: PASS ({len(toks)} tokens)")

    F = [(features(t), lang, sec) for t, lang, sec in toks]

    # ================================================================ M1
    print("\n" + "-" * 72)
    print("M1  MODE x TYPE (all tokens)")
    marker_rows = ["none", "B", "G", "GB", "B+G"]
    vt_cols = ["I", "E", "both", "none"]
    tab = np.zeros((len(marker_rows) * 2, len(vt_cols)))
    names = []
    ri = {}
    for m in marker_rows:
        for qf in (False, True):
            ri[(m, qf)] = len(names)
            names.append(("q+" if qf else "") + m)
    for (u, m, q, vt, mi, vi), lang, sec in F:
        tab[ri[(m, q)], vt_cols.index(vt)] += 1
    chi2, p, dof, v = chi2_v(tab)
    print(f"{'marker':<8}" + "".join(f"{c:>8}" for c in vt_cols) + f"{'total':>8}"
          + f"{'  %E-of-typed':>14}")
    for nm, row in zip(names, tab):
        tot = row.sum()
        if tot < 20:
            continue
        typed = row[0] + row[1]
        eshare = row[1] / typed if typed else float("nan")
        print(f"{nm:<8}" + "".join(f"{x:>8.0f}" for x in row) + f"{tot:>8.0f}"
              + f"{100*eshare:>13.1f}%")
    print(f"chi2={chi2:.0f} dof={dof} p={p:.1e}  Cramer's V={v:.3f}")

    # ================================================================ M2
    print("\n" + "-" * 72)
    print("M2  TYPE x DIALECT (typed words only: E-only vs I-only)")
    def eshare(sel):
        e = sum(1 for (f, lang, sec) in F if f[3] == "E" and sel(f, lang, sec))
        i = sum(1 for (f, lang, sec) in F if f[3] == "I" and sel(f, lang, sec))
        return e, i, (e / (e + i) if e + i else float("nan"))
    for lang in "AB":
        e, i, s = eshare(lambda f, l, x, L=lang: l == L)
        print(f"Currier {lang}: E={e} I={i}  E-share={100*s:.1f}%")
    ea, ia, _ = eshare(lambda f, l, x: l == "A")
    eb, ib, _ = eshare(lambda f, l, x: l == "B")
    chi2, p, _, v = chi2_v(np.array([[ea, ia], [eb, ib]]))
    print(f"language x type: chi2={chi2:.0f} p={p:.1e} V={v:.3f}")
    print("\nby section ($I):")
    secs = Counter(sec for _, _, sec in F)
    for sec, n in secs.most_common(8):
        e, i, s = eshare(lambda f, l, x, S=sec: x == S)
        if e + i > 100:
            print(f"   {sec}: E-share={100*s:.1f}%  (E={e} I={i})")
    print("\nWITHIN-MARKER type migration (E-share A -> B):")
    print(f"{'marker':<8}{'A: E/I':>14}{'A %E':>7}{'B: E/I':>14}{'B %E':>7}"
          f"{'  chi2':>8}{'p':>10}")
    for m in ["none", "B", "G", "GB", "B+G"]:
        for qf in (False, True):
            nm = ("q+" if qf else "") + m
            ea, ia, sa = eshare(lambda f, l, x, M=m, Q=qf:
                                l == "A" and f[1] == M and f[2] == Q)
            eb, ib, sb = eshare(lambda f, l, x, M=m, Q=qf:
                                l == "B" and f[1] == M and f[2] == Q)
            if min(ea + ia, eb + ib) < 50:
                continue
            c2, pp, _, _ = chi2_v(np.array([[ea, ia], [eb, ib]]))
            print(f"{nm:<8}{f'{ea}/{ia}':>14}{100*sa:>6.1f}%"
                  f"{f'{eb}/{ib}':>14}{100*sb:>6.1f}%{c2:>8.0f}{pp:>10.1e}")

    # ================================================================ M3
    print("\n" + "-" * 72)
    print("M3  ORDERING (syntax check)")
    both_mv = [(f, l, s) for f, l, s in F
               if f[4] is not None and f[5] is not None]
    after = sum(1 for f, _, _ in both_mv if f[5] > f[4])
    print(f"words with marker AND value: {len(both_mv)}  "
          f"value AFTER marker: {after} ({100*after/len(both_mv):.1f}%)")
    E_CLOSERS = {"y", "l", "r", "s", "o", "d"}
    I_CLOSERS = {"n", "r", "m", "l", "s"}
    e_words = [f for f, _, _ in F if f[3] == "E"]
    i_words = [f for f, _, _ in F if f[3] == "I"]
    e_cf = sum(1 for f in e_words
               if f[0][-1] in E_CLOSERS or f[0][-1][0] == "e")
    i_cf = sum(1 for f in i_words
               if f[0][-1] in I_CLOSERS or f[0][-1][0] == "i")
    e_bare = sum(1 for f in e_words if f[0][-1][0] == "e")
    i_bare = sum(1 for f in i_words if f[0][-1][0] == "i")
    print(f"E-words ending in E-closer-or-bare-run: {100*e_cf/len(e_words):.1f}% "
          f"(bare unclosed e-run final: {100*e_bare/len(e_words):.1f}%)")
    print(f"I-words ending in I-closer-or-bare-run: {100*i_cf/len(i_words):.1f}% "
          f"(bare unclosed i-run final: {100*i_bare/len(i_words):.1f}%)")
    # value directly adjacent to marker?
    adj = sum(1 for f, _, _ in both_mv if f[5] - f[4] == 1)
    print(f"value IMMEDIATELY after marker (offset 1): "
          f"{100*adj/len(both_mv):.1f}% of marker+value words")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS (header): M1 syntax if V>=0.3; "
          "M2 migration if within-marker shifts; M3 syntactic if >=90/95%")
    print("=" * 72)


if __name__ == "__main__":
    main()

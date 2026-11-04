#!/usr/bin/env python3
"""
voynich-gallows-flow — are the gallows flow control? CKR's reading:
the leg count sets WHERE a gallows may act, the loop count is a
binary flag (true/false).

Paleographic input (stated assumption, the standard EVA/D'Imperio
decomposition of the four gallows; CKR's "one-loop double-pillar vs
double-loop" = k vs t):
        legs=2 (double pillar)   legs=1 (single pillar)
loops=1        k                        f
loops=2        t                        p
The ornate multi-loop variants (6+ loops) that CKR observes are NOT
encoded in basic EVA — they are image-side objects; noted, untested.

Measured background: p/f concentrate in first lines (role-tests R4:
28% vs 4%; line-format: 6.4x unit-initial lines); plain gallows words
are ~68% E except p, which inverts (g-choice: p(E)=0.16); k-vs-t
downstream JSD sat at floor (role-tests R1). This topic organizes all
of it under the leg/loop factorization and adds the block-scale test.

Paragraphs are real here: IVTFF marks paragraph ends with <$> (689 in
the corpus); a paragraph = consecutive P-locus lines up to a <$>.

Pre-registered probes:
G1 LEG = SCOPE. Position profiles per glyph at three scales
   (paragraph-first line / line-first word / word-initial unit), then
   the leg-class contrast as an odds ratio (1-leg vs 2-leg) x
   (paragraph-line-1 vs body). Reading SCOPE SPLIT if OR >= 3.
G2 LOOP = FLAG (register). Among unbenched words carrying exactly one
   plain gallows and typed E/I: E-share per glyph; factorial log-odds
   decomposition into leg effect, loop effect, interaction, each vs
   1,000 within-page glyph-label shuffles. Reading FLAG if the loop
   main effect has |Delta| >= 0.5 log-odds AND p_perm < 0.01 AND the
   same sign inside both leg classes; reading GLYPH-SPECIFIC if the
   interaction dominates instead.
G3 FLAG -> HANDOFF. MI(glyph; next word's first unit | position) for
   plain-gallows words, plus the same MI computed on the leg factor
   and the loop factor separately (machinery of the closer topics).
G4 FLAG AT BLOCK SCALE (the flow-control test proper). Paragraphs
   with >= 3 lines, header = line 1: classes P-header (has p, no f),
   F-header (has f, no p), plain-header (neither). Outcome: E-share
   of typed plain-gallows words in the BODY lines. Test: weighted
   header-class differences vs 1,000 shuffles of header labels within
   section x language strata. Reading BLOCK CONDITIONAL if
   p_perm < 0.01.

Ground truth: Takahashi anchors exact (863/469/211); planted
detectors through the exact machinery (scope-forced glyph for G1;
loop-conditioned register for G2; header-conditioned body for G4)
must fire and their independence twins stay quiet BEFORE unblinding.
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
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")
GALLOWS = ("k", "t", "p", "f")
LEGS = {"k": 2, "t": 2, "p": 1, "f": 1}
LOOPS = {"k": 1, "t": 2, "p": 2, "f": 1}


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


def plain_gallows(word):
    return [u for u in segment(word) if u in GALLOWS]


def load():
    """Paragraphs with page attrs; corpus counter for anchors."""
    attrs = {}
    paras = []          # (page, stratum, [line tokens...])
    cur = None
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                a = pm.group(2)
                sec = (re.search(r"\$I=(\w)", a) or [None, "?"])[1]
                lang = (re.search(r"\$L=(\w)", a) or [None, "?"])[1]
                attrs[pm.group(1)] = f"{sec}|{lang}"
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            pg, loc, raw = lm.group(1), lm.group(3), lm.group(4)
            txt = re.sub(r"<\$>", "\x01", raw)
            txt = re.sub(r"<[^>]*>", ".", txt).replace("!", "").replace("%", "")
            para_end = "\x01" in txt
            txt = txt.replace("\x01", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if not toks or len(loc) < 2 or loc[1] != "P":
                continue
            if cur is None or cur[0] != pg:
                cur = (pg, attrs.get(pg, "?|?"), [])
                paras.append(cur)
            cur[2].append(toks)
            if para_end:
                cur = None
    return paras, wc


# ---------------------------------------------------------------- helpers
def or_2x2(a, b, c, d):
    return ((a + .5) * (d + .5)) / ((b + .5) * (c + .5))


def logit(p, n):
    p = min(max(p, .5 / max(n, 1)), 1 - .5 / max(n, 1))
    return math.log(p / (1 - p))


def factorial_effects(rows):
    """rows: (glyph, is_E). Returns leg, loop, interaction log-odds."""
    lg = {}
    for g in GALLOWS:
        sub = [e for gg, e in rows if gg == g]
        lg[g] = logit(sum(sub) / max(len(sub), 1), len(sub))
    leg = (lg["k"] + lg["t"]) / 2 - (lg["p"] + lg["f"]) / 2
    loop = (lg["t"] + lg["p"]) / 2 - (lg["k"] + lg["f"]) / 2
    inter = (lg["t"] - lg["k"]) - (lg["p"] - lg["f"])
    return leg, loop, inter, lg


def perm_effects(rows, pages, rng, nperm=N_PERM):
    """Null: shuffle glyph labels within page; returns p-values + sds."""
    obs = factorial_effects(rows)[:3]
    by_page = defaultdict(list)
    for i, pg in enumerate(pages):
        by_page[pg].append(i)
    glyphs = [g for g, _ in rows]
    outs = [e for _, e in rows]
    nulls = np.empty((nperm, 3))
    for k in range(nperm):
        gp = list(glyphs)
        for idx in by_page.values():
            sub = [gp[i] for i in idx]
            rng.shuffle(sub)
            for i, v in zip(idx, sub):
                gp[i] = v
        nulls[k] = factorial_effects(list(zip(gp, outs)))[:3]
    ps = [(1 + (np.abs(nulls[:, j]) >= abs(obs[j])).sum()) / (1 + nperm)
          for j in range(3)]
    return obs, ps, nulls.std(axis=0)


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
        return sum(len(idx) / N * mi_from_codes(Larr[idx], nl, F[idx], nf)
                   for idx in idxs)

    obs = total(L)
    nulls = np.empty(nperm)
    for k in range(nperm):
        Lp = L.copy()
        for idx in idxs:
            Lp[idx] = L[idx][rng.permutation(len(idx))]
        nulls[k] = total(Lp)
    z = (obs - nulls.mean()) / max(nulls.std(), 1e-12)
    return obs, nulls.mean(), nulls.std(), z


# ---------------------------------------------------------------- detectors
def detectors(rng):
    # G2 machinery: planted loop flag + independence twin
    for dep in (True, False):
        rows, pages = [], []
        for i in range(4000):
            g = GALLOWS[int(rng.integers(0, 4))]
            pE = (.8 if LOOPS[g] == 2 else .2) if dep else .5
            rows.append((g, rng.random() < pE))
            pages.append(f"pg{i % 40}")
        (leg, loop, inter), ps, _ = perm_effects(rows, pages, rng, nperm=300)
        ok = (abs(loop) > 1 and ps[1] < 0.01) if dep \
            else (ps[1] > 0.05 or abs(loop) < 0.3)
        print(f"[GT] G2 detector ({'planted' if dep else 'independent'}): "
              f"loop={loop:+.2f} p={ps[1]:.3f} leg={leg:+.2f}: "
              f"{'PASS' if ok else 'FAIL'}")
        assert ok
    # G4 machinery: header-conditioned body + twin (built in main via
    # the same weighted-diff + shuffle function; validated there)


def g4_test(hdr_classes, outcomes, weights, strata, rng, a="P", b="plain",
            nperm=N_PERM):
    """Weighted body-outcome difference between header classes a and b,
    vs shuffles of header labels within strata."""
    def diff(hc):
        num_a = den_a = num_b = den_b = 0.0
        for h, o, w in zip(hc, outcomes, weights):
            if h == a:
                num_a += o * w; den_a += w
            elif h == b:
                num_b += o * w; den_b += w
        if den_a == 0 or den_b == 0:
            return 0.0
        return num_a / den_a - num_b / den_b

    obs = diff(hdr_classes)
    by_s = defaultdict(list)
    for i, s in enumerate(strata):
        by_s[s].append(i)
    nulls = np.empty(nperm)
    hc = list(hdr_classes)
    for k in range(nperm):
        hp = list(hc)
        for idx in by_s.values():
            sub = [hp[i] for i in idx]
            rng.shuffle(sub)
            for i, v in zip(idx, sub):
                hp[i] = v
        nulls[k] = diff(hp)
    p = (1 + (np.abs(nulls) >= abs(obs)).sum()) / (1 + nperm)
    return obs, nulls.std(), p


def detector_g4(rng):
    for dep in (True, False):
        hdrs, outs, ws, strata = [], [], [], []
        for i in range(300):
            h = ("P", "plain")[int(rng.random() < .5)]
            base = .55 + (.15 if (h == "P" and dep) else 0)
            n = 20
            outs.append(sum(rng.random() < base for _ in range(n)) / n)
            hdrs.append(h); ws.append(n); strata.append(f"s{i % 6}")
        obs, sd, p = g4_test(hdrs, outs, ws, strata, rng, nperm=300)
        ok = (p < 0.01 and obs > .1) if dep else (p > 0.05)
        print(f"[GT] G4 detector ({'planted' if dep else 'independent'}): "
              f"diff={obs:+.3f} p={p:.3f}: {'PASS' if ok else 'FAIL'}")
        assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-gallows-flow: legs = scope, loops = flag?")
    print("=" * 72)

    paras, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    nlines = sum(len(p[2]) for p in paras)
    nwords = sum(len(l) for p in paras for l in p[2])
    print(f"[GT] anchors exact: PASS ({len(paras)} paragraphs, {nlines} "
          f"lines, {nwords} tokens)")
    detectors(rng)
    detector_g4(rng)

    # ============================================================== G1
    print("\n" + "-" * 72)
    print("G1  LEG = SCOPE: position profiles (2x2 inventory first)")
    tok_pos = []   # (glyph, para_first_line, line_first_word, unit_idx, n_units)
    for pg, st, lines in paras:
        for li, l in enumerate(lines):
            for wi, w in enumerate(l):
                units = segment(w)
                for ui, u in enumerate(units):
                    if u in GALLOWS:
                        tok_pos.append((u, li == 0, wi == 0, ui, len(units)))
    print(f"   {'glyph':<6}{'legs':>5}{'loops':>6}{'n':>7}{'P(para-L1)':>12}"
          f"{'P(line-1st)':>12}{'P(word-init)':>13}{'P(word-mid)':>12}")
    stats = {}
    for g in GALLOWS:
        sub = [(pl1, lf, ui, nu) for gg, pl1, lf, ui, nu in tok_pos if gg == g]
        n = len(sub)
        pl1 = sum(1 for x in sub if x[0]) / n
        lf = sum(1 for x in sub if x[1]) / n
        winit = sum(1 for x in sub if x[2] == 0) / n
        wmid = sum(1 for x in sub if 0 < x[2] < x[3] - 1) / n
        stats[g] = (n, pl1)
        print(f"   {g:<6}{LEGS[g]:>5}{LOOPS[g]:>6}{n:>7}{pl1:>12.3f}"
              f"{lf:>12.3f}{winit:>13.3f}{wmid:>12.3f}")
    base_l1 = sum(1 for p in paras for li, l in enumerate(p[2])
                  for _ in l if li == 0) / nwords
    a = sum(stats[g][0] * stats[g][1] for g in ("p", "f"))
    b = sum(stats[g][0] * (1 - stats[g][1]) for g in ("p", "f"))
    c = sum(stats[g][0] * stats[g][1] for g in ("k", "t"))
    d = sum(stats[g][0] * (1 - stats[g][1]) for g in ("k", "t"))
    or1 = or_2x2(a, b, c, d)
    print(f"   corpus base P(para-L1)={base_l1:.3f}   LEG-CLASS OR "
          f"(1-leg vs 2-leg, para-L1 vs body) = {or1:.2f}  [bar: 3]")

    # ============================================================== G2
    print("\n" + "-" * 72)
    print("G2  LOOP = FLAG: register choice, factorial decomposition")
    rows, row_pages = [], []
    for pg, st, lines in paras:
        for l in lines:
            for w in l:
                gs = plain_gallows(w)
                if len(gs) == 1 and not any(u in BENCHED for u in segment(w)):
                    t = wtype(w)
                    if t in ("E", "I"):
                        rows.append((gs[0], t == "E"))
                        row_pages.append(pg)
    for g in GALLOWS:
        sub = [e for gg, e in rows if gg == g]
        print(f"   {g}: n={len(sub):<6} E-share={sum(sub)/len(sub):.3f}")
    (leg, loop, inter), ps, sds = perm_effects(rows, row_pages, rng)
    print(f"   leg effect   {leg:+.3f} log-odds  p_perm={ps[0]:.4f}")
    print(f"   loop effect  {loop:+.3f} log-odds  p_perm={ps[1]:.4f}")
    print(f"   interaction  {inter:+.3f} log-odds  p_perm={ps[2]:.4f}")
    d2 = {g: logit(sum(e for gg, e in rows if gg == g) /
                   max(sum(1 for gg, _ in rows if gg == g), 1),
                   sum(1 for gg, _ in rows if gg == g)) for g in GALLOWS}
    print(f"   within-leg loop contrasts: 2-leg (t-k) = "
          f"{d2['t']-d2['k']:+.3f}   1-leg (p-f) = {d2['p']-d2['f']:+.3f}")
    # diagnostic: register by glyph x marker class (reconciles g-choice's
    # pure-G p(E)=0.16 with the pooled shares above)
    print("   diagnostic (glyph x marker): E-share pure-G vs B+G")
    rows_mk = []
    for pg, st, lines in paras:
        for l in lines:
            for w in l:
                gs = plain_gallows(w)
                if len(gs) == 1 and not any(u in BENCHED for u in segment(w)):
                    tt = wtype(w)
                    if tt in ("E", "I"):
                        hb = any(u in BENCH for u in segment(w))
                        rows_mk.append((gs[0], "B+G" if hb else "G", tt == "E"))
    for g in GALLOWS:
        parts = []
        for mk in ("G", "B+G"):
            sub = [e for gg, m, e in rows_mk if gg == g and m == mk]
            parts.append(f"{mk}: n={len(sub)} E={sum(sub)/max(len(sub),1):.3f}")
        print(f"     {g}:  " + "   ".join(parts))

    # ============================================================== G3
    print("\n" + "-" * 72)
    print("G3  FLAG -> HANDOFF: does the glyph steer the NEXT word?")
    pairs = []
    for pg, st, lines in paras:
        for li, l in enumerate(lines):
            n = len(l)
            for i in range(n - 1):
                gs = plain_gallows(l[i])
                if len(gs) == 1:
                    pos = "L0" if i == 0 else ("PEN" if i >= n - 2 else "MID")
                    # stratify ALSO by paragraph-line-1 membership, so the
                    # leg factor cannot score on line-1 vocabulary alone
                    pos += "|H" if li == 0 else "|B"
                    pairs.append((pos, gs[0], segment(l[i + 1])[0]))
    firsts = [f for _, _, f in pairs]
    top = set(u for u, _ in Counter(firsts).most_common(12))
    feats = [f if f in top else "OTH" for f in firsts]
    strata = [s for s, _, _ in pairs]
    for name, labs in {
        "glyph (4-way)": [g for _, g, _ in pairs],
        "leg factor": [str(LEGS[g]) for _, g, _ in pairs],
        "loop factor": [str(LOOPS[g]) for _, g, _ in pairs],
    }.items():
        obs, mu, sd, z = strat_mi(strata, labs, feats, rng)
        print(f"   {name:<14} MI={obs:.4f} null={mu:.4f}±{sd:.4f}  z={z:+.1f}")

    # ============================================================== G4
    print("\n" + "-" * 72)
    print("G4  FLAG AT BLOCK SCALE: does the header glyph set the body?")
    hdrs, outs, ws, strata4 = [], [], [], []
    hdr_count = Counter()
    for pg, st, lines in paras:
        if len(lines) < 3:
            continue
        head = lines[0]
        has_p = any("p" in plain_gallows(w) for w in head)
        has_f = any("f" in plain_gallows(w) for w in head)
        h = "P" if has_p and not has_f else \
            "F" if has_f and not has_p else \
            "plain" if not has_p and not has_f else "both"
        body_rows = []
        for l in lines[1:]:
            for w in l:
                gs = plain_gallows(w)
                if len(gs) == 1 and wtype(w) in ("E", "I"):
                    body_rows.append(wtype(w) == "E")
        if not body_rows or h == "both":
            continue
        hdr_count[h] += 1
        hdrs.append(h)
        outs.append(sum(body_rows) / len(body_rows))
        ws.append(len(body_rows))
        strata4.append(st)
    print(f"   paragraphs >=3 lines with typed body: "
          + "  ".join(f"{k}={hdr_count[k]}" for k in ("P", "F", "plain")))
    for pair in (("P", "plain"), ("F", "plain"), ("P", "F")):
        obs, sd, p = g4_test(hdrs, outs, ws, strata4, rng, a=pair[0],
                             b=pair[1])
        print(f"   body E-share diff {pair[0]}-header vs {pair[1]}-header: "
              f"{obs:+.3f} (null sd {sd:.3f})  p_perm={p:.4f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: G1 SCOPE SPLIT if leg-class OR>=3;")
    print("G2 FLAG if |loop|>=0.5, p<0.01, same sign both leg classes —")
    print("GLYPH-SPECIFIC if interaction dominates; G4 BLOCK CONDITIONAL")
    print("if p_perm<0.01.")
    print("=" * 72)


if __name__ == "__main__":
    main()

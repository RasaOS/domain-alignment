#!/usr/bin/env python3
"""
voynich-space-redundancy — are the spaces redundant given the symbols?

CKR's compiler claim, made testable: "they could use spacing and mix
up the words because a compiler wouldn't care — it uses the symbols
to know everything it needs." If the word format is self-delimiting
(like an instruction encoding, where the closer alphabet seals every
token), then the SPACES CARRY ~NO INFORMATION: strip them and the
boundaries are recoverable from the glyph stream alone. Natural
language is famously not like this — although medieval readers did
manage scriptio continua, segmenting Latin from letters alone is
genuinely ambiguous. So the test is comparative: identical machinery
on the Voynich corpus and on a size-matched Vulgate Latin excerpt
(34,505 tokens vs 34,485; derivation in derive_latin_excerpt.py,
source sha256-stamped).

Pre-registered probes (train on even lines, test on odd lines, both
corpora — the split tests generalization, not memorized lines):
S1 LOCAL BOUNDARY INFORMATION. For every gap between adjacent glyphs
   in the de-spaced stream, predict "boundary here?" from the local
   pair (left glyph, right glyph); Laplace-smoothed counts from the
   train half, cross-entropy in bits/gap on the test half, against
   the unconditional boundary entropy H_base. Redundant spacing =
   residual near zero.
S2 SYMBOL-ONLY RE-SEGMENTATION. Viterbi segmentation of each
   de-spaced test line under a train-half unigram lexicon (char-model
   OOV escape), scored as boundary precision/recall/F1.
S3 THE ONE-RULE TOKENIZER (Voynich only, descriptive): cut after
   every glyph in {y,n,m,s}, plus before every q. The dumbest
   compiler front-end the grammar suggests.

Pre-registered readings (fixed before the real run):
  SPACES REDUNDANT  if Voynich S1 residual <= 0.15 bits/gap AND S2
                    F1 >= 0.90 AND both beat Latin (lower residual,
                    higher F1).
  LANGUAGE-LIKE     if Voynich within 0.05 bits and 3 F1 points of
                    Latin.
  MIXED             otherwise; report as measured.

Ground truth: Takahashi anchors exact (863/469/211); a planted
self-delimiting code (terminator discipline) must score near-perfect
through the exact S1+S2 machinery, and a planted non-delimiting code
(no terminator, ambiguous concatenations) must degrade it — BEFORE
the real corpora are unblinded.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
LATIN = HERE / "latin-excerpt.txt.gz"
RNG_SEED = 360

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")
MAXWORD = 14


def load_voynich():
    lines = []
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            loc = lm.group(3)
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if toks and len(loc) >= 2 and loc[1] == "P":
                lines.append(toks)
    return lines, wc


def load_latin():
    with gzip.open(LATIN, "rt", encoding="ascii") as fh:
        return [l.split() for l in fh if l.strip()]


# ---------------------------------------------------------------- S1
def boundary_pairs(lines):
    """Per line: [(left_char, right_char, is_boundary), ...]."""
    out = []
    for toks in lines:
        stream = "".join(toks)
        bset = set(np.cumsum([len(t) for t in toks[:-1]]))
        for i in range(1, len(stream)):
            out.append((stream[i - 1], stream[i], i in bset))
    return out


def s1_local_info(train_lines, test_lines):
    tr = boundary_pairs(train_lines)
    te = boundary_pairs(test_lines)
    counts = defaultdict(lambda: [0.5, 0.5])   # Laplace 0.5
    nb = b = 0
    for l, r, y in tr:
        counts[(l, r)][int(y)] += 1
        b += y
        nb += 1
    p_base = b / nb
    hx = 0.0
    for l, r, y in te:
        c0, c1 = counts[(l, r)]
        p1 = c1 / (c0 + c1)
        hx += -math.log2(p1 if y else 1 - p1)
    h_cond = hx / len(te)
    h_base = -sum(q * math.log2(q) for q in (p_base, 1 - p_base))
    n_words = sum(len(l) for l in test_lines)
    return h_base, h_cond, h_cond * len(te) / n_words


# ---------------------------------------------------------------- S2
def s2_viterbi(train_lines, test_lines):
    lex = Counter(w for l in train_lines for w in l)
    n_tok = sum(lex.values())
    logp = {w: math.log(c / n_tok) for w, c in lex.items()}
    cc = Counter(ch for l in train_lines for w in l for ch in w)
    n_ch = sum(cc.values())
    logc = {ch: math.log(c / n_ch) for ch, c in cc.items()}
    OOV = math.log(1e-6)

    def wscore(w):
        s = logp.get(w)
        if s is not None:
            return s
        return OOV + sum(logc.get(ch, math.log(1e-4)) for ch in w)

    tp = fp = fn = 0
    for toks in test_lines:
        stream = "".join(toks)
        true_b = set(np.cumsum([len(t) for t in toks[:-1]]))
        n = len(stream)
        best = [-1e18] * (n + 1)
        back = [0] * (n + 1)
        best[0] = 0.0
        for i in range(1, n + 1):
            for j in range(max(0, i - MAXWORD), i):
                s = best[j] + wscore(stream[j:i])
                if s > best[i]:
                    best[i], back[i] = s, j
        cuts = set()
        i = n
        while i > 0:
            j = back[i]
            if j > 0:
                cuts.add(j)
            i = j
        tp += len(cuts & true_b)
        fp += len(cuts - true_b)
        fn += len(true_b - cuts)
    prec = tp / max(tp + fp, 1)
    rec = tp / max(tp + fn, 1)
    f1 = 2 * prec * rec / max(prec + rec, 1e-9)
    return prec, rec, f1


# ---------------------------------------------------------------- S3
def s3_rule(test_lines):
    tp = fp = fn = 0
    for toks in test_lines:
        stream = "".join(toks)
        true_b = set(np.cumsum([len(t) for t in toks[:-1]]))
        cuts = set()
        for i in range(1, len(stream)):
            if stream[i - 1] in "ynms" or stream[i] == "q":
                cuts.add(i)
        tp += len(cuts & true_b)
        fp += len(cuts - true_b)
        fn += len(true_b - cuts)
    prec = tp / max(tp + fp, 1)
    rec = tp / max(tp + fn, 1)
    return prec, rec, 2 * prec * rec / max(prec + rec, 1e-9)


def split(lines):
    return lines[0::2], lines[1::2]


def battery(name, lines):
    tr, te = split(lines)
    h_base, h_cond, bpw = s1_local_info(tr, te)
    prec, rec, f1 = s2_viterbi(tr, te)
    print(f"   {name:<22} S1: H_base={h_base:.3f} residual={h_cond:.3f} "
          f"b/gap ({100*(1-h_cond/h_base):.1f}% absorbed; "
          f"{bpw:.3f} b/word)   S2: P={prec:.3f} R={rec:.3f} F1={f1:.3f}")
    return h_cond, f1, h_base


# ---------------------------------------------------------------- detectors
def detectors(rng):
    def mk_lines(vocab, n_lines=1200, wpl=8):
        return [[vocab[int(rng.integers(0, len(vocab)))]
                 for _ in range(wpl)] for _ in range(n_lines)]

    # planted SELF-DELIMITING: every word ends in the terminator 'z',
    # 'z' never internal — a sealed instruction format
    vocab_sd = list({"".join("abcdefgh"[int(rng.integers(0, 8))]
                             for _ in range(int(rng.integers(2, 6)))) + "z"
                     for _ in range(300)})
    # planted NON-DELIMITING: small alphabet, no terminator — ambiguous
    vocab_nd = list({"".join("abc"[int(rng.integers(0, 3))]
                             for _ in range(int(rng.integers(2, 8))))
                     for _ in range(300)})
    res = {}
    for nm, vb in (("self-delimiting", vocab_sd), ("non-delimiting", vocab_nd)):
        h_cond, f1, h_base = battery(f"[GT] {nm}", mk_lines(vb))
        res[nm] = (h_cond, f1, h_base)
    hc_sd, f1_sd, hb_sd = res["self-delimiting"]
    hc_nd, f1_nd, hb_nd = res["non-delimiting"]
    ok = (hc_sd < 0.15 * hb_sd and f1_sd > 0.93
          and hc_nd > 0.4 * hb_nd and f1_nd < 0.85)
    print(f"[GT] separation: {'PASS' if ok else 'FAIL'} "
          f"(sealed: residual {hc_sd:.3f}, F1 {f1_sd:.3f} | "
          f"ambiguous: residual {hc_nd:.3f}, F1 {f1_nd:.3f})")
    assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-space-redundancy: does the stream need its spaces?")
    print("=" * 72)

    v_lines, wc = load_voynich()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    l_lines = load_latin()
    print(f"[GT] anchors exact: PASS  (voynich {sum(map(len, v_lines))} "
          f"tokens / latin {sum(map(len, l_lines))} tokens)")
    detectors(rng)

    print("\n" + "-" * 72)
    print("S1 + S2 on the real corpora (train even lines, test odd)")
    v_res, v_f1, v_hb = battery("VOYNICH", v_lines)
    l_res, l_f1, l_hb = battery("LATIN (Vulgate)", l_lines)

    print("\n" + "-" * 72)
    print("S3  the one-rule tokenizer (voynich): cut after y/n/m/s, before q")
    _, te = split(v_lines)
    p3, r3, f13 = s3_rule(te)
    print(f"   precision={p3:.3f}  recall={r3:.3f}  F1={f13:.3f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: SPACES REDUNDANT if voynich residual")
    print("<=0.15 b/gap AND F1>=0.90 AND both beat latin; LANGUAGE-LIKE if")
    print("within 0.05 b and 3 F1 points of latin; MIXED otherwise.")
    print(f"   voynich: residual={v_res:.3f} F1={v_f1:.3f}   "
          f"latin: residual={l_res:.3f} F1={l_f1:.3f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

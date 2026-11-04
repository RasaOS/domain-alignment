#!/usr/bin/env python3
"""
voynich-genre-battery — is the machine signature a GENRE effect or a
SYSTEM effect?

The question: 34 topics established the Voynich "machine signature":
symbol-determined spacing, a concentrated typed closer alphabet with
handoff syntax, line-edge field typing, a compositional (over-cutting)
lexicon, adjacent-word echo. Maybe that's just what PROCEDURAL text
looks like — recipes and instructions are formulaic, repetitive,
imperative. Or maybe no natural text, whatever its genre, sits where
the Voynich sits. Test: run one six-axis battery, identical machinery,
on three corpora —
  VOYNICH      paragraph lines (34,485 tokens)
  NARRATIVE    Vulgate Latin (latin-excerpt.txt.gz, 34,505 tokens,
               from the space-redundancy topic, source sha-stamped)
  PROCEDURAL   Apicius' recipe collection + Cato's De Agri Cultura
               (procedural-excerpt.txt.gz, 22,073 tokens, CLTK mirror
               of The Latin Library @ 76229ac, derivation committed)
All three stride-sampled to the smallest corpus's token count so MI
estimates face equal data.

The six axes (each a scalar; machinery from prior topics):
  A SPACE      fraction of spacing information absorbed by a 2-glyph
               window (space-redundancy S1)
  B CLOSERS    share of tokens ending in the corpus's top-6 final
               glyphs (the closer-alphabet concentration)
  C HANDOFF    excess MI(final char t ; first char t+1 | position)
               over within-stratum shuffles (emission-syntax machinery)
  D EDGES      excess MI(line position L0/MID/LAST ; first char) over
               within-line shuffles (line-format edge typing)
  E OVER-CUT   Viterbi re-segmentation recall minus precision (the
               compositional-lexicon signature: over-cutting)
  F ECHO       adjacent identical-word rate per 1,000 in-line pairs

Score per axis: lambda = (procedural - narrative)/(voynich - narrative)
— 0 means procedure looks like narrative, 1 means procedure reaches
the Voynich. Axes where |voynich - narrative| is too small to orient
(< 3x the machinery's shuffle sd where applicable) are dropped from
the median.

Pre-registered readings (fixed before the real run):
  SYSTEM EFFECT  if median lambda <= 0.25 — genre does not move Latin
                 meaningfully toward the Voynich; the signature is the
                 system's, not the genre's.
  GENRE EFFECT   if median lambda >= 0.5 — procedural writing covers
                 at least half the distance; the Voynich could be an
                 extreme of procedural genre.
  MIXED          otherwise; per-axis detail decides what moved.

Ground truth: Takahashi anchors exact (863/469/211); the C machinery
must fire on a planted handoff synthetic and stay quiet on iid; the A
machinery must separate sealed vs ambiguous planted codes — all
before the real corpora are unblinded; sampled corpus sizes must
match within 2%.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
LATIN = HERE.parent / "voynich-space-redundancy" / "latin-excerpt.txt.gz"
PROC = HERE / "procedural-excerpt.txt.gz"
RNG_SEED = 360
N_PERM = 500
MAXWORD = 14

LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")


def load_voynich():
    lines, wc = [], Counter()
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


def load_gz(path):
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return [l.split() for l in fh if l.strip()]


def stride_sample(lines, target):
    """Deterministic spread-sample of whole lines to ~target tokens."""
    total = sum(len(l) for l in lines)
    frac = min(1.0, target / total)
    out, acc = [], 0.0
    for l in lines:
        acc += frac
        if acc >= 1.0:
            out.append(l)
            acc -= 1.0
    # trim tail to not overshoot by more than a line
    tot = 0
    kept = []
    for l in out:
        if tot >= target:
            break
        kept.append(l)
        tot += len(l)
    return kept


# ---------------------------------------------------------------- axis A
def axis_space(lines):
    tr, te = lines[0::2], lines[1::2]
    counts = defaultdict(lambda: [0.5, 0.5])
    nb = b = 0
    for toks in tr:
        stream = "".join(toks)
        bset = set(np.cumsum([len(t) for t in toks[:-1]]))
        for i in range(1, len(stream)):
            counts[(stream[i - 1], stream[i])][int(i in bset)] += 1
            b += i in bset
            nb += 1
    p_base = b / nb
    h_base = -sum(q * math.log2(q) for q in (p_base, 1 - p_base))
    hx = n = 0
    for toks in te:
        stream = "".join(toks)
        bset = set(np.cumsum([len(t) for t in toks[:-1]]))
        for i in range(1, len(stream)):
            c0, c1 = counts[(stream[i - 1], stream[i])]
            p1 = c1 / (c0 + c1)
            hx += -math.log2(p1 if i in bset else 1 - p1)
            n += 1
    return 1 - (hx / n) / h_base    # fraction absorbed


# ---------------------------------------------------------------- axis B
def axis_closers(lines):
    fin = Counter(w[-1] for l in lines for w in l)
    top6 = sum(c for _, c in fin.most_common(6))
    return top6 / sum(fin.values())


# ---------------------------------------------------------------- MI core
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
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (pl @ pf)[nz])).sum())


def strat_mi_excess(strata, labels, feats, rng, nperm=N_PERM):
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
    sd = max(nulls.std(), 1e-12)
    return obs - nulls.mean(), (obs - nulls.mean()) / sd


def bucket(vals, top_k=12):
    top = set(v for v, _ in Counter(vals).most_common(top_k))
    return [v if v in top else "OTH" for v in vals]


# ---------------------------------------------------------------- axis C
def axis_handoff(lines, rng):
    strata, labs, feats = [], [], []
    for l in lines:
        n = len(l)
        for i in range(n - 1):
            strata.append("L0" if i == 0 else ("PEN" if i >= n - 2 else "MID"))
            labs.append(l[i][-1])
            feats.append(l[i + 1][0])
    return strat_mi_excess(strata, bucket(labs), bucket(feats), rng)


# ---------------------------------------------------------------- axis D
def axis_edges(lines, rng):
    """MI(position; first char) vs within-line word shuffles."""
    def stat(ls):
        pos, firsts = [], []
        for l in ls:
            n = len(l)
            for i, w in enumerate(l):
                pos.append("L0" if i == 0 else ("LAST" if i == n - 1 else "MID"))
                firsts.append(w[0])
        P, np_ = code(pos)
        F, nf = code(bucket(firsts))
        return mi_from_codes(P, np_, F, nf)

    obs = stat(lines)
    nulls = np.empty(N_PERM)
    for k in range(N_PERM):
        shuf = []
        for l in lines:
            l2 = list(l)
            rng.shuffle(l2)
            shuf.append(l2)
        nulls[k] = stat(shuf)
    sd = max(nulls.std(), 1e-12)
    return obs - nulls.mean(), (obs - nulls.mean()) / sd


# ---------------------------------------------------------------- axis E
def axis_overcut(lines):
    tr, te = lines[0::2], lines[1::2]
    lex = Counter(w for l in tr for w in l)
    n_tok = sum(lex.values())
    logp = {w: math.log(c / n_tok) for w, c in lex.items()}
    cc = Counter(ch for l in tr for w in l for ch in w)
    n_ch = sum(cc.values())
    logc = {ch: math.log(c / n_ch) for ch, c in cc.items()}
    OOV = math.log(1e-6)

    def wscore(w):
        s = logp.get(w)
        if s is not None:
            return s
        return OOV + sum(logc.get(ch, math.log(1e-4)) for ch in w)

    tp = fp = fn = 0
    for toks in te:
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
    return rec - prec, prec, rec


# ---------------------------------------------------------------- axis F
def axis_echo(lines):
    pairs = reps = 0
    for l in lines:
        for i in range(len(l) - 1):
            pairs += 1
            reps += l[i] == l[i + 1]
    return 1000 * reps / max(pairs, 1)


# ---------------------------------------------------------------- detectors
def detectors(rng):
    # C machinery: planted handoff vs iid
    for dep in (True, False):
        lines = []
        vocab = ("dain", "dair", "qoky", "chdy")
        for _ in range(800):
            ln = []
            for t in range(8):
                if not dep:
                    # true iid twin: every word an independent draw
                    ln.append(vocab[int(rng.integers(0, 4))])
                elif not ln or ln[-1][-1] == "y":
                    ln.append("dain" if rng.random() < .5 else "dair")
                else:
                    pr = .7 if ln[-1][-1] == "r" else .1
                    ln.append("qoky" if rng.random() < pr else "chdy")
            lines.append(ln)
        ex, z = axis_handoff(lines, rng)
        ok = (z > 5) if dep else (abs(z) < 3)
        print(f"[GT] C detector ({'planted' if dep else 'iid'}): "
              f"excess={ex:.4f} z={z:+.1f}: {'PASS' if ok else 'FAIL'}")
        assert ok
    # A machinery: sealed vs ambiguous codes
    vocab_sd = list({"".join("abcdefgh"[int(rng.integers(0, 8))]
                             for _ in range(int(rng.integers(2, 6)))) + "z"
                     for _ in range(200)})
    vocab_nd = list({"".join("abc"[int(rng.integers(0, 3))]
                             for _ in range(int(rng.integers(2, 8))))
                     for _ in range(200)})
    res = {}
    for nm, vb in (("sealed", vocab_sd), ("ambig", vocab_nd)):
        lines = [[vb[int(rng.integers(0, len(vb)))] for _ in range(8)]
                 for _ in range(600)]
        res[nm] = axis_space(lines)
    ok = res["sealed"] > 0.9 and res["ambig"] < 0.2
    print(f"[GT] A detector: sealed absorbed={res['sealed']:.3f}, "
          f"ambiguous={res['ambig']:.3f}: {'PASS' if ok else 'FAIL'}")
    assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-genre-battery: genre effect or system effect?")
    print("=" * 72)

    v_lines, wc = load_voynich()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    n_lines = load_gz(LATIN)
    p_lines = load_gz(PROC)
    target = min(sum(map(len, x)) for x in (v_lines, n_lines, p_lines))
    corp = {
        "VOYNICH": stride_sample(v_lines, target),
        "NARRATIVE (Vulgate)": stride_sample(n_lines, target),
        "PROCEDURAL (Apic+Cato)": stride_sample(p_lines, target),
    }
    sizes = {k: sum(map(len, v)) for k, v in corp.items()}
    ok = all(abs(s - target) / target < 0.02 for s in sizes.values())
    print(f"[GT] anchors exact: PASS; sampled to {target} tokens each "
          f"({', '.join(f'{k.split()[0]}={v}' for k, v in sizes.items())}): "
          f"{'PASS' if ok else 'FAIL'}")
    assert ok
    detectors(rng)

    # ============================================================== battery
    print("\n" + "-" * 72)
    print("THE SIX AXES (identical machinery per corpus)")
    results = {}
    for name, lines in corp.items():
        A = axis_space(lines)
        B = axis_closers(lines)
        C, Cz = axis_handoff(lines, rng)
        D, Dz = axis_edges(lines, rng)
        E, Ep, Er = axis_overcut(lines)
        F = axis_echo(lines)
        results[name] = dict(A=A, B=B, C=C, Cz=Cz, D=D, Dz=Dz,
                             E=E, Ep=Ep, Er=Er, F=F)
        print(f"\n   {name}")
        print(f"     A space absorbed          {A:.3f}")
        print(f"     B top-6 closer share      {B:.3f}")
        print(f"     C handoff excess MI       {C:.4f} (z={Cz:+.1f})")
        print(f"     D edge-typing excess MI   {D:.4f} (z={Dz:+.1f})")
        print(f"     E over-cut R-P            {E:+.3f} (P={Ep:.3f} R={Er:.3f})")
        print(f"     F echo /1000 pairs        {F:.2f}")

    # ============================================================== lambdas
    print("\n" + "-" * 72)
    print("LAMBDA per axis: (procedural - narrative)/(voynich - narrative)")
    v, n, p = (results[k] for k in corp)
    lambdas = {}
    for ax in "ABCDEF":
        span = v[ax] - n[ax]
        lam = (p[ax] - n[ax]) / span if abs(span) > 1e-9 else float("nan")
        usable = True
        if ax in ("C", "D") and abs(v[f"{ax}z"]) < 3 and abs(span) < 1e-3:
            usable = False
        lambdas[ax] = (lam, usable)
        print(f"   {ax}: narrative={n[ax]:.4f}  procedural={p[ax]:.4f}  "
              f"voynich={v[ax]:.4f}   lambda={lam:+.2f}"
              f"{'' if usable else '  [dropped: no orientation]'}")
    use = [l for l, u in lambdas.values() if u and not math.isnan(l)]
    med = float(np.median(use))
    print(f"\n   median lambda over {len(use)} axes = {med:+.2f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: SYSTEM EFFECT if median lambda <=0.25;")
    print("GENRE EFFECT if >=0.5; MIXED otherwise.")
    print(f"   median lambda = {med:+.2f}")
    print("=" * 72)


if __name__ == "__main__":
    main()

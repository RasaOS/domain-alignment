#!/usr/bin/env python3
"""
voynich-notation-siblings — which notation family does the Voynich
actually sit near?

The genre battery settled that no natural-language genre produces the
machine signature (median lambda +0.03). This topic drops NON-language
notation systems into the same calibrated six-axis battery — three
serious period candidates for "what kind of thing writes like this":

  MUSIC    Josquin des Prez (~1450-1521), critical-edition scores in
           Humdrum **kern; words = note tokens, lines = measures
           (music-excerpt.txt.gz, 34,726 tokens; derivation committed,
           jrp-scores @ 7bca1f0). A real instruction-like notation:
           each token = [duration][dots][pitch][accidental].
  LLULL    a Llull-style volvelle stream, reconstructed mechanically:
           three 9-letter rings (b c d e f g h i k, the Ars alphabet),
           odometer rotation, one word = the 3 aligned letters,
           repeated-letter alignments skipped (the Ars used distinct-
           letter chambers), one line = 9 consecutive readings.
           Deterministic reconstruction, labelled as such — the era's
           actual combinatorial wheel machine.
  CIPHER   Tranchedino-style homophonic encipherment of the Vulgate
           excerpt: 56 cipher symbols allocated to letters by
           frequency (>=1 each), uniform homophone choice, 8% nulls
           from 4 dedicated null symbols, word divisions kept.
           Round-trip (decipher) asserted exact. The cipher
           hypothesis's last stand at battery level.

Anchored by the two calibration corpora from the genre battery:
VOYNICH and NARRATIVE (Vulgate). All five stride-sampled to the
smallest corpus's token count.

Axes (identical machinery to voynich-genre-battery):
  A space absorbed by 2-glyph window     B top-6 closer share
  C handoff excess MI (final->first|pos) D edge-typing excess MI
  E Viterbi over-cut (R-P)               F echo per 1,000 pairs

Score per candidate X, per axis: lambda_X = (X - narrative) /
(voynich - narrative) — 0 = sits with Latin, 1 = reaches the Voynich.

Pre-registered readings PER CANDIDATE (fixed before the real run):
  NEAR-SIBLING  median lambda >= 0.7
  PARTIAL       0.3 <= median lambda < 0.7
  FOREIGN       median lambda < 0.3
Plus the per-axis profile — a candidate can be a sibling in shape on
some axes and foreign on others; the table is the finding.

Ground truth: Takahashi anchors exact (863/469/211); C machinery
planted/iid pair and A machinery sealed/ambiguous pair must separate
(as in the genre battery) BEFORE unblinding; all corpora sampled to
target within 2%; the cipher must decipher back to its plaintext
exactly; the Llull generator must be deterministic (two builds
identical).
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
MUSIC = HERE / "music-excerpt.txt.gz"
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
    total = sum(len(l) for l in lines)
    frac = min(1.0, target / total)
    out, acc = [], 0.0
    for l in lines:
        acc += frac
        if acc >= 1.0:
            out.append(l)
            acc -= 1.0
    tot, kept = 0, []
    for l in out:
        if tot >= target:
            break
        kept.append(l)
        tot += len(l)
    return kept


# ---------------------------------------------------------------- LLULL
def build_llull(target):
    """Odometer enumeration of a 3-ring, 9-letter volvelle; distinct-
    letter readings only; 9 readings per line. Deterministic."""
    R = "bcdefghik"
    lines, cur, total = [], [], 0
    t = 0
    while total < target:
        w = R[t % 9] + R[(t // 9) % 9] + R[(t // 81) % 9]
        t += 1
        if len(set(w)) < 3:
            continue
        cur.append(w)
        if len(cur) == 9:
            lines.append(cur)
            total += 9 * 1  # tokens
            cur = []
    return [[w for w in l] for l in lines]


# ---------------------------------------------------------------- CIPHER
CIPHER_SYMS = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
               "abcdefghijklmnopqrstuvwxyz")   # pool; assigned below


def build_cipher(latin_lines, rng):
    """Homophonic substitution with nulls over the Latin excerpt.
    56 letter symbols allocated by frequency + 4 null symbols."""
    freq = Counter(ch for l in latin_lines for w in l for ch in w)
    letters = [ch for ch, _ in freq.most_common()]
    n_sym = 56
    total = sum(freq.values())
    alloc = {ch: max(1, round(n_sym * freq[ch] / total)) for ch in letters}
    while sum(alloc.values()) > n_sym:
        big = max(alloc, key=lambda c: alloc[c])
        alloc[big] -= 1
    while sum(alloc.values()) < n_sym:
        big = max(letters, key=lambda c: freq[c] / alloc[c])
        alloc[big] += 1
    pool = list(CIPHER_SYMS[:60])
    table, k = {}, 0
    for ch in letters:
        table[ch] = pool[k:k + alloc[ch]]
        k += alloc[ch]
    nulls = pool[k:k + 4]
    inverse = {s: ch for ch, syms in table.items() for s in syms}
    for s in nulls:
        inverse[s] = ""
    out = []
    for l in latin_lines:
        row = []
        for w in l:
            cw = []
            for ch in w:
                cw.append(table[ch][int(rng.integers(0, len(table[ch])))])
                if rng.random() < 0.08:
                    cw.append(nulls[int(rng.integers(0, 4))])
            row.append("".join(cw))
        out.append(row)
    return out, inverse


# ---------------------------------------------------------------- axes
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
    return 1 - (hx / n) / h_base


def axis_closers(lines):
    fin = Counter(w[-1] for l in lines for w in l)
    return sum(c for _, c in fin.most_common(6)) / sum(fin.values())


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


def axis_handoff(lines, rng):
    strata, labs, feats = [], [], []
    for l in lines:
        n = len(l)
        for i in range(n - 1):
            strata.append("L0" if i == 0 else ("PEN" if i >= n - 2 else "MID"))
            labs.append(l[i][-1])
            feats.append(l[i + 1][0])
    return strat_mi_excess(strata, bucket(labs), bucket(feats), rng)


def axis_edges(lines, rng):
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


def axis_echo(lines):
    pairs = reps = 0
    for l in lines:
        for i in range(len(l) - 1):
            pairs += 1
            reps += l[i] == l[i + 1]
    return 1000 * reps / max(pairs, 1)


# ---------------------------------------------------------------- detectors
def detectors(rng):
    for dep in (True, False):
        lines = []
        vocab = ("dain", "dair", "qoky", "chdy")
        for _ in range(800):
            ln = []
            for t in range(8):
                if not dep:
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
    print(f"[GT] A detector: sealed={res['sealed']:.3f} "
          f"ambiguous={res['ambig']:.3f}: {'PASS' if ok else 'FAIL'}")
    assert ok


# ---------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-notation-siblings: which notation family is it near?")
    print("=" * 72)

    v_lines, wc = load_voynich()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    n_lines = load_gz(LATIN)
    m_lines = load_gz(MUSIC)
    target = min(sum(map(len, x)) for x in (v_lines, n_lines, m_lines))

    llull = build_llull(target)
    assert build_llull(target) == llull   # determinism
    cipher, inverse = build_cipher(n_lines, rng)
    for l_c, l_p in zip(cipher[:100], n_lines[:100]):
        dec = ["".join(inverse[s] for s in w) for w in l_c]
        assert dec == l_p
    print("[GT] anchors exact PASS; llull deterministic PASS; "
          "cipher round-trip exact on 100 lines PASS")

    corp = {
        "VOYNICH": stride_sample(v_lines, target),
        "NARRATIVE (Vulgate)": stride_sample(n_lines, target),
        "MUSIC (Josquin kern)": stride_sample(m_lines, target),
        "LLULL (volvelle)": stride_sample(llull, target),
        "CIPHER (homophonic)": stride_sample(cipher, target),
    }
    sizes = {k: sum(map(len, v)) for k, v in corp.items()}
    ok = all(abs(s - target) / target < 0.02 for s in sizes.values())
    print(f"[GT] sampled to {target} tokens each: "
          f"{'PASS' if ok else 'FAIL'} ({sizes})")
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
        results[name] = dict(A=A, B=B, C=C, D=D, E=E, F=F)
        print(f"\n   {name}")
        print(f"     A space absorbed          {A:.3f}")
        print(f"     B top-6 closer share      {B:.3f}")
        print(f"     C handoff excess MI       {C:.4f} (z={Cz:+.1f})")
        print(f"     D edge-typing excess MI   {D:.4f} (z={Dz:+.1f})")
        print(f"     E over-cut R-P            {E:+.3f} (P={Ep:.3f} R={Er:.3f})")
        print(f"     F echo /1000 pairs        {F:.2f}")

    # ============================================================== lambdas
    print("\n" + "-" * 72)
    print("LAMBDA per axis: (candidate - narrative)/(voynich - narrative)")
    v = results["VOYNICH"]
    n = results["NARRATIVE (Vulgate)"]
    verdicts = {}
    for name in ("MUSIC (Josquin kern)", "LLULL (volvelle)",
                 "CIPHER (homophonic)"):
        x = results[name]
        lams = []
        row = []
        for ax in "ABCDEF":
            span = v[ax] - n[ax]
            lam = (x[ax] - n[ax]) / span if abs(span) > 1e-9 else float("nan")
            lams.append(lam)
            row.append(f"{ax}={lam:+.2f}")
        med = float(np.median([l for l in lams if not math.isnan(l)]))
        verdicts[name] = med
        tag = ("NEAR-SIBLING" if med >= 0.7 else
               "PARTIAL" if med >= 0.3 else "FOREIGN")
        print(f"   {name:<24} {'  '.join(row)}   median={med:+.2f}  -> {tag}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS per candidate: NEAR-SIBLING median>=0.7;")
    print("PARTIAL 0.3-0.7; FOREIGN <0.3. The per-axis profile is the")
    print("finding either way.")
    print("=" * 72)


if __name__ == "__main__":
    main()

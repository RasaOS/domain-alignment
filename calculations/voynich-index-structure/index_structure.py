#!/usr/bin/env python3
"""
voynich-index-structure — invariance, ordinality, and the address map.

voynich-quinary-hunt closed the numeral question: the stroke/e system
is index notation (bounded registers, no arithmetic). Three structural
predictions remain, pre-registered:

X1 REGISTER-SIZE INVARIANCE. Hardware does not resize: the caps (I<=4,
   E<=3) must hold in EVERY partition — section, language, hand, locus
   kind, folio half. Reading: INVARIANT if every cell with n>=100 has
   overflow rate (I>=5 / E>=4) <= 0.5%; any cell breaking the ceiling
   falsifies the register reading.
X2 ORDINALITY. Are the four I-slots an ORDERED scale (a dial: 2 sits
   between 1 and 3) or four arbitrary names in numeral clothing?
   (a) movement: among consecutive in-line I-groups that CHANGE value,
       is |delta|=1 favoured over |delta|=3 beyond a conditioned
       shuffle null? (dial = local steps; categories = jumps)
   (b) context betweenness: build each value's context signature
       (neighbouring word classes + own prefix class); Robinson score
       = Spearman between |i-j| and JSD(i,j) over the 6 pairs, vs a
       label-shuffle null. (ordered scale -> distances grow with
       |i-j|; categories -> no relation)
   Readings: ORDERED if either probe clears z>=3 with the detector-
   validated sign; UNORDERED if both are null — then the "numerals"
   are four arbitrary keys and the stroke-count is pure orthography.
X3 ADDRESS MAP. The full mode x register/slot usage table — the
   memory map of the indexed object: which addresses exist, their
   traffic, and the structural holes. Descriptive reconstruction.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; JSD identities; ordinality detectors
validated on planted ordered and unordered synthetics.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360
N_PERM = 3000

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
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
        return "V"
    if u in "qdslrnm":
        return u
    return "X"


def word_addr(w):
    """(marker, q, register, slot) or None if no value."""
    u = segment(w)
    has_gb = any(x in BENCHED for x in u)
    has_g = any(x in "ktpf" for x in u)
    has_b = any(x in BENCH for x in u)
    marker = ("GB" if has_gb else "B+G" if (has_g and has_b)
              else "G" if has_g else "B" if has_b else "none")
    q = "q" in w
    m = GROUP_RE.match(w)
    e_runs = [len(x) for x in u if x[0] == "e"]
    i_run = None
    if m and m.group(4) in "nrm" and not e_runs:
        i_run = len(m.group(3)) + 1
    if i_run:
        return marker, q, "I", min(i_run, 5)
    if e_runs and not any(x[0] == "i" for x in u):
        return marker, q, "E", min(e_runs[0], 4)
    return marker, q, None, None


def jsd(p, q):
    keys = set(p) | set(q)
    P = np.array([p.get(k, 0) for k in keys], float)
    Q = np.array([q.get(k, 0) for k in keys], float)
    P, Q = P / P.sum(), Q / Q.sum()
    M = (P + Q) / 2

    def kl(a, b):
        m_ = a > 0
        return float((a[m_] * np.log2(a[m_] / b[m_])).sum())
    return 0.5 * kl(P, M) + 0.5 * kl(Q, M)


def robinson(ctxs, vals):
    """Spearman between |i-j| and JSD(ctx_i, ctx_j) over value pairs."""
    pairs, dists = [], []
    for a in range(len(vals)):
        for b in range(a + 1, len(vals)):
            pairs.append(abs(vals[a] - vals[b]))
            dists.append(jsd(ctxs[vals[a]], ctxs[vals[b]]))
    rho, _ = spearmanr(pairs, dists)
    return rho


def load():
    cur_page, cur_vars, lines, meta = None, {}, [], []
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
            kind = "para" if loc[1] == "P" else ("label" if loc[1] == "L"
                                                 else "ring")
            fnum = int(re.match(r"f(\d+)", cur_page).group(1))
            lines.append(dict(tokens=toks, kind=kind,
                              sec=cur_vars.get("I", "?"),
                              lang=cur_vars.get("L", "?"),
                              hand=cur_vars.get("H", "?"),
                              half="early" if fnum <= 57 else "late"))
    return lines, wc


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-index-structure: X1 invariance | X2 ordinality | X3 map")
    print("=" * 72)

    lines, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    assert abs(jsd(Counter(a=1), Counter(b=1)) - 1.0) < 1e-12
    print("[GT] anchors + JSD identities: PASS")

    # ---- detectors for X2
    # ordered synthetic: contexts drift monotonically with value
    ctxs_o = {v: Counter({f"c{k}": max(1, 100 - 30 * abs(v - k))
                          for k in range(1, 5)}) for v in range(1, 5)}
    r_o = robinson(ctxs_o, [1, 2, 3, 4])
    r_us = []
    for _ in range(200):
        ctxs_u = {v: Counter({f"c{k}": int(rng.integers(5, 100))
                              for k in range(1, 7)}) for v in range(1, 5)}
        r_us.append(robinson(ctxs_u, [1, 2, 3, 4]))
    r_u = float(np.mean(r_us))
    # movement detector: dial walk vs categorical
    walk = [1]
    for _ in range(4000):
        walk.append(int(np.clip(walk[-1] + rng.choice([-1, 1]), 1, 4)))
    dw = [abs(b - a) for a, b in zip(walk, walk[1:]) if b != a]
    cat = rng.integers(1, 5, 4000)
    dc = [abs(int(b) - int(a)) for a, b in zip(cat, cat[1:]) if b != a]
    p1_dial = np.mean([d == 1 for d in dw])
    p1_cat = np.mean([d == 1 for d in dc])
    ok = r_o > 0.8 and abs(r_u) < 0.5 and p1_dial > 0.95 and p1_cat < 0.7
    print(f"[GT] detectors: robinson ordered={r_o:+.2f} unordered={r_u:+.2f}; "
          f"dial P(|d|=1)={p1_dial:.2f} categorical={p1_cat:.2f} "
          f"{'PASS' if ok else 'FAIL'}")
    assert ok

    # ================================================================ X1
    print("\n" + "-" * 72)
    print("X1  REGISTER-SIZE INVARIANCE (overflow = I>=5 or E>=4)")
    parts = {
        "section": lambda L: L["sec"],
        "language": lambda L: L["lang"],
        "hand": lambda L: L["hand"],
        "kind": lambda L: L["kind"],
        "half": lambda L: L["half"],
    }
    worst = 0.0
    for pname, fn in parts.items():
        cells = defaultdict(lambda: [0, 0, 0, 0])  # nI, ovI, nE, ovE
        for L in lines:
            key = fn(L)
            for w in L["tokens"]:
                m = GROUP_RE.match(w)
                if m and m.group(4) == "n":
                    c = len(m.group(3)) + 1
                    cells[key][0] += 1
                    cells[key][1] += c >= 5
                for u in segment(w):
                    if u[0] == "e":
                        cells[key][2] += 1
                        cells[key][3] += len(u) >= 4
        row = []
        for key, (nI, ovI, nE, ovE) in sorted(cells.items()):
            if nI < 100 and nE < 100:
                continue
            rI = ovI / nI if nI else 0
            rE = ovE / nE if nE else 0
            worst = max(worst, rI, rE)
            row.append(f"{key}:I {100*rI:.2f}%({nI}) E {100*rE:.2f}%({nE})")
        print(f"   {pname:<9} " + " | ".join(row))
    print(f"   worst overflow rate in any cell: {100*worst:.3f}% "
          f"(bar: <=0.5%) -> {'INVARIANT' if worst <= 0.005 else 'BROKEN'}")

    # ================================================================ X2
    print("\n" + "-" * 72)
    print("X2  ORDINALITY")
    # (a) movement, conditioned on change
    seqs = []
    for L in lines:
        if L["kind"] != "para":
            continue
        s = []
        for w in L["tokens"]:
            m = GROUP_RE.match(w)
            if m and m.group(4) == "n":
                s.append(len(m.group(3)) + 1)
        if len(s) >= 2:
            seqs.append(s)
    moves = [abs(b - a) for s in seqs for a, b in zip(s, s[1:]) if a != b]
    p_obs = {d: np.mean([m == d for m in moves]) for d in (1, 2, 3)}
    null_p1 = []
    flat = [c for s in seqs for c in s]
    lens = [len(s) for s in seqs]
    for _ in range(N_PERM // 3):
        perm = rng.permutation(flat)
        pos, mv = 0, []
        for ln in lens:
            seg = perm[pos:pos + ln]
            mv.extend(abs(int(b) - int(a))
                      for a, b in zip(seg, seg[1:]) if a != b)
            pos += ln
        null_p1.append(np.mean([m == 1 for m in mv]))
    null_p1 = np.array(null_p1)
    z_move = (p_obs[1] - null_p1.mean()) / null_p1.std()
    print(f"   (a) moves: n={len(moves)}  P(|d|=1)={p_obs[1]:.3f} "
          f"P(2)={p_obs[2]:.3f} P(3)={p_obs[3]:.3f}")
    print(f"       null P(|d|=1)={null_p1.mean():.3f}±{null_p1.std():.3f}  "
          f"z={z_move:+.1f}  (dial -> strongly positive)")

    # (b) context betweenness
    ctx = defaultdict(Counter)
    for L in lines:
        if L["kind"] != "para":
            continue
        toks = L["tokens"]
        for i, w in enumerate(toks):
            m = GROUP_RE.match(w)
            if not (m and m.group(4) == "n"):
                continue
            v = len(m.group(3)) + 1
            if v > 4:
                continue
            if i > 0:
                ctx[v]["L:" + uclass(segment(toks[i - 1])[-1])] += 1
            if i + 1 < len(toks):
                ctx[v]["R:" + uclass(segment(toks[i + 1])[0])] += 1
            pfx = segment(m.group(1))
            ctx[v]["P:" + (uclass(pfx[-1]) if pfx else "bare")] += 1
    r_obs = robinson(ctx, [1, 2, 3, 4])
    # null: shuffle value labels across tokens (rebuild contexts)
    items = []
    for v in (1, 2, 3, 4):
        for k, n in ctx[v].items():
            items.extend([(v, k)] * n)
    vals_arr = np.array([v for v, _ in items])
    keys_arr = [k for _, k in items]
    null_r = []
    for _ in range(N_PERM // 6):
        sh = rng.permutation(vals_arr)
        c2 = defaultdict(Counter)
        for v, k in zip(sh, keys_arr):
            c2[int(v)][k] += 1
        null_r.append(robinson(c2, [1, 2, 3, 4]))
    null_r = np.array(null_r)
    z_rob = (r_obs - null_r.mean()) / null_r.std()
    print(f"   (b) context Robinson score: obs={r_obs:+.3f}  "
          f"null={null_r.mean():+.3f}±{null_r.std():.3f}  z={z_rob:+.1f}")
    print(f"       (ordered scale -> strongly positive; detector: "
          f"ordered {r_o:+.2f}, unordered {r_u:+.2f})")
    pair_d = {(a, b): jsd(ctx[a], ctx[b])
              for a in (1, 2, 3, 4) for b in (1, 2, 3, 4) if a < b}
    print("       pairwise context JSD: " +
          "  ".join(f"{a}-{b}:{d:.3f}" for (a, b), d in sorted(pair_d.items())))

    # ================================================================ X3
    print("\n" + "-" * 72)
    print("X3  ADDRESS MAP (mode x q x register/slot, all tokens)")
    amap = Counter()
    total = 0
    for L in lines:
        for w in L["tokens"]:
            marker, q, reg, slot = word_addr(w)
            total += 1
            if reg:
                amap[(marker, q, reg, slot)] += 1
    print(f"   addressed tokens: {sum(amap.values())}/{total} "
          f"({100*sum(amap.values())/total:.0f}%)")
    slots = [("I", s) for s in (1, 2, 3, 4)] + [("E", s) for s in (1, 2, 3)]
    hdr = "".join(f"{r}{s:>1}{'':>5}" for r, s in slots)
    print(f"   {'mode':<10}" + "".join(f"{r}{s:>2}   " for r, s in slots))
    for marker in ("none", "B", "G", "GB", "B+G"):
        for q in (False, True):
            row = [amap.get((marker, q, r, s), 0) for r, s in slots]
            if sum(row) < 30:
                continue
            nm = ("q+" if q else "") + marker
            cells = "".join(f"{v:>6}" if v >= 10 else
                            (f"{'·':>6}" if v == 0 else f"{v:>6}")
                            for v in row)
            print(f"   {nm:<10}{cells}")
    used = sum(1 for v in amap.values() if v >= 10)
    top = amap.most_common()
    cum, k = 0, 0
    tot_a = sum(amap.values())
    for _, v in top:
        cum += v; k += 1
        if cum / tot_a >= 0.95:
            break
    print(f"   addresses with >=10 tokens: {used}; addresses covering 95% "
          f"of traffic: {k}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: X1 invariant -> register hardware;")
    print("X2 either probe z>=3 positive -> ORDERED dial, both null ->")
    print("UNORDERED keys; X3 is the reconstructed memory map.")
    print("=" * 72)


if __name__ == "__main__":
    main()

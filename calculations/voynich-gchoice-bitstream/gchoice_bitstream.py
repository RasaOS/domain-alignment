#!/usr/bin/env python3
"""
voynich-gchoice-bitstream — is the format's one free choice a signal?

voynich-mode-type-syntax localized the word grammar's only free slot:
in plain-gallows words (marker G, with or without q) the value type is
genuinely bivalent (~67% E / 33% I), while every other mode determines
its type at 90-100%. If the system carries per-word payload anywhere,
it is in this E/I choice. Extract it as a bitstream (E=1, I=0) in
reading order and test:

B1 ENTROPY. p(E), H(bit), H(bit | previous bit) vs shuffle null.
B2 RUNS. Wald-Wolfowitz runs test vs Bernoulli(p-hat).
B3 AUTOCORRELATION. Phi at lags 1..15 with a 95% permutation band;
   within-line adjacent pairs reported separately.
B4 PAGE STRUCTURE. Overdispersion of per-page p(E) vs binomial
   (chi-square across pages, z), and per-language split.
B5 CONTEXT PREDICTABILITY. Mutual information of the bit with local
   features: gallows letter (k/t/p/f), q-flag, previous word's type,
   line position, closer unit; conditional entropy given the best
   feature combo. If the "free" choice is determined by context it is
   more grammar, not payload.

Pre-registered readings:
  RANDOM-LIKE   - no serial structure (B2/B3 in bands), no page
                  overdispersion, low feature MI -> generated artifact.
  PATTERNED     - serial structure and/or page overdispersion beyond
                  nulls with residual entropy -> a channel.
  GRAMMAR-DET.  - feature MI absorbs most of H(bit) -> the choice is
                  conditioned, the free slot mostly closes.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H),
paragraph loci in file (reading) order.
Ground truth: anchors exact; H(fair coin)=1 bit; runs-test z ~ 0 and
autocorr in-band on synthetic iid; manual entropy identities.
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
N_PERM = 500

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
TOKEN_OK = re.compile(r"^[a-z]+$")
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


def wtype(u):
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    return "both" if (he and hi) else ("E" if he else ("I" if hi else "none"))


def load_stream():
    cur_page, cur_vars, rows = None, {}, []
    line_idx = 0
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
            if len(loc) < 2 or loc[1] != "P":
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            if not toks:
                continue
            line_idx += 1
            prev_t = "start"
            for j, w in enumerate(toks):
                u = segment(w)
                t = wtype(u)
                has_gb = any(x in BENCHED for x in u)
                has_g = any(x in "ktpf" for x in u)
                has_b = any(x in BENCH for x in u)
                if has_g and not has_b and not has_gb and t in "EI":
                    rows.append(dict(
                        bit=1 if t == "E" else 0, page=cur_page,
                        lang=cur_vars.get("L", "?"), line=line_idx, pos=j,
                        gal=next(x for x in u if x in "ktpf"),
                        q=("q" in w), prev=prev_t, closer=u[-1],
                        word=w))
                prev_t = t
    return rows


def H(counts):
    n = sum(counts)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def cond_H(pairs):
    """pairs: list of (feature, bit) -> H(bit|feature)."""
    by = defaultdict(Counter)
    for f, b in pairs:
        by[f][b] += 1
    n = len(pairs)
    return sum(sum(c.values()) / n * H(list(c.values())) for c in by.values())


def runs_z(bits):
    b = np.asarray(bits)
    n1, n0 = int(b.sum()), int(len(b) - b.sum())
    r = 1 + int((b[1:] != b[:-1]).sum())
    mu = 2 * n1 * n0 / (n1 + n0) + 1
    var = (mu - 1) * (mu - 2) / (n1 + n0 - 1)
    return (r - mu) / math.sqrt(var), r, mu


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-gchoice-bitstream: the E/I choice in plain-gallows words")
    print("=" * 72)

    # ---- ground truths
    assert abs(H([50, 50]) - 1.0) < 1e-12 and abs(H([100])) < 1e-12
    syn = rng.integers(0, 2, 20000)
    zs, _, _ = runs_z(syn)
    ac1 = np.corrcoef(syn[:-1], syn[1:])[0, 1]
    assert abs(zs) < 3 and abs(ac1) < 0.02
    print(f"[GT] entropy identities PASS; iid synthetic: runs z={zs:+.2f}, "
          f"lag-1 phi={ac1:+.4f} (in-band) PASS")

    rows = load_stream()
    wc = Counter()
    # anchors on the same full-load path (paragraph loci only -> use raw file)
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            lm = LOCUS_RE.match(line)
            if lm:
                txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
                for t in re.split(r"[.,\s]+", txt):
                    if TOKEN_OK.match(t):
                        wc[t] += 1
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    bits = np.array([r["bit"] for r in rows])
    n = len(bits)
    p = bits.mean()
    print(f"[GT] anchors exact: PASS")
    print(f"\nbitstream: {n} plain-gallows typed words (E=1 share {p:.4f})")

    # ================================================================ B1
    print("\n" + "-" * 72)
    print("B1  ENTROPY")
    h1 = H([int(bits.sum()), n - int(bits.sum())])
    pairs = list(zip(bits[:-1], bits[1:]))
    h_cond = cond_H(pairs)
    null_hc = []
    for _ in range(N_PERM):
        sh = rng.permutation(bits)
        null_hc.append(cond_H(list(zip(sh[:-1], sh[1:]))))
    null_hc = np.array(null_hc)
    print(f"H(bit)={h1:.4f} bits   H(bit|prev)={h_cond:.4f}  "
          f"null {null_hc.mean():.4f}±{null_hc.std():.4f}  "
          f"info in prev bit: {h1-h_cond:.4f} bits "
          f"(null {h1-null_hc.mean():.4f})")

    # ================================================================ B2
    z, r, mu = runs_z(bits)
    print("\nB2  RUNS: observed %d, expected %.0f, z=%+.1f" % (r, mu, z))

    # ================================================================ B3
    print("\nB3  AUTOCORRELATION (phi), 95%% permutation band")
    band = []
    for _ in range(N_PERM):
        sh = rng.permutation(bits)
        band.append(np.corrcoef(sh[:-1], sh[1:])[0, 1])
    lo, hi = np.percentile(band, [2.5, 97.5])
    print(f"   iid band approx [{lo:+.4f}, {hi:+.4f}]")
    for lag in (1, 2, 3, 5, 8, 15):
        phi = np.corrcoef(bits[:-lag], bits[lag:])[0, 1]
        mark = " *" if (phi < lo or phi > hi) else ""
        print(f"   lag {lag:>2}: phi={phi:+.4f}{mark}")
    same_line_adj = [(a["bit"], b["bit"]) for a, b in zip(rows, rows[1:])
                     if a["line"] == b["line"] and b["pos"] - a["pos"] >= 1]
    phi_line = np.corrcoef(*zip(*same_line_adj))[0, 1]
    print(f"   within-line consecutive G-words only (n={len(same_line_adj)}): "
          f"phi={phi_line:+.4f}")

    # ================================================================ B4
    print("\nB4  PAGE STRUCTURE")
    by_page = defaultdict(list)
    for r_ in rows:
        by_page[r_["page"]].append(r_["bit"])
    big = {pg: v for pg, v in by_page.items() if len(v) >= 20}
    chi2 = sum((sum(v) - len(v) * p) ** 2 / (len(v) * p * (1 - p))
               for v in big.values())
    df = len(big) - 1
    zp = (chi2 - df) / math.sqrt(2 * df)
    print(f"   per-page p(E) overdispersion: chi2={chi2:.0f} df={df} "
          f"z={zp:+.1f}")
    for lang in "AB":
        sub = [r_["bit"] for r_ in rows if r_["lang"] == lang]
        print(f"   Currier {lang}: n={len(sub)} p(E)={np.mean(sub):.4f}")
    ext = sorted(((np.mean(v), len(v), pg) for pg, v in big.items()))
    print(f"   extreme pages: low {ext[0][2]} p={ext[0][0]:.2f} (n={ext[0][1]}), "
          f"{ext[1][2]} p={ext[1][0]:.2f} | high {ext[-1][2]} p={ext[-1][0]:.2f} "
          f"(n={ext[-1][1]}), {ext[-2][2]} p={ext[-2][0]:.2f}")

    # ================================================================ B5
    print("\nB5  CONTEXT PREDICTABILITY: MI(bit; feature)")
    feats = {
        "gallows letter": lambda r_: r_["gal"],
        "q-flag": lambda r_: r_["q"],
        "prev word type": lambda r_: r_["prev"],
        "line position": lambda r_: min(r_["pos"], 5),
        "closer unit": lambda r_: r_["closer"],
        "page": lambda r_: r_["page"],
    }
    mi_res = {}
    for name, fn in feats.items():
        pairs = [(fn(r_), r_["bit"]) for r_ in rows]
        hc = cond_H(pairs)
        nulls = []
        for _ in range(100):
            sh = rng.permutation(bits)
            nulls.append(cond_H([(f, b) for (f, _), b in zip(pairs, sh)]))
        mi = h1 - hc
        mi_null = h1 - np.mean(nulls)
        mi_res[name] = mi
        print(f"   {name:<16} MI={mi:.4f} bits (null {mi_null:.4f})")
    print("   NOTE: closer-unit MI is CIRCULAR (the closer IS the type tag,"
          " y-family=E / n-family=I) - excluded from the verdict.")
    combo = [((r_["gal"], r_["q"], r_["closer"]), r_["bit"]) for r_ in rows]
    hc_combo = cond_H(combo)
    print(f"   combo incl. closer (circular, for reference): "
          f"H(bit|.)={hc_combo:.4f}")
    combo_local = [((r_["gal"], r_["q"], r_["prev"], min(r_["pos"], 5)),
                    r_["bit"]) for r_ in rows]
    hc_local = cond_H(combo_local)
    print(f"   LEGITIMATE local combo (gallows,q,prev,pos): "
          f"H(bit|combo)={hc_local:.4f} -> residual "
          f"{100*hc_local/h1:.0f}% of H(bit)={h1:.3f}")
    hc_page = cond_H([(r_["page"], r_["bit"]) for r_ in rows])
    print(f"   H(bit|page)={hc_page:.4f} "
          f"(page absorbs {h1-hc_page:.3f} bits, perm-null bias ~0.02)")
    # residual serial clustering beyond the page bias: mean-center per page
    mu_page = {pg: np.mean(v) for pg, v in by_page.items()}
    res_pairs = [(a["bit"] - mu_page[a["page"]], b["bit"] - mu_page[b["page"]])
                 for a, b in zip(rows, rows[1:]) if a["page"] == b["page"]]
    ra, rb = np.array([x for x, _ in res_pairs]), np.array([y for _, y in res_pairs])
    phi_res = float(np.corrcoef(ra, rb)[0, 1])
    print(f"   lag-1 phi AFTER removing page bias (n={len(res_pairs)}): "
          f"{phi_res:+.4f}")
    # per gallows letter split
    for g in "ktpf":
        sub = [r_["bit"] for r_ in rows if r_["gal"] == g]
        if len(sub) > 100:
            print(f"   gallows {g}: n={len(sub)} p(E)={np.mean(sub):.4f}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: random-like / patterned / grammar-")
    print("determined per header; numbers above decide.")
    print("=" * 72)


if __name__ == "__main__":
    main()

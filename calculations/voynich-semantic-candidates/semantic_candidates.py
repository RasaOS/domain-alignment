#!/usr/bin/env python3
"""
voynich-semantic-candidates — do the drawn contexts leave fingerprints?

The manuscript supplies ground-truth context: sections ($I), and locus
types separating RUNNING TEXT (P*), LABELS attached to drawn objects
(L*), and RING/CIRCLE texts (R*/C*) on the astro/zodiac pages. Four
semantic candidates, each with a pre-registered fingerprint:

SC1 DESIGNATOR (labels = names). Labels should differ from text in
    format profile — and if q is a LINK opcode (voynich-role-tests /
    mode-type-syntax), labels should be q-STARVED (nothing to link to).
    Reading: q-rate(labels) << q-rate(text) supports q=connective;
    label mode/type profile shift quantifies designator-ness.
SC2 DEGREE / BASE-60 (zodiac ring words = positional designations).
    Around a drawn ring the physical position is an ordered scale. If
    values encode position (degrees, 5-degree steps, base-60 indices),
    value should correlate with position: Spearman rho per ring,
    aggregated; serial autocorrelation around the ring vs shuffle;
    value histogram flatter than text (degrees use all counts).
    Reading: positional structure -> degree candidate lives; none ->
    dies for ring labels.
SC3 QUANTITY (values = doses/amounts). Within I-type words, the count
    distribution by section, CONDITIONED on Currier language (to
    remove the known dialect shift): chi-square per language across
    sections. Reading: section-dependent values beyond dialect ->
    quantity-ish; flat -> against.
SC4 NAME (star labels = distinct names). Type-token ratio of label
    vocabulary vs running-text vocabulary at matched sample size
    (subsampled). Reading: TTR(labels) >> TTR(text) -> name-like.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; parser spot-checks (reused grammar from
voynich-page-interpreter); Spearman on synthetic monotone = 1.0; TTR
subsampler validated on a known-vocabulary synthetic.
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import chi2_contingency, spearmanr

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
RNG_SEED = 360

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


def features(word):
    u = segment(word)
    has_gb = any(x in BENCHED for x in u)
    has_g = any(x in GALLOWS for x in u)
    has_b = any(x in BENCH for x in u)
    marker = ("GB" if has_gb else "B+G" if (has_g and has_b)
              else "G" if has_g else "B" if has_b else "none")
    he = any(x[0] == "e" for x in u)
    hi = any(x[0] == "i" for x in u)
    vtype = "both" if (he and hi) else ("E" if he else ("I" if hi else "none"))
    icount = 0
    for k, x in enumerate(u):
        if x[0] == "i":
            icount = len(x) + (1 if k + 1 < len(u) and u[k + 1] in ("n", "r", "m")
                              else 0)
            break
    else:
        for k, x in enumerate(u):
            if x in ("a", "o") and k == len(u) - 2 and u[k + 1] in ("n", "r", "m"):
                icount = 1
                break
    ecount = next((len(x) for x in u if x[0] == "e"), 0)
    return dict(marker=marker, vtype=vtype, icount=icount, ecount=ecount,
                q=("q" in word), length=len(word),
                gallows_initial=(u[0] in GALLOWS or u[0] in BENCHED))


def load():
    cur_page, cur_vars = None, {}
    recs = []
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
            loc = lm.group(3)  # e.g. "+P0", "@Lf", "@Ri"
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            if not toks or len(loc) < 2:
                continue
            kind = ("para" if loc[1] == "P" else
                    "label" if loc[1] == "L" else
                    "ring" if loc[1] in "RC" else "other")
            recs.append(dict(page=cur_page, kind=kind, locus=loc,
                             sec=cur_vars.get("I", "?"),
                             lang=cur_vars.get("L", "?"), tokens=toks))
    return recs, wc


def profile(tokens):
    fs = [features(t) for t in tokens]
    n = len(fs)
    return dict(
        n=n,
        q=sum(f["q"] for f in fs) / n,
        gal_init=sum(f["gallows_initial"] for f in fs) / n,
        E=sum(f["vtype"] == "E" for f in fs) / n,
        I=sum(f["vtype"] == "I" for f in fs) / n,
        none=sum(f["vtype"] == "none" for f in fs) / n,
        len=np.mean([f["length"] for f in fs]),
    )


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print("voynich-semantic-candidates: SC1 labels | SC2 rings | SC3 doses | SC4 names")
    print("=" * 72)

    # ground truths
    assert features("qokeedy")["q"] and features("qokeedy")["vtype"] == "E"
    assert features("daiin")["icount"] == 3 and features("ar")["icount"] == 1
    rho, _ = spearmanr(np.arange(30), np.arange(30) * 2 + 1)
    assert abs(rho - 1.0) < 1e-12
    recs, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("[GT] parser/feature spot-checks + spearman identity + anchors: PASS")

    para_toks = [t for r in recs if r["kind"] == "para" for t in r["tokens"]]
    label_toks = [t for r in recs if r["kind"] == "label" for t in r["tokens"]]
    ring_recs = [r for r in recs if r["kind"] == "ring"]
    print(f"tokens: text {len(para_toks)} | labels {len(label_toks)} | "
          f"ring-loci {len(ring_recs)} "
          f"({sum(len(r['tokens']) for r in ring_recs)} words)")

    # ================================================================ SC1
    print("\n" + "-" * 72)
    print("SC1  LABELS vs TEXT (designator candidate; q = link test)")
    pt, pl = profile(para_toks), profile(label_toks)
    print(f"{'':>12}{'text':>10}{'labels':>10}")
    for k in ("q", "gal_init", "E", "I", "none", "len"):
        print(f"{k:>12}{pt[k]:>10.3f}{pl[k]:>10.3f}")
    # q-rate significance (binomial z)
    nq_l = sum(1 for t in label_toks if "q" in t)
    p0 = pt["q"]
    z = (nq_l - len(label_toks) * p0) / math.sqrt(len(label_toks) * p0 * (1 - p0))
    print(f"q-rate: text {pt['q']:.3f} vs labels {pl['q']:.3f}  "
          f"(binomial z={z:+.1f} vs text rate)")

    # ================================================================ SC2
    print("\n" + "-" * 72)
    print("SC2  ZODIAC/ASTRO RING POSITION (degree / base-60 candidate)")
    rhos, ns = [], []
    ac_obs, ac_null = [], []
    ring_vals_all = []
    for r in ring_recs:
        if r["sec"] not in ("Z", "A", "C"):
            continue
        vals = []
        for t in r["tokens"]:
            f = features(t)
            v = f["icount"] if f["vtype"] == "I" else (
                f["ecount"] if f["vtype"] == "E" else 0)
            vals.append(v)
        ring_vals_all.extend(vals)
        if len(vals) >= 8 and len(set(vals)) > 1:
            rho, _ = spearmanr(np.arange(len(vals)), vals)
            rhos.append(rho); ns.append(len(vals))
            v = np.array(vals, float)
            ac_obs.append(np.corrcoef(v[:-1], v[1:])[0, 1])
            sh = rng.permutation(v)
            ac_null.append(np.corrcoef(sh[:-1], sh[1:])[0, 1])
    rhos = np.array(rhos)
    print(f"rings analysed (Z/A/C, >=8 words): {len(rhos)}")
    print(f"position-value Spearman rho: mean {rhos.mean():+.3f}  "
          f"(combined z={rhos.mean()/ (rhos.std()/math.sqrt(len(rhos))) :+.1f} "
          f"vs 0)")
    ac_obs, ac_null = np.nanmean(ac_obs), np.nanmean(ac_null)
    print(f"around-ring lag-1 autocorr: obs {ac_obs:+.3f}  "
          f"shuffled {ac_null:+.3f}")
    ring_ic = Counter(v for v in ring_vals_all if v > 0)
    text_ic = Counter()
    for t in para_toks:
        f = features(t)
        if f["vtype"] == "I" and f["icount"] > 0:
            text_ic[f["icount"]] += 1
    def dist(c):
        tot = sum(c.values())
        return "  ".join(f"{k}:{c.get(k,0)/tot:.2f}" for k in (1, 2, 3, 4))
    print(f"I-count distribution — text: {dist(text_ic)}")
    ring_i = Counter()
    for r in ring_recs:
        if r["sec"] not in ("Z", "A", "C"):
            continue
        for t in r["tokens"]:
            f = features(t)
            if f["vtype"] == "I" and f["icount"] > 0:
                ring_i[f["icount"]] += 1
    print(f"I-count distribution — rings: {dist(ring_i)} "
          f"(n={sum(ring_i.values())})")

    # ================================================================ SC3
    print("\n" + "-" * 72)
    print("SC3  I-COUNT x SECTION, conditioned on language (quantity candidate)")
    for lang in "AB":
        tab = defaultdict(Counter)
        for r in recs:
            if r["kind"] != "para" or r["lang"] != lang:
                continue
            for t in r["tokens"]:
                f = features(t)
                if f["vtype"] == "I" and f["icount"] > 0:
                    tab[r["sec"]][min(f["icount"], 4)] += 1
        secs = [s for s in tab if sum(tab[s].values()) >= 100]
        if len(secs) < 2:
            print(f"   language {lang}: <2 sections with n>=100 — skip")
            continue
        M = np.array([[tab[s][c] for c in (1, 2, 3, 4)] for s in secs])
        chi2, p, dof, _ = chi2_contingency(M, correction=False)
        v = math.sqrt(chi2 / (M.sum() * (min(M.shape) - 1)))
        print(f"   language {lang}: sections {secs}  chi2={chi2:.1f} "
              f"dof={dof} p={p:.1e}  V={v:.3f}")
        for s, row in zip(secs, M):
            tot = row.sum()
            print(f"      {s}: " + "  ".join(
                f"{c}:{row[i]/tot:.2f}" for i, c in enumerate((1, 2, 3, 4)))
                + f"  (n={tot})")

    # ================================================================ SC4
    print("\n" + "-" * 72)
    print("SC4  TYPE-TOKEN RATIO (name candidate)")
    n_sub = min(len(label_toks), 2000)
    def ttr(tokens, n, reps=200):
        vals = []
        toks = np.array(tokens)
        for _ in range(reps):
            samp = toks[rng.choice(len(toks), n, replace=False)]
            vals.append(len(set(samp.tolist())) / n)
        return np.mean(vals), np.std(vals)
    # [GT] subsampler sanity: vocabulary of exactly V types uniformly
    synv = [f"w{i%50}" for i in range(5000)]
    m_syn, _ = ttr(synv, 1000)
    assert abs(m_syn - 0.05) < 0.01
    t_l, s_l = ttr(label_toks, n_sub)
    t_p, s_p = ttr(para_toks, n_sub)
    print(f"[GT] TTR subsampler on synthetic 50-type corpus: {m_syn:.3f} "
          f"(expect 0.050) PASS")
    print(f"TTR at n={n_sub}: labels {t_l:.3f}±{s_l:.3f}  "
          f"text {t_p:.3f}±{s_p:.3f}  ratio {t_l/t_p:.2f}")
    lab_counts = Counter(label_toks)
    print(f"labels occurring only once: "
          f"{sum(1 for v in lab_counts.values() if v == 1)}/{len(lab_counts)} types; "
          f"top repeated labels: {lab_counts.most_common(5)}")

    print("\n" + "=" * 72)
    print("PRE-REGISTERED READINGS: SC1 q-starved labels -> q=link;")
    print("SC2 positional structure -> degree candidate; SC3 section-")
    print("dependent counts beyond dialect -> quantity-ish; SC4 high TTR ->")
    print("name-like labels.")
    print("=" * 72)


if __name__ == "__main__":
    main()

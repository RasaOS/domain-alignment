#!/usr/bin/env python3
"""
voynich-minim-contingency — the prefix x pillar-count contingency test.

Question: in the Voynichese i-family ("pillar groups": opener [a|o] +
i-run + emission [n|r|m]), does the pillar COUNT depend on the PREFIX
(the word-remainder before the opener)?

Pre-registered readings of the outcome (fixed before the run):
  A. NEAR-INDEPENDENCE  (Cramer's V < 0.10, permutation p not small):
     prefix and count generated independently -> supports null/autocopy
     models; weakens both semantic readings.
  B. PROMOTION STRUCTURE (V >= 0.10 AND prefix-dependent caps: some
     prefixes truncate at lower max-count / monotone suppression of
     high counts): unit-like behaviour -> quantity reading.
  C. CELLWISE INTERACTION (V >= 0.10, idiosyncratic residuals, no cap
     pattern): address-like behaviour -> wheel/index reading.

Data: Landini-Stolfi Interlinear release 1.6e6 in IVTFF 1.5 (Eva-),
file LSI_ivtff_0d.txt, transcriber ;H> = Takeshi Takahashi (the only
complete transcription in the archive), mirrored from the v4j library
repository (raw.githubusercontent.com/mzattera/v4j, path
eclipse/io.github.mzattera.v4j/src/main/resources/Transcriptions/),
sha256 ab6f89c1e33352c030e9c9a81ff494b1743e9af3a3a59b95e37c979e39267f21.
Original source: voynich.nu / Stolfi's interlinear archive (1998).

Ground truth (validated before any novel number is read):
  1. Parser unit tests on hand-parsed tokens.
  2. Takahashi word-count anchors: daiin=863, aiin=469, dain=211
     (published Takahashi-transcription frequencies; tolerance 2%).
  3. Manual chi-square == scipy.stats.chi2_contingency to 1e-10 on the
     main table.
"""

import gzip
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import chi2_contingency

HERE = Path(__file__).parent
DATA = HERE / "LSI_ivtff_0d.txt.gz"

RNG_SEED = 360  # the founding modulus, for the permutation test
N_PERM = 2000
TOP_PREFIXES = 12
MAX_COUNT_BIN = 5  # counts binned 1,2,3,4,5+

# ---------------------------------------------------------------- parsing

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
VAR_RE = re.compile(r"\$(\w)=(\w+)")
GROUP_RE = re.compile(r"^(.*?)([ao])(i*)([nrm])$")
TOKEN_OK = re.compile(r"^[a-z]+$")


def clean_locus_text(raw: str):
    """IVTFF locus text -> list of clean EVA tokens (+ n excluded)."""
    txt = re.sub(r"<[^>]*>", ".", raw)  # inline comments / <-> gaps -> break
    txt = txt.replace("!", "").replace("%", "")  # interlinear padding
    toks, bad = [], 0
    for t in re.split(r"[.,\s]+", txt):
        if not t:
            continue
        if TOKEN_OK.match(t):
            toks.append(t)
        else:
            bad += 1
    return toks, bad


def parse_group(token: str):
    """Return (prefix, opener, count, emission) or None."""
    m = GROUP_RE.match(token)
    if not m:
        return None
    prefix, opener, i_run, em = m.groups()
    return prefix, opener, len(i_run) + 1, em


def load_tokens():
    """Yield dicts: token, page, lang, illo, line_final (bool)."""
    cur_page, cur_vars = None, {}
    out, excluded = [], 0
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            line = line.rstrip("\n")
            pm = PAGE_RE.match(line)
            if pm:
                cur_page = pm.group(1)
                cur_vars = dict(VAR_RE.findall(pm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            toks, bad = clean_locus_text(lm.group(4))
            excluded += bad
            for j, t in enumerate(toks):
                out.append(
                    dict(
                        token=t,
                        page=cur_page,
                        lang=cur_vars.get("L", "?"),
                        illo=cur_vars.get("I", "?"),
                        line_final=(j == len(toks) - 1),
                    )
                )
    return out, excluded


# ------------------------------------------------------------- statistics

def contingency(rows, row_of, col_of, row_order, n_cols):
    tab = np.zeros((len(row_order), n_cols), dtype=int)
    idx = {r: i for i, r in enumerate(row_order)}
    for r in rows:
        tab[idx[row_of(r)], col_of(r)] += 1
    return tab


def cramers_v(tab):
    tab = tab[tab.sum(axis=1) > 0][:, tab.sum(axis=0) > 0]
    chi2, p, dof, _ = chi2_contingency(tab, correction=False)
    n = tab.sum()
    k = min(tab.shape) - 1
    return chi2, p, dof, (np.sqrt(chi2 / (n * k)) if k > 0 else 0.0)


def manual_chi2(tab):
    tab = np.asarray(tab, float)
    tab = tab[tab.sum(axis=1) > 0][:, tab.sum(axis=0) > 0]
    exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
    return ((tab - exp) ** 2 / exp).sum()


def std_residuals(tab):
    tab = np.asarray(tab, float)
    n = tab.sum()
    r = tab.sum(1, keepdims=True) / n
    c = tab.sum(0, keepdims=True) / n
    exp = r * c * n
    with np.errstate(divide="ignore", invalid="ignore"):
        return (tab - exp) / np.sqrt(exp * (1 - r) * (1 - c))


def permutation_v(prefixes, counts, n_perm, seed):
    """Null distribution of Cramer's V under shuffled count assignment."""
    rng = np.random.default_rng(seed)
    pre_order = sorted(set(prefixes))
    pidx = np.array([pre_order.index(p) for p in prefixes])
    cidx = np.array(counts) - 1
    n_r, n_c = len(pre_order), max(cidx) + 1

    def v_of(ci):
        tab = np.zeros((n_r, n_c), int)
        np.add.at(tab, (pidx, ci), 1)
        tab = tab[tab.sum(1) > 0][:, tab.sum(0) > 0]
        exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
        chi2 = ((tab - exp) ** 2 / exp).sum()
        k = min(tab.shape) - 1
        return np.sqrt(chi2 / (tab.sum() * k)) if k > 0 else 0.0

    v_obs = v_of(cidx)
    null = np.array([v_of(rng.permutation(cidx)) for _ in range(n_perm)])
    return v_obs, null, float((null >= v_obs).mean())


def print_table(tab, row_names, col_names, title, pct=False):
    print(f"\n{title}")
    w = max(8, max(len(r) for r in row_names) + 1)
    print(" " * w + "".join(f"{c:>8}" for c in col_names) + f"{'total':>8}")
    for name, row in zip(row_names, tab):
        tot = row.sum()
        if pct and tot:
            cells = "".join(f"{100*v/tot:>7.1f}%" for v in row)
        else:
            cells = "".join(f"{v:>8d}" for v in row)
        print(f"{name:<{w}}" + cells + f"{tot:>8d}")
    col_tot = tab.sum(axis=0)
    print(f"{'total':<{w}}" + "".join(f"{v:>8d}" for v in col_tot) + f"{tab.sum():>8d}")


# ------------------------------------------------------------------ main

def main():
    print("=" * 72)
    print("voynich-minim-contingency: prefix x pillar-count test")
    print("=" * 72)

    # ---- ground truth 1: parser unit tests
    assert parse_group("daiin") == ("d", "a", 3, "n")
    assert parse_group("aiin") == ("", "a", 3, "n")
    assert parse_group("dain") == ("d", "a", 2, "n")
    assert parse_group("an") == ("", "a", 1, "n")
    assert parse_group("aiiin") == ("", "a", 4, "n")
    assert parse_group("okaiin") == ("ok", "a", 3, "n")
    assert parse_group("qokaiin") == ("qok", "a", 3, "n")
    assert parse_group("ar") == ("", "a", 1, "r")
    assert parse_group("or") == ("", "o", 1, "r")
    assert parse_group("chor") == ("ch", "o", 1, "r")
    assert parse_group("dam") == ("d", "a", 1, "m")
    assert parse_group("oiin") == ("", "o", 3, "n")
    assert parse_group("chedy") is None
    assert parse_group("ol") is None  # l is not an emission
    print("[GT1] parser unit tests: PASS")

    # ---- load
    tokens, excluded = load_tokens()
    print(f"\nLoaded {len(tokens)} clean EVA tokens "
          f"({excluded} fragments excluded) from transcriber H (Takahashi).")

    # ---- ground truth 2: word-count anchors
    wc = Counter(t["token"] for t in tokens)
    anchors = {"daiin": 863, "aiin": 469, "dain": 211}
    print("\n[GT2] word-count anchors (published Takahashi frequencies):")
    ok = True
    for w, expect in anchors.items():
        got = wc[w]
        dev = abs(got - expect) / expect
        flag = "PASS" if dev <= 0.02 else "FAIL"
        ok &= dev <= 0.02
        print(f"   {w:<7} expected {expect:>4}  got {got:>4}  ({dev:+.1%})  {flag}")
    if not ok:
        print("   ANCHORS FAILED - stop; numbers below are not to be trusted.")
        sys.exit(1)

    # ---- extract pillar groups
    groups = []
    for t in tokens:
        g = parse_group(t["token"])
        if g:
            prefix, opener, count, em = g
            groups.append({**t, "prefix": prefix, "opener": opener,
                           "count": min(count, MAX_COUNT_BIN), "raw_count": count,
                           "em": em})
    print(f"\nPillar groups found: {len(groups)} "
          f"({100*len(groups)/len(tokens):.1f}% of tokens)")
    for em in "nrm":
        sub = [g for g in groups if g["em"] == em]
        print(f"   emission {em}: {len(sub):>6} groups")
    run5 = [g for g in groups if g["raw_count"] >= 5]
    print(f"   raw i-runs of count >=5: {len(run5)} "
          f"({[g['token'] for g in run5][:8]})")

    col_names = [str(c) for c in range(1, MAX_COUNT_BIN)] + [f"{MAX_COUNT_BIN}+"]

    # ---- emission x count overview
    em_order = ["n", "r", "m"]
    tab_em = contingency(groups, lambda g: g["em"], lambda g: g["count"] - 1,
                         em_order, MAX_COUNT_BIN)
    print_table(tab_em, em_order, col_names, "TABLE 0: emission x count (tokens)")
    print_table(tab_em, em_order, col_names, "TABLE 0b: emission x count (row %)", pct=True)

    # ---- the main test, per emission family
    results = {}
    for em in ("n", "r"):
        fam = [g for g in groups if g["em"] == em]
        top = [p for p, _ in Counter(g["prefix"] for g in fam).most_common(TOP_PREFIXES)]
        for g in fam:
            g["pbin"] = g["prefix"] if g["prefix"] in top else "OTHER"
        row_order = sorted(top, key=lambda p: -sum(1 for g in fam if g["pbin"] == p)) + ["OTHER"]
        tab = contingency(fam, lambda g: g["pbin"], lambda g: g["count"] - 1,
                          row_order, MAX_COUNT_BIN)
        names = [p if p else "(bare)" for p in row_order]
        print_table(tab, names, col_names,
                    f"TABLE {em.upper()}: prefix x count, emission-{em} family (tokens)")
        print_table(tab, names, col_names,
                    f"TABLE {em.upper()}b: row % (per-prefix count distribution)", pct=True)

        chi2, p, dof, v = cramers_v(tab)
        # ground truth 3: manual chi2 == scipy
        dev = abs(manual_chi2(tab) - chi2)
        print(f"[GT3] manual chi2 vs scipy ({em}-family): |delta| = {dev:.2e} "
              f"{'PASS' if dev < 1e-8 else 'FAIL'}")
        v_obs, null, p_perm = permutation_v(
            [g["pbin"] for g in fam], [g["count"] for g in fam], N_PERM, RNG_SEED)
        print(f"\n{em}-family: chi2={chi2:.1f} dof={dof} p={p:.2e}  "
              f"Cramer's V={v:.4f}")
        print(f"permutation: V_obs={v_obs:.4f}  null mean={null.mean():.4f} "
              f"max={null.max():.4f}  p_perm={p_perm:.4f} ({N_PERM} shuffles)")

        res = std_residuals(tab)
        print(f"standardized residuals (|z|>3 marked *):")
        w = max(8, max(len(n) for n in names) + 1)
        print(" " * w + "".join(f"{c:>8}" for c in col_names))
        for name, row in zip(names, res):
            print(f"{name:<{w}}" + "".join(
                f"{z:>7.1f}{'*' if abs(z) > 3 else ' '}" for z in row))

        # cap / promotion diagnostics
        print(f"per-prefix cap diagnostics ({em}-family):")
        for name, row in zip(names, tab):
            tot = row.sum()
            if tot < 30:
                continue
            mx = max(i + 1 for i, v in enumerate(row) if v > 0)
            p4 = row[3] / tot if MAX_COUNT_BIN > 3 else 0
            print(f"   {name:<8} n={tot:>5}  max={mx}  P(count=3)={row[2]/tot:.3f}  "
                  f"P(count=4)={p4:.4f}")
        results[em] = dict(chi2=chi2, dof=dof, p=p, v=v, p_perm=p_perm, tab=tab,
                           names=names)

    # ---- language A vs B (n-family)
    fam = [g for g in groups if g["em"] == "n"]
    for lang in ("A", "B"):
        sub = [g for g in fam if g["lang"] == lang]
        cnt = Counter(g["count"] for g in sub)
        tot = sum(cnt.values())
        dist = "  ".join(f"{c}:{cnt.get(c,0)/tot:.3f}" for c in range(1, MAX_COUNT_BIN + 1))
        print(f"\nn-family count marginal, Currier {lang} (n={tot}): {dist}")
        top5 = Counter(g["prefix"] or "(bare)" for g in sub).most_common(5)
        print(f"   top prefixes {lang}: {top5}")
    ab = [g for g in fam if g["lang"] in "AB"]
    tab_ab = contingency(ab, lambda g: g["lang"], lambda g: g["count"] - 1,
                         ["A", "B"], MAX_COUNT_BIN)
    chi2, p, dof, v = cramers_v(tab_ab)
    print(f"language x count (n-family): chi2={chi2:.1f} p={p:.2e} V={v:.4f}")

    # ---- mediation check: is the A/B count shift carried by the prefix mix,
    # or does count|prefix itself drift between languages?
    print("\nmediation check - count distribution per (prefix, language), n-family:")
    for pref in ("d", "", "ok", "qok", "s"):
        line = f"   {pref if pref else '(bare)':<7}"
        rows = []
        for lang in ("A", "B"):
            sub = [g for g in fam if g["lang"] == lang and g["prefix"] == pref]
            tot = len(sub)
            if tot < 30:
                line += f"  {lang}: n={tot:<4} (too few)      "
                rows.append(None)
                continue
            cnt = Counter(g["count"] for g in sub)
            dist = "/".join(f"{cnt.get(c,0)/tot:.2f}" for c in (1, 2, 3, 4))
            line += f"  {lang}: n={tot:<4} [{dist}]"
            rows.append([cnt.get(c, 0) for c in (1, 2, 3, 4)])
        if all(r is not None for r in rows):
            tab2 = np.array(rows)
            tab2 = tab2[:, tab2.sum(axis=0) > 0]
            chi2_2, p_2, _, _ = chi2_contingency(tab2, correction=False)
            line += f"  chi2={chi2_2:.1f} p={p_2:.1e}"
        print(line)

    # ---- m-emission line-position check
    m_fam = [g for g in groups if g["em"] == "m"]
    base = sum(1 for t in tokens if t["line_final"]) / len(tokens)
    mf = sum(1 for g in m_fam if g["line_final"]) / len(m_fam)
    nf = sum(1 for g in groups if g["em"] == "n" and g["line_final"]) / max(
        1, sum(1 for g in groups if g["em"] == "n"))
    print(f"\nline-final rates: all tokens {base:.3f} | m-emission {mf:.3f} "
          f"| n-emission {nf:.3f}")

    # ---- verdict block
    print("\n" + "=" * 72)
    print("PRE-REGISTERED READING:")
    for em in ("n", "r"):
        r = results[em]
        label = ("A/near-independence" if r["v"] < 0.10
                 else "B or C (dependence - see caps/residuals)")
        print(f"  {em}-family: V={r['v']:.4f}, p_perm={r['p_perm']:.4f} -> {label}")
    print("=" * 72)


if __name__ == "__main__":
    main()

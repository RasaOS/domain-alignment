#!/usr/bin/env python3
"""
voynich-figure-attributes / attribute_test.py

Stage 2 — THE PRE-REGISTERED TEST, fixed before any annotation exists
(this file is committed while annotations.csv is still a template, so
the criteria cannot drift after seeing data).

Question: does the label suffix encode an attribute of the drawn
figure? Attributes annotated per figure: tub (in a tub/barrel = 1,
standing/free = 0), nude (1/0), star (holds a star = 1/0).

Test, per attribute: suffix x attribute contingency over annotated
figures, STRATIFIED per page (within-page permutation of suffixes,
5,000-fold), pooled L1 share-difference statistic + per-suffix z —
identical machinery to voynich-suffix-radius. The same criteria:

  REAL only if pooled p_perm < 0.01 AND the direction of the leading
  suffix effect is consistent on a majority of pages with both
  attribute values present. Anything else -> the suffix-attribute
  hypothesis is rejected for that attribute.

Also reported: value-type (E/I/none) x attribute, same criteria.
Requires >= 100 annotated rows across >= 6 pages to run (else prints
a coverage report and exits — underpowered runs are not evidence).
"""

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SUFFIXES = ["y", "l", "r", "n", "m", "s"]
RNG_SEED = 360
N_PERM = 5000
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


def stratified_test(strata, keys, key_of, rng):
    """strata: page -> list of (word, attr01). Returns obs diffs,
    L1, p_perm, per-key z."""
    def stat(st):
        a1, a0 = Counter(), Counter()
        n1 = n0 = 0
        for rows in st.values():
            for w, a in rows:
                k = key_of(w)
                if k is None:
                    continue
                if a == 1:
                    a1[k] += 1; n1 += 1
                else:
                    a0[k] += 1; n0 += 1
        d = {k: a1.get(k, 0) / max(n1, 1) - a0.get(k, 0) / max(n0, 1)
             for k in keys}
        return d, sum(abs(v) for v in d.values())
    obs_d, obs_l1 = stat(strata)
    null_l1, null_d = [], defaultdict(list)
    for _ in range(N_PERM):
        sh = {}
        for pg, rows in strata.items():
            attrs = [a for _, a in rows]
            perm = rng.permutation(len(rows))
            sh[pg] = [(rows[i][0], attrs[j])
                      for i, j in enumerate(perm)]
        d, l1 = stat(sh)
        null_l1.append(l1)
        for k, v in d.items():
            null_d[k].append(v)
    null_l1 = np.array(null_l1)
    p = float((null_l1 >= obs_l1).mean())
    zs = {}
    for k in keys:
        nd = np.array(null_d[k])
        zs[k] = (obs_d[k] - nd.mean()) / nd.std() if nd.std() else 0.0
    return obs_d, obs_l1, p, zs


def main():
    rng = np.random.default_rng(RNG_SEED)
    path = HERE / "annotations.csv"
    if not path.exists():
        print("annotations.csv not found — run make_cropsheets.py first")
        sys.exit(1)
    rows = list(csv.DictReader(open(path)))
    for attr in ("tub", "nude", "star"):
        ann = [r for r in rows if r[attr] in ("0", "1")]
        pages = {r["page"] for r in ann}
        print(f"\n=== attribute '{attr}': {len(ann)} annotated rows on "
              f"{len(pages)} pages")
        if len(ann) < 100 or len(pages) < 6:
            print("    UNDERPOWERED (need >=100 rows on >=6 pages) — "
                  "not run; annotate more figures first")
            continue
        strata = defaultdict(list)
        for r in ann:
            strata[r["page"]].append((r["word"], int(r[attr])))
        # suffix test
        d, l1, p, zs = stratified_test(
            strata, SUFFIXES,
            lambda w: segment(w)[-1] if segment(w)[-1] in SUFFIXES else None,
            rng)
        print(f"    suffix x {attr}: L1={l1:.4f} p_perm={p:.4f}")
        for k in SUFFIXES:
            print(f"       {k}: diff={d[k]:+.4f} z={zs[k]:+.1f}")
        # consistency of the leading suffix
        lead = max(SUFFIXES, key=lambda k: abs(zs[k]))
        signs = []
        for pg, rws in strata.items():
            g1 = [1 if segment(w)[-1] == lead else 0 for w, a in rws if a == 1]
            g0 = [1 if segment(w)[-1] == lead else 0 for w, a in rws if a == 0]
            if g1 and g0:
                signs.append(np.mean(g1) - np.mean(g0))
        agree = sum(1 for s in signs if (s > 0) == (d[lead] > 0))
        print(f"    leading suffix '{lead}': direction consistent on "
              f"{agree}/{len(signs)} pages")
        # type test
        d2, l12, p2, zs2 = stratified_test(
            strata, ["E", "I", "none"], wtype, rng)
        print(f"    type x {attr}: L1={l12:.4f} p_perm={p2:.4f}  " +
              "  ".join(f"{k}:{zs2[k]:+.1f}" for k in ("E", "I", "none")))
        verdict = "REAL" if (p < 0.01 and agree > len(signs) / 2) else \
                  "NOT SUPPORTED"
        print(f"    PRE-REGISTERED VERDICT ({attr}): {verdict}")


if __name__ == "__main__":
    main()

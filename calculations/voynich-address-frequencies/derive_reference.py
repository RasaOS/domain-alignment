#!/usr/bin/env python3
"""
voynich-address-frequencies / derive_reference.py

Distills reference letter statistics from two period-adjacent
language corpora into reference-stats.json (committed; the source
XMLs are not committed — provenance below).

Sources (fetched 2026-08-07 via raw.githubusercontent.com):
  https://raw.githubusercontent.com/christos-c/bible-corpus/master/bibles/Latin.xml
  https://raw.githubusercontent.com/christos-c/bible-corpus/master/bibles/Italian.xml
  (christos-c/bible-corpus — CES-encoded bibles; Latin = Vulgate,
   534,314 words. sha256 of the files used are recorded in the JSON.)

Per language: lowercase a–z letter stream with everything else
stripped and spaces removed (the words-as-letters cipher hypothesis
compares against a continuous plaintext letter stream), then:
unigram counts, lag-1 repeat rate (geminates), conditional entropy
H(next|prev). Usage: python3 derive_reference.py <Latin.xml> <Italian.xml>
"""

import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent


def stats(path):
    raw = Path(path).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    txt = raw.decode("utf-8", errors="ignore")
    txt = re.sub(r"<[^>]+>", " ", txt)
    letters = re.sub(r"[^a-z]", "", txt.lower())
    uni = Counter(letters)
    rep = sum(1 for a, b in zip(letters, letters[1:]) if a == b)
    big = defaultdict(Counter)
    for a, b in zip(letters, letters[1:]):
        big[a][b] += 1
    n = len(letters) - 1
    h_cond = 0.0
    for a, row in big.items():
        pa = sum(row.values()) / n
        h_row = -sum((c / sum(row.values())) *
                     math.log2(c / sum(row.values())) for c in row.values())
        h_cond += pa * h_row
    return dict(sha256=sha, n_letters=len(letters), unigram=dict(uni),
                repeat_rate=rep / n, h_cond=h_cond)


def main():
    out = {}
    for name, path in zip(("latin", "italian"), sys.argv[1:3]):
        out[name] = stats(path)
        top = sorted(out[name]["unigram"].items(), key=lambda kv: -kv[1])[:6]
        print(f"{name}: {out[name]['n_letters']} letters  sha256 "
              f"{out[name]['sha256'][:12]}…  top: {top}")
    (HERE / "reference-stats.json").write_text(json.dumps(out))
    print("reference-stats.json written")


if __name__ == "__main__":
    main()

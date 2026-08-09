#!/usr/bin/env python3
"""
Derivation script for latin-excerpt.txt.gz (provenance record).

Source: Latin.xml — the Latin (Vulgate) volume of the christos-c
bible-corpus (the same source, same download, and same sha256 as the
voynich-address-frequencies reference derivation):
  sha256(Latin.xml) =
  5bba9f75c06858a28ebe7b2fcc19cc32b3fbf587d6bc237ceac6fe7addd3df31

Extraction: every <seg type='verse'> element, non-letters collapsed
to single spaces, lowercased; verses with < 3 tokens dropped; verses
accumulated in order until >= 34,500 tokens (matching the Voynich's
34,485 paragraph tokens). Result: 2,037 verses, 34,505 tokens.

Run beside the source file:
  python3 derive_latin_excerpt.py /path/to/Latin.xml
"""

import gzip
import hashlib
import re
import sys
from pathlib import Path

EXPECT_SHA = "5bba9f75c06858a28ebe7b2fcc19cc32b3fbf587d6bc237ceac6fe7addd3df31"


def main(src):
    src = Path(src)
    sha = hashlib.sha256(src.read_bytes()).hexdigest()
    assert sha == EXPECT_SHA, f"source mismatch: {sha}"
    txt = src.read_text(encoding="utf-8", errors="replace")
    segs = re.findall(r"<seg[^>]*type='verse'[^>]*>(.*?)</seg>", txt, re.S)
    lines, total = [], 0
    for s in segs:
        toks = re.sub(r"[^a-zA-Z]+", " ", s).lower().split()
        if len(toks) < 3:
            continue
        lines.append(" ".join(toks))
        total += len(toks)
        if total >= 34500:
            break
    out = Path(__file__).parent / "latin-excerpt.txt.gz"
    with gzip.open(out, "wt", encoding="ascii") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {out.name}: {len(lines)} verses, {total} tokens")


if __name__ == "__main__":
    main(sys.argv[1])

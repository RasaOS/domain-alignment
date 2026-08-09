#!/usr/bin/env python3
"""
Derivation script for procedural-excerpt.txt.gz (provenance record).

Source: the CLTK plain-text mirror of The Latin Library,
  https://github.com/cltk/lat_text_latin_library
  @ commit 76229acaf02efd1964ac32009408a90b6f279758
Files (the procedural corpus — recipes and step-by-step instruction):
  apicius/apicius1.txt .. apicius5.txt   (Apicius, De Re Coquinaria —
                                          the Roman recipe collection)
  cato/cato.agri.txt                     (Cato, De Agri Cultura —
                                          imperative farm instructions)

Extraction: header lines (majority-ALL-CAPS words) dropped; remaining
text joined and split into clause-lines on sentence punctuation
[.;:?!]; each clause reduced to lowercase a-z tokens (single letters
kept only for real Latin words a/e/o/i); clauses with < 3 tokens
dropped. Result: 2,235 clause-lines, 22,073 tokens.

Run beside a checkout of the source repo:
  python3 derive_procedural_excerpt.py /path/to/lat_text_latin_library
"""

import gzip
import re
import sys
from pathlib import Path

FILES = ["apicius/apicius1.txt", "apicius/apicius2.txt",
         "apicius/apicius3.txt", "apicius/apicius4.txt",
         "apicius/apicius5.txt", "cato/cato.agri.txt"]


def main(repo):
    repo = Path(repo)
    lines_out, total = [], 0
    for f in FILES:
        raw = (repo / f).read_text(encoding="utf-8", errors="replace")
        keep = []
        for ln in raw.splitlines():
            w = ln.split()
            if not w:
                continue
            caps = sum(1 for t in w if t.isupper() and len(t) > 1)
            if caps > len(w) / 2:
                continue
            keep.append(ln)
        for clause in re.split(r"[.;:?!]+", " ".join(keep)):
            toks = re.sub(r"[^a-zA-Z]+", " ", clause).lower().split()
            toks = [t for t in toks if len(t) > 1 or t in "aeoi"]
            if len(toks) < 3:
                continue
            lines_out.append(" ".join(toks))
            total += len(toks)
    out = Path(__file__).parent / "procedural-excerpt.txt.gz"
    with gzip.open(out, "wt", encoding="ascii") as fh:
        fh.write("\n".join(lines_out) + "\n")
    print(f"wrote {out.name}: {len(lines_out)} clause-lines, {total} tokens")


if __name__ == "__main__":
    main(sys.argv[1])

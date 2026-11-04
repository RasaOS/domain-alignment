#!/usr/bin/env python3
"""
Derivation script for music-excerpt.txt.gz (provenance record).

Source: the Josquin Research Project's critical-edition scores in
Humdrum **kern format,
  https://github.com/josquin-research-project/jrp-scores
  @ commit recorded in the topic README — Jos/ directory only
  (Josquin des Prez, ~1450-1521: exactly the manuscript's era).

Extraction, per .krn file (alphabetical order):
- columns split on tabs; the LAST **kern spine is taken (staff1 =
  Superius, the most active voice);
- interpretation lines (*...), comments (!...), null tokens (.) and
  barline tokens (=...) are skipped; barlines delimit measures;
- note/rest tokens keep their notational content — duration digits,
  augmentation dots, pitch letters (case = octave), accidentals #/-/n,
  rests r — while purely visual markup (stem direction \\ /, beams
  J L, slurs/ties ( ) [ ] {{ }}, editorial ; y X) is stripped;
- a measure with >= 3 surviving tokens becomes one line of the
  excerpt ("words" = note tokens, "lines" = measures);
- files are consumed in order until >= 34,500 tokens.

Run beside a checkout of the source repo:
  python3 derive_music_excerpt.py /path/to/jrp-scores
"""

import gzip
import re
import sys
from pathlib import Path

STRIP = str.maketrans("", "", "\\/JLKkq()[]{};yXxNVvZzMmWwSsO&|@<>`'\"~^+_ ")


def main(repo):
    repo = Path(repo)
    lines_out, total = [], 0
    for f in sorted((repo / "Jos").glob("*.krn")):
        cols = None
        measure = []
        for raw in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if raw.startswith("!"):
                continue
            parts = raw.split("\t")
            if raw.startswith("**"):
                cols = [i for i, c in enumerate(parts) if c == "**kern"]
                continue
            if cols is None or not parts:
                continue
            tok = parts[cols[-1]] if cols[-1] < len(parts) else ""
            if tok.startswith("*"):
                continue
            if tok.startswith("="):
                if len(measure) >= 3:
                    lines_out.append(" ".join(measure))
                    total += len(measure)
                measure = []
                continue
            tok = tok.translate(STRIP)
            if tok and tok != ".":
                measure.append(tok)
        if len(measure) >= 3:
            lines_out.append(" ".join(measure))
            total += len(measure)
        if total >= 34500:
            break
    out = Path(__file__).parent / "music-excerpt.txt.gz"
    with gzip.open(out, "wt", encoding="ascii") as fh:
        fh.write("\n".join(lines_out) + "\n")
    print(f"wrote {out.name}: {len(lines_out)} measures, {total} tokens")


if __name__ == "__main__":
    main(sys.argv[1])

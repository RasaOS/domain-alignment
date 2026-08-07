#!/usr/bin/env python3
"""
voynich-numeral-concordance — pre-1500 digit forms x the computus
wheel x the Voynich glyph inventory.

A DOCUMENTARY topic (a concordance renderer, not a solver): each row
carries its provenance. Sources:
  [H]   G.F. Hill, The Development of Arabic Numerals in Europe
        (1915), 64 dated tables — the standard reference for pre-1500
        digit forms; Smith & Karpinski (1911) corroborating.
  [W]   CKR's computus wheel (15th-c. calendar/Easter wheel; months
        panel Martius..Februarius + "Embolismus"; supplied in-session
        as an image, NOT yet committed — readings below are
        annotator observations: CKR at full resolution
        (sequence-anchored: "after 3, over and over"), Claude at chat
        resolution.
  [V]   Voynich EVA glyphs, shapes long noted in the literature
        (D'Imperio 1978; the "4o" pair attested verbatim in the
        Tranchedino c.1450-70 and Albertoni 1444-80 cipher ledgers),
        with the ROLES as measured across this notebook's topics.

Run = rendering of the scored table (integrity asserts only).
Status of the topic: ongoing — crop-verified forms await the image
file; rows carry confidence accordingly.
"""

ROWS = [
    # digit, documented pre-1500 form [H], wheel evidence [W],
    # voynich cousin [V], measured Voynich ROLE, verdict, confidence
    ("0", "plain circle", "circles visible in ring numbers (Claude)",
     "o", "designator / opener — global machinery (1.05 bits)",
     "SHAPE MATCH, role reassigned", "strong"),
    ("1", "single vertical stroke (minim)", "strokes visible (Claude)",
     "i", "the index stroke — lowest-information glyph (0.14 bits)",
     "SHAPE MATCH, role reassigned", "strong"),
    ("2", "z-like form", "z-forms visible in e.g. 12/20 (Claude)",
     "-", "no clean EVA cousin",
     "NO MATCH", "n/a"),
    ("3", "3/ezh-like form", "visible (Claude)",
     "-", "no clean EVA cousin",
     "NO MATCH", "n/a"),
    ("4", "LOOPED, bottom-crossed ('bow-tie'/half-8) — the standard "
     "pre-1500 four", "CKR: sequence-anchored, follows 3 repeatedly; "
     "loop-forms at 4-positions (Claude, resolution-limited)",
     "q (the '4'-shape; '4o' attested in Tranchedino/Albertoni keys)",
     "the LINK operator (q-starved labels, z=-12.8)",
     "SHAPE MATCH, role reassigned", "strong"),
    ("5", "h-like / hooked form (notoriously unlike modern 5)",
     "not resolvable at chat resolution",
     "-", "no clean EVA cousin",
     "UNDETERMINED", "low"),
    ("6", "near-modern 6 / G-like", "visible (Claude, weak)",
     "-", "no clean EVA cousin",
     "WEAK / NO MATCH", "low"),
    ("7", "caret- or hook-form", "not resolvable at chat resolution",
     "v (rare glyph; f57v key-ring cell 5)",
     "rare/'escape' class, line-final biased",
     "SPECULATIVE shape echo", "low"),
    ("8", "double loop, near-modern (stable early)",
     "clear 8s in rings (Claude)",
     "d", "crust machinery (Currier transcribed it AS '8': 8aiin=daiin)",
     "SHAPE MATCH, role reassigned", "strong"),
    ("9", "near-modern 9, tail / g-like", "CKR: g-shape = 9 in counting "
     "runs; AND the wheel's own months panel writes 'Embolism9' "
     "(-us abbreviation) with the SAME shape — digit and abbreviation "
     "on one page",
     "y (and rare g)", "the E-closer (final fixity 0.86)",
     "SHAPE MATCH, role reassigned — TRIPLE-ROLE GLYPH (digit / "
     "-us sign / Voynich closer)", "strong"),
]


def main():
    assert len(ROWS) == 10 and all(len(r) == 7 for r in ROWS)
    print("=" * 78)
    print("voynich-numeral-concordance: pre-1500 digits x computus wheel "
          "x Voynich")
    print("=" * 78)
    for d, hill, wheel, eva, role, verdict, conf in ROWS:
        print(f"\nDIGIT {d}  [{conf}]  -> {verdict}")
        print(f"   documented form [H]: {hill}")
        print(f"   computus wheel  [W]: {wheel}")
        print(f"   Voynich cousin  [V]: {eva}   role: {role}")
    strong = [r for r in ROWS if r[6] == "strong"]
    print("\n" + "-" * 78)
    print(f"SUMMARY: {len(strong)}/10 digits with strong Voynich "
          f"shape-cousins ({', '.join(r[0] for r in strong)});")
    print("every strong match has its VALUE role reassigned to a MACHINE")
    print("role in the Voynich; the wheel itself demonstrates the era's")
    print("multi-role glyph culture (9-shape = digit AND -us sign on the")
    print("same page).")
    print("=" * 78)


if __name__ == "__main__":
    main()

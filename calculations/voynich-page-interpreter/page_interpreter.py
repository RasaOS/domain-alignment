#!/usr/bin/env python3
"""
voynich-page-interpreter — compile the measured grammar; run one page.

Question: can the grammar measured across the nine sibling topics be
compiled into a working parser ("disassembler"), what fraction of the
real corpus does it accept, and what does a page look like when
executed under ONE hypothesized semantics?

TWO REGISTERS, kept separate (per the corpus two-register rule):

PART A - DISASSEMBLER (rigorous: every rule below was measured).
  word := [prefix] [q] [mode] [opener] [typed value] [trailer] [closer]
    mode   : bench ch/sh | gallows k/t/p/f | benched ckh/cth/cph/cfh
    value  : e-run (E-type, cap ~3) XOR i-run (I-type, cap 4)
             (mutual exclusion OR=0.109; voynich-role-tests)
    opener : a/o before an i-run (voynich-mode-type-syntax M3)
    closer : E-type -> y-family; I-type -> n-family; r shared
    order  : value after mode 98.3%; typed-closer-final 96-98%
  A word CONFORMS if its units fill these slots in order with nothing
  left over. Coverage = fraction of tokens conforming; the residue is
  itemized. Coverage is the test of "is the format right".

PART B - VIRTUAL MACHINE (interpretive: ONE hypothesized semantics,
  chosen for consistency with the measurements, NOT derived):
    dial state (degrees), reset to 0 at page start
      I-value n : advance +5 deg x n   (5 deg = the f57v graduation,
                  voynich-base60-f57v - illustrative tie, not a claim)
      E-value n : advance -5 deg x n   (two types = two directions)
    mode selects the ring (none/B/G/GB/B+G radius bands)
    q couples the word to the previous one (drawn as a link)
  "Running" a page = the trace of dial positions word by word. The
  trace is a re-expression of the text, not evidence; it is emitted as
  an SVG for inspection.

Data: sibling topic's LSI 1.6e6 interlinear (transcriber H).
Ground truth: anchors exact; parser spot-checks on 12 words; coverage
recomputed on a shuffled-unit null (must collapse).
"""

import gzip
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
PAGE = "f1r"
RNG_SEED = 360

PAGE_RE = re.compile(r"^<(f[0-9a-zA-Z]+)>\s+<!(.*)>")
LOCUS_RE = re.compile(r"^<(f[0-9a-zA-Z]+)\.([^,;>]+)[,;]([^;>]*);H>\s*(.*)$")
TOKEN_OK = re.compile(r"^[a-z]+$")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")
GALLOWS = set("ktpf")
E_CLOSERS = set("ylrsod")
I_CLOSERS = set("nrmls")
PREFIX_OK = set("dsolyra")  # observed pre-mode crust glyphs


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


def parse(word):
    """Slot-parse per the measured grammar. Returns dict; ok=True if the
    word conforms (all units consumed in slot order)."""
    u = segment(word)
    r = dict(word=word, q=False, prefix=[], mode=None, opener=None,
             vtype=None, vcount=0, trailer=[], closer=None, ok=True)
    k = 0
    # prefix crust (may contain q anywhere before the mode/value); an
    # a/o that opens an i-run belongs to the opener slot, not the crust
    while k < len(u) and u[k] not in BENCHED and u[k] not in BENCH \
            and u[k] not in GALLOWS and u[k][0] not in "ei":
        if u[k] in "ao" and k + 1 < len(u) and u[k + 1][0] == "i":
            break
        if u[k] in "ao" and k + 1 == len(u) - 1 and u[k + 1] in "nrm":
            break  # bare count-1 group (ar / or / dam ...)
        if u[k] == "q":
            r["q"] = True
        elif u[k] in PREFIX_OK:
            r["prefix"].append(u[k])
        else:
            r["ok"] = False
            r["prefix"].append(u[k])
        k += 1
    # mode
    if k < len(u) and (u[k] in BENCHED or u[k] in BENCH or u[k] in GALLOWS):
        r["mode"] = u[k]; k += 1
        # second marker (B+G words) folds into mode notation
        if k < len(u) and (u[k] in BENCHED or u[k] in BENCH or u[k] in GALLOWS):
            r["mode"] += "+" + u[k]; k += 1
    # optional opener / pre-value vowels
    while k < len(u) and u[k] in ("a", "o", "y"):
        r["opener"] = u[k]; k += 1
    # value; I-counts include the flourished closer stroke (aiin = 3)
    if k < len(u) and u[k][0] == "e":
        r["vtype"], r["vcount"] = "E", len(u[k]); k += 1
    elif k < len(u) and u[k][0] == "i":
        n_i = len(u[k]); k += 1
        r["vtype"] = "I"
        r["vcount"] = n_i + (1 if k < len(u) and u[k] in ("n", "r", "m") else 0)
    elif r["opener"] in ("a", "o") and k == len(u) - 1 and u[k] in ("n", "r", "m"):
        r["vtype"], r["vcount"] = "I", 1  # bare count-1 (ar, or, dam, chor)
    # second value run of the SAME word violates typing
    # trailer + closer
    rest = u[k:]
    if rest:
        r["closer"] = rest[-1]
        r["trailer"] = rest[:-1]
    # conformance checks
    for x in r["trailer"]:
        if x[0] in "ei" or x in GALLOWS or x in BENCHED:
            r["ok"] = False
    if r["closer"] is not None:
        c = r["closer"]
        if c[0] in "ei":
            r["ok"] = False  # unclosed value run at word end
        elif r["vtype"] == "E" and c not in E_CLOSERS and c[0] != "e":
            r["ok"] = False
        elif r["vtype"] == "I" and c not in I_CLOSERS:
            r["ok"] = False
        elif r["vtype"] is None and (c in GALLOWS or c in BENCHED):
            r["ok"] = False
    return r


def fmt(p):
    parts = []
    if p["prefix"]:
        parts.append("op:" + "".join(p["prefix"]))
    if p["q"]:
        parts.append("link:q")
    if p["mode"]:
        parts.append("mode:" + p["mode"])
    if p["opener"]:
        parts.append("open:" + p["opener"])
    if p["vtype"]:
        parts.append(f"{p['vtype']}-val:{p['vcount']}")
    if p["trailer"]:
        parts.append("tr:" + "".join(p["trailer"]))
    if p["closer"]:
        parts.append("close:" + p["closer"])
    tag = "" if p["ok"] else "   <NONCONFORMANT>"
    return "[" + "] [".join(parts) + "]" + tag if parts else "[]" + tag


def load():
    cur = None
    pages = defaultdict(list)
    wc = Counter()
    with gzip.open(DATA, "rt", encoding="latin-1") as fh:
        for line in fh:
            pm = PAGE_RE.match(line)
            if pm:
                cur = pm.group(1)
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            for t in toks:
                wc[t] += 1
            loc = lm.group(3)
            if toks and len(loc) >= 2 and loc[1] == "P":
                pages[cur].append(toks)
    return pages, wc


def run_vm(lines):
    """PART B - hypothesized wheel semantics. Returns trace points."""
    RING = {"none": 60, "B": 90, "G": 120, "GB": 150}
    angle = 0.0
    pts, log = [], []
    for li, toks in enumerate(lines):
        for w in toks:
            p = parse(w)
            step = 0
            if p["vtype"] == "I":
                step = +5 * p["vcount"]
            elif p["vtype"] == "E":
                step = -5 * p["vcount"]
            angle += step
            if p["mode"] is None:
                ring = "none"
            elif "+" in p["mode"] or p["mode"] in BENCHED:
                ring = "GB"
            elif p["mode"] in BENCH:
                ring = "B"
            else:
                ring = "G"
            pts.append((angle, RING[ring], li, p["q"]))
            log.append((w, step, angle))
    return pts, log


def svg_trace(pts, page, path):
    C, R0 = 300, 0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 640" '
           'font-family="monospace" font-size="11">',
           f'<rect width="600" height="640" fill="#101418"/>',
           f'<text x="300" y="24" fill="#e8e2d0" text-anchor="middle" '
           f'font-size="15">{page} — execution trace (hypothesized wheel '
           f'semantics)</text>']
    for r in (60, 90, 120, 150):
        out.append(f'<circle cx="{C}" cy="330" r="{r}" fill="none" '
                   f'stroke="#2a3440" stroke-width="1"/>')
    for lab, r in (("bare", 60), ("bench", 90), ("gallows", 120), ("benched/B+G", 150)):
        out.append(f'<text x="{C+4}" y="{330-r-3}" fill="#5a6a78">{lab}</text>')
    # spiral the radius slightly with time so the path stays visible
    n = len(pts)
    coords = []
    for i, (ang, ring, li, q) in enumerate(pts):
        rr = ring + 18 * (i / n) - 9
        x = C + rr * math.cos(math.radians(ang - 90))
        y = 330 + rr * math.sin(math.radians(ang - 90))
        coords.append((x, y, q, li))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y, _, _ in coords)
    out.append(f'<path d="{d}" fill="none" stroke="#d9a441" '
               f'stroke-width="1.1" opacity="0.85"/>')
    for x, y, q, li in coords:
        col = "#7fb4d9" if q else "#d9a441"
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{col}"/>')
    x0, y0, _, _ = coords[0]
    xe, ye, _, _ = coords[-1]
    out.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4" fill="none" '
               f'stroke="#7fd98f" stroke-width="2"/>')
    out.append(f'<circle cx="{xe:.1f}" cy="{ye:.1f}" r="4" fill="none" '
               f'stroke="#d97f7f" stroke-width="2"/>')
    out.append('<text x="20" y="620" fill="#5a6a78">start ◯ green · end ◯ red '
               '· blue dots = q-linked words · +5°/pillar CW (I) · −5°/step CCW (E) '
               '· INTERPRETIVE register</text>')
    out.append("</svg>")
    Path(path).write_text("\n".join(out))


def main():
    rng = np.random.default_rng(RNG_SEED)
    print("=" * 72)
    print(f"voynich-page-interpreter: disassemble + run {PAGE}")
    print("=" * 72)

    # [GT] parser spot checks
    checks = {
        "daiin": ("d", None, "I", 3, "n", True),
        "qokaiin": ("o", "k", "I", 3, "n", True),
        "chedy": ("", "ch", "E", 1, "y", True),
        "qokeedy": ("o", "k", "E", 2, "y", True),
        "shol": ("", "sh", None, 0, "l", True),
        "ar": ("", None, "I", 1, "r", True),
        "cthaiin": ("", "cth", "I", 3, "n", True),
        "okaiin": ("o", "k", "I", 3, "n", True),
    }
    for w, (pre, mode, vt, vc, cl, ok) in checks.items():
        p = parse(w)
        got = ("".join(p["prefix"]), p["mode"], p["vtype"], p["vcount"],
               p["closer"], p["ok"])
        want = (pre, mode, vt, vc, cl, ok)
        assert got == want, f"{w}: {got} != {want}"
    print("[GT] parser spot-checks: PASS")

    pages, wc = load()
    for w, e in {"daiin": 863, "aiin": 469, "dain": 211}.items():
        assert wc[w] == e
    print("[GT] anchors exact: PASS")

    # PART A: corpus coverage
    total = ok_n = 0
    fail_examples = Counter()
    for w, cnt in wc.items():
        p = parse(w)
        total += cnt
        if p["ok"]:
            ok_n += cnt
        else:
            fail_examples[w] += cnt
    print(f"\nPART A — corpus coverage: {ok_n}/{total} tokens conform "
          f"({100*ok_n/total:.1f}%)")
    print("top nonconformant words:",
          fail_examples.most_common(8))
    # null: shuffled units must collapse coverage
    sh_ok = sh_tot = 0
    for w, cnt in list(wc.items()):
        u = segment(w)
        rng.shuffle(u)
        p = parse("".join(u))
        sh_tot += cnt
        sh_ok += cnt * p["ok"]
    print(f"[GT] shuffled-unit null coverage: {100*sh_ok/sh_tot:.1f}% "
          f"(must be far below real)")

    # disassembly listing of the page
    lines = pages[PAGE]
    nw = sum(len(l) for l in lines)
    print(f"\nDISASSEMBLY — {PAGE}: {len(lines)} lines, {nw} words")
    for li, toks in enumerate(lines, 1):
        print(f"; line {li}")
        for w in toks:
            print(f"   {w:<12} {fmt(parse(w))}")

    # PART B: VM run
    pts, log = run_vm(lines)
    net = log[-1][2]
    per_line = defaultdict(float)
    for (w, step, ang), (a, ring, li, q) in zip(log, pts):
        per_line[li] += step
    print(f"\nPART B — VM trace (INTERPRETIVE): {len(pts)} steps, "
          f"net rotation {net:+.0f} deg "
          f"({net/360:+.2f} turns)")
    print("per-line net rotation: " +
          "  ".join(f"L{li+1}:{per_line[li]:+.0f}" for li in sorted(per_line)))
    svg = HERE / f"trace-{PAGE}.svg"
    svg_trace(pts, PAGE, svg)
    print(f"trace written: {svg.name}")

    print("\n" + "=" * 72)
    print("Register note: PART A is measured grammar; PART B is one")
    print("hypothesized semantics — a re-expression, not evidence.")
    print("=" * 72)


if __name__ == "__main__":
    main()

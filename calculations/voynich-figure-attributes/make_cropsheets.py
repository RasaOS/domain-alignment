#!/usr/bin/env python3
"""
voynich-figure-attributes / make_cropsheets.py

Stage 1 of the iconographic annotation: from a zodiac page scan +
the committed voynichese label coordinates, produce one crop per
label (the figure standing at that label) and a contact sheet for
fast annotation.

Usage:
  python3 make_cropsheets.py            # process scans/<page>.(jpg|png)
  python3 make_cropsheets.py --selftest # validate pipeline, no scans

Scans: drop files named f70v1.jpg, f70v2.jpg, f71r.jpg, f71v.jpg,
f72r1.jpg, f72r2.jpg, f72r3.jpg, f72v1.jpg, f72v2.jpg, f72v3.jpg,
f73r.jpg, f73v.jpg into scans/ (any resolution; full-page upright
scans, e.g. from the Beinecke digital collections or voynich.nu).

Registration: the voynichese coordinates live in the project's
viewport space; for an arbitrary scan the mapping is estimated by
fitting the coordinate cloud's bounding box to the scan's ink
bounding box (grayscale threshold), i.e. scale+offset. Crops are
generous (~16% of page width) to absorb registration error.

Output: crops/<page>/NN_<word>.png and sheet-<page>.png, plus a
template annotations.csv (page, idx, word, suffix, tub, nude, star,
notes) for the annotator to fill (tub/nude/star: 1/0/blank).
"""

import csv
import gzip
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).parent
COORDS = HERE.parent / "voynich-ring-geometry" / "coords"
DATA = HERE.parent / "voynich-minim-contingency" / "LSI_ivtff_0d.txt.gz"
SCANS = HERE / "scans"
CROPS = HERE / "crops"
ZPAGES = ["f70v1", "f70v2", "f71r", "f71v", "f72r1", "f72r2", "f72r3",
          "f72v1", "f72v2", "f72v3", "f73r", "f73v"]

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


def load_label_multisets():
    cur_page, cur_vars = None, {}
    labels = defaultdict(list)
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
            txt = re.sub(r"<[^>]*>", ".", lm.group(4)).replace("!", "").replace("%", "")
            toks = [t for t in re.split(r"[.,\s]+", txt) if TOKEN_OK.match(t)]
            if toks and len(loc) >= 2 and loc[1] == "L" \
                    and cur_vars.get("I") == "Z":
                labels[cur_page].extend(toks)
    return labels


def page_labels_with_coords(pg, labels):
    types, toks = json.loads((COORDS / f"{pg}.json").read_text())
    lab_ms = Counter(labels[pg])
    used = Counter()
    out = []
    for tok in toks:
        w = types[tok[0]][0]
        if used[w] < lab_ms.get(w, 0):
            used[w] += 1
            out.append(dict(word=w, x=tok[1] + tok[3] / 2,
                            y=tok[2] + tok[4] / 2))
    return out


def ink_bbox(img, thresh=200):
    g = img.convert("L")
    small = g.resize((max(1, g.width // 4), max(1, g.height // 4)))
    px = small.load()
    xs, ys = [], []
    for yy in range(small.height):
        for xx in range(small.width):
            if px[xx, yy] < thresh:
                xs.append(xx); ys.append(yy)
    if not xs:
        return 0, 0, img.width, img.height
    return (min(xs) * 4, min(ys) * 4, max(xs) * 4, max(ys) * 4)


def process_page(pg, img, labels, out_rows):
    marks = page_labels_with_coords(pg, labels)
    cx = [m["x"] for m in marks]; cy = [m["y"] for m in marks]
    cb = (min(cx), min(cy), max(cx), max(cy))
    ib = ink_bbox(img)
    sx = (ib[2] - ib[0]) / max(cb[2] - cb[0], 1)
    sy = (ib[3] - ib[1]) / max(cb[3] - cb[1], 1)
    half = int(0.08 * img.width)
    pdir = CROPS / pg
    pdir.mkdir(parents=True, exist_ok=True)
    tiles = []
    for i, m in enumerate(marks):
        X = ib[0] + (m["x"] - cb[0]) * sx
        Y = ib[1] + (m["y"] - cb[1]) * sy
        box = (int(X - half), int(Y - half), int(X + half), int(Y + half))
        crop = img.crop(box)
        crop.save(pdir / f"{i:02d}_{m['word']}.png")
        tiles.append((i, m["word"], crop))
        out_rows.append([pg, i, m["word"], segment(m["word"])[-1],
                         "", "", "", ""])
    # contact sheet, 5 columns
    tw = 2 * half
    cols = 5
    rows_n = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * tw, rows_n * (tw + 18)), "white")
    dr = ImageDraw.Draw(sheet)
    for k, (i, w, crop) in enumerate(tiles):
        px, py = (k % cols) * tw, (k // cols) * (tw + 18)
        sheet.paste(crop.resize((tw, tw)), (px, py))
        dr.text((px + 3, py + tw + 2), f"{i:02d} {w}", fill="black")
    sheet.save(HERE / f"sheet-{pg}.png")
    return len(tiles)


def selftest(labels):
    """Synthesize a page image with ink blobs at the coordinate frame,
    run the full pipeline, verify every crop contains its blob."""
    pg = "f72v1"
    marks = page_labels_with_coords(pg, labels)
    cx = [m["x"] for m in marks]; cy = [m["y"] for m in marks]
    W, H = 1200, 1697
    pad = 90
    cb = (min(cx), min(cy), max(cx), max(cy))
    img = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(img)
    sx = (W - 2 * pad) / (cb[2] - cb[0])
    sy = (H - 2 * pad) / (cb[3] - cb[1])
    for m in marks:
        X = pad + (m["x"] - cb[0]) * sx
        Y = pad + (m["y"] - cb[1]) * sy
        dr.ellipse((X - 6, Y - 6, X + 6, Y + 6), fill="black")
    rows = []
    n = process_page(pg, img, labels, rows)
    ok = 0
    for i, m in enumerate(marks):
        crop = Image.open(CROPS / pg / f"{i:02d}_{m['word']}.png").convert("L")
        w, h = crop.size
        centre = crop.crop((w // 2 - 30, h // 2 - 30, w // 2 + 30, h // 2 + 30))
        if min(centre.getdata()) < 100:
            ok += 1
    print(f"[GT] selftest {pg}: {n} crops, blob found at crop centre in "
          f"{ok}/{n}  {'PASS' if ok >= 0.95 * n else 'FAIL'}")
    return ok >= 0.95 * n


def main():
    labels = load_label_multisets()
    if "--selftest" in sys.argv:
        assert selftest(labels)
        return
    SCANS.mkdir(exist_ok=True)
    found = [pg for pg in ZPAGES
             for ext in ("jpg", "jpeg", "png")
             if (SCANS / f"{pg}.{ext}").exists()]
    if not found:
        print("no scans found in scans/ — drop f70v1.jpg … f73v.jpg there")
        print("(sources reachable outside this session: Beinecke digital")
        print(" collections, voynich.nu gallery)")
        return
    rows = []
    for pg in ZPAGES:
        for ext in ("jpg", "jpeg", "png"):
            p = SCANS / f"{pg}.{ext}"
            if p.exists():
                n = process_page(pg, Image.open(p), labels, rows)
                print(f"{pg}: {n} crops + sheet-{pg}.png")
                break
    with open(HERE / "annotations.csv", "w", newline="") as fh:
        wcsv = csv.writer(fh)
        wcsv.writerow(["page", "idx", "word", "suffix",
                       "tub", "nude", "star", "notes"])
        wcsv.writerows(rows)
    print(f"annotations.csv template written ({len(rows)} rows) — fill "
          f"tub/nude/star with 1/0, then run attribute_test.py")


if __name__ == "__main__":
    main()

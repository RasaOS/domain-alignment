# docs/atlas/ — how the Visual Symbol Atlas is built

Source for [`../visual-symbol-atlas.html`](../visual-symbol-atlas.html), the
rendered companion to [`content/SYMBOLS-VISUAL.md`](../../content/SYMBOLS-VISUAL.md).

The page is a **single self-contained file** — seventeen hand-authored inline
SVG plates, no libraries, no external requests, fonts embedded as data URIs. It
is committed as a build artifact because it is the deliverable; this folder is
here so it can be rebuilt rather than hand-patched.

## Files

| File | What |
|---|---|
| `gen.py` | The generator. Holds the atlas content (every glyph → one-word gesture → picture) and computes each plate's geometry, emitting `atlas.html` with font placeholders. |
| `atlas.css` | The stylesheet, with `__CHARTER_*__` / `__SPEC*__` placeholders for the embedded fonts. |
| `build-fonts.py` | Converts Bitstream Charter from Type 1 (`.pfb`) to TTF via fontTools + cu2qu — the text face. |
| `inline-fonts.py` | Subsets the fonts to exactly the characters the page uses, compresses to WOFF2, base64-inlines them, and writes `../visual-symbol-atlas.html`. |

## Rebuilding

Run from this directory:

```
pip install fonttools brotli
python3 build-fonts.py     # Charter .pfb → charter-{regular,bold,italic}.ttf
python3 gen.py             # content + plate geometry → atlas.html
python3 inline-fonts.py    # subset + embed fonts → ../visual-symbol-atlas.html
```

`build-fonts.py` reads `/usr/share/fonts/X11/Type1/c064{8,2,9}bt_.pfb`; on a
system without those, drop the `CharterX` faces from `atlas.css` and the stack
falls through to Iowan Old Style / Palatino / Georgia.

The intermediates (`atlas.html`, `*.ttf`, `*.woff2`) are build scratch and are
not committed.

## Typography

Two faces, deliberately split:

- **Text** — Bitstream Charter (converted above). Matthew Carter's flat-serif
  text face; the plate-book voice.
- **Specimens** — a subset of DejaVu Serif for every displayed glyph and all
  SVG label text, so ∇, ∮, ϕ and Ψ render identically on every platform
  instead of falling back to whatever the OS happens to ship. Five glyphs
  DejaVu Serif lacks (∮ ≪ ≫ 𝓔 𝓕) come from a five-glyph FreeSerif subset
  attached by `unicode-range`.

Both are freely redistributable (Bitstream Charter's X Consortium terms;
DejaVu and FreeSerif's respective free licences).

## Design

Chalk on slate — every symbol in the atlas was first explained to someone at a
blackboard. Dark theme is slate with chalk-teal and chalk-ochre; light theme is
cool paper with verdigris and ochre ink. All three viewer theme states are
handled at token level (bare `:root`, `prefers-color-scheme` guarded against an
explicit light choice, and `[data-theme="dark"]`).

The two spirals (Plate 9, the golden spiral; Plate 17, time) draw themselves
once when scrolled into view; the effect is skipped entirely under
`prefers-reduced-motion`.

## Content rule

The page carries the same hard boundary as the markdown it renders: Parts I–III
are mainstream mathematics and physics read visually — unmarked glyphs in their
standard senses, per the A-mark contract — and Part IV takes its meanings for
the A-marked symbols from `content/SYMBOLS.md` rather than adding to them. If a
symbol's meaning changes in the registry, change it there and regenerate; do not
edit the HTML directly.

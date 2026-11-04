import sys
from fontTools import t1Lib
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen

def convert(pfb, out, psname, style):
    f = t1Lib.T1Font(pfb); f.parse()
    cs = f.font['CharStrings']
    enc = f.font['Encoding']
    upm = 1000
    try:
        m = f.font['FontMatrix']; upm = int(round(1/m[0]))
    except Exception: pass
    # build cmap from StandardEncoding names
    from fontTools.agl import AGL2UV
    glyphs, metrics, cmap = {}, {}, {}
    order = ['.notdef'] + [n for n in cs.keys() if n != '.notdef']
    skipped = []
    for name in order:
        pen = TTGlyphPen(glyphs)
        try:
            cs[name].draw(Cu2QuPen(pen, 1.0))
            g = pen.glyph()
        except Exception as e:
            skipped.append((name, str(e)[:40])); continue
        glyphs[name] = g
        w = cs[name].width if cs[name].width is not None else 500
        bp = BoundsPen(None)
        try: cs[name].draw(bp)
        except Exception: pass
        lsb = int(bp.bounds[0]) if bp.bounds else 0
        metrics[name] = (int(w), lsb)
        uv = AGL2UV.get(name)
        if uv is not None: cmap[uv] = name
    names = list(glyphs.keys())
    fb = FontBuilder(upm, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=int(upm*0.78), descent=-int(upm*0.22))
    fb.setupNameTable({"familyName":"CharterX","styleName":style,"psName":psname,
                       "fullName":"CharterX "+style,"version":"1.0","copyright":"Bitstream Charter"})
    fb.setupOS2(sTypoAscender=int(upm*0.78), sTypoDescender=-int(upm*0.22), usWinAscent=int(upm*0.9), usWinDescent=int(upm*0.25))
    fb.setupPost()
    fb.save(out)
    print(out, "glyphs:", len(names), "cmap:", len(cmap), "upm:", upm, "skipped:", len(skipped), skipped[:3])

convert('/usr/share/fonts/X11/Type1/c0648bt_.pfb','charter-regular.ttf','CharterX-Regular','Regular')
convert('/usr/share/fonts/X11/Type1/c0632bt_.pfb','charter-bold.ttf','CharterX-Bold','Bold')
convert('/usr/share/fonts/X11/Type1/c0649bt_.pfb','charter-italic.ttf','CharterX-Italic','Italic')

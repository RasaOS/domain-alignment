import re, base64, io
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options

src = open('atlas.html', encoding='utf-8').read()
# characters that can actually reach a glyph: text nodes + everything, be inclusive
chars = set(src)
chars |= set(''.join(chr(c) for c in range(0x20, 0x7f)))
uni = sorted(ord(c) for c in chars if ord(c) >= 0x20 and c not in '\n\r\t')

def cover(path):
    f = TTFont(path, fontNumber=0)
    cm = set()
    for t in f['cmap'].tables: cm |= set(t.cmap.keys())
    f.close(); return cm

dv = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
import os
if not os.path.exists(dv):
    import glob; dv = glob.glob('/usr/share/fonts/**/DejaVuSerif.ttf', recursive=True)[0]
cov = cover(dv)
missing = [u for u in uni if u not in cov]
print("spec font:", dv)
print("missing from DejaVu Serif:", [(hex(u), chr(u)) for u in missing])

def subset(path, keep, out, flavor='woff2'):
    f = TTFont(path, fontNumber=0)
    o = Options(); o.layout_features = ['*']; o.notdef_outline = True
    o.drop_tables += ['DSIG']; o.recalc_bounds = True
    s = Subsetter(options=o)
    s.populate(unicodes=keep)
    s.subset(f)
    f.flavor = flavor
    f.save(out)
    return os.path.getsize(out)

specsz = subset(dv, [u for u in uni if u in cov], 'spec.woff2')
fs = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
spec2sz = subset(fs, [0x222e,0x226a,0x226b,0x1d4d4,0x1d4d5], 'spec2.woff2')
latin = [u for u in uni if u < 0x180]
sizes = {}
for tag, src_ttf in [('R','charter-regular.ttf'), ('I','charter-italic.ttf'), ('B','charter-bold.ttf')]:
    c = cover(src_ttf)
    sizes[tag] = subset(src_ttf, [u for u in latin if u in c], f'charter-{tag}.woff2')

def b64(p):
    return "data:font/woff2;base64," + base64.b64encode(open(p,'rb').read()).decode()

css = open('atlas.css', encoding='utf-8').read()
html = src.replace('__SPEC__', b64('spec.woff2')).replace('__SPEC2__', b64('spec2.woff2'))
for tag in 'RIB':
    html = html.replace(f'__CHARTER_{tag}__', b64(f'charter-{tag}.woff2'))
# fragment (what the Artifact publisher wraps) …
open('atlas.html', 'w', encoding='utf-8').write(html)
# … and a standalone document for the repo copy
doc = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
       "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
       + html + "\n</head>\n<body>\n</body>\n</html>\n")
# move everything after </style> into the body
head, sep, rest = doc.partition('</style>')
doc = head + sep + "\n</head>\n<body>\n" + rest.replace('\n</head>\n<body>\n</body>\n</html>\n','') + "\n</body>\n</html>\n"
open('../visual-symbol-atlas.html', 'w', encoding='utf-8').write(doc)
print("spec.woff2", specsz, "charter", sizes, "| final html", len(html), "bytes")
print('spec2', spec2sz)
print('placeholders left:', [p for p in ['__SPEC__','__SPEC2__','__CHARTER_R__','__CHARTER_I__','__CHARTER_B__'] if p in html])

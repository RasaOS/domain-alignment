# -*- coding: utf-8 -*-
"""Generate the Visual Symbol Atlas page."""
import math, html as H

P = []            # page chunks
def w(s): P.append(s)

# ---------------------------------------------------------------- svg helpers
def defs(n):
    return (f'<defs>'
            f'<marker id="ai{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="fi" d="M0,0 L10,5 L0,10 z"/></marker>'
            f'<marker id="aa{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="fa" d="M0,0 L10,5 L0,10 z"/></marker>'
            f'<marker id="ab{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="fb" d="M0,0 L10,5 L0,10 z"/></marker>'
            f'<marker id="as{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="fs" d="M0,0 L10,5 L0,10 z"/></marker>'
            f'</defs>')

def arr(n, x1, y1, x2, y2, kind="a", cls=""):
    m = {"i": "ai", "a": "aa", "b": "ab", "s": "as"}[kind]
    c = {"i": "si", "a": "sa", "b": "sb", "s": "ss"}[kind]
    return f'<line class="{c} {cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" marker-end="url(#{m}{n})"/>'

def txt(x, y, s, cls="tl", anchor="middle"):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>'

def poly(pts, cls="si", extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline class="{cls}" points="{d}" {extra}/>'

PLATE = [0]
def plate(svg, cap, label, wide=False):
    PLATE[0] += 1
    n = PLATE[0]
    w(f'<figure class="plate{" wide" if wide else ""}">'
      f'<div class="plate-head"><span class="pn">Plate {n}</span><span class="pt">{label}</span></div>'
      f'<div class="plate-body">{svg}</div>'
      f'<figcaption>{cap}</figcaption></figure>')

def svg(n, W, Hh, body, aria):
    return (f'<svg role="img" aria-label="{H.escape(aria)}" viewBox="0 0 {W} {Hh}">'
            f'{defs(n)}{body}</svg>')

# ---------------------------------------------------------------- plate 1
def p1():
    n = 1; b = []
    # -- left: delta
    b.append(txt(30, 34, 'Δ', 'tgB', 'start'))
    b.append(txt(62, 34, 'CHANGE', 'tl', 'start'))
    ax0, ax1, base, top = 40, 330, 258, 60
    b.append(f'<line class="ss" x1="{ax0}" y1="{base}" x2="{ax1}" y2="{base}"/>')
    b.append(f'<line class="ss" x1="{ax0}" y1="{base}" x2="{ax0}" y2="{top}"/>')
    def f(u): return base - 178 * math.sin(math.pi / 2 * u)
    pts = [(ax0 + u * (ax1 - ax0 - 10), f(u)) for u in [i / 60 for i in range(61)]]
    b.append(poly(pts, "si"))
    u1, u2 = 0.26, 0.72
    x1, y1 = ax0 + u1 * 280, f(u1)
    x2, y2 = ax0 + u2 * 280, f(u2)
    b.append(f'<line class="ss sd" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y1:.1f}"/>')
    b.append(f'<line class="ss sd" x1="{x2:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    b.append(arr(n, x1 + 4, y1, x2 - 4, y1, "b"))
    b.append(arr(n, x2, y1 - 4, x2, y2 + 4, "b"))
    b.append(txt((x1 + x2) / 2, y1 + 20, 'Δx', 'tbg'))
    b.append(txt(x2 + 10, (y1 + y2) / 2 + 4, 'Δy', 'tbg', 'start'))
    for (px, py) in [(x1, y1), (x2, y2)]:
        b.append(f'<circle class="fi" cx="{px:.1f}" cy="{py:.1f}" r="4"/>')
    b.append(txt(185, 288, 'a step you can point at', 'tl'))
    # -- divider
    b.append('<line class="rl" x1="368" y1="20" x2="368" y2="290"/>')
    # -- right: nabla, contour map
    b.append(txt(400, 34, '∇', 'tgB', 'start'))
    b.append(txt(432, 34, 'SLOPE', 'tl', 'start'))
    cx, cy = 560, 165
    for rx, ry in [(28, 18), (58, 38), (90, 60), (122, 82)]:
        b.append(f'<ellipse class="ss" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>')
    b.append(f'<path class="ss" d="M{cx-7},{cy} h14 M{cx},{cy-7} v14"/>')
    b.append(txt(cx, cy - 96, 'peak', 'tl'))
    a = math.radians(195)
    px, py = cx + 122 * math.cos(a), cy + 82 * math.sin(a)
    gx, gy = -(px - cx) / 122 ** 2, -(py - cy) / 82 ** 2
    m = math.hypot(gx, gy); gx, gy = gx / m, gy / m
    b.append(f'<circle class="fi" cx="{px:.1f}" cy="{py:.1f}" r="4"/>')
    b.append(arr(n, px, py, px + 62 * gx, py + 62 * gy, "a"))
    b.append(txt(px + 68 * gx + 6, py + 62 * gy + 16, '∇f', 'tag', 'start'))
    b.append(arr(n, px, py, px - 40 * gx, py - 40 * gy, "b"))
    b.append(txt(px - 44 * gx - 4, py - 44 * gy - 4, '−∇f  force', 'tbl', 'end'))
    b.append(txt(560, 288, 'an arrow with a direction and a steepness', 'tl'))
    return svg(n, 720, 310, "".join(b),
               "Left: a curve with a finite step marked, delta x and delta y. Right: a contour map with a gradient arrow pointing uphill and a shorter downhill arrow labelled minus gradient, force.")

# ---------------------------------------------------------------- plate 2
def p2():
    n = 2; b = []
    cx, cy = 360, 175
    for rx, ry in [(35, 22), (72, 46), (112, 72), (155, 100)]:
        b.append(f'<ellipse class="ss" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>')
    b.append(f'<path class="ss" d="M{cx-7},{cy} h14 M{cx},{cy-7} v14"/>')
    a = math.radians(200)
    px, py = cx + 155 * math.cos(a), cy + 100 * math.sin(a)
    gx, gy = -(px - cx) / 155 ** 2, -(py - cy) / 100 ** 2
    m = math.hypot(gx, gy); gx, gy = gx / m, gy / m
    tx, ty = px + 108 * gx, py + 108 * gy
    b.append(f'<line class="ss sd" x1="{tx:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{ty:.1f}"/>')
    b.append(f'<line class="ss sd" x1="{px:.1f}" y1="{ty:.1f}" x2="{tx:.1f}" y2="{ty:.1f}"/>')
    b.append(arr(n, px, py, tx, py, "b"))
    b.append(txt((px + tx) / 2, py - 12, '∂f/∂x', 'tbg'))
    b.append(arr(n, px, py, px, ty, "b"))
    b.append(txt(px - 10, (py + ty) / 2 + 4, '∂f/∂y', 'tbg', 'end'))
    b.append(arr(n, px, py, tx, ty, "a"))
    b.append(txt(tx + 13, ty + 20, '∇f', 'tag', 'start'))
    b.append(f'<circle class="fi" cx="{px:.1f}" cy="{py:.1f}" r="4"/>')
    b.append(txt(360, 300, 'tilt along x  ·  tilt along y  ·  add the two arrows', 'tl'))
    return svg(n, 720, 320, "".join(b),
               "A contour map with two partial-derivative arrows along the x and y axes and a dashed parallelogram completing them into the gradient arrow.")

# ---------------------------------------------------------------- plate 3
def p3():
    n = 3; b = []
    b.append(txt(30, 34, '∇·', 'tgB', 'start'))
    b.append(txt(72, 34, 'SPREADING', 'tl', 'start'))
    cx, cy = 185, 165
    b.append(f'<circle class="ss sd" cx="{cx}" cy="{cy}" r="84"/>')
    for k in range(8):
        a = math.radians(k * 45)
        b.append(arr(n, cx + 20 * math.cos(a), cy + 20 * math.sin(a),
                     cx + 74 * math.cos(a), cy + 74 * math.sin(a), "a"))
    b.append(f'<circle class="fi" cx="{cx}" cy="{cy}" r="4"/>')
    b.append(txt(cx, 268, 'more leaves than arrives', 'tl'))
    b.append(txt(cx, 288, 'a spring, or a drain', 'tl'))
    b.append('<line class="rl" x1="368" y1="20" x2="368" y2="292"/>')
    b.append(txt(400, 34, '∇×', 'tgB', 'start'))
    b.append(txt(448, 34, 'SWIRL', 'tl', 'start'))
    cx2, r = 545, 68
    for k in range(8):
        a = math.radians(k * 45)
        x0, y0 = cx2 + r * math.cos(a), cy - r * math.sin(a)
        dx, dy = -math.sin(a), -math.cos(a)
        b.append(arr(n, x0 - 22 * dx, y0 - 22 * dy, x0 + 22 * dx, y0 + 22 * dy, "a"))
    b.append(f'<circle class="ss" cx="{cx2}" cy="{cy}" r="13"/>')
    b.append(f'<circle class="fb" cx="{cx2}" cy="{cy}" r="4"/>')
    b.append(txt(cx2, 268, 'the flow goes round', 'tl'))
    b.append(txt(cx2, 288, 'and the axis points out of the page', 'tl'))
    return svg(n, 720, 305, "".join(b),
               "Left: eight arrows radiating out of a point inside a dashed circle, divergence. Right: eight arrows running tangent around a circle with a dot-in-circle at the centre marking an axis pointing out of the page, curl.")

# ---------------------------------------------------------------- plate 4
def p4():
    n = 4; b = []
    base = 250
    b.append(f'<line class="ss" x1="60" y1="{base}" x2="660" y2="{base}"/>')
    def f(x): return 118 + 68 * math.exp(-((x - 360) / 105) ** 2)
    pts = [(x, f(x)) for x in range(70, 656, 6)]
    b.append(poly(pts, "si"))
    xs = [250, 360, 470]
    ys = [f(x) for x in xs]
    for x, y in zip(xs, ys):
        b.append(f'<line class="ss sd" x1="{x}" y1="{y:.1f}" x2="{x}" y2="{base}"/>')
        b.append(f'<circle class="fi" cx="{x}" cy="{y:.1f}" r="4.5"/>')
    b.append(f'<line class="sb" x1="{xs[0]}" y1="{ys[0]:.1f}" x2="{xs[2]}" y2="{ys[2]:.1f}"/>')
    mid = (ys[0] + ys[2]) / 2
    b.append(f'<circle class="fb" cx="360" cy="{mid:.1f}" r="4.5"/>')
    b.append(arr(n, 360, ys[1] - 4, 360, mid + 4, "a"))
    b.append(arr(n, 360, mid + 4, 360, ys[1] - 4, "a"))
    b.append(txt(374, (mid + ys[1]) / 2 + 5, '∇²f', 'tag', 'start'))
    b.append(txt(xs[0], base + 20, 'x − h', 'tl'))
    b.append(txt(xs[1], base + 20, 'x', 'tl'))
    b.append(txt(xs[2], base + 20, 'x + h', 'tl'))
    b.append(txt(560, mid - 34, "neighbours' average", 'tbl'))
    b.append(txt(360, 292, 'how far you sit below what surrounds you', 'tl'))
    return svg(n, 720, 310, "".join(b),
               "A curve with a valley. Three sample points marked; the chord between the outer two has its midpoint marked, and a double-headed arrow measures the gap between the middle point and that midpoint.")

# ---------------------------------------------------------------- plate 5
def p5():
    n = 5; b = []
    base = 240
    def f(x, x0):
        u = (x - x0) / 250.0
        return base - (46 + 118 * math.sin(math.pi * (0.18 + 0.62 * u)))
    for x0, lab, sub in [(45, 'Σ', 'add the steps'), (415, '∫', 'let the step vanish')]:
        b.append(f'<line class="ss" x1="{x0-8}" y1="{base}" x2="{x0+262}" y2="{base}"/>')
        if lab == 'Σ':
            k = 6; wd = 250 / k
            for j in range(k):
                xa = x0 + j * wd
                hh = base - f(xa, x0)
                b.append(f'<rect class="fat" x="{xa:.1f}" y="{base-hh:.1f}" width="{wd-1.5:.1f}" height="{hh:.1f}"/>')
                b.append(f'<rect class="ss" x="{xa:.1f}" y="{base-hh:.1f}" width="{wd-1.5:.1f}" height="{hh:.1f}" fill="none"/>')
        else:
            pp = [(x, f(x, x0)) for x in [x0 + i * 5 for i in range(51)]]
            d = "M" + f"{x0},{base} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pp) + f" L{x0+250},{base} Z"
            b.append(f'<path class="fat" d="{d}"/>')
        pp = [(x, f(x, x0)) for x in [x0 + i * 5 for i in range(51)]]
        b.append(poly(pp, "si"))
        b.append(txt(x0 + 125, base + 26, sub, 'tl'))
        b.append(txt(x0 - 4, 40, lab, 'tgB', 'start'))
    b.append(arr(n, 322, 150, 396, 150, "b"))
    b.append(txt(359, 138, 'h → 0', 'tbl'))
    return svg(n, 720, 290, "".join(b),
               "Left: the area under a curve approximated by six rectangles, labelled sum. Right: the same curve with the area filled smoothly, labelled integral, with an arrow between them marked h tends to zero.")

# ---------------------------------------------------------------- plate 6
def p6():
    n = 6; b = []
    cx, cy, r = 195, 165, 100
    b.append(f'<circle class="si" cx="{cx}" cy="{cy}" r="{r}"/>')
    for k in range(12):
        a = math.radians(k * 30)
        x0, y0 = cx + r * math.cos(a - math.pi / 2), cy + r * math.sin(a - math.pi / 2)
        ph = a
        dx, dy = math.cos(ph - math.pi / 2), math.sin(ph - math.pi / 2)
        cls = "a" if k else "b"
        b.append(arr(n, x0 - 11 * dx, y0 - 11 * dy, x0 + 11 * dx, y0 + 11 * dy, cls))
    b.append(f'<circle class="fb" cx="{cx}" cy="{cy-r}" r="4.5"/>')
    b.append(txt(cx, cy - r - 18, 'start = end', 'tbl'))
    b.append(txt(cx, 300, 'leave · go all the way around · come back', 'tl'))
    b.append('<line class="rl" x1="368" y1="20" x2="368" y2="304"/>')
    b.append(txt(400, 36, '∮', 'tgB', 'start'))
    b.append(txt(432, 36, 'ROUND TRIP', 'tl', 'start'))
    y0 = 150
    for k in range(13):
        x0 = 412 + k * 22
        ph = math.radians(k * 30)
        dx, dy = math.cos(ph - math.pi / 2), math.sin(ph - math.pi / 2)
        cls = "b" if k in (0, 12) else "a"
        b.append(arr(n, x0 - 10 * dx, y0 - 10 * dy, x0 + 10 * dx, y0 + 10 * dy, cls))
    b.append(f'<line class="ss sd" x1="412" y1="190" x2="676" y2="190"/>')
    b.append(txt(544, 208, 'one whole turn accumulated', 'tl'))
    b.append(txt(544, 240, '∮ dφ = 2π  ·  the winding is q = 1', 'tag'))
    b.append(txt(544, 300, 'whatever does not cancel on return is the charge', 'tl'))
    return svg(n, 720, 320, "".join(b),
               "Left: a circle with twelve phase arrows placed around it, each rotated a further thirty degrees, returning to the start. Right: the same twelve arrows unrolled in a straight line, showing one complete turn accumulated over the trip.")

# ---------------------------------------------------------------- plate 7
def p7():
    n = 7; b = []
    cx, cy, r = 235, 200, 132
    b.append(f'<line class="ss" x1="{cx-r-32}" y1="{cy}" x2="{cx+r+32}" y2="{cy}"/>')
    b.append(f'<line class="ss" x1="{cx}" y1="{cy-r-32}" x2="{cx}" y2="{cy+r+32}"/>')
    b.append(f'<circle class="si" cx="{cx}" cy="{cy}" r="{r}"/>')
    b.append(f'<path class="sb" d="M{cx+r},{cy} A{r},{r} 0 0 0 {cx-r},{cy}" marker-end="url(#ab{n})"/>')
    for (dx, dy, lab, an) in [(r, 0, '1', 'start'), (0, -r, 'i', 'middle'),
                              (-r, 0, '−1', 'end'), (0, r, '−i', 'middle')]:
        b.append(f'<circle class="fi" cx="{cx+dx}" cy="{cy+dy}" r="4.5"/>')
        if dx: ox, oy, an2 = (14 if dx > 0 else -14), 6, ('start' if dx > 0 else 'end')
        else:  ox, oy, an2 = -14, 6, 'end'
        b.append(txt(cx + dx + ox, cy + dy + oy, lab, 'tgs', an2))
    a = math.radians(36)
    ex, ey = cx + r * math.cos(a), cy - r * math.sin(a)
    b.append(f'<line class="ss sd" x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex:.1f}" y2="{cy}"/>')
    b.append(f'<line class="ss sd" x1="{ex:.1f}" y1="{ey:.1f}" x2="{cx}" y2="{ey:.1f}"/>')
    b.append(arr(n, cx, cy, ex, ey, "a"))
    b.append(f'<circle class="fa" cx="{ex:.1f}" cy="{ey:.1f}" r="4.5"/>')
    b.append(txt(ex + 12, ey - 8, 'e^{iθ}'.replace('^{iθ}', ''), 'tgs', 'start'))
    b.append(f'<text class="tgs" x="{ex+12:.1f}" y="{ey-8:.1f}" text-anchor="start">e<tspan dy="-7" font-size="14">iθ</tspan></text>')
    b.append(txt(cx + 46, cy - 12, 'θ', 'tag'))
    b.append(f'<path class="ss" d="M{cx+40},{cy} A40,40 0 0 0 {cx+40*math.cos(a):.1f},{cy-40*math.sin(a):.1f}"/>')
    b.append(txt(cx, cy - r - 42, 'π  ·  half a lap lands on −1', 'tbl'))
    b.append(txt(cx, 372, 'multiply by i and nothing stretches — it turns a quarter', 'tl'))
    b.append('<line class="rl" x1="452" y1="24" x2="452" y2="376"/>')
    cx2, cy2, r2 = 586, 172, 80
    b.append(f'<circle class="ss" cx="{cx2}" cy="{cy2}" r="{r2}"/>')
    b.append(f'<path class="sa" d="M{cx2+r2},{cy2} A{r2},{r2} 0 0 0 {cx2-r2},{cy2}" marker-end="url(#aa{n})"/>')
    b.append(f'<circle class="fi" cx="{cx2+r2}" cy="{cy2}" r="4"/>')
    b.append(f'<circle class="fi" cx="{cx2-r2}" cy="{cy2}" r="4"/>')
    b.append(txt(cx2 + r2 + 10, cy2 + 16, '1', 'tgs', 'start'))
    b.append(txt(cx2 - r2 - 10, cy2 + 16, '−1', 'tgs', 'end'))
    b.append(f'<text class="tgb" x="{cx2}" y="{cy2+126}" text-anchor="middle">e<tspan dy="-9" font-size="15">iπ</tspan><tspan dy="9"> + 1 = 0</tspan></text>')
    b.append(txt(cx2, cy2 + 156, 'growth, turned instead of grown —', 'tl'))
    b.append(txt(cx2, cy2 + 174, 'half a lap, one unit past the origin', 'tl'))
    return svg(n, 720, 392, "".join(b),
               "Left: the unit circle in the complex plane with 1, i, minus 1 and minus i marked, a ray at angle theta reaching the point e to the i theta, and the upper half arc marked as pi, half a lap. Right: a small circle showing the half lap from 1 to minus 1, with Euler's identity below it.")

# ---------------------------------------------------------------- plate 8
def p8():
    n = 8; b = []
    ox, oy, sx, sy = 200.0, 262.0, 182.0, 39.0
    def X(x): return ox + x * sx
    def Y(v): return oy - v * sy
    b.append(f'<line class="ss" x1="30" y1="{oy}" x2="690" y2="{oy}"/>')
    b.append(f'<line class="ss" x1="{ox}" y1="40" x2="{ox}" y2="{oy+18}"/>')
    pts = [(X(x / 100.0), Y(math.exp(x / 100.0))) for x in range(-95, 176, 3)]
    b.append(poly(pts, "si"))
    x0 = 1.2; v = math.exp(x0)
    px, py = X(x0), Y(v)
    ix = X(x0 - 1)
    slope = (py - oy) / (px - ix)
    b.append(f'<line class="sb" x1="{ix:.1f}" y1="{oy}" x2="{X(1.62):.1f}" y2="{oy + slope*(X(1.62)-ix):.1f}"/>')
    b.append(f'<line class="sa" x1="{px:.1f}" y1="{oy}" x2="{px:.1f}" y2="{py:.1f}"/>')
    b.append(f'<circle class="fi" cx="{px:.1f}" cy="{py:.1f}" r="5"/>')
    b.append(f'<circle class="fb" cx="{ix:.1f}" cy="{oy}" r="4.5"/>')
    b.append(f'<path class="sb" d="M{ix:.1f},{oy+12} v9 M{px:.1f},{oy+12} v9 M{ix:.1f},{oy+16.5} H{px:.1f}"/>')
    b.append(txt((ix + px) / 2, oy + 38, 'exactly 1', 'tbl'))
    b.append(txt(px + 12, (oy + py) / 2, 'height = eˣ', 'tag', 'start'))
    b.append(txt(X(1.62) + 6, oy + slope * (X(1.62) - ix) - 6, 'tangent', 'tbl', 'start'))
    b.append(txt(360, 330, 'the tangent always meets the axis one unit back — slope equals height, everywhere', 'tl'))
    return svg(n, 720, 346, "".join(b),
               "The exponential curve with a point marked, its height drawn as a vertical segment, and its tangent line meeting the horizontal axis exactly one unit to the left of the point.")

# ---------------------------------------------------------------- plate 9
def p9():
    n = 9; b = []
    g = ['<g transform="translate(28,26)">']
    sq = [(0, 0, 377), (377, 0, 233), (466, 233, 144), (377, 288, 89), (377, 233, 55), (432, 233, 34)]
    for (x, y, s) in sq:
        g.append(f'<rect class="ss" x="{x}" y="{y}" width="{s}" height="{s}" fill="none"/>')
        g.append(f'<text class="tl" x="{x+s/2}" y="{y+s/2+4}" text-anchor="middle">{s}</text>')
    d = ("M0,377 A377,377 0 0 1 377,0 A233,233 0 0 1 610,233 A144,144 0 0 1 466,377 "
         "A89,89 0 0 1 377,288 A55,55 0 0 1 432,233 A34,34 0 0 1 466,267")
    g.append(f'<path class="sa spiral" d="{d}"/>')
    g.append('</g>')
    b.append("".join(g))
    b.append(txt(360, 438, '34 · 55 · 89 · 144 · 233 · 377   —   each side the sum of the two before it', 'tl'))
    b.append(txt(360, 458, 'and the ratio between them settles, forever, on ϕ', 'tag'))
    return svg(n, 720, 476, "".join(b),
               "A golden rectangle subdivided into Fibonacci squares of sides 34, 55, 89, 144, 233 and 377, with a quarter-circle arc through each forming the golden spiral.")

# ---------------------------------------------------------------- plate 10
def p10():
    n = 10; b = []
    b.append(txt(30, 34, '·', 'tgB', 'start'))
    b.append(txt(56, 34, 'OVERLAP', 'tl', 'start'))
    O = (105, 235)
    A = (320, 190); B = (232, 96)
    a = (A[0] - O[0], A[1] - O[1]); bb = (B[0] - O[0], B[1] - O[1])
    t = (a[0] * bb[0] + a[1] * bb[1]) / (a[0] ** 2 + a[1] ** 2)
    Pp = (O[0] + t * a[0], O[1] + t * a[1])
    b.append(arr(n, O[0], O[1], A[0], A[1], "i"))
    b.append(arr(n, O[0], O[1], B[0], B[1], "b"))
    b.append(f'<line class="ss sd" x1="{B[0]}" y1="{B[1]}" x2="{Pp[0]:.1f}" y2="{Pp[1]:.1f}"/>')
    b.append(f'<line class="sa" x1="{O[0]}" y1="{O[1]}" x2="{Pp[0]:.1f}" y2="{Pp[1]:.1f}" stroke-width="4.5"/>')
    b.append(txt(A[0] + 10, A[1] + 6, 'a', 'tgs', 'start'))
    b.append(txt(B[0] - 4, B[1] - 10, 'b', 'tgs', 'end'))
    b.append(txt(186, 288, 'how much of b lies along a', 'tag'))
    b.append(txt(186, 310, 'zero means they share no direction at all', 'tl'))
    b.append('<line class="rl" x1="368" y1="20" x2="368" y2="312"/>')
    b.append(txt(400, 34, '×', 'tgB', 'start'))
    b.append(txt(430, 34, 'AXIS OF A TURN', 'tl', 'start'))
    O2 = (470, 235); A2 = (640, 200); B2 = (545, 110)
    C2 = (O2[0] + (A2[0] - O2[0]) + (B2[0] - O2[0]), O2[1] + (A2[1] - O2[1]) + (B2[1] - O2[1]))
    b.append(f'<path class="fat" d="M{O2[0]},{O2[1]} L{A2[0]},{A2[1]} L{C2[0]},{C2[1]} L{B2[0]},{B2[1]} Z"/>')
    b.append(f'<path class="ss sd" d="M{A2[0]},{A2[1]} L{C2[0]},{C2[1]} L{B2[0]},{B2[1]}"/>')
    b.append(arr(n, O2[0], O2[1], A2[0], A2[1], "i"))
    b.append(arr(n, O2[0], O2[1], B2[0], B2[1], "b"))
    b.append(txt(A2[0] + 10, A2[1] + 6, 'a', 'tgs', 'start'))
    b.append(txt(B2[0] - 6, B2[1] - 10, 'b', 'tgs', 'end'))
    b.append(f'<circle class="ss" cx="{O2[0]+72}" cy="{O2[1]-60}" r="14"/>')
    b.append(f'<circle class="fa" cx="{O2[0]+72}" cy="{O2[1]-60}" r="4.5"/>')
    b.append(txt(O2[0] + 92, O2[1] - 56, 'a × b', 'tag', 'start'))
    b.append(txt(545, 290, 'pointing out of the page', 'tl'))
    b.append(txt(545, 310, 'its length is the area the two arrows span', 'tl'))
    return svg(n, 720, 328, "".join(b),
               "Left: two arrows from a common origin with a dashed perpendicular dropping from one onto the other, marking the projection. Right: the parallelogram spanned by two arrows, with a dot-in-circle marking the cross product pointing out of the page.")

# ---------------------------------------------------------------- plate 11
def p11():
    n = 11; b = []
    b.append(txt(30, 34, '⊗', 'tgB', 'start'))
    b.append(txt(66, 34, 'BOTH AT ONCE', 'tl', 'start'))
    x0, y0, cw, ch = 108, 88, 56, 50
    for j in range(3):
        b.append(txt(x0 + j * cw + cw / 2, y0 - 12, ['b₁', 'b₂', 'b₃'][j], 'tbl'))
    for i in range(2):
        b.append(txt(x0 - 16, y0 + i * ch + ch / 2 + 4, ['a₁', 'a₂'][i], 'tbl', 'end'))
        for j in range(3):
            b.append(f'<rect class="ss" x="{x0+j*cw}" y="{y0+i*ch}" width="{cw}" height="{ch}" fill="none"/>')
            b.append(f'<circle class="fa" cx="{x0+j*cw+cw/2}" cy="{y0+i*ch+ch/2}" r="5"/>')
    b.append(txt(x0 + 84, y0 + 128, '2 × 3 = 6 states', 'tag'))
    b.append(txt(x0 + 84, y0 + 152, 'every combination — dimensions multiply', 'tl'))
    b.append('<line class="rl" x1="368" y1="20" x2="368" y2="268"/>')
    b.append(txt(400, 34, '⊕', 'tgB', 'start'))
    b.append(txt(436, 34, 'SIDE BY SIDE', 'tl', 'start'))
    xb, yb = 424, 108
    b.append(f'<rect class="ss" x="{xb}" y="{yb}" width="{2*54}" height="{54}" fill="none"/>')
    b.append(f'<rect class="ss" x="{xb+2*54+18}" y="{yb}" width="{3*54}" height="{54}" fill="none"/>')
    for k in range(2):
        b.append(f'<circle class="fb" cx="{xb+k*54+27}" cy="{yb+27}" r="5"/>')
    for k in range(3):
        b.append(f'<circle class="fb" cx="{xb+2*54+18+k*54+27}" cy="{yb+27}" r="5"/>')
    b.append(txt(xb + 54, yb + 76, 'a', 'tgs'))
    b.append(txt(xb + 2 * 54 + 18 + 81, yb + 76, 'b', 'tgs'))
    b.append(txt(545, y0 + 128, '2 + 3 = 5 slots', 'tbg'))
    b.append(txt(545, y0 + 152, 'kept apart in one container — dimensions add', 'tl'))
    return svg(n, 720, 280, "".join(b),
               "Left: a two-by-three grid of six filled cells, the tensor product, dimensions multiplying. Right: a box of two slots beside a box of three slots, five in total, the direct sum, dimensions adding.")

# ---------------------------------------------------------------- plate 12
def p12():
    n = 12; b = []
    S = (150, 250); M1 = (370, 250); Q1 = (445, 130)
    M2 = (215, 130); Q2 = (520, 168)
    b.append(f'<circle class="fi" cx="{S[0]}" cy="{S[1]}" r="5.5"/>')
    b.append(txt(S[0] - 12, S[1] + 8, 'start', 'tl', 'end'))
    b.append(arr(n, S[0] + 8, S[1], M1[0], M1[1], "a"))
    b.append(txt((S[0] + M1[0]) / 2, M1[1] + 22, 'A', 'tag'))
    b.append(arr(n, M1[0] + 6, M1[1] - 4, Q1[0], Q1[1], "a", "sd"))
    b.append(txt(M1[0] + 52, 196, 'then B', 'tal', 'start'))
    b.append(arr(n, S[0] + 4, S[1] - 8, M2[0], M2[1], "b", "sd"))
    b.append(txt(S[0] - 6, 178, 'B', 'tbg', 'end'))
    b.append(arr(n, M2[0] + 8, M2[1] + 2, Q2[0], Q2[1], "b"))
    b.append(txt(372, 124, 'then A', 'tbl'))
    b.append(f'<circle class="fa" cx="{Q1[0]}" cy="{Q1[1]}" r="5.5"/>')
    b.append(f'<circle class="fb" cx="{Q2[0]}" cy="{Q2[1]}" r="5.5"/>')
    b.append(f'<line class="si sd" x1="{Q1[0]}" y1="{Q1[1]}" x2="{Q2[0]}" y2="{Q2[1]}" stroke-width="2.4" marker-end="url(#ai{n})" marker-start="url(#ai{n})"/>')
    b.append(txt(Q2[0] + 14, (Q1[1] + Q2[1]) / 2 - 4, '[A, B]', 'tgs', 'start'))
    b.append(txt(Q2[0] + 14, (Q1[1] + Q2[1]) / 2 + 18, 'AB − BA', 'tl', 'start'))
    b.append(txt(330, 306, 'the square does not close, and the gap is the disturbance', 'tl'))
    return svg(n, 720, 320, "".join(b),
               "Two routes from a common start: A then B lands at one point, B then A lands at another, and a double-headed arrow between the two endpoints is labelled the commutator, A B minus B A.")

# ---------------------------------------------------------------- plate 13
def p13():
    n = 13; b = []
    CW, NX, NY = 46, 6, 4
    Y0 = 74
    RMAX = math.hypot(3 * CW, 2 * CW)
    B, C = 80.0, 35.0
    SCALE = RMAX / (RMAX + B * math.log(1 + RMAX / C))

    def mk(x0, warped):
        mx, my = x0 + 3 * CW, Y0 + 2 * CW
        def wp(x, y):
            if not warped: return x, y
            dx, dy = x - mx, y - my
            r = math.hypot(dx, dy)
            if r < 1e-6: return mx, my
            f = (r + B * math.log(1 + r / C)) * SCALE / r
            return mx + dx * f, my + dy * f
        return (mx, my), wp

    for x0, warped, lab in [(48, False, 'far from anything'), (396, True, 'near a mass')]:
        (mx, my), wp = mk(x0, warped)
        # the cell immediately right of the centre, highlighted in both panels
        c0 = [wp(x0 + 3 * CW + t * CW / 8, Y0 + 2 * CW) for t in range(9)]
        c1 = [wp(x0 + 4 * CW - t * CW / 8, Y0 + 3 * CW) for t in range(9)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in c0 + c1) + " Z"
        b.append(f'<path class="fat" d="{d}"/>')
        for i in range(NY + 1):
            b.append(poly([wp(x0 + j * CW / 6, Y0 + i * CW) for j in range(NX * 6 + 1)], "ss"))
        for j in range(NX + 1):
            b.append(poly([wp(x0 + j * CW, Y0 + i * CW / 6) for i in range(NY * 6 + 1)], "ss"))
        if warped:
            b.append(f'<circle class="fb" cx="{mx:.1f}" cy="{my:.1f}" r="10"/>')
        xa = wp(x0 + 3 * CW, Y0 + 2 * CW)[0]
        xb = wp(x0 + 4 * CW, Y0 + 2 * CW)[0]
        ry = 296
        b.append(f'<path class="sa" d="M{xa:.1f},{ry-7} v14 M{xb:.1f},{ry-7} v14 M{xa:.1f},{ry} H{xb:.1f}"/>')
        b.append(txt((xa + xb) / 2, ry + 24, 'one step of the grid', 'tal'))
        b.append(txt(x0 + 138, 46, lab, 'tl'))
    b.append('<line class="rl" x1="366" y1="26" x2="366" y2="330"/>')
    b.append(txt(360, 356, 'the same one step of the grid — a longer real distance near the mass', 'tl'))
    return svg(n, 720, 372, "".join(b),
               "Two coordinate grids of identical size. The left is evenly ruled; on the right the same grid is "
               "stretched near a mass at its centre. One highlighted coordinate cell, identical in both grids, "
               "is measured underneath: it spans a visibly longer distance in the warped panel.")

# ---------------------------------------------------------------- plate 14
def p14():
    n = 14; b = []
    allowed = {1, 2, 3, 4, 6, 12}
    hs = [62, 40, 55, 30, 48, 66, 26, 44, 34, 58, 22, 50]
    top, sieve_y, bot = 158, 182, 224
    b.append(txt(30, 36, 'in', 'tl', 'start'))
    b.append(txt(30, 210, 'out', 'tl', 'start'))
    for k in range(1, 13):
        x = 96 + (k - 1) * 46
        b.append(f'<rect class="fi" x="{x}" y="{top-hs[k-1]}" width="9" height="{hs[k-1]}"/>')
        b.append(txt(x + 4.5, 150 - hs[k - 1] - 8 if False else top - hs[k - 1] - 8, str(k), 'tl'))
        if k in allowed:
            b.append(f'<rect class="fa" x="{x}" y="{bot}" width="9" height="{hs[k-1]}"/>')
        else:
            b.append(f'<line class="ss" x1="{x-3}" y1="{bot}" x2="{x+12}" y2="{bot}"/>')
    for k in sorted(allowed):
        x = 96 + (k - 1) * 46 + 4.5
        b.append(f'<line class="sa sd" x1="{x:.1f}" y1="{top+4}" x2="{x:.1f}" y2="{bot-4}" stroke-width="1.4"/>')
    slots = [(96 + (k - 1) * 46 - 7, 96 + (k - 1) * 46 + 16) for k in sorted(allowed)]
    edge = 74.0
    for (lo, hi) in slots:
        if lo - edge > 6:
            b.append(f'<rect class="sieve" x="{edge:.1f}" y="{sieve_y}" width="{lo-edge:.1f}" height="26"/>')
        edge = hi
    b.append(f'<rect class="sieve" x="{edge:.1f}" y="{sieve_y}" width="{668-edge:.1f}" height="26"/>')
    b.append(txt(690, sieve_y + 17, 'P', 'tgs', 'end'))
    b.append(f'<text class="tgs" x="700" y="{sieve_y+17}" text-anchor="end">P<tspan dy="4" font-size="13">D</tspan></text>')
    b.append(txt(373, 300, 'permitted harmonics pass through untouched; everything else is set to zero', 'tl'))
    b.append(txt(373, 322, 'drawn for a 12-cycle {1, 2, 3, 4, 6, 12} — the founding instance is the 24 divisors of 360', 'tl'))
    return svg(n, 720, 336, "".join(b),
               "A spectrum of twelve bars passes down through a slotted bar acting as a sieve; only the bars at positions 1, 2, 3, 4, 6 and 12 emerge below, the rest flattened to zero.")

# ---------------------------------------------------------------- plate 15
def p15():
    n = 15; b = []
    for (cx, steps, step_deg, ok, lab) in [(196, 8, 45.0, True, '8 divides 360'),
                                           (524, 7, 51.0, False, '7 does not')]:
        cy, r = 176, 108
        b.append(f'<circle class="ss" cx="{cx}" cy="{cy}" r="{r}"/>')
        for t in range(0, 360, 5):
            a = math.radians(t - 90)
            b.append(f'<line class="rl" x1="{cx+(r-4)*math.cos(a):.1f}" y1="{cy+(r-4)*math.sin(a):.1f}" x2="{cx+r*math.cos(a):.1f}" y2="{cy+r*math.sin(a):.1f}"/>')
        cls = "sa" if ok else "sb"
        acc = 0.0
        for k in range(steps):
            a0 = math.radians(acc - 90); a1 = math.radians(acc + step_deg - 90)
            large = 0
            b.append(f'<path class="{cls}" d="M{cx+r*math.cos(a0):.1f},{cy+r*math.sin(a0):.1f} A{r},{r} 0 {large} 1 {cx+r*math.cos(a1):.1f},{cy+r*math.sin(a1):.1f}"/>')
            b.append(f'<line class="{cls}" x1="{cx+(r-13)*math.cos(a0):.1f}" y1="{cy+(r-13)*math.sin(a0):.1f}" x2="{cx+(r+13)*math.cos(a0):.1f}" y2="{cy+(r+13)*math.sin(a0):.1f}"/>')
            acc += step_deg
        b.append(f'<circle class="fi" cx="{cx}" cy="{cy-r}" r="5"/>')
        if ok:
            b.append(txt(cx, cy - r - 20, 'lands home', 'tal'))
        else:
            a1 = math.radians(acc - 90)
            b.append(f'<line class="sb" x1="{cx+(r-13)*math.cos(a1):.1f}" y1="{cy+(r-13)*math.sin(a1):.1f}" x2="{cx+(r+13)*math.cos(a1):.1f}" y2="{cy+(r+13)*math.sin(a1):.1f}"/>')
            b.append(txt(cx + 4, cy - r - 20, '3° short', 'tbl', 'start'))
        b.append(txt(cx, 316, lab, 'tl'))
        b.append(txt(cx, 338, f'step = {step_deg:g}°  ×  {steps}', 'tl'))
    b.append('<line class="rl" x1="360" y1="26" x2="360" y2="346"/>')
    return svg(n, 720, 358, "".join(b),
               "Two circles ruled in degrees. On the left, eight steps of 45 degrees return exactly to the starting mark. On the right, seven whole-degree steps of 51 degrees fall three degrees short of the start.")

# ---------------------------------------------------------------- plate 16
def p16():
    n = 16; b = []
    def ring(cx, cy, r, gaps=()):
        segs, cur = [], []
        for t in range(0, 361, 3):
            a = math.radians(t)
            skip = any((lo <= t <= hi) for lo, hi in gaps)
            if skip:
                if len(cur) > 1: segs.append(cur)
                cur = []
            else:
                cur.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        if len(cur) > 1: segs.append(cur)
        return "".join(poly(s, "si") for s in segs)
    b.append(ring(150, 168, 62))
    b.append(ring(292, 168, 62))
    b.append(txt(221, 288, 'Lk = 0', 'tl'))
    b.append(txt(221, 310, 'they lift apart without cutting', 'tl'))
    b.append(f'<text class="tgs" x="221" y="264" text-anchor="middle">Q<tspan dy="5" font-size="14">top</tspan><tspan dy="-5"> = 0</tspan></text>')
    b.append('<line class="rl" x1="400" y1="26" x2="400" y2="340"/>')
    top_a, bot_a = 216.25, 36.25
    b.append(ring(614, 168, 62, gaps=((int(top_a) - 12, int(top_a) + 12),)))
    b.append(ring(514, 168, 62, gaps=((int(bot_a) - 12, int(bot_a) + 12),)))
    b.append(f'<text class="tgs" x="564" y="264" text-anchor="middle">Q<tspan dy="5" font-size="14">top</tspan><tspan dy="-5"> ≠ 0</tspan></text>')
    b.append(txt(564, 288, 'Lk = 1', 'tal'))
    b.append(txt(564, 310, 'each passes through the other', 'tl'))
    b.append(txt(564, 332, 'a count time cannot undo', 'tl'))
    return svg(n, 720, 352, "".join(b),
               "Left: two separate rings side by side, linking number zero. Right: two rings threaded through each other with over and under crossings drawn, linking number one.")

# ---------------------------------------------------------------- plate 17
def p17():
    n = 17; b = []
    cx, cy = 320, 176
    pts = []
    th = 0.0
    while th <= 6.6 * math.pi:
        r = 22 + 5.55 * th
        pts.append((cx + r * math.cos(th), cy - r * math.sin(th)))
        th += 0.06
    b.append(poly(pts, "sa spiral"))
    b.append(f'<line class="ss sd" x1="{cx}" y1="{cy}" x2="{cx+250}" y2="{cy}"/>')
    for k in range(4):
        r = 22 + 5.55 * (2 * math.pi * k)
        b.append(f'<circle class="fb" cx="{cx+r:.1f}" cy="{cy}" r="5"/>')
        if k:
            r0 = 22 + 5.55 * (2 * math.pi * (k - 1))
            b.append(f'<path class="sb" d="M{cx+r0:.1f},{cy+26} v7 M{cx+r:.1f},{cy+26} v7 M{cx+r0:.1f},{cy+29.5} H{cx+r:.1f}"/>')
            if k == 3:
                b.append(txt((2 * cx + r0 + r) / 2, cy + 48, 'one cycle', 'tbl'))
    b.append(txt(cx + 250, cy - 10, 'the same phase,', 'tl', 'start'))
    b.append(txt(cx + 250, cy + 8, 'every time', 'tl', 'start'))
    b.append(txt(360, 348, 'a return, and a return, and a return — each arriving somewhere new', 'tl'))
    return svg(n, 720, 364, "".join(b),
               "An Archimedean spiral with a straight ray from the centre crossing it four times at the same phase, each crossing further out, with the radial gap between crossings marked as one cycle.")

# ---------------------------------------------------------------- content data
GEST = [
 ("A", "Slope", "which way does it lean", [
  ("Δ","Delta","change","End minus start. A finite step you can point at on a graph."),
  ("δ","Variation","nudge","A difference shrunk to a whisper — a nudge you take to see what happens, then give back. As <b>δ(x)</b>, Dirac's spike: all height, no width, area exactly one."),
  ("d","Differential","last sliver","The nudge after the shrinking finishes — the step so small it has become a direction."),
  ("∂","Partial derivative","one-way slope","A <i>d</i> with a bend in it, and the bend is the warning: freeze every other variable, tilt along this axis only."),
  ("∇","Gradient","slope","The uphill arrow — direction of fastest increase, length the steepness."),
  ("∇·","Divergence","spreading","How much is flowing <i>away</i> from a point. Positive is a spring, negative a drain, zero means whatever comes in goes out."),
  ("∇×","Curl","swirl","How much the flow spins around a point — and the arrow points along the <i>axis</i> of the spin, where your thumb goes when your fingers follow the whirl."),
  ("∇²","Laplacian","sticking out","A point compared with the average of its neighbours. Zero means perfectly blended in. This one operator drives diffusion, heat, and every wave."),
  ("□","d'Alembertian","spacetime slope","The Laplacian with time folded in. A wave is exactly the thing that makes this box read zero."),
  ("ẋ","Newton's dot","per second","A dot above means <i>and how fast is that moving</i>."),
  ("f ′","Prime","per whatever","The same slope, taken against the function's own variable."),
 ]),
 ("B", "Accumulation", "add it all up", [
  ("Σ","Sum","staircase","A Greek S built out of steps: add these terms, one rung at a time."),
  ("Π","Product","staircase, multiplied","The same ladder, but each rung multiplies instead of adds."),
  ("∫","Integral","smooth sum","An S stretched until the steps vanish — the area swept out under a curve as the variable slides."),
  ("∮","Closed-loop integral","round trip","Leave, go all the way around, come back. Whatever <i>doesn't</i> cancel on return is the interesting thing: winding, circulation, flux, charge."),
  ("∬ ∭","Multiple integrals","over a sheet, through a solid","The same accumulation across more dimensions at once."),
  ("⟨·⟩","Average","typical","Brackets that flatten fluctuation down to the one value standing for the whole."),
 ]),
 ("C", "Turn", "go around", [
  ("i","Imaginary unit","quarter turn","Multiplying by i stretches nothing — it rotates ninety degrees. Do it twice and you face backwards: i² = −1. This is the entire reason i lives wherever waves live."),
  ("e<sup>iθ</sup>","Euler's formula","the circle","Growth's number with rotation's number in its exponent, and the growth cancels into pure spin: the point sitting at angle θ on the unit circle."),
  ("π","Pi","half turn","One full lap is 2π; π is the half-lap that lands you on −1, facing the way you came."),
  ("θ","Angle","where on the turn","How far around you have gone."),
  ("ω","Angular frequency","turn rate","Radians of the cycle per second — the speedometer of going round. Multiply by time to get the angle."),
  ("×","Cross product","axis of turn","Two arrows produce a third sticking out of their plane — a rotation you can point at. Its length is the area they span."),
  ("∧","Wedge","the sheet itself","The same object kept as an oriented slab of area instead of an arrow — the version that still works when there is no <i>out of the plane</i> to point to."),
 ]),
 ("D", "Growth", "more makes more", [
  ("e","Euler's number","growth","The one base whose rate of growth equals its current size. Anything growing or decaying in proportion to how much there already is — interest, population, cooling, decay — compiles to e. It is not a number about circles; it is the number of becoming."),
  ("e<sup>x</sup>","Exponential","compounding","Interest paid infinitely often. The curve that never stops accelerating because its own height is its engine."),
  ("ln","Natural log","how long it took","The exponential read backwards: given the growth, recover the time. Turns multiplying into adding."),
  ("ϕ","Golden ratio","proportion","The one split where the whole is to the larger part as the larger is to the smaller. Grow a rectangle by ϕ and it is <i>the same rectangle</i> — growth that preserves shape."),
  ("∝","Proportional to","same shape","Everything about the relationship except its size. Strip the constant, keep the law."),
  ("√","Root","undo the square","The side length that would give this area."),
 ]),
 ("E", "Balance", "how close are we", [
  ("=","Equals","the same","Two names for one thing."),
  ("≡","Identically","true always","Not a coincidence to be checked — a definition, or true at every point."),
  ("≈","Approximately","close enough","Equal for the purposes at hand."),
  ("∼","Goes like","same size","Same order of magnitude, same scaling behaviour, constants ignored."),
  ("→","Tends to","heads toward","Motion, not arrival."),
  ("lim","Limit","destination","Where the process is heading, whether or not it ever gets there."),
  ("∞","Infinity","no last one","Not a large number — the absence of a final one."),
  ("±","Plus-or-minus","both branches","Two answers where the mathematics will not choose."),
  ("≪ ≫","Much less, much greater","droppable","So much smaller it can be thrown away without lying. The workhorse of every approximation in physics."),
 ]),
 ("F", "Combining", "put two things together", [
  ("·","Dot product","overlap","How much of this points along that. Collapses two arrows to one number; zero means perpendicular — no shared direction at all."),
  ("⊗","Tensor product","both at once","Not <i>and</i> as a list — <i>and</i> as every combination. Dimensions multiply: two two-state systems make four states."),
  ("⊕","Direct sum","side by side","Two things kept separate in one container. Dimensions add."),
  ("[A, B]","Commutator","does order matter","AB − BA. Zero means the two leave each other alone; non-zero means measuring one disturbs the other. Physics' formal word for <i>interference</i>."),
  ("{A, B}","Anticommutator","does swapping flip it","AB + BA in quantum mechanics. In classical mechanics the same braces mean the Poisson bracket — the commutator's ancestor."),
  ("†","Dagger","mirror","Flip and conjugate — the operator seen from the other side. A = A† is how a symbol promises its measurements come out real."),
  ("z*","Conjugate","reflection","Flip the imaginary part: reflect across the real axis. Rotation runs backwards."),
  ("⟨ψ|χ⟩","Inner product","how much of one is the other","The overlap of two states. Split the bracket and you get a question and a thing being asked."),
 ]),
 ("G", "Size", "how much is there", [
  ("|x|","Absolute value","size","How big, direction discarded."),
  ("‖v‖","Norm","length","The arrow's length, by Pythagoras in however many dimensions."),
  ("|ψ|²","Modulus squared","how much is here","The bridge from a complex wave to something you can meter: probability, intensity, energy density. Squaring throws the phase away and keeps the presence."),
  ("‖·‖<sub>F</sub>","Frobenius norm","matrix size","Every entry squared, summed, rooted — a whole matrix's size as one number."),
  ("sup, inf","Supremum, infimum","ceiling, floor","The tightest bound above and below, whether or not it is ever reached."),
 ]),
 ("H", "Sets and logic", "who is in, what follows", [
  ("∈","Element of","in the club","This one belongs to that collection."),
  ("⊂ ∪ ∩","Subset, union, intersection","inside, either, both","The three ways collections relate."),
  ("∀ ∃","For all, there exists","every, at least one","An upside-down A and a backwards E — <i>All</i> and <i>Exists</i>, written as their own initials turned over."),
  ("⇒ ⇔","Implies, if and only if","then, exactly when","One-way and two-way logical arrows."),
  ("∂Ω","Boundary","the edge","The same ∂ glyph in geometric clothing: the rim of a region. Stokes' theorem is the sentence <i>what happens on the edge is the sum of what happens inside</i>."),
 ]),
]

QUANT = [
 ("Motion and mechanics", [
  ("x, r","Position","where","The place, or the arrow from origin to it."),
  ("v","Velocity","how fast, which way","Position's slope in time."),
  ("a","Acceleration","change of motion","Velocity's slope — the thing you actually feel."),
  ("m","Mass","reluctance","How hard it is to change this thing's motion. Not <i>how much stuff</i> — how stubborn."),
  ("p","Momentum","motion to be stopped","Mass times velocity: the quantity a collision hands around and never destroys."),
  ("F","Force","push","What bends a trajectory. In a potential, the downhill arrow: F = −∇V."),
  ("L","Angular momentum","spin to be stopped","Momentum with a lever arm — why a spinning top stays up."),
  ("τ","Torque","twist","Force with a lever arm."),
  ("I","Moment of inertia","spread-out-ness","Mass counted by how far it sits from the axis — reluctance to being spun."),
  ("W","Work","force × distance","Energy handed over along the way."),
 ]),
 ("Energy, heat and counting", [
  ("E","Energy","the budget","The convertible currency; conserved because the laws do not care what time it is."),
  ("K, U","Kinetic, potential","motion, position","Energy of moving and energy of <i>being somewhere</i> — the two pockets it moves between."),
  ("T","Temperature","jiggle","Not heat — how <i>hard</i> the average jiggle is, independent of how much stuff is jiggling."),
  ("Q","Heat","energy in transit","Energy crossing a boundary because of a temperature difference."),
  ("S","Entropy","how many ways","The count of microscopic arrangements that look identical from outside. It grows because there are simply more ways to be disordered."),
  ("H, G, F","Enthalpy, Gibbs, Helmholtz","budgets after rent","Energy once the environment's claim is subtracted — the part actually available to do something."),
  ("P","Pressure","push per area","Collisions per wall, smoothed."),
 ]),
 ("Waves and fields", [
  ("λ","Wavelength","ripple length","Crest to crest."),
  ("f, ν","Frequency","ripples per second","How often a crest goes past you."),
  ("k","Wavenumber","ripples per length","Frequency's spatial twin, k = 2π/λ."),
  ("A","Amplitude","how tall","The size of the swing."),
  ("ψ, Ψ","Wavefunction, field","the whole state","Everything present, held as a wave — phase and amplitude together."),
  ("Φ","Flux","how much threads through","Field lines crossing a surface, counted."),
  ("E","Electric field","push per charge","Where a unit charge would be shoved."),
  ("B","Magnetic field","sideways push","The field that only pushes on things already moving, and always at right angles."),
  ("ρ","Density","how much per volume","Stuff, charge or mass, per unit of room."),
  ("J","Current density","flow per area","How much crosses a square metre each second, and in which direction."),
  ("ε₀, μ₀","Permittivity, permeability","how empty space yields, how it wraps","The vacuum's two stiffnesses; their product fixes the speed of light."),
 ]),
 ("Quantum", [
  ("h","Planck constant","action per cycle","The smallest meaningful amount of <i>energy × time</i> a whole cycle can carry."),
  ("ℏ","Reduced Planck constant","action per radian","h divided by a full turn — the natural unit once the cycle is measured in radians instead of laps."),
  ("Ĥ","Hamiltonian","the time-stepper","The machine that says how the state moves forward; its eigenvalues are the energies the system is allowed to have."),
  ("[x̂, p̂]","Canonical commutator","why sharpness costs","= iℏ. Position and momentum disturb each other; the uncertainty principle is this one non-zero bracket, restated."),
  ("s","Spin","intrinsic turn","Angular momentum that is not going anywhere — a turn the particle <i>is</i>, not one it does."),
  ("α","Fine-structure constant","how hard light grabs charge","≈ 1/137. A pure number with no units: the strength of electromagnetism itself."),
 ]),
 ("Relativity and gravity", [
  ("c","Speed of light","the exchange rate","Less <i>how fast light goes</i> than the conversion between distance and duration — the reason space and time are one fabric."),
  ("γ","Lorentz factor","the stretch","How much moving clocks slow and moving rulers shorten. One at rest, unbounded at c."),
  ("τ","Proper time","your own clock","Duration as measured by the thing itself, not by anyone watching."),
  ("g<sub>μν</sub>","Metric","the ruler at each point","How to measure distance <i>here</i> — and it differs from place to place. Gravity, entirely."),
  ("R<sub>μν</sub>","Ricci tensor","how much the ruler bends","Curvature, compressed to what matters for gravity."),
  ("G<sub>μν</sub>","Einstein tensor","bending that answers to matter","The left side of Einstein's equation; the right side is stress-energy."),
  ("T<sub>μν</sub>","Stress-energy","what does the bending","Energy, momentum and pressure in one bookkeeping object."),
  ("Λ","Cosmological constant","the push in empty space","A tension the vacuum carries whether or not anything is in it."),
  ("G","Newton's constant","how loudly mass speaks","The tiny number setting how much curvature a given mass buys."),
 ]),
]

CONST = [
 ("π","3.14159…","cycle","Going around. Half a lap; circumference per diameter."),
 ("e","2.71828…","growth","Becoming. The base whose growth is its own size."),
 ("i","√−1","rotation","Turning without stretching. A quarter turn, made arithmetic."),
 ("ϕ","1.61803…","proportion","Growth that keeps its shape."),
 ("√2","1.41421…","the diagonal","The square's corner-to-corner, in units of its side."),
 ("√3","1.73205…","the triangle's height","The vesica ratio — the height of an equilateral triangle of side 2."),
 ("√5","2.23607…","the pentagon","The diagonal that builds ϕ, since ϕ = (1 + √5)/2."),
 ("0","—","the origin","The place you measure from, and the thing that turns a claim into an equation."),
 ("1","—","the unit","Whatever you decided to count in."),
]

MARKS = [
 ("The field and its phase", [
  ("Ψ","The field","what is present","Everything the substrate is currently doing, written as the sum of the harmonics its context permits."),
  ("a<sub>n</sub>","Mode amplitude","how much of this note","The loudness of one allowed harmonic in the chord."),
  ("φ","Phase","where in the cycle","Not <i>how much</i> but <i>how far around</i> — the position of a point of the substrate within its own turn."),
  ("∇φ","Phase gradient","the slope of the turn","Which way the cycle falls, and how steeply."),
  ("c<sub>φ</sub>","Phase speed","how fast the turn travels","The rate at which phase itself propagates through the substrate."),
 ]),
 ("The selection rule", [
  ("P<sub>D</sub>","The projector","the sieve","A filter with holes cut only where the allowed harmonics are: everything permitted passes through unchanged, everything else is zeroed."),
  ("χ₃₆₀(k)","The mask","yes or no per note","The sieve written as a list of ones and zeros, one entry per mode number."),
  ("D₃₆₀","The divisor set","the founding menu","The 24 numbers that divide 360 — the harmonics that close on a 360-cycle without leftovers."),
  ("D<sub>N(t)</sub>","The contextual set","this context's menu","The same idea with the cycle no longer fixed: whichever harmonics <i>this</i> system's cycle admits, right now."),
  ("N(t)","The context cycle","the current lap length","How long one turn of the present context is — and it moves."),
  ("σ(H)","The spectrum","the context's own notes","An operator's eigenvalues: the allowed set read off the dynamics rather than assumed."),
  ("[P, H] = 0","Emergence criterion","the sieve holds still","A filter is a real selection rule only if the context's own motion leaves it unchanged."),
  ("gcd, lcm","Cycle arithmetic","shared lap, smallest common lap","What two cycles agree on, and the shortest cycle containing both — how contexts compose."),
 ]),
 ("Coherence, drive and loss", [
  ("α<sub>A</sub>","Coherence index","how in tune","How much of the energy sits in allowed harmonics rather than scattered outside them."),
  ("γ<sub>A</sub>","Loss rate","leak, in amplitude","How fast a mode's swing bleeds away."),
  ("Γ<sub>A</sub>","Phase-leakage coefficient","leak, in energy","The same leak counted in energy rather than amplitude — twice γ<sub>A</sub> in the linear regime."),
  ("S<sub>A</sub>","Drive, source","the push from outside","What feeds a mode — including the act of measuring it."),
  ("η<sub>A</sub>","Update rate","how fast it tracks","How quickly coherence chases its drive."),
  ("κ<sub>A</sub>","Coupling","handover strength","How readily one harmonic passes energy to the next."),
  ("λ<sub>A</sub>","Misfit penalty","the fine","How hard the action punishes field content lying off the allowed set; an infinite penalty is a hard sieve."),
  ("Λ<sub>A</sub>","Saturation ceiling","the cap","The Born–Infeld ceiling — field strength flattens instead of running away."),
 ]),
 ("Energy, tensors and topology", [
  ("E<sub>A</sub>","Resonant energy","coherence, weighed","Substrate density × phase-speed² × presence — the corpus's replacement reading for E = mc²."),
  ("ρ<sub>A</sub>","Substrate density","how much lattice","How much substrate there is locally to carry the resonance."),
  ("R<sup>(A)</sup><sub>μν</sub>","Resonance tensor","the interference pattern","Every pair of harmonics beating against each other, indexed. Marked precisely because bare R<sub>μν</sub> is Ricci curvature."),
  ("T<sup>(A)</sup><sub>μν</sub>","Harmonic stress-energy","the pattern's weight","Mode intensities weighted into tensor form."),
  ("h<sup>(A)</sup><sub>μν</sub>(n)","Mode weight","one note's share","How much a single harmonic contributes to each tensor slot."),
  ("q","Charge, winding","how many twists","Phase counted all the way around a closed loop — and it can only come out whole."),
  ("Q<sub>top</sub>","Topological charge","the knot number","The count time cannot untie: non-zero only when defects are actually linked."),
  ("Lk","Linking number","how many times threaded","Two closed loops, counted by how often each passes through the other."),
 ]),
 ("The operator system", [
  ("Ĝ M̂ Â L̂ D̂ B̂","The six operators","the six dials","Geometry, Material, Alignment, Loss, Drive, Boundary — the knobs any system actually has. The hats free the bare letters for mainstream use."),
  ("R","The alignment map","best fit","The rotation carrying one system's operator as close as possible onto another's."),
  ("𝓔","Misalignment functional","the leftover gap","How far the best fit still misses."),
  ("𝓕","Reality functional","gap plus leak","Misalignment plus loss — what gets minimised."),
  ("argmin","The minimiser","the winner","Not the smallest value — the <i>configuration that achieves it</i>."),
  ("t","Time","the spiral of cycles","Each return arriving at a new place."),
 ]),
]

def rows(items):
    out = ['<div class="atlas">']
    for g, name, one, pic in items:
        out.append(f'<div class="r"><div class="g">{g}</div>'
                   f'<div class="m"><span class="chip">{one}</span><span class="nm">{name}</span></div>'
                   f'<div class="p">{pic}</div></div>')
    out.append('</div>')
    return "".join(out)

def group(letter, title, sub, items):
    return (f'<div class="grp"><h3><span class="gl">{letter}</span>{title}'
            f'<span class="gs">{sub}</span></h3>{rows(items)}</div>')

# ---------------------------------------------------------------- assemble
CSS = open('atlas.css').read()

w('<title>The Visual Symbol Atlas — Alignment Theory</title>')
w(f'<style>{CSS}</style>')

w('<nav class="topnav"><a class="brand" href="#top">Visual Symbol Atlas</a>'
  '<span class="navlinks"><a href="#i">I Gestures</a><a href="#ii">II Quantities</a>'
  '<a href="#iii">III Constants</a><a href="#iv">IV The marks</a></span></nav>')

w('<header id="top" class="hero">'
  '<p class="eyebrow">rasa.domain.alignment · content/SYMBOLS-VISUAL.md</p>'
  '<h1>The Visual<br>Symbol Atlas</h1>'
  '<p class="deck">Every glyph in physics and mathematics encodes a <em>motion</em> — a slope, a lap, '
  'a sum, a turn. This is the picture layer: one word for what each symbol does, one sentence for '
  'what it looks like, and seventeen plates for the ones a drawing says better than a paragraph.</p>'
  '<div class="strip">'
  + "".join(f'<div class="sc"><span class="sg">{g}</span><span class="sw">{lab}</span></div>'
            for g, lab in [('∇','slope'),('e','growth'),('i','rotation'),('π','cycle'),('ϕ','proportion')])
  + '</div>'
  '<p class="note">Parts I–III are mainstream mathematics and physics, read visually — unmarked glyphs '
  'in their standard senses. Part IV gives the same treatment to Alignment Theory\'s own '
  '<span class="sc-i">A-marked</span> symbols, with meanings taken from the registry. '
  'This page teaches notation; it makes no theory claims.</p>'
  '</header>')

w('<main>')

# ---- Part I
w('<section id="i"><div class="sechead"><span class="rn">I</span>'
  '<h2>The gestures</h2><p class="sd">Operators are verbs. There are about six verbs in all of '
  'physics notation; everything else is dialect.</p></div>')

w('<div class="lede"><p>Almost every reader\'s first question is the triangle — and there are two of them, '
  'pointing opposite ways, which is the whole lesson. <b>Δ</b> answers <em>how much</em>. '
  '<b>∇</b> answers <em>which way</em>.</p></div>')
plate(p1(), 'Two triangles. Δ is the finite step between two places on a curve. ∇ is the arrow standing '
      'on the hillside, pointing straight up it — direction and steepness in one mark. Force is the '
      'downhill version, F = −∇V.', 'Δ and ∇')

w(group(*GEST[0]))
plate(p2(), 'A gradient is nothing more than its partials, added as arrows: tilt along x, tilt along y, '
      'complete the parallelogram. The ∂ glyph is a bent d, and the bend is the instruction — hold '
      'everything else still.', '∂ into ∇')
plate(p3(), 'Two ways a flow can behave at a point. Divergence asks whether more leaves than arrives; '
      'curl asks whether it goes round — and answers with an arrow along the axis of the spin, not '
      'along the flow.', '∇· and ∇×')
plate(p4(), 'The Laplacian measures one thing: how far you sit from the average of what surrounds you. '
      'Zero means blended in. It is why heat spreads, why a drum has notes, and why the wave equation '
      'looks the way it does.', '∇²')

w(group(*GEST[1]))
plate(p5(), 'The integral is the sum after the steps have vanished. Leibniz drew ∫ as a stretched S for '
      'exactly this reason — it is a Σ that has gone smooth.', 'Σ into ∫')
plate(p6(), 'A closed-loop integral is a round trip, and its whole point is the leftover. Carry a phase '
      'arrow all the way around and it can come back turned — that leftover turn, always a whole '
      'number of laps, is what we call charge.', '∮')

w(group(*GEST[2]))
plate(p7(), 'One figure holds i, π, θ and Euler together. Multiplying by i is a quarter turn; four of '
      'them return you to 1. π is the half-lap. And e raised to a rotation is just the point on the '
      'circle — which makes the famous identity a short journey rather than a mystery.', 'i · π · e<sup>iθ</sup>')

w(group(*GEST[3]))
plate(p8(), 'The property that defines e, drawn: the tangent at any point meets the axis exactly one '
      'unit back. That is the same as saying the slope equals the height — growth in proportion to '
      'what is already there.', 'e')
plate(p9(), 'ϕ is growth that preserves shape. Take the square off a golden rectangle and what remains '
      'is a golden rectangle. Do it forever and the quarter-circles trace the spiral.', 'ϕ')

w(group(*GEST[4]))
w(group(*GEST[5]))
plate(p10(), 'Two products, two pictures. The dot collapses to a number — how much of one arrow lies '
      'along the other. The cross keeps an arrow, pointing out of the plane, with the length of the '
      'area the two of them span.', '· and ×')
plate(p11(), 'The difference that trips people up. ⊗ multiplies dimensions because it holds every '
      'combination; ⊕ adds them because it keeps the two apart.', '⊗ and ⊕')
plate(p12(), 'The commutator, drawn as a route. Do A then B, then do B then A. If the square closes, '
      'the two operations leave each other alone. If it does not, the gap is [A, B] — and in quantum '
      'mechanics that gap is why measuring one thing blurs another.', '[A, B]')

w(group(*GEST[6]))
w(group(*GEST[7]))
w('</section>')

# ---- Part II
w('<section id="ii"><div class="sechead"><span class="rn">II</span>'
  '<h2>The quantities</h2><p class="sd">Letters name things. Grouped by what they picture, '
  'not by alphabet.</p></div>')
for title, items in QUANT:
    w(f'<div class="grp"><h3>{title}</h3>{rows(items)}</div>')
plate(p13(), 'What a metric actually claims. Not that space is bent into some higher dimension — that '
      'the ruler is different at every point. The highlighted cell is the same one step of the '
      'coordinate grid in both panels, and near a mass it covers more real distance. That is the '
      'whole of general relativity, in one picture.', 'g<sub>μν</sub>')
w('</section>')

# ---- Part III
w('<section id="iii"><div class="sechead"><span class="rn">III</span>'
  '<h2>Constants that are pictures</h2><p class="sd">Some numbers are not measurements. They are '
  'shapes that happened to come out as numbers.</p></div>')
w(rows(CONST))
w('<div class="pull"><p>Which is why <span class="eq">e<sup>iπ</sup> + 1 = 0</span> is not a curiosity. '
  'Read it as a journey: <em>take growth, turn it instead of growing it, go half a lap, and land one '
  'unit past the origin.</em> Growth and rotation are the same operation seen from two angles — '
  'Plate 7 is the proof you can point at.</p></div>')
w('</section>')

# ---- Part IV
w('<section id="iv"><div class="sechead"><span class="rn">IV</span>'
  '<h2>The corpus\'s own marks</h2><p class="sd">The same treatment for Alignment Theory\'s marked '
  'symbols. Meanings are taken from the symbol registry — these pages add the picture and '
  'nothing else.</p></div>')
for title, items in MARKS[:2]:
    w(f'<div class="grp"><h3>{title}</h3>{rows(items)}</div>')
plate(p14(), 'The selection rule as a sieve. A spectrum arrives, and only the harmonics the cycle '
      'permits come out the other side — untouched, not attenuated. Everything else is set to zero.',
      'P<sub>D</sub> · χ₃₆₀')
plate(p15(), 'The founding law, drawn on a circle ruled in whole degrees. Eight steps of 45° land '
      'exactly back on the start, because 8 divides 360. Seven cannot: the nearest whole step of 51° '
      'leaves you three degrees short after a full lap. Only harmonics that divide the cycle come '
      'home.', 'D₃₆₀')
for title, items in MARKS[2:4]:
    w(f'<div class="grp"><h3>{title}</h3>{rows(items)}</div>')
plate(p16(), 'Why linking matters. Two rings lying side by side can be pulled apart without cutting, so '
      'there is nothing to conserve. Threaded, they cannot — and that impossibility is an integer '
      'no amount of time can change.', 'Q<sub>top</sub> · Lk')
for title, items in MARKS[4:]:
    w(f'<div class="grp"><h3>{title}</h3>{rows(items)}</div>')
plate(p17(), 'Time as the corpus reads it. A circle returns you to the same place; a spiral returns you '
      'to the same phase, somewhere new. The ray marks one point of the cycle, crossed again and '
      'again at a greater radius.', 't')
w('</section>')

# ---- closing
w('<section id="close"><div class="sechead"><span class="rn">·</span>'
  '<h2>How to read an unfamiliar formula</h2></div>'
  '<ol class="steps">'
  '<li><b>Find the verb.</b> Is the outermost symbol a slope (∇, ∂, d), an accumulation (∫, Σ, ∮), '
  'a turn (i, e<sup>iθ</sup>, ×) or a comparison (=, ≈, ∝)? That is what the equation <em>does</em>.</li>'
  '<li><b>Read the balance.</b> What sits on each side of the =? An equation is always a claim that '
  'two descriptions of the same thing agree.</li>'
  '<li><b>Name the nouns.</b> Which quantities are being related — and in which register: mainstream, '
  'or marked?</li>'
  '<li><b>Say it aloud without symbols.</b> If it cannot be said, it is not understood yet.</li>'
  '</ol>'
  '<p class="foot">Companion to <b>SYMBOLS.md</b> (the registry: meaning, canonical home, status, '
  'collisions) and <b>EQUATIONS.md</b> (every equation with a plain reading). '
  'Alignment ↔ mainstream correspondences live in <b>vocabulary.md</b>.</p>'
  '</section>')

w('</main>')

w("""<script>
(function(){
  var sp = document.querySelectorAll('.spiral');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    sp.forEach(function(p){ p.classList.add('drawn'); });
    return;
  }
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('drawn'); io.unobserve(e.target); } });
  }, { threshold: 0.25 });
  sp.forEach(function(p){
    try { p.style.setProperty('--len', p.getTotalLength()); } catch(err) { p.classList.add('drawn'); return; }
    p.classList.add('pending'); io.observe(p);
  });
})();
</script>""")

open('atlas.html', 'w').write("\n".join(P))
print("wrote atlas.html", len("\n".join(P)), "bytes,", PLATE[0], "plates")

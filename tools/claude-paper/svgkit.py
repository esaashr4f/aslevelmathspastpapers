"""svgkit - OCR-style diagrams as SVG strings for Claude Papers.

All functions return an SVG string sized in points (1 user unit = 1 pt), black
line art with 0.75 pt (= 1 px) lines, labels in Times (Tinos) 12 pt.  Labels
follow OCR conventions automatically (see `label`): single letters (variables,
points) are italic, digits and words such as "cm", "kg", "N" are upright.

    import sys; sys.path.insert(0, 'tools/claude-paper')
    import svgkit as sk
    g = sk.Graph(-1, 4, -3, 6, width=260, height=200)
    g.axes(); g.curve(lambda x: x**3 - 4*x**2 + 3*x + 2, -0.8, 3.9)
    g.point(2, 0, 'P', pos='ne'); svg = g.svg()

Render to PNG to check:  node tools/claude-paper/preview.js fig.svg fig.png
Paste the SVG string into the paper JSON ("figure": "<svg ...>") or save it
and reference it as {"src": "figs/q3.svg"} (path relative to the JSON file).
"""
from __future__ import annotations

import math
import re
from typing import Callable, Iterable, Sequence

__all__ = [
    'Figure', 'Graph', 'label', 'triangle', 'circle_diagram', 'sector', 'vector_grid', 'vector_triangle',
    'parallelogram', 'histogram', 'box_plot', 'cumulative_frequency', 'scatter', 'bar_chart', 'line_chart',
    'tree_diagram', 'venn', 'frequency_table', 'particle', 'block_on_surface', 'pulley_table', 'pulley_hanging',
    'force_diagram', 'vt_graph', 'lift', 'inclined_plane_free',
]

FONT = "Tinos, 'Times New Roman', Times, serif"
SW = 0.75          # stroke width (1 px)
FS = 12            # label font size (pt)
GREY = '#c8c8c8'   # shading as in OCR diagrams


def _f(v: float) -> str:
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def _esc(s: str) -> str:
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


_UNIT_LETTERS = {'N', 'm', 's', 'J', 'W', 'h', 'l'}
_UPRIGHT_WORDS = {'cm', 'mm', 'm', 'km', 'kg', 'N', 's', 'ms', 'h', 'sin', 'cos', 'tan', 'ln', 'log', 'e',
                  'units', 'min', 'hours', 'ml', 'l', 'kN', 'J', 'W', 'rad'}


def label(text: str, mode: str = 'auto') -> str:
    """Return <tspan> markup for a label.

    mode 'auto': single letters italic (x, P, O, θ, a), multi-letter words upright,
    digits/punctuation upright.  After a number, unit words (m, kg, N, s, cm) are upright.
    'it' = all italic, 'rm' = all upright.  ^{..} / ^c = superscript, _{..} / _c = subscript.
    Bold vectors: wrap in ** **, e.g. '**i**'.
    """
    out = []
    toks = re.findall(r'\*\*.+?\*\*|\^\{[^}]*\}|_\{[^}]*\}|\^.|_.|[A-Za-zα-ωΑ-Ω]+|\d+(?:\.\d+)?|\s+|.', text)
    prev_num = False
    for t in toks:
        if t.startswith('**'):
            out.append(f'<tspan font-weight="bold">{_esc(t[2:-2])}</tspan>')
            prev_num = False
            continue
        if t[0] in '^_' and len(t) > 1:
            inner = t[2:-1] if t[1] == '{' else t[1:]
            dy = '-4.5' if t[0] == '^' else '3'
            back = '4.5' if t[0] == '^' else '-3'
            out.append(f'<tspan dy="{dy}" font-size="{FS * 0.7:.1f}">{label(inner, mode)}</tspan><tspan dy="{back}"></tspan>')
            continue
        if t.isspace():
            out.append(' ')
            continue
        if re.match(r'\d', t):
            out.append(_esc(t))
            prev_num = True
            continue
        if re.match(r'[A-Za-zα-ωΑ-Ω]', t):
            unit = len(t) == 1 and t in _UNIT_LETTERS and (prev_num or len(out) > 0)
            italic = mode == 'it' or (mode == 'auto' and len(t) == 1 and not unit)
            if mode == 'auto' and len(t) > 1 and t not in _UPRIGHT_WORDS and not prev_num:
                italic = False
            if mode == 'rm':
                italic = False
            out.append(f'<tspan font-style="italic">{_esc(t)}</tspan>' if italic else _esc(t))
            prev_num = prev_num and t in _UPRIGHT_WORDS
            continue
        out.append(_esc(t.replace('-', '−')) if t == '-' else _esc(t))
        prev_num = False
    return ''.join(out)


class Figure:
    """A blank canvas in points.  Add elements, then call .svg()."""

    def __init__(self, width: float, height: float, pad: float = 0):
        self.w, self.h, self.pad = width, height, pad
        self.items: list[str] = []
        self._defs: dict[str, str] = {}

    # -- primitives ---------------------------------------------------------
    def raw(self, s: str):
        self.items.append(s)
        return self

    def line(self, x1, y1, x2, y2, dash=False, width=SW, color='#000'):
        d = ' stroke-dasharray="4 3"' if dash else ''
        self.items.append(f'<line x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" stroke="{color}" stroke-width="{width}"{d}/>')
        return self

    def polyline(self, pts, closed=False, fill='none', dash=False, width=SW):
        d = ' stroke-dasharray="4 3"' if dash else ''
        tag = 'polygon' if closed else 'polyline'
        p = ' '.join(f'{_f(x)},{_f(y)}' for x, y in pts)
        self.items.append(f'<{tag} points="{p}" fill="{fill}" stroke="#000" stroke-width="{width}" stroke-linejoin="round"{d}/>')
        return self

    def polygon_fill(self, pts, fill=GREY):
        p = ' '.join(f'{_f(x)},{_f(y)}' for x, y in pts)
        self.items.append(f'<polygon points="{p}" fill="{fill}" stroke="none"/>')
        return self

    def path(self, d, fill='none', dash=False, width=SW):
        ds = ' stroke-dasharray="4 3"' if dash else ''
        self.items.append(f'<path d="{d}" fill="{fill}" stroke="#000" stroke-width="{width}"{ds}/>')
        return self

    def circle(self, cx, cy, r, fill='none', width=SW):
        self.items.append(f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}" fill="{fill}" stroke="#000" stroke-width="{width}"/>')
        return self

    def dot(self, cx, cy, r=2.2):
        self.items.append(f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}" fill="#000"/>')
        return self

    def rect(self, x, y, w, h, fill='none', width=SW, dash=False):
        d = ' stroke-dasharray="4 3"' if dash else ''
        self.items.append(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" fill="{fill}" stroke="#000" stroke-width="{width}"{d}/>')
        return self

    def arrowhead(self, x, y, angle, size=7, open_=False):
        """Filled arrowhead with its tip at (x, y) pointing in direction `angle` (radians, SVG coords)."""
        a1, a2 = angle + math.pi - 0.33, angle + math.pi + 0.33
        p = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
        pts = ' '.join(f'{_f(a)},{_f(b)}' for a, b in p)
        self.items.append(f'<polygon points="{pts}" fill="{"none" if open_ else "#000"}" stroke="#000" stroke-width="{SW}" stroke-linejoin="miter"/>')
        return self

    def arrow(self, x1, y1, x2, y2, size=7, both=False, dash=False, width=SW, mid=False):
        """Line with a filled arrowhead at (x2, y2) (and at (x1, y1) if both). mid=True puts the head halfway."""
        ang = math.atan2(y2 - y1, x2 - x1)
        if mid:
            self.line(x1, y1, x2, y2, dash=dash, width=width)
            self.arrowhead((x1 + x2) / 2 + 3.5 * math.cos(ang), (y1 + y2) / 2 + 3.5 * math.sin(ang), ang, size)
            return self
        self.line(x1, y1, x2 - 0.8 * size * math.cos(ang), y2 - 0.8 * size * math.sin(ang), dash=dash, width=width)
        self.arrowhead(x2, y2, ang, size)
        if both:
            self.line(x1, y1, x1 + 0.8 * size * math.cos(ang), y1 + 0.8 * size * math.sin(ang), width=width)
            self.arrowhead(x1, y1, ang + math.pi, size)
        return self

    def text(self, x, y, s, anchor='middle', mode='auto', size=FS, baseline='middle', bold=False):
        """Label centred (anchor) at x and vertically centred (baseline='middle') on y."""
        dy = {'middle': size * 0.35, 'top': size * 0.8, 'bottom': 0}[baseline]
        b = ' font-weight="bold"' if bold else ''
        fs = '' if size == FS else f' font-size="{_f(size)}"'
        self.items.append(f'<text x="{_f(x)}" y="{_f(y + dy)}" text-anchor="{anchor}"{fs}{b}>{label(s, mode)}</text>')
        return self

    def label_at(self, x, y, s, pos='ne', gap=4, mode='auto'):
        """Place a label next to point (x, y); pos is n, ne, e, se, s, sw, w, nw or c."""
        dx = {'n': 0, 's': 0, 'c': 0, 'e': 1, 'ne': 1, 'se': 1, 'w': -1, 'nw': -1, 'sw': -1}[pos]
        dy = {'e': 0, 'w': 0, 'c': 0, 'n': -1, 'ne': -1, 'nw': -1, 's': 1, 'se': 1, 'sw': 1}[pos]
        anchor = 'start' if dx > 0 else 'end' if dx < 0 else 'middle'
        ox = dx * gap
        oy = dy * (gap + FS * 0.45)
        return self.text(x + ox, y + oy, s, anchor=anchor, mode=mode)

    def arc(self, cx, cy, r, a1, a2, width=SW):
        """Arc from angle a1 to a2 (degrees, mathematical: anticlockwise from +x, y up)."""
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
        x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
        sweep = (a2 - a1) % 360
        large = 1 if sweep > 180 else 0
        self.path(f'M{_f(x1)},{_f(y1)} A{_f(r)},{_f(r)} 0 {large} 0 {_f(x2)},{_f(y2)}', width=width)
        return self

    def right_angle(self, x, y, a1, size=7):
        """Right-angle mark at (x, y) between directions a1 and a1+90 (degrees, y up)."""
        u = (math.cos(math.radians(a1)), -math.sin(math.radians(a1)))
        v = (math.cos(math.radians(a1 + 90)), -math.sin(math.radians(a1 + 90)))
        p1 = (x + size * u[0], y + size * u[1])
        p2 = (x + size * (u[0] + v[0]), y + size * (u[1] + v[1]))
        p3 = (x + size * v[0], y + size * v[1])
        return self.polyline([p1, p2, p3])

    def svg(self) -> str:
        body = '\n'.join(self.items)
        defs = f'<defs>{"".join(self._defs.values())}</defs>' if self._defs else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{_f(self.w)}pt" height="{_f(self.h)}pt" '
                f'viewBox="0 0 {_f(self.w)} {_f(self.h)}" font-family="{FONT}" font-size="{FS}" '
                f'fill="#000" stroke-linecap="butt">{defs}{body}</svg>')

    def save(self, path: str) -> str:
        s = self.svg()
        with open(path, 'w', encoding='utf8') as fh:
            fh.write(s)
        return s


# ---------------------------------------------------------------------------
# Graphs
# ---------------------------------------------------------------------------
class Graph(Figure):
    """Cartesian sketch.  Data window [xmin, xmax] x [ymin, ymax] mapped into a
    plot area of width x height points (plus margins for labels).

    equal=True forces equal scales (circles look round).
    """

    def __init__(self, xmin, xmax, ymin, ymax, width=260, height=200, margin=(18, 22, 18, 22), equal=False):
        ml, mt, mr, mb = margin[3], margin[0], margin[1], margin[2]
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        sx = width / (xmax - xmin)
        sy = height / (ymax - ymin)
        if equal:
            s = min(sx, sy)
            sx = sy = s
            width, height = s * (xmax - xmin), s * (ymax - ymin)
        self.sx, self.sy, self.ml, self.mt = sx, sy, ml, mt
        self.pw, self.ph = width, height
        super().__init__(width + ml + mr, height + mt + mb)

    def X(self, x):
        return self.ml + (x - self.xmin) * self.sx

    def Y(self, y):
        return self.mt + (self.ymax - y) * self.sy

    def P(self, x, y):
        return self.X(x), self.Y(y)

    def axes(self, xlabel='x', ylabel='y', origin='O', arrows=True, x_at=0.0, y_at=0.0, origin_pos='sw'):
        """Axes through (y_at, x_at) with arrowheads and italic x, y labels; O at the origin."""
        y0 = self.Y(x_at if self.ymin <= x_at <= self.ymax else self.ymin)
        x0 = self.X(y_at if self.xmin <= y_at <= self.xmax else self.xmin)
        if arrows:
            self.arrow(self.X(self.xmin), y0, self.X(self.xmax) + 6, y0, size=7)
            self.arrow(x0, self.Y(self.ymin), x0, self.Y(self.ymax) - 6, size=7)
        else:
            self.line(self.X(self.xmin), y0, self.X(self.xmax), y0)
            self.line(x0, self.Y(self.ymin), x0, self.Y(self.ymax))
        if xlabel:
            self.text(self.X(self.xmax) + 10, y0, xlabel, anchor='start')
        if ylabel:
            self.text(x0, self.Y(self.ymax) - 13, ylabel, anchor='middle')
        if origin:
            self.label_at(x0 - 2, y0 + 1, origin, pos=origin_pos, gap=3)
        return self

    def grid(self, dx=1, dy=1, color='#b0b0b0', width=0.4):
        x = math.ceil(self.xmin / dx) * dx
        while x <= self.xmax + 1e-9:
            self.line(self.X(x), self.Y(self.ymin), self.X(x), self.Y(self.ymax), width=width, color=color)
            x += dx
        y = math.ceil(self.ymin / dy) * dy
        while y <= self.ymax + 1e-9:
            self.line(self.X(self.xmin), self.Y(y), self.X(self.xmax), self.Y(y), width=width, color=color)
            y += dy
        return self

    def ticks(self, xs: Iterable = (), ys: Iterable = (), labels=True, size=3, x_at=0.0, y_at=0.0):
        """Tick marks (and numeric labels) on the axes."""
        for x in xs:
            self.line(self.X(x), self.Y(x_at) - size, self.X(x), self.Y(x_at) + size)
            if labels:
                self.text(self.X(x), self.Y(x_at) + size + 8, _num(x))
        for y in ys:
            self.line(self.X(y_at) - size, self.Y(y), self.X(y_at) + size, self.Y(y))
            if labels:
                self.text(self.X(y_at) - size - 3, self.Y(y), _num(y), anchor='end')
        return self

    def _sample(self, f, a, b, n):
        pts = []
        segs = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
                ok = y is not None and math.isfinite(y) and self.ymin - (self.ymax - self.ymin) <= y <= self.ymax + (self.ymax - self.ymin)
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            if ok:
                pts.append((x, y))
            elif pts:
                segs.append(pts)
                pts = []
        if pts:
            segs.append(pts)
        return segs

    def _clip_id(self):
        cid = f'clip{id(self)}'
        self._defs[cid] = (f'<clipPath id="{cid}"><rect x="{_f(self.ml - 1)}" y="{_f(self.mt - 1)}" '
                           f'width="{_f(self.pw + 2)}" height="{_f(self.ph + 2)}"/></clipPath>')
        return cid

    def curve(self, f: Callable[[float], float], a=None, b=None, n=400, dash=False, width=SW, clip=True):
        """Plot y = f(x) for a <= x <= b, clipped to the window; breaks at undefined points."""
        a = self.xmin if a is None else a
        b = self.xmax if b is None else b
        cp = f' clip-path="url(#{self._clip_id()})"' if clip else ''
        for seg in self._sample(f, a, b, n):
            d = 'M' + ' L'.join(f'{_f(self.X(x))},{_f(self.Y(y))}' for x, y in seg)
            ds = ' stroke-dasharray="4 3"' if dash else ''
            self.items.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{width}"{ds}{cp}/>')
        return self

    def param(self, fx, fy, t0, t1, n=400, closed=False):
        pts = [(self.X(fx(t0 + (t1 - t0) * i / n)), self.Y(fy(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]
        return self.polyline(pts, closed=closed)

    def shade(self, f, a, b, g: Callable | float = 0.0, n=200, fill=GREY):
        """Shade the region between y = f(x) and y = g(x) (default the x-axis) for a <= x <= b."""
        gf = g if callable(g) else (lambda x, c=g: c)
        top = [(self.X(a + (b - a) * i / n), self.Y(f(a + (b - a) * i / n))) for i in range(n + 1)]
        bot = [(self.X(b - (b - a) * i / n), self.Y(gf(b - (b - a) * i / n))) for i in range(n + 1)]
        self.items.insert(0, '')  # keep shading under the lines
        p = ' '.join(f'{_f(x)},{_f(y)}' for x, y in top + bot)
        self.items[0] = f'<polygon points="{p}" fill="{fill}" stroke="none"/>'
        return self

    def asymptote(self, x=None, y=None, label_text=None, pos='ne'):
        """Dashed asymptote x = c or y = c across the window."""
        if x is not None:
            self.line(self.X(x), self.Y(self.ymin), self.X(x), self.Y(self.ymax), dash=True)
            if label_text:
                self.label_at(self.X(x), self.Y(self.ymax), label_text, pos=pos)
        if y is not None:
            self.line(self.X(self.xmin), self.Y(y), self.X(self.xmax), self.Y(y), dash=True)
            if label_text:
                self.label_at(self.X(self.xmax), self.Y(y), label_text, pos=pos)
        return self

    def tangent(self, f, x0, half_length=1.5, dash=False, h=1e-5):
        """Tangent to y = f(x) at x0, drawn for x0 +- half_length (data units in x)."""
        m = (f(x0 + h) - f(x0 - h)) / (2 * h)
        y0 = f(x0)
        return self.seg(x0 - half_length, y0 - m * half_length, x0 + half_length, y0 + m * half_length, dash=dash)

    def seg(self, x1, y1, x2, y2, dash=False, width=SW):
        return self.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), dash=dash, width=width)

    def vline(self, x, y1=None, y2=0.0, dash=True):
        """Vertical line from (x, y2) to (x, y1) (default to the axis)."""
        return self.seg(x, y2, x, self.ymax if y1 is None else y1, dash=dash)

    def hline(self, y, x1=None, x2=0.0, dash=True):
        return self.seg(x2, y, self.xmax if x1 is None else x1, y, dash=dash)

    def point(self, x, y, text=None, pos='ne', dot=False, gap=4):
        """Label a point (optionally with a dot)."""
        if dot:
            self.dot(self.X(x), self.Y(y))
        if text:
            self.label_at(self.X(x), self.Y(y), text, pos=pos, gap=gap)
        return self

    def tag(self, x, y, text, anchor='start', mode='auto'):
        """Free text at a data position, e.g. the curve name 'y = f(x)'."""
        return self.text(self.X(x), self.Y(y), text, anchor=anchor, mode=mode)


def _num(v):
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v))).replace('-', '−')
    return f'{v:g}'.replace('-', '−')


# ---------------------------------------------------------------------------
# Geometry
# ---------------------------------------------------------------------------
def _fit(points, width, height, pad=22):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    sx = (width - 2 * pad) / max(1e-9, max(xs) - min(xs))
    sy = (height - 2 * pad) / max(1e-9, max(ys) - min(ys))
    s = min(sx, sy)
    w = (max(xs) - min(xs)) * s + 2 * pad
    h = (max(ys) - min(ys)) * s + 2 * pad
    tr = lambda p: (pad + (p[0] - min(xs)) * s, pad + (max(ys) - p[1]) * s)
    return tr, w, h, s


def _outward(p, centroid, d):
    vx, vy = p[0] - centroid[0], p[1] - centroid[1]
    n = math.hypot(vx, vy) or 1
    return p[0] + d * vx / n, p[1] + d * vy / n


def triangle(A, B, C, names=('A', 'B', 'C'), sides=(None, None, None), angles=(None, None, None),
             arcs=(False, False, False), right=(False, False, False), width=240, height=170, dots=False):
    """Triangle with vertices A, B, C given in data coordinates (y up).

    sides: labels for BC, CA, AB (a, b, c), e.g. ('7 cm', None, 'x cm').
    angles: labels inside the angles at A, B, C, e.g. ('θ', None, '40°').
    arcs: draw an angle arc at A/B/C; right: draw a right-angle mark.
    """
    tr, w, h, s = _fit([A, B, C], width, height)
    P = [tr(A), tr(B), tr(C)]
    fig = Figure(w, h)
    fig.polyline(P, closed=True)
    cen = (sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3)
    for p, n in zip(P, names):
        if n:
            q = _outward(p, cen, 11)
            fig.text(q[0], q[1], n)
        if dots:
            fig.dot(*p)
    pairs = [(1, 2), (2, 0), (0, 1)]
    for (i, j), lab in zip(pairs, sides):
        if lab:
            mx, my = (P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2
            dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
            n = math.hypot(dx, dy)
            nx, ny = -dy / n, dx / n
            if (mx + nx - cen[0]) ** 2 + (my + ny - cen[1]) ** 2 < (mx - cen[0]) ** 2 + (my - cen[1]) ** 2:
                nx, ny = -nx, -ny
            off = 11 + 2.6 * len(lab) * abs(nx)
            fig.text(mx + nx * off, my + ny * off, lab)
    for k in range(3):
        p, q, r = P[k], P[(k + 1) % 3], P[(k + 2) % 3]
        a1 = math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0]))
        a2 = math.degrees(math.atan2(-(r[1] - p[1]), r[0] - p[0]))
        if (a2 - a1) % 360 > 180:
            a1, a2 = a2, a1
        if right[k]:
            fig.right_angle(p[0], p[1], a1, size=8)
        elif arcs[k] or angles[k]:
            if arcs[k] or angles[k]:
                fig.arc(p[0], p[1], 14, a1, a2)
        if angles[k]:
            mid = math.radians(a1 + ((a2 - a1) % 360) / 2)
            fig.text(p[0] + 25 * math.cos(mid), p[1] - 25 * math.sin(mid), angles[k])
    return fig.svg()


def circle_diagram(r=1.0, centre_label='C', points: dict | None = None, chords=(), tangents=(), radii=(), size=200,
                   show_centre=True, axes=False, centre=(0, 0)):
    """Circle with labelled points on it (given by angle in degrees), chords, radii and tangents.

    points: {'A': 30, 'B': 150}; chords: [('A', 'B')]; radii: ['A']; tangents: [('A', 1.2)] (half-length in radii).
    """
    points = points or {}
    span = r * 2.6
    g = Graph(centre[0] - span / 2, centre[0] + span / 2, centre[1] - span / 2, centre[1] + span / 2,
              width=size, height=size, equal=True, margin=(10, 10, 10, 10))
    if axes:
        g.axes()
    g.param(lambda t: centre[0] + r * math.cos(t), lambda t: centre[1] + r * math.sin(t), 0, 2 * math.pi, closed=True)
    pos = {k: (centre[0] + r * math.cos(math.radians(a)), centre[1] + r * math.sin(math.radians(a))) for k, a in points.items()}
    if show_centre:
        g.point(centre[0], centre[1], centre_label, pos='s', dot=True)
    for k, a in points.items():
        x, y = pos[k]
        compass = ['e', 'ne', 'n', 'nw', 'w', 'sw', 's', 'se'][int(((a % 360) + 22.5) // 45) % 8]
        g.point(x, y, k, pos=compass, dot=False)
    for a, b in chords:
        g.seg(*pos[a], *pos[b])
    for a in radii:
        g.seg(centre[0], centre[1], *pos[a])
    for a, hl in tangents:
        ang = math.radians(points[a])
        tx, ty = -math.sin(ang), math.cos(ang)
        x, y = pos[a]
        g.seg(x - hl * r * tx, y - hl * r * ty, x + hl * r * tx, y + hl * r * ty)
    return g.svg()


def sector(radius_label='r', angle_label='θ', angle_deg=60, start_deg=0, names=('O', 'A', 'B'), size=180,
           shade=False, segment=False, chord=False, rad_labels=True):
    """Sector OAB of a circle; optional shading of the sector or of the segment."""
    a0, a1 = math.radians(start_deg), math.radians(start_deg + angle_deg)
    pts = [(0, 0), (math.cos(a0), math.sin(a0)), (math.cos(a1), math.sin(a1))]
    arc = [(math.cos(a0 + (a1 - a0) * i / 60), math.sin(a0 + (a1 - a0) * i / 60)) for i in range(61)]
    tr, w, h, s = _fit(pts + arc, size, size, pad=24)
    fig = Figure(w, h)
    O, A, B = tr(pts[0]), tr(pts[1]), tr(pts[2])
    arcp = [tr(p) for p in arc]
    if shade:
        fig.polygon_fill([O] + arcp)
    if segment:
        fig.polygon_fill(arcp)
    fig.line(*O, *A).line(*O, *B).polyline(arcp)
    if chord or segment:
        fig.line(*A, *B)
    cen = ((O[0] + A[0] + B[0]) / 3, (O[1] + A[1] + B[1]) / 3)
    for p, n in zip((O, A, B), names):
        q = _outward(p, cen, 10)
        fig.text(q[0], q[1], n)
    fig.arc(O[0], O[1], 16, start_deg, start_deg + angle_deg)
    mid = math.radians(start_deg + angle_deg / 2)
    fig.text(O[0] + 28 * math.cos(mid), O[1] - 28 * math.sin(mid), angle_label)
    if rad_labels and radius_label:
        mx, my = (O[0] + A[0]) / 2, (O[1] + A[1]) / 2
        fig.text(mx + 9 * math.sin(a0), my + 9 * math.cos(a0) + 2, radius_label)
    return fig.svg()


# ---------------------------------------------------------------------------
# Vectors
# ---------------------------------------------------------------------------
def vector_grid(vectors: Sequence[tuple], xmin=-1, xmax=6, ymin=-1, ymax=5, unit=24, grid=True, axes=False, points=None):
    """Vectors drawn as arrows on a square grid.

    vectors: [(x1, y1, x2, y2, 'label', 'pos')]; points: [(x, y, 'A', 'ne')].
    """
    g = Graph(xmin, xmax, ymin, ymax, width=(xmax - xmin) * unit, height=(ymax - ymin) * unit, margin=(8, 8, 8, 8))
    if grid:
        g.grid(1, 1, color='#9a9a9a', width=0.4)
    if axes:
        g.axes()
    for v in vectors:
        x1, y1, x2, y2 = v[:4]
        g.arrow(g.X(x1), g.Y(y1), g.X(x2), g.Y(y2), mid=True, width=1.0)
        if len(v) > 4 and v[4]:
            pos = v[5] if len(v) > 5 else 'n'
            g.label_at((g.X(x1) + g.X(x2)) / 2, (g.Y(y1) + g.Y(y2)) / 2, v[4], pos=pos, gap=6)
    for p in points or []:
        g.point(p[0], p[1], p[2], pos=p[3] if len(p) > 3 else 'ne', dot=True)
    return g.svg()


def vector_triangle(O=(0, 0), A=(4, 1), B=(1.5, 3), names=('O', 'A', 'B'), labels=('**a**', '**b**', None), width=220, height=160):
    """Triangle OAB with arrows O->A (label a), O->B (label b) and optionally A->B."""
    tr, w, h, s = _fit([O, A, B], width, height)
    fig = Figure(w, h)
    P = [tr(O), tr(A), tr(B)]
    fig.arrow(*P[0], *P[1], mid=True).arrow(*P[0], *P[2], mid=True)
    if labels[2] is not None:
        fig.arrow(*P[1], *P[2], mid=True)
    else:
        fig.line(*P[1], *P[2])
    cen = (sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3)
    for p, n in zip(P, names):
        q = _outward(p, cen, 10)
        fig.text(q[0], q[1], n)
    for (i, j), lab in zip([(0, 1), (0, 2), (1, 2)], labels):
        if lab:
            m = ((P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2)
            q = _outward(m, cen, 11)
            fig.text(q[0], q[1], lab)
    return fig.svg()


def parallelogram(base=4.0, side=2.5, angle_deg=60, names=('A', 'B', 'C', 'D'), sides=(None, None, None, None),
                  angle_label=None, diagonals=(), width=240, height=150, arrows=False):
    """Parallelogram ABCD (A bottom-left, anticlockwise).  sides labels for AB, BC, CD, DA."""
    a = math.radians(angle_deg)
    A, B = (0, 0), (base, 0)
    D = (side * math.cos(a), side * math.sin(a))
    C = (B[0] + D[0], D[1])
    tr, w, h, s = _fit([A, B, C, D], width, height)
    P = [tr(A), tr(B), tr(C), tr(D)]
    fig = Figure(w, h)
    if arrows:
        for i in range(4):
            fig.arrow(*P[i], *P[(i + 1) % 4], mid=True)
    else:
        fig.polyline(P, closed=True)
    cen = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
    for p, n in zip(P, names):
        q = _outward(p, cen, 10)
        fig.text(q[0], q[1], n)
    for i, lab in enumerate(sides):
        if lab:
            m = ((P[i][0] + P[(i + 1) % 4][0]) / 2, (P[i][1] + P[(i + 1) % 4][1]) / 2)
            q = _outward(m, cen, 11)
            fig.text(q[0], q[1], lab)
    for d in diagonals:
        i, j = names.index(d[0]), names.index(d[1])
        fig.line(*P[i], *P[j], dash=False)
    if angle_label:
        fig.arc(P[0][0], P[0][1], 14, 0, angle_deg)
        mid = math.radians(angle_deg / 2)
        fig.text(P[0][0] + 26 * math.cos(mid), P[0][1] - 26 * math.sin(mid), angle_label)
    return fig.svg()


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
def _axes_box(g: Graph, xlabel, ylabel, xticks, yticks, grid=None):
    if grid:
        g.grid(*grid, color='#a8a8a8', width=0.35)
    g.line(g.X(g.xmin), g.Y(g.ymin), g.X(g.xmax), g.Y(g.ymin))
    g.line(g.X(g.xmin), g.Y(g.ymin), g.X(g.xmin), g.Y(g.ymax))
    for x in xticks:
        g.line(g.X(x), g.Y(g.ymin), g.X(x), g.Y(g.ymin) + 3)
        g.text(g.X(x), g.Y(g.ymin) + 12, _num(x))
    for y in yticks:
        g.line(g.X(g.xmin) - 3, g.Y(y), g.X(g.xmin), g.Y(y))
        g.text(g.X(g.xmin) - 5, g.Y(y), _num(y), anchor='end')
    if xlabel:
        g.text((g.X(g.xmin) + g.X(g.xmax)) / 2, g.Y(g.ymin) + 28, xlabel, mode='rm')
    if ylabel:
        x, y = g.X(g.xmin) - 32, (g.Y(g.ymin) + g.Y(g.ymax)) / 2
        g.raw(f'<text x="{_f(x)}" y="{_f(y)}" text-anchor="middle" transform="rotate(-90 {_f(x)} {_f(y)})">{label(ylabel, "rm")}</text>')


def histogram(boundaries: Sequence[float], heights: Sequence[float], xlabel='', ylabel='Frequency density',
              xticks=None, yticks=None, width=300, height=190, grid=None, ymax=None):
    """Histogram from class boundaries and frequency densities (bars touch)."""
    ymax = ymax or max(heights) * 1.15
    g = Graph(boundaries[0], boundaries[-1], 0, ymax, width=width, height=height, margin=(10, 14, 36, 44))
    _axes_box(g, xlabel, ylabel, xticks if xticks is not None else boundaries,
              yticks if yticks is not None else _nice_ticks(0, ymax), grid)
    for a, b, h in zip(boundaries, boundaries[1:], heights):
        g.rect(g.X(a), g.Y(h), g.X(b) - g.X(a), g.Y(0) - g.Y(h))
    return g.svg()


def _nice_ticks(a, b, n=5):
    raw = (b - a) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=raw)
    t = math.ceil(a / step) * step
    out = []
    while t <= b + 1e-9:
        out.append(round(t, 10))
        t += step
    return out


def box_plot(plots: Sequence[tuple], lo, hi, ticks=None, xlabel='', width=300, row=34, names=None, outliers=None):
    """One or more box plots on a common scale.  plots: [(min, q1, median, q3, max)].
    outliers: [[x, ...], ...] drawn as crosses."""
    n = len(plots)
    g = Graph(lo, hi, 0, n, width=width, height=row * n, margin=(6, 14, 42 if xlabel else 26, 60 if names else 14))
    ticks = ticks if ticks is not None else _nice_ticks(lo, hi, 8)
    base = g.Y(0) + 4
    g.line(g.X(lo), base, g.X(hi), base)
    for t in ticks:
        g.line(g.X(t), base, g.X(t), base + 3)
        g.text(g.X(t), base + 12, _num(t))
    if xlabel:
        g.text((g.X(lo) + g.X(hi)) / 2, base + 26, xlabel, mode='rm')
    for i, (mn, q1, md, q3, mx) in enumerate(plots):
        yc = g.Y(n - i - 0.5)
        hh = row * 0.32
        g.rect(g.X(q1), yc - hh, g.X(q3) - g.X(q1), 2 * hh)
        g.line(g.X(md), yc - hh, g.X(md), yc + hh)
        g.line(g.X(mn), yc, g.X(q1), yc).line(g.X(q3), yc, g.X(mx), yc)
        g.line(g.X(mn), yc - hh / 2, g.X(mn), yc + hh / 2).line(g.X(mx), yc - hh / 2, g.X(mx), yc + hh / 2)
        if names:
            g.text(g.X(lo) - 8, yc, names[i], anchor='end', mode='rm')
        for x in (outliers[i] if outliers else []):
            g.line(g.X(x) - 3, yc - 3, g.X(x) + 3, yc + 3).line(g.X(x) - 3, yc + 3, g.X(x) + 3, yc - 3)
    return g.svg()


def cumulative_frequency(points: Sequence[tuple], xlabel='', ylabel='Cumulative frequency', xticks=None, yticks=None,
                         width=300, height=200, grid=None, smooth=True, xmin=None, ymax=None):
    """Cumulative frequency curve through (upper boundary, cf) points."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    ymax = ymax or max(ys) * 1.08
    g = Graph(xmin if xmin is not None else xs[0], xs[-1], 0, ymax, width=width, height=height, margin=(10, 14, 36, 44))
    _axes_box(g, xlabel, ylabel, xticks if xticks is not None else xs, yticks if yticks is not None else _nice_ticks(0, ymax), grid)
    P = [g.P(x, y) for x, y in points]
    if smooth and len(P) > 2:
        d = f'M{_f(P[0][0])},{_f(P[0][1])}'
        for i in range(len(P) - 1):
            p0 = P[i - 1] if i else P[i]
            p1, p2 = P[i], P[i + 1]
            p3 = P[i + 2] if i + 2 < len(P) else P[i + 1]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += f' C{_f(c1[0])},{_f(c1[1])} {_f(c2[0])},{_f(c2[1])} {_f(p2[0])},{_f(p2[1])}'
        g.path(d)
    else:
        g.polyline(P)
    for p in P:
        g.line(p[0] - 2.5, p[1] - 2.5, p[0] + 2.5, p[1] + 2.5).line(p[0] - 2.5, p[1] + 2.5, p[0] + 2.5, p[1] - 2.5)
    return g.svg()


def scatter(points: Sequence[tuple], xlabel='', ylabel='', xlim=None, ylim=None, xticks=None, yticks=None,
            width=280, height=200, grid=None, line=None, marker='x'):
    """Scatter diagram; line=(m, c) adds y = mx + c across the window."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    x0, x1 = xlim or (min(xs), max(xs))
    y0, y1 = ylim or (min(ys), max(ys))
    g = Graph(x0, x1, y0, y1, width=width, height=height, margin=(10, 14, 36, 44))
    _axes_box(g, xlabel, ylabel, xticks if xticks is not None else _nice_ticks(x0, x1), yticks if yticks is not None else _nice_ticks(y0, y1), grid)
    for x, y in points:
        X, Y = g.P(x, y)
        if marker == 'x':
            g.line(X - 2.5, Y - 2.5, X + 2.5, Y + 2.5).line(X - 2.5, Y + 2.5, X + 2.5, Y - 2.5)
        else:
            g.dot(X, Y, 1.8)
    if line:
        m, c = line
        g.curve(lambda x: m * x + c)
    return g.svg()


def bar_chart(categories: Sequence[str], values: Sequence[float], xlabel='', ylabel='Frequency', yticks=None,
              width=280, height=180, grid=None, bar=0.6, vertical_line=False):
    """Bar chart (gaps between bars), or a vertical line graph if vertical_line=True (discrete distributions)."""
    n = len(categories)
    ymax = max(values) * 1.15
    g = Graph(0, n, 0, ymax, width=width, height=height, margin=(10, 14, 36, 44))
    _axes_box(g, xlabel, ylabel, [], yticks if yticks is not None else _nice_ticks(0, ymax), grid)
    for i, (c, v) in enumerate(zip(categories, values)):
        if vertical_line:
            g.line(g.X(i + 0.5), g.Y(0), g.X(i + 0.5), g.Y(v), width=1.5)
        else:
            g.rect(g.X(i + 0.5 - bar / 2), g.Y(v), g.X(bar) - g.X(0), g.Y(0) - g.Y(v))
        g.text(g.X(i + 0.5), g.Y(0) + 12, str(c), mode='rm')
    return g.svg()


def line_chart(xs, ys, xlabel='', ylabel='', xticks=None, yticks=None, width=300, height=180, grid=None, ylim=None, markers=True):
    """Time-series style line chart with point markers."""
    y0, y1 = ylim or (min(0, min(ys)), max(ys) * 1.1)
    g = Graph(min(xs), max(xs), y0, y1, width=width, height=height, margin=(10, 14, 36, 44))
    _axes_box(g, xlabel, ylabel, xticks if xticks is not None else xs, yticks if yticks is not None else _nice_ticks(y0, y1), grid)
    P = [g.P(x, y) for x, y in zip(xs, ys)]
    g.polyline(P)
    if markers:
        for p in P:
            g.line(p[0] - 2.5, p[1] - 2.5, p[0] + 2.5, p[1] + 2.5).line(p[0] - 2.5, p[1] + 2.5, p[0] + 2.5, p[1] - 2.5)
    return g.svg()


def tree_diagram(tree: list, level_gap=95, leaf_gap=26, prob_mode='auto', width=None):
    """Probability tree.  tree = [(label, prob, children), ...] where children is a list of the
    same shape (or []).  Outcome labels go at branch ends, probabilities beside each branch.
    Probabilities may be strings such as '0.3', 'p', '1 - p' (rendered with OCR label rules).
    """
    def depth(nodes):
        return 1 + max((depth(ch) for _, _, ch in nodes if ch), default=0)

    cnt = [0]
    centres = {}

    def centre_pass(nodes):
        ys = []
        for _, _, ch in nodes:
            if ch:
                y = centre_pass(ch)
            else:
                y = 6 + leaf_gap * (cnt[0] + 0.5)
                cnt[0] += 1
            ys.append(y)
        centres[id(nodes)] = ys
        return sum(ys) / len(ys)

    root_y = centre_pass(tree)
    W = width or (depth(tree) * level_gap + 30)
    H = cnt[0] * leaf_gap + 12
    fig = Figure(W, H)

    def draw(nodes, x0, y0):
        for (lab, p, ch), yc in zip(nodes, centres[id(nodes)]):
            x1 = x0 + level_gap - 24
            fig.line(x0 + 2, y0, x1, yc)
            fig.text(x1 + 5, yc, str(lab), anchor='start')
            if p is not None:
                mx, my = (x0 + x1) / 2, (y0 + yc) / 2
                off = -9 if yc < y0 - 1 else 12 if yc > y0 + 1 else -9
                fig.text(mx - 2, my + off, str(p), mode=prob_mode)
            if ch:
                draw(ch, x1 + 24, yc)

    draw(tree, 0, root_y)
    return fig.svg()


def venn(sets=('A', 'B'), regions: dict | None = None, universal='ξ', width=260, height=170, shade=()):
    """Venn diagram for 2 or 3 sets inside a rectangle.

    regions: values/labels by region key: for 2 sets 'A', 'B', 'AB', 'out'; for 3 sets
    'A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC', 'out'.  shade: region keys to shade (2 sets only: 'A','B','AB').
    """
    regions = regions or {}
    fig = Figure(width, height)
    fig.rect(1, 1, width - 2, height - 2)
    fig.text(12, 14, universal)
    if len(sets) == 2:
        r = height * 0.33
        c1 = (width / 2 - r * 0.55, height / 2 + 4)
        c2 = (width / 2 + r * 0.55, height / 2 + 4)
        if shade:
            cid = f'v{id(fig)}'
            fig._defs[cid] = f'<clipPath id="{cid}"><circle cx="{_f(c2[0])}" cy="{_f(c2[1])}" r="{_f(r)}"/></clipPath>'
            if 'AB' in shade:
                fig.raw(f'<circle cx="{_f(c1[0])}" cy="{_f(c1[1])}" r="{_f(r)}" fill="{GREY}" clip-path="url(#{cid})"/>')
        fig.circle(*c1, r).circle(*c2, r)
        fig.text(c1[0] - r * 0.75, c1[1] - r * 0.95, sets[0])
        fig.text(c2[0] + r * 0.75, c2[1] - r * 0.95, sets[1])
        spots = {'A': (c1[0] - r * 0.5, c1[1]), 'B': (c2[0] + r * 0.5, c2[1]), 'AB': ((c1[0] + c2[0]) / 2, c1[1]),
                 'out': (width - 22, height - 14)}
    else:
        r = height * 0.27
        cx, cy = width / 2, height / 2 + 6
        c1 = (cx - r * 0.6, cy - r * 0.35)
        c2 = (cx + r * 0.6, cy - r * 0.35)
        c3 = (cx, cy + r * 0.62)
        fig.circle(*c1, r).circle(*c2, r).circle(*c3, r)
        fig.text(c1[0] - r * 0.9, c1[1] - r * 0.8, sets[0])
        fig.text(c2[0] + r * 0.9, c2[1] - r * 0.8, sets[1])
        fig.text(c3[0] + r * 1.05, c3[1] + r * 0.6, sets[2])
        spots = {'A': (c1[0] - r * 0.45, c1[1] - r * 0.15), 'B': (c2[0] + r * 0.45, c2[1] - r * 0.15),
                 'C': (c3[0], c3[1] + r * 0.5), 'AB': (cx, c1[1] - r * 0.35), 'AC': (cx - r * 0.55, cy + r * 0.25),
                 'BC': (cx + r * 0.55, cy + r * 0.25), 'ABC': (cx, cy - r * 0.02), 'out': (width - 22, height - 14)}
    for k, v in regions.items():
        if k in spots:
            fig.text(*spots[k], str(v), mode='auto')
    return fig.svg()


def frequency_table(headers: Sequence[str], rows: Sequence[Sequence], horizontal=False, widths=None):
    """Return a paper-JSON table block: {"table": {...}} (not SVG).

    horizontal=True gives the OCR two-row layout  | Score x | 1 | 2 | ... |  /  | Frequency f | ... |.
    Variables in headers can use $..$ markup, e.g. 'Score $x$'.
    """
    if horizontal:
        rows_out = [[headers[0]] + [str(c) for c in rows[0]], [headers[1]] + [str(c) for c in rows[1]]]
        return {'table': {'rows': rows_out, 'header_rows': 0, 'header_cols': 1, 'first_col_align': 'left',
                          'widths': widths}}
    return {'table': {'rows': [list(headers)] + [[str(c) for c in r] for r in rows], 'header_rows': 1,
                      'widths': widths}}


# ---------------------------------------------------------------------------
# Mechanics
# ---------------------------------------------------------------------------
def particle(forces: Sequence[tuple] = (), name='P', size=180, mass_label=None, r=4):
    """A particle (dot) with force arrows radiating from it.

    forces: [(angle_deg, length, 'label')] with angle measured anticlockwise from the +x direction.
    """
    fig = Figure(size, size)
    cx, cy = size / 2, size / 2
    fig.dot(cx, cy, r)
    for ang, length, lab in forces:
        a = math.radians(ang)
        x2, y2 = cx + length * math.cos(a), cy - length * math.sin(a)
        fig.arrow(cx + r * math.cos(a), cy - r * math.sin(a), x2, y2)
        if lab:
            fig.text(cx + (length + 13) * math.cos(a), cy - (length + 11) * math.sin(a), lab)
    if name:
        fig.text(cx - 11, cy + 12, name)
    if mass_label:
        fig.text(cx + 14, cy + 13, mass_label)
    return fig.svg()


def force_diagram(forces: Sequence[tuple], body='dot', size=200, angles: Sequence[tuple] = (), name=None):
    """General force diagram: forces [(angle_deg, length, label)], angle marks [(from_deg, to_deg, 'θ')]
    drawn at the body; body 'dot' or 'box'."""
    fig = Figure(size, size)
    cx, cy = size / 2, size / 2
    if body == 'box':
        fig.rect(cx - 14, cy - 10, 28, 20)
    else:
        fig.dot(cx, cy, 3.5)
    for ang, length, lab in forces:
        a = math.radians(ang)
        fig.arrow(cx, cy, cx + length * math.cos(a), cy - length * math.sin(a))
        if lab:
            fig.text(cx + (length + 13) * math.cos(a), cy - (length + 11) * math.sin(a), lab)
    for a1, a2, lab in angles:
        fig.arc(cx, cy, 22, a1, a2)
        mid = math.radians((a1 + a2) / 2)
        fig.text(cx + 34 * math.cos(mid), cy - 34 * math.sin(mid), lab)
    for a1, a2 in []:
        pass
    if name:
        fig.text(cx - 12, cy + 14, name)
    return fig.svg()


def block_on_surface(forces: Sequence[tuple] = (), name='A', mass_label=None, width=260, height=130, rough=False,
                     block_w=46, block_h=30, surface_label=None):
    """Block on a horizontal surface with forces.  forces: [(angle_deg, length, 'label', 'at')],
    at = 'centre' | 'left' | 'right' | 'top' | 'bottom' (point of application)."""
    fig = Figure(width, height)
    gy = height * 0.62
    fig.line(10, gy, width - 10, gy)
    if rough:
        for x in range(14, int(width - 10), 9):
            fig.line(x, gy, x - 6, gy + 6, width=0.5)
    bx, by = width / 2 - block_w / 2, gy - block_h
    fig.rect(bx, by, block_w, block_h)
    if name:
        fig.text(width / 2, by + block_h / 2, name)
    if mass_label:
        fig.text(width / 2, gy + 14, mass_label)
    pts = {'centre': (width / 2, by + block_h / 2), 'left': (bx, by + block_h / 2), 'right': (bx + block_w, by + block_h / 2),
           'top': (width / 2, by), 'bottom': (width / 2, gy)}
    for f in forces:
        ang, length, lab = f[:3]
        at = f[3] if len(f) > 3 else None
        a = math.radians(ang)
        if at is None:
            at = 'right' if -60 < ang < 60 else 'left' if 120 < ang % 360 < 240 else 'top' if 60 <= ang <= 120 else 'bottom'
        x0, y0 = pts[at]
        if at in ('left', 'bottom') and (90 < ang % 360 < 270 or at == 'bottom'):
            # pulling away from the block
            pass
        x1, y1 = x0 + length * math.cos(a), y0 - length * math.sin(a)
        fig.arrow(x0, y0, x1, y1)
        if lab:
            fig.text(x0 + (length + 13) * math.cos(a), y0 - (length + 10) * math.sin(a), lab)
    if surface_label:
        fig.text(width - 40, gy + 14, surface_label, mode='rm')
    return fig.svg()


def pulley_table(name_table='A', name_hanging='B', mass_table=None, mass_hanging=None, width=300, height=190,
                 table_label=None, show_forces=False, height_label=None, block_label_inside=True):
    """Particle/block A on a horizontal table, string over a smooth pulley at the table edge, particle B
    hanging freely.  height_label e.g. '0.8 m' draws B's height above the floor."""
    fig = Figure(width, height)
    ty = 62                        # table top
    tx1 = width * 0.68             # table edge
    fig.line(8, ty, tx1, ty)
    fig.line(tx1, ty, tx1, height - 8)
    if height_label:
        fig.line(8, height - 8, width - 8, height - 8)
    # pulley: circle touching the table-top line, centred just beyond the edge
    pr = 9
    pc = (tx1 + pr + 1, ty - pr)
    fig.circle(*pc, pr)
    fig.line(tx1, ty, pc[0], pc[1], width=SW)  # bracket
    # block on table
    bw, bh = 40, 26
    bx = tx1 * 0.38
    fig.rect(bx, ty - bh, bw, bh)
    sy = ty - pr * 2 + 0.0  # string height = top of pulley
    fig.line(bx + bw, pc[1] - pr, pc[0], pc[1] - pr)
    # hanging particle
    hx = pc[0] + pr
    hy = ty + 60
    fig.line(hx, pc[1], hx, hy - 5)
    fig.dot(hx, hy, 5)
    if block_label_inside:
        fig.text(bx + bw / 2, ty - bh / 2, name_table)
    else:
        fig.text(bx + bw / 2, ty - bh - 9, name_table)
    fig.text(hx + 10, hy - 10, name_hanging, anchor='start')
    if mass_table:
        fig.text(bx + bw / 2, ty - bh - 10 if block_label_inside else ty - bh - 22, mass_table)
    if mass_hanging:
        fig.text(hx + 10, hy + 12, mass_hanging, anchor='start')
    if height_label:
        ax = hx + 58
        fig.line(hx + 7, hy, ax + 6, hy, dash=True)
        fig.arrow(ax, hy, ax, height - 8, both=True, size=6)
        fig.text(ax + 6, (hy + height - 8) / 2 + 2, height_label, anchor='start')
    if table_label:
        fig.text(tx1 / 2, ty + 14, table_label, mode='rm')
    if show_forces:
        fig.arrow(bx + bw / 2, ty - bh, bx + bw / 2, ty - bh - 26)
        fig.arrow(hx, hy + 5, hx, hy + 34)
    return fig.svg()


def pulley_hanging(left='P', right='Q', left_mass=None, right_mass=None, width=200, height=200, drop_label=None,
                   left_drop=110, right_drop=110):
    """Two particles hanging either side of a smooth fixed pulley (strings vertical)."""
    fig = Figure(width, height)
    cx, cy, r = width * 0.35, 30, 15
    fig.line(cx - 22, 6, cx + 22, 6)
    fig.line(cx, 6, cx, cy)
    fig.circle(cx, cy, r)
    xl, xr = cx - r, cx + r
    yl, yr = cy + left_drop, cy + right_drop
    fig.line(xl, cy, xl, yl - 5).line(xr, cy, xr, yr - 5)
    fig.dot(xl, yl, 5).dot(xr, yr, 5)
    fig.text(xl - 12, yl - 10, left)
    fig.text(xr + 12, yr - 10, right)
    if left_mass:
        fig.text(xl - 6, yl + 15, left_mass, anchor='end')
    if right_mass:
        fig.text(xr + 6, yr + 15, right_mass, anchor='start')
    if drop_label:
        fy = height - 8
        fig.line(8, fy, width - 8, fy)
        x = xr + 34
        fig.arrow(x, max(yl, yr), x, fy, both=True, size=6)
        fig.text(x + 5, (max(yl, yr) + fy) / 2, drop_label, anchor='start')
    return fig.svg()


def vt_graph(points: Sequence[tuple], t_labels: dict | None = None, v_labels: dict | None = None, width=300,
             height=170, tmax=None, vmax=None, vmin=None, dashed_guides=True, xlabel='t', ylabel='v', unit_t='', unit_v='',
             shade=False):
    """Velocity-time (or speed-time) graph: polyline through (t, v) points from the origin.

    t_labels {t: 'T'} label times on the t-axis, v_labels {v: 'V'} on the v-axis; numbers are fine too.
    Dashed guide lines are drawn from labelled points to the axes.  Use vmin < 0 for motion in both directions.
    """
    ts = [p[0] for p in points]
    vs = [p[1] for p in points]
    tmax = tmax or max(ts) * 1.08
    vmax = vmax or max(max(vs) * 1.18, 1)
    vmin = vmin if vmin is not None else min(0, min(vs) * 1.18)
    g = Graph(0, tmax, vmin, vmax, width=width, height=height, margin=(26, 40, 18, 30))
    if shade:
        poly = [g.P(t, v) for t, v in points] + [g.P(points[-1][0], 0), g.P(points[0][0], 0)]
        g.polygon_fill(poly)
    g.axes(xlabel=xlabel + (f' ({unit_t})' if unit_t else ''), ylabel=ylabel + (f' ({unit_v})' if unit_v else ''), origin='O')
    g.polyline([g.P(t, v) for t, v in points])
    for t, labt in (t_labels or {}).items():
        v_at = _interp(points, t)
        if dashed_guides and abs(v_at) > 1e-9:
            g.seg(t, 0, t, v_at, dash=True)
        g.text(g.X(t), g.Y(0) + 12 if v_at >= 0 else g.Y(0) - 10, str(labt))
    for v, labv in (v_labels or {}).items():
        t_at = next((t for t, vv in points if abs(vv - v) < 1e-9), None)
        if dashed_guides and t_at:
            g.seg(0, v, t_at, v, dash=True)
        g.text(g.X(0) - 5, g.Y(v), str(labv), anchor='end')
    return g.svg()


def _interp(points, t):
    for (t1, v1), (t2, v2) in zip(points, points[1:]):
        if t1 <= t <= t2:
            return v1 if t2 == t1 else v1 + (v2 - v1) * (t - t1) / (t2 - t1)
    return points[-1][1]


def lift(mass_label=None, person=False, forces: Sequence[tuple] = (), width=160, height=220, cable_label='T',
         box_label=None):
    """A lift (box) hanging from a vertical cable; optional box/person inside and labelled forces.
    forces: [('up'|'down', length, 'label')] drawn from the lift."""
    fig = Figure(width, height)
    lx, ly, lw, lh = width / 2 - 38, 60, 76, 100
    fig.line(width / 2, 4, width / 2, ly)
    if cable_label:
        fig.text(width / 2 + 10, 30, cable_label, anchor='start')
    fig.rect(lx, ly, lw, lh, width=1.0)
    if person:
        px, py = width / 2, ly + lh - 2
        fig.circle(px, py - 58, 7)
        fig.line(px, py - 51, px, py - 26).line(px, py - 26, px - 8, py).line(px, py - 26, px + 8, py)
        fig.line(px - 12, py - 44, px + 12, py - 44)
    elif box_label is not None:
        fig.rect(width / 2 - 16, ly + lh - 26, 32, 26)
        fig.text(width / 2, ly + lh - 13, box_label)
    if mass_label:
        fig.text(lx + lw + 6, ly + 14, mass_label, anchor='start')
    for d, length, lab in forces:
        if d == 'down':
            fig.arrow(width / 2, ly + lh, width / 2, ly + lh + length)
            fig.text(width / 2 + 10, ly + lh + length - 4, lab, anchor='start')
        else:
            fig.arrow(width / 2 + 24, ly, width / 2 + 24, ly - length)
            fig.text(width / 2 + 32, ly - length + 4, lab, anchor='start')
    return fig.svg()


def inclined_plane_free(angle_deg=30, name='P', forces: Sequence[tuple] = (), width=260, height=150, angle_label='θ'):
    """(Beyond AS mechanics, provided for completeness) particle on an inclined plane."""
    fig = Figure(width, height)
    a = math.radians(angle_deg)
    x0, y0 = 12, height - 12
    L = width - 30
    x1, y1 = x0 + L, y0
    x2, y2 = x1, y0 - L * math.tan(a)
    fig.polyline([(x0, y0), (x1, y1), (x2, y2)], closed=True)
    fig.arc(x0, y0, 26, 0, angle_deg)
    fig.text(x0 + 38 * math.cos(a / 2), y0 - 38 * math.sin(a / 2), angle_label)
    px, py = x0 + L * 0.55, y0 - L * 0.55 * math.tan(a)
    fig.dot(px - 3 * math.sin(a), py - 3 * math.cos(a), 4)
    fig.text(px - 14 * math.sin(a) - 8, py - 14 * math.cos(a) - 4, name)
    for ang, length, lab in forces:
        r = math.radians(ang)
        fig.arrow(px, py - 4, px + length * math.cos(r), py - 4 - length * math.sin(r))
        fig.text(px + (length + 12) * math.cos(r), py - 4 - (length + 10) * math.sin(r), lab)
    return fig.svg()


if __name__ == '__main__':
    import sys
    # quick demo: python3 svgkit.py outdir  -> writes a few sample SVGs
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    import os
    os.makedirs(out, exist_ok=True)
    g = Graph(-1.2, 3.6, -4, 5, width=230, height=190)
    g.shade(lambda x: x ** 3 - 3 * x ** 2 + 4 - 4, 0, 2)
    g.axes()
    g.curve(lambda x: x ** 3 - 3 * x ** 2)
    g.point(2, -4, 'P', pos='s')
    g.save(os.path.join(out, 'demo_curve.svg'))
    open(os.path.join(out, 'demo_pulley.svg'), 'w').write(pulley_table('A', 'B', '3 kg', '2 kg', height_label='0.8 m'))
    open(os.path.join(out, 'demo_vt.svg'), 'w').write(vt_graph([(0, 0), (4, 12), (10, 12), (14, 0)], {4: 4, 10: 10, 14: 14}, {12: 12}, unit_t='s', unit_v='m s^{-1}'))
    open(os.path.join(out, 'demo_triangle.svg'), 'w').write(triangle((0, 0), (6, 0), (2, 3.5), sides=('7 cm', '5 cm', '6 cm'), angles=('θ', None, None)))
    open(os.path.join(out, 'demo_hist.svg'), 'w').write(histogram([0, 10, 20, 40, 60], [1.2, 3.4, 2.1, 0.6], xlabel='Time (minutes)', grid=(5, 0.5)))
    open(os.path.join(out, 'demo_box.svg'), 'w').write(box_plot([(2, 5, 7, 9, 14), (3, 4, 6, 11, 13)], 0, 15, names=['Group A', 'Group B'], xlabel='Score'))
    open(os.path.join(out, 'demo_tree.svg'), 'w').write(tree_diagram([('R', '0.3', [('R', '0.2', []), ('B', '0.8', [])]), ('B', '0.7', [('R', '0.4', []), ('B', '0.6', [])])]))
    open(os.path.join(out, 'demo_venn.svg'), 'w').write(venn(('A', 'B', 'C'), {'A': 5, 'B': 7, 'C': 3, 'AB': 2, 'AC': 1, 'BC': 4, 'ABC': 'x', 'out': 6}))
    open(os.path.join(out, 'demo_block.svg'), 'w').write(block_on_surface([(0, 50, 'P N'), (180, 40, 'F N'), (90, 35, 'R N'), (-90, 35, '4g N')], rough=True))
    open(os.path.join(out, 'demo_lift.svg'), 'w').write(lift('500 kg', person=True, forces=[('down', 30, '500g N')]))
    open(os.path.join(out, 'demo_vectors.svg'), 'w').write(vector_grid([(0, 0, 3, 2, '**a**', 'nw'), (3, 2, 5, -0.5, '**b**', 'ne')], -1, 6, -2, 4))
    open(os.path.join(out, 'demo_sector.svg'), 'w').write(sector('6 cm', 'θ', 70, 10, segment=True))
    open(os.path.join(out, 'demo_hanging.svg'), 'w').write(pulley_hanging('P', 'Q', '3 kg', '2 kg', drop_label='4 m'))
    open(os.path.join(out, 'demo_circle.svg'), 'w').write(circle_diagram(1, 'C', {'A': 40, 'B': 160}, chords=[('A', 'B')], tangents=[('A', 1.0)], radii=['A']))
    open(os.path.join(out, 'demo_scatter.svg'), 'w').write(scatter([(1, 2), (2, 3.1), (3, 3.9), (4, 5.2), (5, 5.8)], 'Age (years)', 'Height (m)', line=(0.95, 1.1)))
    open(os.path.join(out, 'demo_cf.svg'), 'w').write(cumulative_frequency([(0, 0), (10, 8), (20, 30), (30, 52), (40, 58), (50, 60)], 'Mass (g)'))
    open(os.path.join(out, 'demo_bar.svg'), 'w').write(bar_chart(['0', '1', '2', '3'], [0.1, 0.4, 0.3, 0.2], ylabel='Probability', vertical_line=True))
    print('wrote demos to', out)

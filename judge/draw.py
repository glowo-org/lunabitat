"""Figures for problem pages (D-020): small SVG drawings made from a variant's numbers.

A problem's `figures.py` has one function per figure. It takes the variant's parameters (None where
there is no variant: the overview, or a problem without variants) and returns a drawing:

    from draw import Plane, Widget, row, fit

    def columns(p):
        f = Plane(x=(-1, 5), y=(-2, 4))
        f.grid(); f.axes()
        f.vector(p["a1"], color="blue", label="a_1")
        f.vector(p["a2"], color="orange", label="a_2")
        return f

A page shows it with a line of its own, `![An optional caption, $x$ allowed](figure:columns)`. The
judge draws every figure a page names and hands the SVG to the web with the page (`judge.py page`,
`judge.py list`); verify draws each one on every variant.

A function may also return a `Widget`: an interactive component of the web (D-018 A), with its
settings and a drawing to show until it starts. Its function is `name(p, lang="en")` and passes `lang` on,
`Widget(kind, config, fallback, lang)`, or a Vietnamese page gets English words; a kind that
`Widget.VIETNAMESE` has no words for needs its `labels` in the config, in that language. Drawings are plain
SVG, one line, no scripts.

Coordinates are those of the problem: `Plane(y_down=True)` draws a screen, with y growing downwards.
Labels are written like LaTeX lite: `a_1`, `x'`, `e_{12}`, `\\theta`; letters come out in italics.
Captions of `row` and `note` are words, with `$…$` for maths.

Helpers that keep figures readable on every variant: `fit(points, room)` picks a frame and a scale
that hold the points; `tick_step(scale)` a step for the numbers; `Plane.numbers()` writes coordinates
along the edges; `Plane.place(at, text, avoid)` picks a spot for a label clear of what is drawn and of
earlier labels (`f.label(at, text, colour, **f.place(at, text, avoid))`); `Plane.walk(runs)` draws a
combination step by step; `Plane.lattice(m1, m2, i, j)` the cells of the grid two arrows draw (`sheet`, `lattice` and `walk` take `start=`
for a grid or walk that starts elsewhere, and `walk` fractional runs);
`Plane.turn_arrow(centre, radius, start, end)` a curved arrow for the sense of a turn;
`Plane.right_angle(vertex, a, b)` a square mark that shrinks with short legs; `angle(..., clamp=True)`
keeps an arc within its arms; `polygon(..., clip=True)` cuts a shape at the frame (a band);
`Plane.line_abc((a, b, c))` the line a x + b y + c = 0; `Plane.sheet(u, v)` the grid two arrows draw across the whole plane, thinned where it would hatch;
`Space(..., fit=points)` cuts the frame to what is drawn; `Space.box_edges(o, a, b, c)` a box with its
hidden edges dashed; `Space.best_view(vectors, faces=[n])` a (turn, tilt) that shows arrows apart and off the axes, and
faces open, also for arrows in groups that start at several points, `best_view([[a, b], [c, d]])`, and with a
`score` of your own over a `View`; `Camera(at, axes, size)` the pyramid of what a camera sees, its points and edges there
before the drawing, and `Space.camera(cam)` draws it; in `Space`, `place(..., axes=True)` keeps a label off the axes and their names; `Space.line`
a whole line of space within the box; `Space.project` where a point falls; `row(between=["+", "="])`
a sign per gap. Labels take `\\hat{q}`, `\\bar{x}`, `\\tilde{x}`, `\\vec{v}`.
Colour as data: `rgb(values, full)` and `grey(v, full)` a fill from numbers, `Plane.swatch(at, size, fill)` a square of it,
`bars(values, title, scale)` a few numbers as bars (R, G, B, or others by `names` and `colors`), with a swatch if asked,
and `bar_scale(x, y)` the scale that panels in one row share.
Images and charts: `image(values, full=..., numbers=..., signed=..., pad=..., windows=...)` an image as squares of
grey or colour, or what a filter answers, with its padding and the place of a kernel (`Plane.image` puts several on one
`canvas`; `bitmap` is for black and white masks; `Plane.photo` a large image as a picture, to draw over); `Chart(x, y, xticks=..., names=...)` axes with a scale each, with
`columns` (a histogram), `curve` (a function or points) and `mark` (a dashed line at an x).
Matrices as grids of cells: `matrix(M, fills=..., dim=..., outline=...)` one on its own drawing,
`Plane.matrix(M, at=...)` several on one `canvas(width, height)` (pixels, y down), with one look for
one role on every page (a pivot `strong`, a finished part `dim`, a block `outline`, a right-hand side
after `bar`). `Plane.cycle(points)` a shape with arrows along its edges in corner order (a signed
area); `Plane.visible(a, b)` / `visible_abc(l)` the piece of a line inside the frame, for `avoid`;
`place(..., inside=[corners])` keeps a label out of a shape.
`problems/columns-of-a-matrix/figures.py` uses most of them, `problems/where-the-camera-stands/figures.py` a
`Camera` and views in groups.
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import math
import re
import struct
import zlib

PALETTE = {
    "blue": "#2563eb", "orange": "#ea580c", "green": "#16a34a", "purple": "#9333ea", "red": "#dc2626",
    "teal": "#0d9488", "gray": "#6b7280", "light": "#d1d5db", "ink": "#1f2328", "accent": "#3b5998",
}
GRID = "#e8eaee"
LATTICE = "#b9cdf6"  # the grid a matrix draws (Plane.lattice), lighter than its first column
FONT = "KaTeX_Main, 'Times New Roman', serif"
MATH = "KaTeX_Math, 'Times New Roman', serif"
GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "theta": "θ", "vartheta": "ϑ",
         "kappa": "κ", "lambda": "λ", "mu": "μ", "rho": "ρ", "sigma": "σ", "tau": "τ", "phi": "φ", "varphi": "φ",
         "psi": "ψ", "ell": "ℓ", "pi": "π", "omega": "ω", "Delta": "Δ", "Sigma": "Σ", "Omega": "Ω"}
ACCENTS = {"hat": "\u0302", "bar": "\u0304", "tilde": "\u0303", "vec": "\u20d7"}  # combining marks: \hat{q} is q̂
SYMBOLS = {"top": "⊤", "circ": "°", "cdot": "·", "times": "×", "pm": "±", "infty": "∞", "to": "→", "approx": "≈", "le": "≤",
           "ge": "≥", "ne": "≠"}  # set upright


# how far the top of an italic letter leans out past its width, in em (KaTeX's italic correction): a
# superscript moves right by that much, a subscript does not. Letters not listed lean too little to matter.
LEAN = {"B": 0.05, "C": 0.07, "E": 0.06, "F": 0.14, "H": 0.08, "I": 0.08, "J": 0.10, "K": 0.07, "M": 0.11, "N": 0.11,
        "P": 0.14, "S": 0.06, "T": 0.14, "U": 0.11, "V": 0.22, "W": 0.14, "X": 0.08, "Y": 0.22, "Z": 0.07, "f": 0.11,
        "j": 0.06, "β": 0.05, "γ": 0.06, "τ": 0.11, "Σ": 0.06, "Ω": 0.05}


def colour(c: str) -> str:
    return PALETTE.get(c, c)


def rgb(values, full: float = 1) -> str:
    """Three numbers as a colour for the screen, to fill a shape with: 0 and below is no light, `full`
    is all the light a channel has."""
    return "rgb(" + ",".join(str(round(255 * min(1.0, max(0.0, float(v) / full)))) for v in values) + ")"


def grey(v: float, full: float = 1, dark: int = 105) -> str:
    """A brightness as a grey on which a number in ink stays readable: from `dark` (0 and below), not
    from black, to white (`full`)."""
    level = round(dark + (255 - dark) * min(1.0, max(0.0, float(v) / full)))
    return f"rgb({level},{level},{level})"


def _n(v: float) -> str:
    """A pixel coordinate, short."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def _math(text: str) -> str:
    """A label in LaTeX lite as SVG tspans: letters in italics, digits and signs upright,
    `_x` or `_{..}` as a subscript, `^x` or `^{..}` as a superscript, `\\name` for a Greek letter."""
    out, i = [], 0
    last = ""  # the italic letter just written, if the text so far ends in one

    def aside(size: float) -> str:
        """The step to the right of a superscript of this size, after a letter that leans into it."""
        lean = LEAN.get(last, 0)
        return f' dx="{(lean + 0.02) / size:.2f}em"' if lean else ""  # 0.02: for the white edge of the text

    def piece(s: str, shift: str | None = None) -> str:
        nonlocal last
        step = aside(0.72) if shift == "super" else ""
        if shift:
            last = ""
        parts = []
        s = re.sub(r"\\(hat|bar|tilde|vec)\{(\w)\}", lambda m: m.group(2) + ACCENTS[m.group(1)], s)
        s = s.replace("\\,", "\u2009").replace("\\;", "\u2005").replace("\\!", "").replace("\\quad", "\u2003")
        for m in re.finditer(r"\\([A-Za-z]+)|([A-Za-zĉĝĥĵŝŭ][A-Za-zĉĝĥĵŝŭ\u0300-\u036f\u20d7]*)|([^A-Za-zĉĝĥĵŝŭ\\]+)", s):
            if m.group(1) in SYMBOLS:
                word, italic = SYMBOLS[m.group(1)], False
            elif m.group(1):
                word, italic = GREEK.get(m.group(1), m.group(1)), True
            elif m.group(2):
                word, italic = m.group(2), True
            else:
                word, italic = m.group(3).replace("-", "−"), False
            style = f' font-family="{MATH}"' if italic else ""
            for k, chunk in enumerate(word.split("'")):
                if k:  # a prime is a small superscript, as LaTeX sets it
                    parts.append(f'<tspan baseline-shift="super" font-size="70%"{aside(0.7)}>′</tspan>')
                    last = ""
                if chunk:
                    parts.append(f"<tspan{style}>{html.escape(chunk)}</tspan>")
                    last = chunk[-1] if italic else ""
        body = "".join(parts)
        if shift:
            body = f'<tspan baseline-shift="{shift}" font-size="72%"{step}>{body}</tspan>'
            last = ""
        return body

    while i < len(text):
        c = text[i]
        if text.startswith("^\\circ", i):  # a degree sign reads better at full size
            out.append(piece("°"))
            i += len("^\\circ")
            continue
        if c in "_^" and i + 1 < len(text):
            if text[i + 1] == "{":
                j = text.index("}", i + 2)
                sub, i = text[i + 2:j], j + 1
            elif text[i + 1] == "\\" and re.match(r"\\[A-Za-z]+", text[i + 1:]):  # ^\circ
                sub = re.match(r"\\[A-Za-z]+", text[i + 1:]).group(0)
                i += 1 + len(sub)
            else:
                sub, i = text[i + 1], i + 2
            out.append(piece(sub, "sub" if c == "_" else "super"))
            continue
        j = i
        while j < len(text) and text[j] not in "_^":
            j += 1
        out.append(piece(text[i:j]))
        i = j
    return "".join(out)


def _mixed(text: str) -> str:
    """Words upright and `$…$` as maths, as in a page: "the image of $e_1$"."""
    out = []
    for k, part in enumerate(text.split("$")):
        if part:
            out.append(_math(part) if k % 2 else html.escape(part))
    return "".join(out)


class _Drawing:
    """Shapes in pixels, in layers: grid, fills, lines, arrows, points, labels."""

    def __init__(self, width: float, height: float, title: str | None):
        self.width, self.height, self.title = width, height, title
        self._items: list[tuple[int, str]] = []

    def _add(self, layer: int, svg: str):
        self._items.append((layer, svg))

    def body(self) -> str:
        return "".join(s for _, s in sorted(self._items, key=lambda t: t[0]))

    def svg(self) -> str:
        label = f' aria-label="{html.escape(self.title)}"' if self.title else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_n(self.width)} {_n(self.height)}" '
                f'width="{_n(self.width)}" height="{_n(self.height)}" role="img"{label} '
                f'font-family="{FONT}" font-size="15">{self.body()}</svg>')

    # ---- primitives in pixels
    def _line(self, a, b, color, width, dashed=False, layer=2, opacity=1.0):
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        op = f' stroke-opacity="{opacity}"' if opacity < 1 else ""
        self._add(layer, f'<line x1="{_n(a[0])}" y1="{_n(a[1])}" x2="{_n(b[0])}" y2="{_n(b[1])}" '
                         f'stroke="{colour(color)}" stroke-width="{width}"{dash}{op} stroke-linecap="round"/>')

    def _arrow(self, a, b, color, width, dashed=False, layer=3, head=True):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        if length < 1e-9:
            return
        ux, uy = dx / length, dy / length
        size = min(11.0, 0.45 * length) if head else 0
        tip_base = (b[0] - ux * size, b[1] - uy * size)
        self._line(a, tip_base if head else b, color, width, dashed, layer)
        if head:
            w = size * 0.42
            pts = [b, (tip_base[0] - uy * w, tip_base[1] + ux * w), (tip_base[0] + uy * w, tip_base[1] - ux * w)]
            self._add(layer, f'<polygon points="{" ".join(f"{_n(x)},{_n(y)}" for x, y in pts)}" fill="{colour(color)}"/>')

    def _rect(self, x0, y0, x1, y1, color, opacity=0.16, stroke=None, width=1.4, layer=1):
        edge = f' stroke="{colour(stroke)}" stroke-width="{width}"' if stroke else ""
        self._add(layer, f'<rect x="{_n(x0)}" y="{_n(y0)}" width="{_n(x1 - x0)}" height="{_n(y1 - y0)}" '
                         f'fill="{colour(color)}" fill-opacity="{opacity}"{edge}/>')

    def _label(self, at, text, color="ink", anchor="middle", size=15, upright=False, edge=True):
        """`edge`: a white rim, which keeps a label readable where it crosses a line."""
        content = _mixed(text) if upright else _math(text)
        rim = ' paint-order="stroke" stroke="#fff" stroke-width="3" stroke-linejoin="round"' if edge else ""
        self._add(5, f'<text x="{_n(at[0])}" y="{_n(at[1])}" text-anchor="{anchor}" dominant-baseline="central" '
                     f'fill="{colour(color)}" font-size="{size}"{rim}>{content}</text>')


class Plane(_Drawing):
    """The plane from x[0] to x[1] and y[0] to y[1], `scale` pixels to a unit."""

    def __init__(self, x=(-5, 5), y=(-5, 5), *, y_down: bool = False, scale: float = 36, pad: float = 18,
                 title: str | None = None):
        self.x0, self.x1 = x
        self.y0, self.y1 = y
        self.y_down, self.s, self.pad = y_down, scale, pad
        super().__init__((self.x1 - self.x0) * scale + 2 * pad, (self.y1 - self.y0) * scale + 2 * pad, title)

    def px(self, p) -> tuple[float, float]:
        x, y = float(p[0]), float(p[1])
        X = self.pad + (x - self.x0) * self.s
        Y = self.pad + ((y - self.y0) if self.y_down else (self.y1 - y)) * self.s
        return X, Y

    def _inner(self):
        """The frame without its margins, in pixels (x0, y0, x1, y1)."""
        return self.pad, self.pad, self.width - self.pad, self.height - self.pad

    def visible(self, a, b):
        """The part of the whole line through a and b inside the frame, as two points, or None: what
        `line` draws, for `place(avoid=[...])`. `visible_abc(l)` the same for a x + b y + c = 0."""
        return self._clip(a, b)

    def visible_abc(self, l):
        a, b, c = (float(v) for v in l)
        if abs(a) < 1e-12 and abs(b) < 1e-12:
            return None
        n2 = a * a + b * b
        foot = (-a * c / n2, -b * c / n2)
        return self._clip(foot, (foot[0] - b, foot[1] + a))

    def _clip(self, a, b):
        """The part of the line through a and b (world) inside the plane's box, or None."""
        (x0, y0), (dx, dy) = a, (b[0] - a[0], b[1] - a[1])
        lo, hi = -1e9, 1e9
        for p, q in ((-dx, x0 - self.x0), (dx, self.x1 - x0), (-dy, y0 - self.y0), (dy, self.y1 - y0)):
            if abs(p) < 1e-12:
                if q < 0:
                    return None
                continue
            t = q / p
            if p < 0:
                lo = max(lo, t)
            else:
                hi = min(hi, t)
        if lo > hi:
            return None
        return (x0 + lo * dx, y0 + lo * dy), (x0 + hi * dx, y0 + hi * dy)

    # ---- the frame
    def grid(self, step: float = 1, color: str = GRID):
        k = math.ceil(self.x0 / step)
        while k * step <= self.x1 + 1e-9:
            self._line(self.px((k * step, self.y0)), self.px((k * step, self.y1)), color, 1, layer=0)
            k += 1
        k = math.ceil(self.y0 / step)
        while k * step <= self.y1 + 1e-9:
            self._line(self.px((self.x0, k * step)), self.px((self.x1, k * step)), color, 1, layer=0)
            k += 1
        return self

    def _axis_names(self):
        """Where `axes` writes the names of the x and y axes (None for an axis outside the frame)."""
        xname = yname = None
        if self.y0 <= 0 <= self.y1:
            xname = (self.px((self.x1, 0))[0] - 6, self.px((self.x1, 0))[1] - 12)
        if self.x0 <= 0 <= self.x1:
            ex, ey = self.px((0, self.y1))
            yname = (ex + 12, ey + (-6 if self.y_down else 6))
        if xname and yname and abs(xname[0] - yname[0]) < 22 and abs(xname[1] - yname[1]) < 16:
            xname = (xname[0], xname[1] + 24)  # both ends in one corner: the x name goes under its axis
        return xname, yname

    def axes(self, names=("x", "y"), ticks: float | None = None, color: str = "gray"):
        """The two axes through the origin, arrows at their positive ends; numbers every `ticks` units."""
        if self.y0 <= 0 <= self.y1:
            self._arrow(self.px((self.x0, 0)), self.px((self.x1, 0)), color, 1.2, layer=1)
        if self.x0 <= 0 <= self.x1:
            self._arrow(self.px((0, self.y0)), self.px((0, self.y1)), color, 1.2, layer=1)
        xname, yname = self._axis_names()
        if xname:
            self._label(xname, names[0], color, "end")
        if yname:
            self._label(yname, names[1], color, "start")
        if ticks:
            k = math.ceil(self.x0 / ticks)
            while k * ticks <= self.x1 - 1e-9:
                if k and self.y0 <= 0 <= self.y1:
                    x, y = self.px((k * ticks, 0))
                    self._line((x, y - 3), (x, y + 3), color, 1, layer=1)
                    self._label((x, y + 13), _fmt(k * ticks), "gray", size=11, upright=True)
                k += 1
            k = math.ceil(self.y0 / ticks)
            while k * ticks <= self.y1 - 1e-9:
                if k and self.x0 <= 0 <= self.x1:
                    x, y = self.px((0, k * ticks))
                    self._line((x - 3, y), (x + 3, y), color, 1, layer=1)
                    self._label((x - 6, y), _fmt(k * ticks), "gray", "end", size=11, upright=True)
                k += 1
        return self

    def grid_image(self, M, step: float = 1, color: str = "blue", reach: int = 30, opacity: float = 0.35):
        """The grid lines carried by the map x -> M x (2x2), or M x + t (M given as 2x3)."""
        A = [[float(v) for v in row] for row in M]
        t = (A[0][2], A[1][2]) if len(A[0]) > 2 else (0.0, 0.0)

        def f(x, y):
            return (A[0][0] * x + A[0][1] * y + t[0], A[1][0] * x + A[1][1] * y + t[1])

        for k in range(-reach, reach + 1):
            for a, b in ((f(k * step, 0), f(k * step, 1)), (f(0, k * step), f(1, k * step))):
                seg = self._clip(a, b)
                if seg:
                    self._line(self.px(seg[0]), self.px(seg[1]), color, 1, layer=0, opacity=opacity)
        return self

    def sheet(self, u, v, color: str = "blue", opacity: float = 0.22, min_gap: float = 5, start=None):
        """The grid two arrows u and v draw across the whole plane (the points o + a u + b v with a whole
        a or b, o = `start`, the origin by default); where its lines would be closer than `min_gap`
        pixels, only every n-th line."""
        det = u[0] * v[1] - u[1] * v[0]
        if abs(det) < 1e-12:
            return self
        o = (float(start[0]), float(start[1])) if start is not None else (0.0, 0.0)
        gap = abs(det) / max(math.hypot(*u), math.hypot(*v)) * self.s
        n = max(1, math.ceil(min_gap / gap))
        far = 0.0
        for cx in (self.x0 - o[0], self.x1 - o[0]):
            for cy in (self.y0 - o[1], self.y1 - o[1]):
                far = max(far, abs(cx * v[1] - cy * v[0]) / abs(det), abs(u[0] * cy - u[1] * cx) / abs(det))
        M = [[u[0], v[0]], [u[1], v[1]]] if start is None else [[u[0], v[0], o[0]], [u[1], v[1], o[1]]]
        return self.grid_image(M, step=n, reach=math.ceil(far / n) + 1, color=color, opacity=opacity)

    # ---- shapes, in the problem's coordinates
    def arrow(self, a, b, color: str = "blue", label: str | None = None, width: float = 2.2, dashed=False,
              label_at: float | None = None, side: str = "left", offset=None):
        """An arrow from a to b. Its label sits past the tip, or at `label_at` (0..1 along it) on `side`."""
        A, B = self.px(a), self.px(b)
        self._arrow(A, B, color, width, dashed)
        if label:
            self._label(self._label_spot(A, B, label_at, side, offset), label, color)
        return self

    def vector(self, v, color: str = "blue", label: str | None = None, start=None, **kw):
        start = start if start is not None else (0,) * len(v)
        return self.arrow(start, tuple(s + d for s, d in zip(start, v)), color, label, **kw)

    def segment(self, a, b, color: str = "gray", width: float = 1.6, dashed=False, label: str | None = None,
                side: str = "left", offset=None):
        A, B = self.px(a), self.px(b)
        self._line(A, B, color, width, dashed)
        if label:
            self._label(self._label_spot(A, B, 0.5, side, offset), label, color)
        return self

    def line(self, a, b, color: str = "gray", width: float = 1.4, dashed=False, label: str | None = None):
        """The whole line through a and b, as far as the plane goes."""
        seg = self._clip(a, b)
        if seg:
            A, B = self.px(seg[0]), self.px(seg[1])
            self._line(A, B, color, width, dashed)
            if label:
                self._label(self._label_spot(A, B, 0.92, "left", None), label, color)
        return self

    def line_abc(self, l, color: str = "gray", width: float = 1.4, dashed=False, label: str | None = None):
        """The line a x + b y + c = 0 given as l = (a, b, c), homogeneous coordinates, as far as the
        plane goes; nothing for (0, 0, c), the line at infinity."""
        a, b, c = (float(v) for v in l)
        if abs(a) < 1e-12 and abs(b) < 1e-12:
            return self
        n2 = a * a + b * b
        foot = (-a * c / n2, -b * c / n2)
        return self.line(foot, (foot[0] - b, foot[1] + a), color, width, dashed, label)

    def point(self, p, label: str | None = None, color: str = "ink", r: float = 3.6, hollow=False,
              offset=(10, -12), anchor: str = "start"):
        X, Y = self.px(p)
        fill = "#fff" if hollow else colour(color)
        self._add(4, f'<circle cx="{_n(X)}" cy="{_n(Y)}" r="{r}" fill="{fill}" stroke="{colour(color)}" stroke-width="1.6"/>')
        if label:
            self._label((X + offset[0], Y + offset[1]), label, color, anchor)
        return self

    def polygon(self, points, color: str = "blue", opacity: float = 0.14, stroke: bool = True, width: float = 1.6,
                dashed=False, label: str | None = None, clip: bool = False):
        """A filled shape; `clip=True` cuts it at the edge of the frame (a band, a half-plane)."""
        pts = [self.px(p) for p in points]
        s = f' stroke="{colour(color)}" stroke-width="{width}"' if stroke else ""
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        shape = (f'<polygon points="{" ".join(f"{_n(x)},{_n(y)}" for x, y in pts)}" fill="{colour(color)}" '
                 f'fill-opacity="{opacity}"{s}{dash} stroke-linejoin="round"/>')
        if clip:
            x0, y0, x1, y1 = self._inner()
            key = hashlib.sha1(f"{shape}{x0}{y0}{x1}{y1}".encode()).hexdigest()[:10]  # stable: same figure, same id
            shape = (f'<clipPath id="c{key}"><rect x="{_n(x0)}" y="{_n(y0)}" width="{_n(x1 - x0)}" height="{_n(y1 - y0)}"/>'
                     f'</clipPath><g clip-path="url(#c{key})">{shape}</g>')
        self._add(1, shape)
        if label:
            cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
            self._label((cx, cy), label, color)
        return self

    def right_angle(self, vertex, a, b, color: str = "gray", size: float = 9):
        """A square mark at `vertex` between the directions to a and b, never longer than 0.4 of the
        shorter leg (a foot close to a point stays readable)."""
        V, A, B = self.px(vertex), self.px(a), self.px(b)
        la, lb = math.hypot(A[0] - V[0], A[1] - V[1]), math.hypot(B[0] - V[0], B[1] - V[1])
        if min(la, lb) < 1e-6:
            return self
        r = min(size, 0.4 * min(la, lb))
        ua = ((A[0] - V[0]) / la * r, (A[1] - V[1]) / la * r)
        ub = ((B[0] - V[0]) / lb * r, (B[1] - V[1]) / lb * r)
        p1, p2 = (V[0] + ua[0], V[1] + ua[1]), (V[0] + ub[0], V[1] + ub[1])
        c = (V[0] + ua[0] + ub[0], V[1] + ua[1] + ub[1])
        self._add(2, f'<polyline points="{_n(p1[0])},{_n(p1[1])} {_n(c[0])},{_n(c[1])} {_n(p2[0])},{_n(p2[1])}" '
                     f'fill="none" stroke="{colour(color)}" stroke-width="1.4"/>')
        return self

    def angle(self, vertex, a, b, color: str = "gray", label: str | None = None, radius: float = 22,
              clamp: bool = False):
        """The angle at `vertex` between the directions to a and b, as an arc (a square mark at 90°).
        `clamp=True` keeps the arc and its label within the shorter arm."""
        V = self.px(vertex)
        A, B = self.px(a), self.px(b)
        if clamp:
            arm = min(math.hypot(A[0] - V[0], A[1] - V[1]), math.hypot(B[0] - V[0], B[1] - V[1]))
            radius = max(8.0, min(radius, 0.6 * arm))
        t1 = math.atan2(A[1] - V[1], A[0] - V[0])
        t2 = math.atan2(B[1] - V[1], B[0] - V[0])
        d = (t2 - t1 + math.pi) % (2 * math.pi) - math.pi
        if abs(abs(d) - math.pi / 2) < 1e-6:
            r = radius * 0.6
            p1 = (V[0] + r * math.cos(t1), V[1] + r * math.sin(t1))
            p2 = (V[0] + r * math.cos(t2), V[1] + r * math.sin(t2))
            c = (p1[0] + p2[0] - V[0], p1[1] + p2[1] - V[1])
            self._add(2, f'<polyline points="{_n(p1[0])},{_n(p1[1])} {_n(c[0])},{_n(c[1])} {_n(p2[0])},{_n(p2[1])}" '
                         f'fill="none" stroke="{colour(color)}" stroke-width="1.4"/>')
        else:
            p1 = (V[0] + radius * math.cos(t1), V[1] + radius * math.sin(t1))
            p2 = (V[0] + radius * math.cos(t1 + d), V[1] + radius * math.sin(t1 + d))
            sweep = 1 if d > 0 else 0
            self._add(2, f'<path d="M {_n(p1[0])} {_n(p1[1])} A {radius} {radius} 0 0 {sweep} {_n(p2[0])} {_n(p2[1])}" '
                         f'fill="none" stroke="{colour(color)}" stroke-width="1.4"/>')
        if label:
            mid = t1 + d / 2
            r = radius + 13
            self._label((V[0] + r * math.cos(mid), V[1] + r * math.sin(mid)), label, color)
        return self

    @staticmethod
    def arc_segments(centre, radius: float, start: float, end: float) -> list:
        """The arc of `turn_arrow` as short segments in the problem's coordinates, for `place(avoid=…)`."""
        steps = max(8, int(abs(end - start) / 6))
        pts = [(centre[0] + radius * math.cos(math.radians(start + (end - start) * k / steps)),
                centre[1] + radius * math.sin(math.radians(start + (end - start) * k / steps))) for k in range(steps + 1)]
        return list(zip(pts, pts[1:]))

    def turn_arrow(self, centre, radius: float, start: float, end: float, color: str = "gray", width: float = 1.6,
                   label: str | None = None, head: bool = True):
        """A curved arrow on the circle of `radius` (units) about `centre`, from the angle `start` to `end` in
        degrees, counted from the x axis towards the y axis (so it turns the way the page's y axis says).
        `head=False` draws the bare arc, e.g. to mark an angle. `arc_segments` gives the same arc to avoid."""
        segs = self.arc_segments(centre, radius, start, end)
        pts = [self.px(segs[0][0])] + [self.px(b) for _, b in segs]
        size = 10.0
        if head:  # the arc runs into the base of the head, which points along the arc's end
            tip = pts[-1]
            t = math.radians(end)
            sign = 1 if end >= start else -1
            # the tangent of the circle at the end, in pixels (y flips unless the plane is a screen)
            dx, dy = -math.sin(t) * sign, math.cos(t) * sign
            ux, uy = dx, (dy if self.y_down else -dy)
            bx, by = tip[0] - ux * size, tip[1] - uy * size
            while len(pts) > 2 and math.hypot(pts[-2][0] - tip[0], pts[-2][1] - tip[1]) < size:
                pts.pop(-2)
            pts[-1] = (bx, by)
        path = " ".join(f"{'M' if k == 0 else 'L'} {_n(x)} {_n(y)}" for k, (x, y) in enumerate(pts))
        self._add(3, f'<path d="{path}" fill="none" stroke="{colour(color)}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
        if head:
            w = size * 0.42
            head_pts = [tip, (bx - uy * w, by + ux * w), (bx + uy * w, by - ux * w)]
            self._add(3, f'<polygon points="{" ".join(f"{_n(x)},{_n(y)}" for x, y in head_pts)}" fill="{colour(color)}"/>')
        if label:
            mid = math.radians((start + end) / 2)
            at = (centre[0] + (radius * 1.25) * math.cos(mid), centre[1] + (radius * 1.25) * math.sin(mid))
            self.label(at, label, color)
        return self

    def label(self, p, text: str, color: str = "ink", offset=(0, 0), anchor: str = "middle", upright=False):
        X, Y = self.px(p)
        self._label((X + offset[0], Y + offset[1]), text, color, anchor, upright=upright)
        return self

    def note(self, p, text: str, color: str = "gray", offset=(0, 0), anchor: str = "middle"):
        """Plain words, small; `$…$` inside is maths."""
        X, Y = self.px(p)
        self._label((X + offset[0], Y + offset[1]), text, color, anchor, size=12, upright=True)
        return self

    def swatch(self, at, size: float, fill: str | None = None):
        """A square of colour with a thin frame, `size` units wide, from its corner `at` towards larger x
        and y (its top left corner on a `canvas`); `fill` is a colour of `rgb` or `grey`. Without a
        fill, a dashed square with a question mark: a colour that is not known yet."""
        (x, y), known = at, fill is not None
        corners = [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]
        if known:
            self.polygon(corners, fill, opacity=1, stroke=False)
        self.polygon(corners, "gray", opacity=0, width=1, dashed=not known)
        if not known:
            self.label((x + size / 2, y + size / 2), "?", "gray", upright=True)
        return self

    def cycle(self, points, color: str = "blue", opacity: float = 0.16, stroke: str = "ink", width: float = 1.4):
        """A shape filled, with an arrow head halfway along each edge in the order of its corners (the
        sense of a signed area). Returns its edges, for `place(avoid=...)`."""
        pts = [tuple(q) for q in points]
        self.polygon(pts, color, opacity=opacity, stroke=False)
        edges = list(zip(pts, pts[1:] + pts[:1]))
        for a, b in edges:
            self.segment(a, b, stroke, width=width)
            self.arrow(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), stroke, width=width)
        return edges

    def matrix(self, values, at=(0, 0), cell=44, fills=None, rows=None, cols=None, strong=(), colors=None,
               dim=(), outline=None, bar=None, heads=None, names=None, shade: float = 0.16, brackets: bool = True,
               label=None):
        """A matrix as rows of cells in brackets, its top left corner at the point `at`; `cell` is the
        size of a cell in pixels, one number or (width, height). Entries are numbers (a Fraction is
        stacked when the cell is 38 px tall or more, else written a/b; a float as %g) or strings, LaTeX
        lite ("" leaves a cell empty).

        One role, one look, on every page: `fills` {(i, j): colour} shades cells, `rows` {i: colour}
        and `cols` {j: colour} shade bands, `strong` cells get an outline too (a pivot), `colors`
        {(i, j): colour} colours a number, `dim` cells have gray numbers (a finished part), `outline`
        ((i0, j0), (i1, j1)[, colour]) boxes a block (purple), `bar` a column before which a line sets
        off a right-hand side, `heads` names over the columns and `names` names left of the rows, each
        a text or (text, colour); `label` names the whole matrix on its left, halfway down ("A =").
        Returns the cells' box in pixels (x0, y0, x1, y1).

            f = canvas(300, 160); x0, y0, x1, y1 = f.matrix(M, at=(20, 20), fills={(0, 0): "blue"})
        """
        cw, ch = (cell, cell) if isinstance(cell, (int, float)) else cell
        m, n = len(values), max(len(r) for r in values)
        X, Y = self.px(at)
        W, H = n * cw, m * ch
        box = lambda i, j: (X + j * cw, Y + i * ch, X + (j + 1) * cw, Y + (i + 1) * ch)
        for i, c in (rows or {}).items():
            self._rect(X, Y + i * ch, X + W, Y + (i + 1) * ch, c, shade * 0.8)
        for j, c in (cols or {}).items():
            self._rect(X + j * cw, Y, X + (j + 1) * cw, Y + H, c, shade * 0.8)
        fills, colors = dict(fills or {}), colors or {}
        for (i, j), c in fills.items():
            x0, y0, x1, y1 = box(i, j)
            self._rect(x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5, c, shade * 2 if (i, j) in strong else shade)
        for (i, j) in strong:
            x0, y0, x1, y1 = box(i, j)
            self._rect(x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5, fills.get((i, j), "blue"), 0, fills.get((i, j), "blue"), 1.6, 2)
        for k in range(n + 1):  # the cells, thin
            self._line((X + k * cw, Y), (X + k * cw, Y + H), "#e5e7eb", 1, layer=0)
        for k in range(m + 1):
            self._line((X, Y + k * ch), (X + W, Y + k * ch), "#e5e7eb", 1, layer=0)
        if outline:
            (i0, j0), (i1, j1), *c = outline
            self._rect(X + j0 * cw + 2, Y + i0 * ch + 2, X + (j1 + 1) * cw - 2, Y + (i1 + 1) * ch - 2, "purple", 0,
                       c[0] if c else "purple", 1.8, 2)
        if bar is not None:
            self._line((X + bar * cw, Y + 4), (X + bar * cw, Y + H - 4), "gray", 1.4)
        if brackets:
            for side, tip in ((X - 4, 6), (X + W + 4, -6)):
                self._line((side + tip, Y - 2), (side, Y - 2), "ink", 1.4)
                self._line((side, Y - 2), (side, Y + H + 2), "ink", 1.4)
                self._line((side, Y + H + 2), (side + tip, Y + H + 2), "ink", 1.4)
        for j, h in enumerate(heads or []):
            text, c = (h, "gray") if isinstance(h, str) else h
            self._label((X + (j + 0.5) * cw, Y - 14), text, c)
        for i, h in enumerate(names or []):
            text, c = (h, "gray") if isinstance(h, str) else h
            self._label((X - 12, Y + (i + 0.5) * ch), text, c, "end")
        if label:
            text, c = (label, "ink") if isinstance(label, str) else label
            room = max((_text_width(h if isinstance(h, str) else h[0], 15) for h in names or []), default=-12) + 12
            self._label((X - 12 - room, Y + H / 2), text, c, "end")
        for i, r in enumerate(values):
            for j, v in enumerate(r):
                if isinstance(v, str) and not v:
                    continue
                c = colors.get((i, j), "#9ca3af" if (i, j) in dim else "ink")
                self._entry((X + (j + 0.5) * cw, Y + (i + 0.5) * ch), v, c, ch >= 38)
        return X, Y, X + W, Y + H

    def image(self, values, at=(0, 0), cell: float = 34, full: float = 1, numbers: bool = True, signed: bool = False,
              pad: int = 0, windows=(), index: bool = False, colors=None):
        """An image as one sees it, a square per pixel, its top left corner at the point `at`; `cell` in
        pixels. `values` are rows of numbers, 0 black and `full` white, or rows of (R, G, B).

        With `numbers` every pixel carries its value, light on dark pixels (an RGB image carries none). `signed` is for what a filter
        answers: 0 is white, positive orange and negative blue, strongest at `full` in size. The outer `pad`
        rings of `values` are not pixels but what a border rule puts around the image: pale, outside the
        image's frame. `windows` are boxes ((i0, j0), (i1, j1)[, colour]) around cells, corners included,
        purple by default (where a kernel lies). `index` writes the row and column numbers, from 0 at the
        first pixel inside the padding; they need 16 px above and left. `colors` {(i, j): colour} colours a number.
        Cells are counted from 0 in `values`, padding included. Returns the box in pixels (x0, y0, x1, y1).

            f = canvas(230, 200); f.image([[0, 9], [4, 9]], at=(20, 20), full=9, windows=[((0, 0), (1, 1))])
        """
        m, n = len(values), len(values[0])
        X, Y = self.px(at)
        for i, line in enumerate(values):
            for j, v in enumerate(line):
                x, y = X + j * cell, Y + i * cell
                if hasattr(v, "__len__"):
                    fill = rgb(v, full)
                elif signed:
                    t = 0.6 * min(1.0, abs(float(v)) / full)
                    fill = rgb([1 + t * (c / 255 - 1) for c in ((234, 88, 12) if v > 0 else (37, 99, 235))])
                else:
                    fill = rgb([v] * 3, full)
                outside = not (pad <= i < m - pad and pad <= j < n - pad)
                self._rect(x, y, x + cell, y + cell, fill, 0.45 if outside else 1, "light", 0.8, layer=1)
                if numbers and not hasattr(v, "__len__"):
                    light = 1 if signed else min(1.0, max(0.0, float(v) / full))
                    ink = "#ffffff" if (1 - 0.45 * (1 - light) if outside else light) < 0.56 else "#4b5563" if outside else "ink"
                    self._entry((x + cell / 2, y + cell / 2), v, (colors or {}).get((i, j), ink), False, edge=False)
        inner = (X + pad * cell, Y + pad * cell, X + (n - pad) * cell, Y + (m - pad) * cell)
        self._rect(*inner, "ink", 0, "ink" if pad else "gray", 1.6 if pad else 1, layer=2)
        for (i0, j0), (i1, j1), *c in windows:
            self._rect(X + j0 * cell, Y + i0 * cell, X + (j1 + 1) * cell, Y + (i1 + 1) * cell, "purple", 0,
                       c[0] if c else "purple", 2.6, layer=3)
        if index:
            for j in range(n - 2 * pad):
                self._label((X + (j + pad + 0.5) * cell, Y - 9), str(j), "gray", size=12)
            for i in range(m - 2 * pad):
                self._label((X - 7, Y + (i + pad + 0.5) * cell), str(i), "gray", "end", size=12)
        return X, Y, X + n * cell, Y + m * cell

    def photo(self, values, at=(0, 0), cell: float = 1, full: float = 1):
        """A large image (a noisy scene, a page) as a picture instead of a square per pixel, its top left
        corner at the point `at`, `cell` pixels of the drawing to one of the image. `values` as in `image`,
        a numpy array too. Keep it small, about 200 by 200: noise does not compress, and the page carries
        it. Returns the box in pixels (x0, y0, x1, y1), to draw over it: on a `canvas`, the centre of image pixel (x, y)
        is (x0 + (x + 0.5) * cell, y0 + (y + 0.5) * cell)."""
        rows = values.tolist() if hasattr(values, "tolist") else values
        byte = lambda v: round(255 * min(1.0, max(0.0, float(v) / full)))
        colour_image = hasattr(rows[0][0], "__len__")
        data = b"".join(b"\0" + bytes([byte(c) for v in r for c in v] if colour_image else [byte(v) for v in r]) for r in rows)
        chunk = lambda kind, body: struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
        head = struct.pack(">IIBBBBB", len(rows[0]), len(rows), 8, 2 if colour_image else 0, 0, 0, 0)
        png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", zlib.compress(data, 9)) + chunk(b"IEND", b"")
        X, Y = self.px(at)
        W, H = len(rows[0]) * cell, len(rows) * cell
        self._add(0, f'<image x="{_n(X)}" y="{_n(Y)}" width="{_n(W)}" height="{_n(H)}" preserveAspectRatio="none" '
                     f'style="image-rendering:pixelated" href="data:image/png;base64,{base64.b64encode(png).decode()}"/>')
        self._rect(X, Y, X + W, Y + H, "ink", 0, "gray", 1, layer=2)
        return X, Y, X + W, Y + H

    def _entry(self, at, v, color, stack, edge=True):
        """One entry of a matrix, centred on the pixel `at`."""
        from fractions import Fraction
        if isinstance(v, str):
            return self._label(at, v, color, edge=edge)
        if isinstance(v, float) and not v.is_integer():
            return self._label(at, f"{v:g}", color, edge=edge)
        v = Fraction(v)
        if v.denominator == 1:
            return self._label(at, str(v.numerator), color, edge=edge)
        num, den = str(abs(v.numerator)), str(v.denominator)
        if not stack:
            return self._label(at, f"{'-' if v < 0 else ''}{num}/{den}", color, edge=edge)
        half = 3.6 * max(len(num), len(den)) + 1.5
        self._label((at[0], at[1] - 8.5), num, color, size=12, upright=True)
        self._label((at[0], at[1] + 8.5), den, color, size=12, upright=True)
        self._line((at[0] - half, at[1]), (at[0] + half, at[1]), color, 1.1)
        if v < 0:
            self._label((at[0] - half - 6, at[1]), "-", color)

    # ---- placing labels, walks and lattices (from the first figures, columns-of-a-matrix)
    def numbers(self, step: float = 1):
        """The coordinates along the bottom and left edges, where no arrow passes (instead of `axes(ticks=…)`)."""
        self.numbered = True
        bottom = self.y1 if self.y_down else self.y0  # the lower edge on the page, whichever way y runs
        k = math.ceil(self.x0 / step)
        while k * step <= self.x1:
            self.note((k * step, bottom), _fmt(k * step), offset=(0, 11))
            k += 1
        k = math.ceil(self.y0 / step)
        while k * step <= self.y1:
            if abs(k * step - bottom) > 1e-9:  # the corner holds the first x number already
                self.note((self.x0, k * step), _fmt(k * step), offset=(-6, 0), anchor="end")
            k += 1
        return self

    def place(self, at, text: str, avoid=(), dist: float = 13, axes: bool | None = None, inside=()) -> dict:
        """Where to put the label `text` of the point `at`, as `offset` and `anchor` for `label`: the best
        of eight spots around it and eight further out, the first of them when several are clear. A spot
        is worst on a label placed before by `place` or outside the frame, bad on something in `avoid`
        (points, and segments as pairs of points) or inside a shape of `inside` (lists of corners: a
        triangle's name stays outside it), and second best across an axis of the plane.

            f.label(a1, "a_1", "blue", **f.place(a1, "a_1", avoid=[((0, 0), a1), ((0, 0), a2)]))
        """
        axes3 = isinstance(self, Space) and axes is True  # in space: keep off the three axes and their names
        axes = not isinstance(self, Space) if axes is None else (axes and not isinstance(self, Space))
        X, Y = self.px(at)
        w, h = max(12.0, 7.6 * len(re.sub(r"[_^{}\\$]", "", text))), 16.0

        def dotted(things):
            dots = []
            for a in things:
                if isinstance(a[0], (list, tuple)):
                    (x0, y0), (x1, y1) = self.px(a[0]), self.px(a[1])
                    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 5))
                    dots += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n + 1)]
                else:
                    dots.append(self.px(a))
            return dots

        dots = dotted(avoid)
        for shape in inside:  # an area counts as taken: dots on a 6 px grid inside it
            pts = [self.px(q) for q in shape]
            xs, ys = [q[0] for q in pts], [q[1] for q in pts]
            gy = min(ys)
            while gy <= max(ys):
                gx = min(xs)
                while gx <= max(xs):
                    crossings = 0
                    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                        if (y0 > gy) != (y1 > gy) and gx < x0 + (gy - y0) * (x1 - x0) / (y1 - y0):
                            crossings += 1
                    if crossings % 2:
                        dots.append((gx, gy))
                    gx += 6
                gy += 6
        if axes3:
            (bx0, bx1), (by0, by1), (bz0, bz1) = self.box
            ends = [(bx1, 0, 0), (0, by1, 0), (0, 0, bz1)]
            dots += dotted([((0, 0, 0), e) for e in ends] + [((bx0, 0, 0), (0, 0, 0)), ((0, by0, 0), (0, 0, 0)), ((0, 0, bz0), (0, 0, 0))])
            for e in ends:  # where `axes` writes the names, a little past each end
                E, O = self.px(e), self.px((0, 0, 0))
                L = math.hypot(E[0] - O[0], E[1] - O[1]) or 1
                dots.append((E[0] + (E[0] - O[0]) / L * 12, E[1] + (E[1] - O[1]) / L * 12))
        soft = dotted([((self.x0, 0), (self.x1, 0)), ((0, self.y0), (0, self.y1))]) if axes else []
        if axes:  # the names of the two axes, where `axes` writes them (x ends there, y starts there)
            xname, yname = self._axis_names()
            dots += [(xname[0] - k, xname[1]) for k in (0, 6)] if xname else []
            dots += [(yname[0] + k, yname[1]) for k in (0, 6)] if yname else []
        boxes = self.__dict__.setdefault("_taken", [])
        edge = self.pad if getattr(self, "numbered", False) else 3  # `numbers` writes along the left and the bottom

        def gap(box, other):
            dx = max(other[0] - box[2], box[0] - other[2], 0)
            dy = max(other[1] - box[3], box[1] - other[3], 0)
            return math.hypot(dx, dy)

        around = ((1, 0, "start"), (-1, 0, "end"), (0, -1, "middle"), (0, 1, "middle"),
                  (0.7, -0.7, "start"), (0.7, 0.7, "start"), (-0.7, -0.7, "end"), (-0.7, 0.7, "end"))
        best = None
        for dx, dy, anchor, d in [(*a, dist) for a in around] + [(*a, dist + 12) for a in around]:
            ox, oy = dx * d, dy * (d + 6 if dx == 0 else d + 3)
            cx = X + ox + (w / 2 if anchor == "start" else -w / 2 if anchor == "end" else 0)
            box = (cx - w / 2, Y + oy - h / 2, cx + w / 2, Y + oy + h / 2)
            room = min([gap(box, (x, y, x, y)) for x, y in dots] + [gap(box, b) or -30 for b in boxes]
                       + [box[0] - edge, box[1] - 3, self.width - 3 - box[2], self.height - edge - box[3]])
            aside = min([gap(box, (x, y, x, y)) for x, y in soft] + [10.0])
            score = min(room, 10.0) + 0.1 * min(aside, 10.0)  # clear is clear: then the first spot wins
            if best is None or score > best[0] + 1e-9:
                best = (score, box, (ox, oy), anchor)
        boxes.append(best[1])
        return {"offset": best[2], "anchor": best[3]}

    def walk(self, runs, width: float = 1.8, avoid=(), end=None, start=None):
        """A walk from `start` (the origin by default), drawn step by step: each run (n, v, colour,
        label) is |n| arrows along v, against it when n is negative; a fractional n ends with a part of
        an arrow (5/2: two arrows and a half). A run's label sits beside its middle where there is room;
        `end` (colour, label) closes the walk with one arrow from the start and labels its tip.
        Returns the end point. Works in `Space` too."""
        stops = [tuple(float(c) for c in start) if start is not None else tuple(0.0 for _ in runs[0][1])]
        for n, v, *_ in runs:
            stops.append(tuple(s + float(n) * t for s, t in zip(stops[-1], v)))
        paths = list(zip(stops, stops[1:])) + list(avoid)
        for (n, v, color, _), at in zip(runs, stops):
            whole, part, sign = int(abs(n) + 1e-9), abs(n) - int(abs(n) + 1e-9), (1 if n > 0 else -1)
            for _ in range(whole):
                nxt = tuple(a + sign * t for a, t in zip(at, v))
                self.arrow(at, nxt, color=color, width=width)
                at = nxt
            if part > 1e-9:
                self.arrow(at, tuple(a + sign * part * t for a, t in zip(at, v)), color=color, width=width)
        if end:
            paths.append((stops[0], stops[-1]))
            self.arrow(stops[0], stops[-1], color=end[0], width=2.4)
            self.label(stops[-1], end[1], end[0], **self.place(stops[-1], end[1], paths))
        for (n, v, color, label), a, b in zip(runs, stops, stops[1:]):
            if label:
                middle = tuple((s + t) / 2 for s, t in zip(a, b))
                self.label(middle, label, color, **self.place(middle, label, paths, dist=11))
        return stops[-1]

    def lattice(self, m1, m2, i, j, color: str = LATTICE, start=None):
        """The grid drawn by the arrows m1 and m2 from `start` (the origin by default), only its lines
        i[0]..i[1] along m1 and j[0]..j[1] along m2 (the cells a walk goes round, where `grid_image` would
        fill the plane). Returns its corners."""
        o = (float(start[0]), float(start[1])) if start is not None else (0.0, 0.0)

        def at(a, b):
            return (o[0] + a * m1[0] + b * m2[0], o[1] + a * m1[1] + b * m2[1])

        for a in range(i[0], i[1] + 1):
            self.segment(at(a, j[0]), at(a, j[1]), color, width=1)
        for b in range(j[0], j[1] + 1):
            self.segment(at(i[0], b), at(i[1], b), color, width=1)
        return [at(a, b) for a in i for b in j]

    @staticmethod
    def _label_spot(A, B, at, side, offset):
        dx, dy = B[0] - A[0], B[1] - A[1]
        length = math.hypot(dx, dy) or 1.0
        ux, uy = dx / length, dy / length
        if offset is not None and at is None:
            return (B[0] + offset[0], B[1] + offset[1])
        if at is None:
            return (B[0] + ux * 14, B[1] + uy * 14)
        nx, ny = (uy, -ux) if side == "left" else (-uy, ux)
        x, y = A[0] + dx * at + nx * 13, A[1] + dy * at + ny * 13
        if offset is not None:
            x, y = x + offset[0], y + offset[1]
        return (x, y)


def _unit(v) -> tuple:
    size = math.sqrt(sum(float(c) ** 2 for c in v)) or 1.0
    return tuple(float(c) / size for c in v)


class View:
    """What a scene in space looks like from one side, for a `score` of `Space.best_view`. `groups` are
    lists of arrows (their directions), each list the arrows that start at one point; `best_view` leaves out
    arrows of length 0 and the groups they leave empty.

    - `seen`: for each arrow, the part of its length it is drawn with (0 end-on, 1 at full length);
    - `gaps`: for each two arrows of one group, the angle between them on the page, in radians; empty when no
      group has two arrows, so give `min` a `default`;
    - `off_axes`: for each arrow, the angle on the page to the nearest axis, either half, in radians;
    - `opens`: for each flat shape, given by its normal in `faces`, 0 from its edge to 1 from straight above;
    - `page(q)`: where a point of space falls on the page, in units;
    - `turn`, `tilt`: the side itself, in degrees."""

    def __init__(self, turn: float, tilt: float, groups=(), faces=()):
        self.turn, self.tilt = turn, tilt
        a, e = math.radians(turn), math.radians(tilt)
        self._r = ca, sa, se, ce = (math.cos(a), math.sin(a), math.sin(e), math.cos(e))
        axes = [self._heading(q) for q in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        self.seen, self.gaps, self.off_axes = [], [], []
        for group in groups:
            headings = [self._heading(v) for v in group]
            self.seen += [math.hypot(*self.page(v)) / (math.sqrt(sum(float(c) ** 2 for c in v)) or 1.0) for v in group]
            for i, h in enumerate(headings):
                turns = [abs(h - other) % (2 * math.pi) for other in headings[i + 1:]]
                self.gaps += [min(d, 2 * math.pi - d) for d in turns]
                self.off_axes.append(min(min(d, math.pi - d) for d in (abs(h - t) % math.pi for t in axes)))
        sight = (-sa * ce, -ca * ce, se)
        self.opens = [abs(sum(x * y for x, y in zip(_unit(n), sight))) for n in faces]

    def page(self, q) -> tuple[float, float]:
        ca, sa, se, ce = self._r
        x, y, z = (float(v) for v in q)
        u = ca * x - sa * y                    # across the page, to the right
        depth = sa * x + ca * y                # into the page
        return (u, ce * z + se * depth)        # up the page: seen from above, what is further away sits higher

    def _heading(self, v) -> float:
        u, w = self.page(v)
        return math.atan2(w, u)


class Camera:
    """A camera as the pyramid of what it sees, in points of space, so that they are there before the
    drawing: for `Space(fit=...)`, for a view and for labels. `Space.camera` draws it.

    `at` is the camera, the tip of the pyramid; `axes` its x, y and z axes (right, down and forward in the
    image) as unit vectors of the drawing: the rows of R when the drawing is in world coordinates. The
    image is `size` in front of the tip, with a small triangle (`mark`) over its top edge. `image` are the
    x and the y of its sides at distance 1; for a ray to cross it at the pixel of a given K, take
    ((-cx / fx, (W - cx) / fx), (-cy / fy, (H - cy) / fy)).

    `corners` are those of the image, `points` all that is drawn, `edges` its lines for
    `place(avoid=...)`, `faces` its sides for `place(inside=...)`."""

    def __init__(self, at, axes, size: float = 1, image=((-0.6, 0.6), (-0.42, 0.42))):
        right, down, forward = axes
        (x0, x1), (y0, y1) = image

        def spot(x, y):
            return tuple(at[k] + size * (forward[k] + x * right[k] + y * down[k]) for k in range(3))

        self.at = tuple(at)
        self.corners = [spot(x0, y0), spot(x1, y0), spot(x1, y1), spot(x0, y1)]
        self.mark = [spot(-0.2, y0), spot(0.2, y0), spot(0, y0 - 0.24)]
        self.points = [self.at] + self.corners + self.mark
        sides = list(zip(self.corners, self.corners[1:] + self.corners[:1]))
        self.edges = [(self.at, q) for q in self.corners] + sides + list(zip(self.mark, self.mark[1:] + self.mark[:1]))
        self.faces = [self.corners] + [[self.at, p, q] for p, q in sides]


class Space(Plane):
    """Space seen from a direction, drawn without perspective: turned `turn` degrees about the z axis,
    looked at from `tilt` degrees above the horizon. Shapes take points (x, y, z). By default x comes
    towards you to the lower left, y goes to the right and z up the page, as in textbooks.
    `line` and `grid_image` are for the plane only."""

    def __init__(self, x=(-3, 3), y=(-3, 3), z=(-3, 3), *, turn: float = -115, tilt: float = 22,
                 scale: float = 40, pad: float = 22, title: str | None = None, fit=None):
        """`fit`: points of space whose drawing the frame is cut to, instead of the whole box (a flat or
        slanted shape in a tall box leaves wide empty bands otherwise)."""
        self.box = (x, y, z)
        self._view = View(turn, tilt)
        self._r = self._view._r
        corners = [self._project(q) for q in fit] if fit else [self._project((cx, cy, cz)) for cx in x for cy in y for cz in z]
        us, vs = [u for u, _ in corners], [v for _, v in corners]
        super().__init__((min(us), max(us)), (min(vs), max(vs)), scale=scale, pad=pad, title=title)

    def _project(self, p):
        return self._view.page(p)

    def px(self, p):
        return Plane.px(self, self._project(p)) if len(p) == 3 else Plane.px(self, p)

    def project(self, p) -> tuple[float, float]:
        """Where a point of space falls on the page, in the units of the page (before scaling)."""
        return self._project(p)

    @staticmethod
    def best_view(vectors, turns=range(-160, -64, 5), tilts=(12, 18, 24, 30, 36), axes: bool = True, faces=(),
                  min_seen: float = 0.6, axis_lines: bool = False, score=None):
        """The (turn, tilt) that shows `vectors` best: each drawn at least `min_seen` of its length (when
        some view allows it), none lying on another or on an axis, the axes apart. The default turns keep
        the textbook view, x towards you. Pass it on: `Space(..., turn=t, tilt=e)` with
        `t, e = Space.best_view([u, v])`. `faces` are normals of flat shapes to show open, never edge-on. `axis_lines=True` keeps arrows off
        the negative halves of the axes too.

        When the arrows start at several points, or are drawn in several pictures seen from one side, give
        them in groups, `best_view([[a, b], [c, d]])`: only arrows of one group are kept apart.

        A scene with wishes of its own gives a `score`: a function of a `View`, which holds what each
        side shows, that returns a number (or a tuple) to make as large as possible, or None for a side
        that will not do. The first of equal sides wins. It takes the place of every rule above; they
        choose only if it refuses every side.

            Space.best_view([[a, b], [c, d]], score=lambda v: min(min(v.gaps, default=2), 2 * min(v.seen)))
        """
        items = [list(v) for v in vectors]
        groups = items if any(hasattr(c, "__len__") for v in items for c in v[:1]) else [items]
        groups = [[tuple(float(c) for c in v) for v in group] for group in groups]
        groups = [kept for group in groups if (kept := [v for v in group if any(v)])]
        faces = [tuple(float(c) for c in n) for n in faces]
        if score:
            best = None
            for turn in turns:
                for tilt in tilts:
                    value = score(View(turn, tilt, groups, faces))
                    if value is not None and (best is None or value > best[0]):
                        best = (value, (turn, tilt))
            if best:
                return best[1]
        grouped = [(k, v) for k, group in enumerate(groups) for v in group]
        vs, of = [v for _, v in grouped], [k for k, _ in grouped]
        vs_axes = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)] if axes else []

        def rate(t: float, e: float, floor: float) -> float | None:
            a, el = math.radians(t), math.radians(e)
            ca, sa, se, ce = math.cos(a), math.sin(a), math.sin(el), math.cos(el)
            if faces:  # how squarely each face is seen: its normal against the line of sight
                sight = (-sa * ce, -ca * ce, se)
                opens = [abs(sum(x * y for x, y in zip(n, sight))) / (math.sqrt(sum(c * c for c in n)) or 1)
                         for n in faces]
                if min(opens) < 0.35:
                    return None
            every = vs + vs_axes
            shown = [(ca * x - sa * y, ce * z + se * (sa * x + ca * y)) for x, y, z in every]
            seen = [math.hypot(*q) / (math.sqrt(sum(c * c for c in v)) or 1) for q, v in zip(shown, every)]
            if min(seen) < 1e-6 or (vs and min(seen[:len(vs)]) < floor):
                return None
            gap = math.pi
            for i in range(len(shown)):
                for j in range(i + 1, len(shown)):
                    if j < len(vs) and of[i] != of[j]:
                        continue  # they start at different points
                    d = abs(math.atan2(shown[i][1], shown[i][0]) - math.atan2(shown[j][1], shown[j][0])) % (2 * math.pi)
                    d = min(d, 2 * math.pi - d)
                    if axis_lines and (i >= len(vs) or j >= len(vs)):
                        d = min(d, math.pi - d)  # an axis is a whole line: its negative half counts too
                    gap = min(gap, d * 1.5 if i >= len(vs) and j >= len(vs) else d)  # two axes may sit closer
            return min(min(seen[:len(vs)] or [1.0]), 1.0) + gap + (min(min(opens), 0.8) if faces else 0)

        for floor in (min_seen, 0.0):  # without the floor only if no view reached it
            scored = [(sc, (t, e)) for t in turns for e in tilts if (sc := rate(t, e, floor)) is not None]
            if scored:
                return max(scored)[1]
        return (-115, 22)

    def line(self, a, b, color: str = "gray", width: float = 1.4, dashed=False, label: str | None = None):
        """The whole line of space through a and b, as far as the box goes."""
        (x0, x1), (y0, y1), (z0, z1) = self.box
        d = [b[i] - a[i] for i in range(3)]
        lo, hi = -1e9, 1e9
        for k, (low, high) in enumerate(((x0, x1), (y0, y1), (z0, z1))):
            if abs(d[k]) < 1e-12:
                if not low <= a[k] <= high:
                    return self
                continue
            t1, t2 = (low - a[k]) / d[k], (high - a[k]) / d[k]
            lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
        if lo > hi:
            return self
        P = tuple(a[i] + lo * d[i] for i in range(3))
        Q = tuple(a[i] + hi * d[i] for i in range(3))
        A, B = self.px(P), self.px(Q)
        self._line(A, B, color, width, dashed)
        if label:
            self._label(self._label_spot(A, B, 0.92, "left", None), label, color)
        return self

    def axes(self, names=("x", "y", "z"), color: str = "gray", reach: float | None = None):
        (x0, x1), (y0, y1), (z0, z1) = self.box
        for name, a, b in ((names[0], (x0, 0, 0), (x1, 0, 0)), (names[1], (0, y0, 0), (0, y1, 0)),
                           (names[2], (0, 0, z0), (0, 0, z1))):
            A, B = self.px(a), self.px(b)
            self._arrow(A, B, color, 1.2, layer=1)
            dx, dy = B[0] - A[0], B[1] - A[1]
            L = math.hypot(dx, dy) or 1
            self._label((B[0] + dx / L * 12, B[1] + dy / L * 12), name, color)
        return self

    def floor(self, step: float = 1, color: str = GRID):
        """The grid of the plane z = 0."""
        (x0, x1), (y0, y1), _ = self.box
        k = math.ceil(x0 / step)
        while k * step <= x1 + 1e-9:
            self._line(self.px((k * step, y0, 0)), self.px((k * step, y1, 0)), color, 1, layer=0)
            k += 1
        k = math.ceil(y0 / step)
        while k * step <= y1 + 1e-9:
            self._line(self.px((x0, k * step, 0)), self.px((x1, k * step, 0)), color, 1, layer=0)
            k += 1
        return self

    def grid(self, step: float = 1, color: str = GRID):
        return self.floor(step, color)

    def box_edges(self, origin, a, b, c, color: str = "ink", width: float = 1.4, fill: str | None = None,
                  opacity: float = 0.08):
        """The parallelepiped on the edges a, b, c from `origin` (a box, slanted or not): its twelve
        edges, those meeting at the corner furthest from the reader dashed, as hidden."""
        o = tuple(float(v) for v in origin)
        corner = {(i, j, k): tuple(o[n] + i * a[n] + j * b[n] + k * c[n] for n in range(3))
                  for i in (0, 1) for j in (0, 1) for k in (0, 1)}
        ca, sa, se, ce = self._r
        into = (sa * ce, ca * ce, -se)  # the direction into the page
        hidden = max(corner, key=lambda key: sum(x * y for x, y in zip(corner[key], into)))
        if fill:
            for face in (((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)),
                         ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1))):
                self.polygon([corner[q] for q in face], fill, opacity, stroke=False)
        for key, p in corner.items():
            for n in range(3):
                if key[n] == 0:
                    other = tuple(1 if m == n else key[m] for m in range(3))
                    dashed = hidden in (key, other)
                    self._line(self.px(p), self.px(corner[other]), "light" if dashed else color, width, dashed=dashed)
        return self

    def camera(self, camera: Camera, color: str = "gray"):
        """Draws a `Camera`: its pyramid, the image a little darker, the mark over its top edge. Returns its
        edges, for `place(avoid=...)`.

            cam = Camera(C, R, size=1.2)
            f = Space(x, y, z, fit=[*points, *cam.points]); lines = f.camera(cam, "blue")
        """
        self.polygon(camera.corners, color, opacity=0.12, width=1.2)
        for q in camera.corners:
            self.segment(camera.at, q, color, width=1.1)
        self.polygon(camera.mark, color, opacity=0.4, width=1.0)
        return camera.edges

    def drop(self, p, color: str = "light", axes: bool = True):
        """Dashed guides from a point to the floor (z = 0), above or below it, and from there across to
        the axes (`axes=False` keeps only the first), to show where it is."""
        x, y, z = p
        self._line(self.px((x, y, 0)), self.px((x, y, z)), color, 1.2, dashed=True, layer=1)
        if axes:
            self._line(self.px((x, 0, 0)), self.px((x, y, 0)), color, 1.2, dashed=True, layer=1)
            self._line(self.px((0, y, 0)), self.px((x, y, 0)), color, 1.2, dashed=True, layer=1)
        return self


class Chart(Plane):
    """A chart: x and y each with a scale of its own, so that both sides fill the drawing (a histogram, a
    curve of grey levels, an error against a parameter). `x` and `y` are the ranges, `width` and `height`
    the size of the area inside the axes, in pixels. `xticks`, `yticks` are the numbers to write along the
    axes, each a value or (value, text); `names` what the axes measure, as in `note`.

    Everything takes points in the units of the axes, also `segment`, `point`, `polygon`, `note`, `label` and
    `place` of `Plane` (but nothing that needs true angles or lengths).

        f = Chart((0, 255), (0, 40), xticks=(0, 128, 255), names=("grey level", "pixels"))
        f.columns(counts, start=0, colors={t: "orange"}); f.mark(t + 0.5, "$t$", "purple")
    """

    def __init__(self, x, y, *, width: float = 320, height: float = 160, xticks=(), yticks=(), names=("", ""),
                 title: str | None = None):
        self._margins = left, top, right, bottom = 44, 40 if names[1] else 26, 24, 46 if names[0] else 30
        super().__init__(x, y, scale=1, pad=left)
        _Drawing.__init__(self, width + left + right, height + top + bottom, title)
        self._sx, self._sy = width / (self.x1 - self.x0), height / (self.y1 - self.y0)
        self.numbered = True
        x0, y0, x1, y1 = self._inner()
        floor = self.px((self.x0, min(max(0, self.y0), self.y1)))[1]  # the x axis lies at 0 when 0 is in view
        self._line((x0, floor), (x1, floor), "gray", 1.2)
        self._line((x0, y0), (x0, y1), "gray", 1.2)
        tick = lambda t: t if isinstance(t, tuple) else (t, _fmt(round(t, 6)))
        for v, text in map(tick, xticks):
            X = self.px((v, self.y0))[0]
            self._line((X, floor), (X, floor + 4), "gray", 1.2)
            self._label((X, y1 + 13), text, "gray", size=12, upright=True)
        for v, text in map(tick, yticks):
            Y = self.px((self.x0, v))[1]
            self._line((x0 - 4, Y), (x0, Y), "gray", 1.2)
            self._label((x0 - 8, Y), text, "gray", "end", size=12, upright=True)
        self._label((x1, y1 + 32), names[0], "gray", "end", size=12, upright=True)
        self._label((x0 - 30, y0 - 29), names[1], "gray", "start", size=12, upright=True)

    def px(self, p) -> tuple[float, float]:
        left, top, *_ = self._margins
        return left + (float(p[0]) - self.x0) * self._sx, top + (self.y1 - float(p[1])) * self._sy

    def _inner(self):
        left, top, right, bottom = self._margins
        return left, top, self.width - right, self.height - bottom

    def place(self, at, text: str, avoid=(), dist: float = 13, axes: bool | None = False, inside=()) -> dict:
        return super().place(at, text, avoid, dist, axes, inside)

    def columns(self, heights, start: float = 0, wide: float = 1, color: str = "gray", colors=None, opacity: float = 0.55):
        """A column per number, standing on 0: the k-th covers `start + k * wide` to the next one (start
        half a step earlier to centre whole values on their tick). `colors` {k: colour} picks some out."""
        gap = 0.06 * wide if wide * self._sx > 6 else 0
        for k, h in enumerate(heights):
            if h:
                a, b = self.px((start + k * wide + gap, h)), self.px((start + (k + 1) * wide - gap, 0))
                self._rect(a[0], min(a[1], b[1]), b[0], max(a[1], b[1]), (colors or {}).get(k, color), opacity, layer=1)
        return self

    def curve(self, f, color: str = "blue", width: float = 2, lo: float | None = None, hi: float | None = None, dashed=False):
        """A curve: a function of x drawn from `lo` to `hi` (the whole axis by default), or a list of points
        joined in order. What leaves the chart is cut off."""
        if callable(f):
            lo, hi = self.x0 if lo is None else lo, self.x1 if hi is None else hi
            f = [(lo + (hi - lo) * k / 240, f(lo + (hi - lo) * k / 240)) for k in range(241)]
        x0, y0, x1, y1 = self._inner()
        points = " ".join(f"{_n(X)},{_n(Y)}" for X, Y in map(self.px, f))
        key = hashlib.sha1(f"{points}{color}{width}{self.width}{self.height}".encode()).hexdigest()[:10]
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self._add(3, f'<clipPath id="c{key}"><rect x="{_n(x0)}" y="{_n(y0 - 2)}" width="{_n(x1 - x0)}" height="{_n(y1 - y0 + 4)}"/>'
                     f'</clipPath><polyline clip-path="url(#c{key})" points="{points}" fill="none" stroke="{colour(color)}" '
                     f'stroke-width="{width}"{dash} stroke-linejoin="round"/>')
        return self

    def mark(self, x: float, text: str = "", color: str = "purple"):
        """A dashed line up the chart at x, with words over it."""
        self._line(self.px((x, self.y0)), self.px((x, self.y1)), color, 1.5, dashed=True, layer=3)
        self._label((self.px((x, self.y1))[0], self._margins[1] - 10), text, color, size=12, upright=True)
        return self


def fit(points, room: float, high: float = 30.0, low: float = 8.0, margin: float = 1, clear: float = 0):
    """A whole-number frame around the points, and the scale at which its longer side takes `room`
    pixels (between `low` and `high`): `Plane(*fit(...)[:2], scale=fit(...)[2])`. `margin` is in units;
    `clear` asks for that many pixels around the points as well, for their labels."""
    xs, ys = [q[0] for q in points], [q[1] for q in points]
    for _ in range(3):
        x = (math.floor(min(xs)) - margin, math.ceil(max(xs)) + margin)
        y = (math.floor(min(ys)) - margin, math.ceil(max(ys)) + margin)
        scale = max(low, min(high, room / max(x[1] - x[0], y[1] - y[0])))
        if margin * scale >= clear:
            break
        margin = math.ceil(clear / scale)
    return x, y, scale


def tick_step(scale: float) -> int:
    """A step for grid numbers that stay readable at this scale (at least about 26 px apart)."""
    if scale >= 24:
        return 1
    if scale >= 14:
        return 2
    for step in (5, 10, 20, 50, 100):
        if step * scale >= 26:
            return step
    return 200


def _fmt(v: float) -> str:
    return (str(int(v)) if float(v).is_integer() else f"{v:g}").replace("-", "−")


class Row:
    """Drawings side by side, each with an optional caption under it ("words, $maths$"), and an
    optional sign between them: one for every gap ("→"), or one per gap (["+", "="])."""

    def __init__(self, *drawings, captions=None, between: str | None = None, gap: float = 28,
                 title: str | None = None):
        self.drawings, self.captions, self.between, self.gap, self.title = drawings, captions, between, gap, title

    def svg(self) -> str:
        # a caption wider than its drawing wraps onto more lines (a translation is often longer)
        lines = [_wrap(c or "", d.width) for c, d in zip(self.captions or [], self.drawings)]
        cap_h = (24 + 16 * (max((len(ls) for ls in lines), default=1) - 1)) if self.captions else 0
        height = max(d.height for d in self.drawings) + cap_h
        parts, x = [], 0.0
        for i, d in enumerate(self.drawings):
            sign = (self.between[i - 1] if i - 1 < len(self.between) else None) if isinstance(self.between, (list, tuple)) else self.between
            if i and sign:
                parts.append(f'<text x="{_n(x - self.gap / 2)}" y="{_n((height - cap_h) / 2)}" text-anchor="middle" '
                             f'dominant-baseline="central" font-size="22" fill="{PALETTE["gray"]}">{html.escape(sign)}</text>')
            top = (height - cap_h - d.height) / 2
            parts.append(f'<g transform="translate({_n(x)} {_n(top)})">{d.body()}</g>')
            if self.captions and i < len(self.captions) and self.captions[i]:
                first = height - cap_h + 11.5
                for k, line in enumerate(lines[i]):  # central, as labels are: a subscript hangs as low as in a label
                    parts.append(f'<text x="{_n(x + d.width / 2)}" y="{_n(first + 16 * k)}" text-anchor="middle" '
                                 f'dominant-baseline="central" font-size="13" fill="{PALETTE["gray"]}">{_mixed(line)}</text>')
            x += d.width + self.gap
        width = x - self.gap
        label = f' aria-label="{html.escape(self.title)}"' if self.title else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_n(width)} {_n(height)}" width="{_n(width)}" '
                f'height="{_n(height)}" role="img"{label} font-family="{FONT}" font-size="15">{"".join(parts)}</svg>')


def _text_width(text: str, size: float = 13) -> float:
    """About how wide a caption is drawn: maths counts what it shows, not its LaTeX."""
    shown = re.sub(r"\\[A-Za-z]+|[_^{}$]", "", text)
    return 0.52 * size * len(shown)


def _wrap(text: str, width: float, size: float = 13) -> list[str]:
    """A caption broken into lines no wider than `width`, never inside `$…$`."""
    words, buf = [], []
    for w in text.split(" "):  # keep a $…$ group whole
        buf.append(w)
        if " ".join(buf).count("$") % 2 == 0:
            words.append(" ".join(buf))
            buf = []
    if buf:
        words.append(" ".join(buf))
    lines, line = [], ""
    for w in words:
        trial = f"{line} {w}".strip()
        if line and _text_width(trial, size) > width - 8:
            lines.append(line)
            line = w
        else:
            line = trial
    return lines + [line] if line else lines or [""]


def row(*drawings, **kw) -> Row:
    return Row(*drawings, **kw)


def canvas(width: float, height: float, title: str | None = None) -> Plane:
    """A drawing in pixels, y down: a point (x, y) is the pixel (x, y). For matrices and layouts."""
    return Plane(x=(0, width), y=(0, height), y_down=True, scale=1, pad=0, title=title)


def matrix(values, cell=44, title: str | None = None, **kw) -> Plane:
    """One matrix on a drawing of its own, just large enough (room for `heads` and `names` included);
    the options are those of `Plane.matrix`. Put several in a row: `row(matrix(L), matrix(U), between="·")`."""
    cw, ch = (cell, cell) if isinstance(cell, (int, float)) else cell
    m, n = len(values), max(len(r) for r in values)
    names = kw.get("names") or []
    left = 10 + (max(_text_width(h if isinstance(h, str) else h[0], 15) for h in names) + 14 if names else 0)
    label = kw.get("label")
    left += _text_width(label if isinstance(label, str) else label[0], 15) + 14 if label else 0
    top = 8 + (22 if kw.get("heads") else 0)
    f = canvas(left + n * cw + 10, top + m * ch + 8, title)
    f.matrix(values, at=(left, top), cell=cell, **kw)
    return f


def image(values, cell: float = 34, title: str | None = None, **kw) -> Plane:
    """One image on a drawing of its own, just large enough; the options are those of `Plane.image`. Put
    several in a row: `row(image(I), image(response, signed=True, full=4), between="→")`."""
    edge = 20 if kw.get("index") else 4
    f = canvas(edge + len(values[0]) * cell + 4, edge + len(values) * cell + 4, title)
    f.image(values, at=(edge, edge), cell=cell, **kw)
    return f


def bar_scale(*lists) -> tuple[float, float]:
    """The scale of a row of `bars` panels that are compared: (the largest size among the numbers, at
    least 1; how far the lowest one is below 0). Give it every list of the row."""
    flat = [float(v) for values in lists for v in values if not isinstance(v, str)] or [0.0]
    return max(max(map(abs, flat)), 1.0), max(0.0, -min(flat))


def bars(values, title: str, scale=None, names=("R", "G", "B"), colors=("red", "green", "blue"),
         swatch: bool = False, white: float | None = None, level=None) -> Plane:
    """A few numbers as bars with the numbers on them and a title over them; a negative one hangs under
    the line. An entry that is a letter ("t") is an unknown: its name, and no bar. Panels that stand in
    one row share `scale=bar_scale(x, y, …)`, so their heights compare and their base lines meet.

    By default the numbers are a colour, R, G and B. `swatch=True` shows that colour beside the bars, at
    full brightness (its largest channel fills the screen's), so swatches compare by hue; with `white`,
    the number shown as full light, they compare by brightness too. For other numbers give `names`,
    written under the bars, and `colors`, one for all or a list. `level` (value, text) is a dashed line
    across the bars; in a row with a shared scale give its value to `bar_scale` too, `bar_scale(x, y, [value])`.
    Other than three numbers need both `names` and `colors` (two make do with R and G). Numbers are written with
    at most two decimals. Words come out as in `note`; a title or a name that is all maths ("$c_1$") is larger.

        s = bar_scale(x, c)
        row(bars(x, "RGB", s, swatch=True), bars(c, "$P^{-1}x$", s, names=("$c_1$", "$c_2$", "$c_3$"), colors="gray"))
    """
    full, below = scale or bar_scale(values, [level[0]] if level else [])
    colors = [colors] * len(values) if isinstance(colors, str) else colors
    if min(len(names), len(colors)) < len(values):
        raise ValueError(f"bars: {len(values)} numbers, but {len(names)} names and {len(colors)} colors; give one of each per number")
    if level and not -below - 1e-9 <= float(level[0]) <= full + 1e-9:
        raise ValueError(f"bars: the level {level[0]} is outside the scale ({-below:g} to {full:g}); give it to bar_scale too")
    tall, wide, gap = 84.0, 30.0, 12.0
    under = below / full * tall
    base = 30 + under + (16 if round(below, 2) else 0)  # room for the number under a bar
    top = base + tall + 20
    left = 90 if swatch else 14
    right = left + len(values) * (wide + gap) - gap
    width = right + (22 if swatch else 14)

    def size(text):
        return 15 if re.fullmatch(r"\$[^$]+\$", text) else 12

    def write(at, text, color):
        f._label(f.px(at), text, color, size=size(text), upright=True)

    aside = max(0.0, _text_width(title, size(title)) + 8 - width) / 2  # a title wider than the bars: room on both sides
    left, right, width = left + aside, right + aside, width + 2 * aside
    beside = max(width + 44, right + 12 + _text_width(level[1], 12)) if level else width
    f = Plane(x=(0, beside), y=(0, top + 25), scale=1, pad=0)
    write((width / 2, top + 13), title, "ink")  # clear of the tallest number, also with a subscript
    if swatch:
        known = not any(isinstance(v, str) for v in values)
        f.swatch((aside + 8, base + 8), 60, rgb(values, white or max(max(values), 1)) if known else None)
    f.segment((left - 6, base), (right + 6, base), "gray", width=1.2)
    spots = []  # the middle of each bar and the height of its number
    for k, (v, name, color) in enumerate(zip(values, names, colors)):
        x0 = left + k * (wide + gap)
        if isinstance(v, str):
            spots.append((x0 + wide / 2, base + 12))
            f.label(spots[-1], v, "ink")
        else:
            h, shown = float(v) / full * tall, round(float(v), 2)
            if v:
                f.polygon([(x0, base), (x0 + wide, base), (x0 + wide, base + h), (x0, base + h)], color, opacity=0.8,
                          stroke=False)
            spots.append((x0 + wide / 2, base + h + (11 if shown >= 0 else -11)))
            f.label(spots[-1], _fmt(shown), "ink", upright=True)
        write((x0 + wide / 2, 10), name, color if color != "gray" else "ink")
    if level:  # broken at a bar whose number it would cross: a dash beside a number reads as a minus
        y = base + float(level[0]) / full * tall
        ends = [left - 8]
        for x, at in spots:
            if abs(at - y) < 12:
                ends += [x - wide / 2 - 3, x + wide / 2 + 3]
        ends.append(right + 8)
        for a, b in zip(ends[::2], ends[1::2]):
            if b - a >= 14 or b == ends[-1]:  # a stub reads as a minus too; the last leads to the text
                f.segment((a, y), (b, y), "ink", width=1.1, dashed=True)
        f.note((right + 12, y), level[1], "ink", anchor="start")
    return f


def bitmap(mask, cell=18, outline=None, gone=(), new=(), title: str | None = None) -> Plane:
    """A binary image as one sees it: white pixels are 1, black ones 0. `outline` ((i0, j0), (i1, j1))
    draws a purple box around cells, corners included (a structuring element); `gone` cells are drawn
    as just removed (red), `new` ones as just added (green)."""
    rows, cols = len(mask), len(mask[0])
    f = canvas(cols * cell + 8, rows * cell + 8, title)
    f._rect(4, 4, 4 + cols * cell, 4 + rows * cell, "ink", 0.9, layer=0)
    for i in range(rows):
        for j in range(cols):
            x, y = 4 + j * cell, 4 + i * cell
            colour = "red" if (i, j) in gone else "green" if (i, j) in new else None
            if mask[i][j] or colour:
                f._rect(x + 0.6, y + 0.6, x + cell - 0.6, y + cell - 0.6, "#ffffff", 1, layer=1)
            else:
                f._rect(x, y, x + cell, y + cell, "ink", 0, "#4b5563", 0.5, layer=1)
            if colour:
                f._rect(x + 0.6, y + 0.6, x + cell - 0.6, y + cell - 0.6, colour, 0.55, layer=1)
    if outline:
        (i0, j0), (i1, j1) = outline
        f._rect(4 + j0 * cell, 4 + i0 * cell, 4 + (j1 + 1) * cell, 4 + (i1 + 1) * cell, "purple", 0.12, "purple", 2.4, 3)
    return f


class Widget:
    """An interactive component of the web (`web/src/lib/widgets/`), its settings, and a drawing to
    show until it starts (and where scripts do not run)."""

    KINDS = {"gaussian", "hsv", "integral-image", "linear-map", "mix", "morphology", "otsu", "resize", "vectors"}

    # The words of the widgets that have English of their own, for a Vietnamese page (`lang="vi"`).
    _ARROWS = {"hint": "Kéo đầu hai mũi tên (hoặc chọn một đầu rồi dùng các phím mũi tên).", "reset": "Làm lại"}
    VIETNAMESE = {
        "linear-map": {**_ARROWS, "areas": "diện tích", "flipped": "lật hình",
                       "flat": "mọi thứ rơi vào một đường thẳng (hoặc một điểm)",
                       "plane": "Một ánh xạ tuyến tính của mặt phẳng", "matrix": "Ma trận"},
        "vectors": {**_ARROWS, "angle": "góc", "shadow": "bóng của {b} trên {a}: dài {n}", "plane": "Hai vectơ"},
    }

    def __init__(self, kind: str, config: dict, fallback=None, lang: str = "en"):
        """`lang` is the page's language: the words the config does not give itself (its `labels`) are
        then in it."""
        if kind not in self.KINDS:
            raise ValueError(f"no widget {kind!r}; there are {sorted(self.KINDS)}")
        if lang == "vi" and kind in self.VIETNAMESE:
            config = {**config, "labels": {**self.VIETNAMESE[kind], **config.get("labels", {})}}
        self.kind, self.config, self.fallback = kind, config, fallback

    def html(self) -> str:
        fallback = to_html(self.fallback) if self.fallback is not None else ""
        config = html.escape(json.dumps(self.config, separators=(",", ":")), quote=True)
        return f'<div class="widget" data-widget="{self.kind}" data-config="{config}">{fallback}</div>'


def to_html(drawing) -> str:
    """What a figure function returned, as one line of HTML."""
    if isinstance(drawing, Widget):
        out = drawing.html()
    elif isinstance(drawing, str):
        out = drawing
    elif hasattr(drawing, "svg"):
        out = drawing.svg()
    else:
        raise TypeError(f"a figure must return a Plane, Space, Row, Widget or an SVG string, not {type(drawing).__name__}")
    return out.replace("\n", " ")

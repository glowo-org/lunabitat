"""The figures of grid-detector (D-020, D-022). The problem has no variants: every function gets p = None.

Green is a true box or a kept one, orange an answer that is off, blue a cell that answers and what it says. The
glyphs are ink on white; nothing here comes from a trained network. Coordinates are those of the problem: pixels
of the 96 x 96 picture, its top-left corner at (0, 0).

`cells`: a picture under its grid, with the cells that hold a centre, and the cell of the brief's Example close up.
`same_error`: a shift of 2 pixels each way on a small and on a large box; the IoUs are computed.
`three_answers`: a toy glyph that three cells report, before and after NMS.
`between_or_each`: the mean of four boxes, and the four cells that hold their centres.
"""
import math

from draw import Plane, row

STRIDE, SIZE = 8, 96
WORDS = {
    "en": {"iou": "IoU", "before": "before NMS", "after": "after NMS", "mean": "one box for the picture",
           "each": "one answer per cell", "cell": "row 2, column 5"},
    "vi": {"iou": "IoU", "before": "trước NMS", "after": "sau NMS", "mean": "một hộp cho cả ảnh",
           "each": "mỗi ô một câu trả lời", "cell": "hàng 2, cột 5"},
}
SHAPES = {  # strokes in a box from (-1, -1) to (1, 1), y down
    "plus": [(-1, 0, 1, 0), (0, -1, 0, 1)],
    "cross": [(-1, -1, 1, 1), (-1, 1, 1, -1)],
    "square": [(-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)],
    "triangle": [(0, -1, 1, 1), (1, 1, -1, 1), (-1, 1, 0, -1)],
    "ring": [(math.cos(a * math.pi / 12), math.sin(a * math.pi / 12), math.cos((a + 1) * math.pi / 12),
              math.sin((a + 1) * math.pi / 12)) for a in range(24)],
}


def _corners(b):
    return [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]


def _centre(b):
    return (b[0] + b[2]) / 2, (b[1] + b[3]) / 2


def _cell(b):
    """The cell that holds the centre of a box, as a box."""
    x, y = (STRIDE * math.floor(v / STRIDE) for v in _centre(b))
    return x, y, x + STRIDE, y + STRIDE


def _glyph(f, kind, b, width=3.0):
    """The strokes of a glyph, their ink reaching to the sides of its box b."""
    (cx, cy), m = _centre(b), width / 2 / f.s
    w, h = (b[2] - b[0]) / 2 - m, (b[3] - b[1]) / 2 - m
    for x0, y0, x1, y1 in SHAPES[kind]:
        f.segment((cx + w * x0, cy + h * y0), (cx + w * x1, cy + h * y1), "ink", width=width)


def _grid(f, lo, hi):
    for k in range(lo, hi + 1, STRIDE):
        f.segment((k, lo), (k, hi), "light", width=0.8)
        f.segment((lo, k), (hi, k), "light", width=0.8)


def _picture(scale, pad=20):
    return Plane(x=(0, SIZE), y=(0, SIZE), y_down=True, scale=scale, pad=pad)


def _iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    inter = max(w, 0) * max(h, 0)
    area = lambda q: (q[2] - q[0]) * (q[3] - q[1])
    return inter / (area(a) + area(b) - inter)


SCENE = [("cross", (32, 12, 56, 24)), ("ring", (9, 50, 35, 76)), ("triangle", (54, 55, 84, 83))]


def cells(p, lang="en"):
    """The picture with its grid on the left, the cell of the Example (row 2, column 5) on the right."""
    f = _picture(2.9, pad=26)
    _grid(f, 0, SIZE)
    f.polygon(_corners((0, 0, SIZE, SIZE)), "gray", opacity=0, width=1.2)
    for kind, b in SCENE:
        f.polygon(_corners(_cell(b)), "blue", opacity=0.3, width=1.8)
        _glyph(f, kind, b)
        f.polygon(_corners(b), "green", opacity=0, width=2)
        f.point(_centre(b), color="blue", r=3.4)
    f.arrow((0, -4), (15, -4), "gray", width=1.4)
    f.arrow((-4, 0), (-4, 15), "gray", width=1.4)
    f.label((19, -4), "x", "gray")
    f.label((-4, 19), "y", "gray")

    b = SCENE[0][1]
    x0, y0, x1, y1 = _cell(b)
    cx, cy = _centre(b)
    g = Plane(x=(x0 - 1.5, x1 + 4.5), y=(y0 - 2.5, y1 + 1.5), y_down=True, scale=19, pad=4)
    g.polygon(_corners((x0, y0, x1, y1)), "blue", opacity=0.14, width=1.8)
    g.segment((x0, cy), (cx, cy), "blue", width=2)
    g.segment((cx, y0), (cx, cy), "blue", width=2)
    g.point((cx, cy), color="blue", r=4.6)
    g.label((cx, cy), "(x_c, y_c)", "blue", offset=(6, 17), anchor="start")
    g.label(((x0 + cx) / 2, cy), "0.5", "blue", offset=(0, 14))
    g.label((cx, (y0 + cy) / 2), "0.25", "blue", offset=(7, 0), anchor="start")
    g.note((x0, y0), f"$x = {x0}$", offset=(0, -12))
    g.note((x1, y0), f"${x1}$", offset=(0, -12))
    g.note((x1, y0), f"$y = {y0}$", offset=(9, 4), anchor="start")
    g.note((x1, y1), f"${y1}$", offset=(9, 0), anchor="start")
    g.note(((x0 + x1) / 2, y1), WORDS[lang]["cell"], "blue", offset=(0, 16))
    return row(f, g, gap=36)


def same_error(p, lang="en"):
    """Two true boxes at one scale, each with an answer 2 pixels off both ways."""
    f = Plane(x=(0, 66), y=(-1, 49), y_down=True, scale=5.4, pad=8)
    for x, y, side in ((3, 28, 12), (22, 0, 40)):
        true = (x, y, x + side, y + side)
        off = tuple(v + 2 for v in true)
        f.polygon(_corners(true), "green", opacity=0.12, width=2.2)
        f.polygon(_corners(off), "orange", opacity=0.12, width=2.2)
        f.note((x + side / 2 + 1, y + side + 2), f"{WORDS[lang]['iou']} ${_iou(true, off):.2f}$", "ink", offset=(0, 15))
    return f


RING = (33, 30, 61, 58)  # its centre (47, 44) lies in row 5, column 5, near the right side of the cell
ANSWERS = [  # score, centre, and where the score is written: beside the box, off the others
    ("0.93", (47, 44), (33, 55), (-7, 0), "end"),        # the cell that holds the centre
    ("0.81", (49.5, 45), (63.5, 50), (7, 0), "start"),   # its right neighbour
    ("0.74", (46, 39.4), (39, 25.4), (0, -11), "middle"),  # its upper neighbour
]


def three_answers(p, lang="en"):
    """The boxes of three neighbouring cells for one glyph, and the one that is left."""
    side = (RING[2] - RING[0]) / 2
    drawings = []
    for shown in (ANSWERS, ANSWERS[:1]):
        f = Plane(x=(24, 72), y=(16, 64), y_down=True, scale=5, pad=4)
        for k in range(24, 73, STRIDE):
            f.segment((k, 16), (k, 64), "light", width=0.8)
        for k in range(16, 65, STRIDE):
            f.segment((24, k), (72, k), "light", width=0.8)
        _glyph(f, "ring", RING, 3.5)
        for n, (score, c, at, offset, anchor) in reversed(list(enumerate(shown))):
            color = "orange" if n else "green"
            b = (c[0] - side, c[1] - side, c[0] + side, c[1] + side)
            f.polygon(_corners(_cell(b)), color, opacity=0.28, stroke=False)
            f.polygon(_corners(b), color, opacity=0, width=2.2)
            f.point(c, color=color, r=3.4)
            f.label(at, score, color, offset=offset, anchor=anchor)
        drawings.append(f)
    return row(*drawings, captions=[WORDS[lang]["before"], WORDS[lang]["after"]], between="→", gap=44)


FOUR = [("plus", (8, 9, 34, 33)), ("ring", (60, 5, 84, 31)), ("cross", (10, 62, 32, 86)), ("triangle", (57, 58, 87, 86))]


def between_or_each(p, lang="en"):
    """Four glyphs twice: with the mean of their boxes, and with the cells that hold their centres."""
    left, right = _picture(2.6, pad=6), _picture(2.6, pad=6)
    _grid(right, 0, SIZE)
    for f in (left, right):
        f.polygon(_corners((0, 0, SIZE, SIZE)), "gray", opacity=0, width=1.2)
    mean = tuple(sum(b[k] for _, b in FOUR) / len(FOUR) for k in range(4))
    left.polygon(_corners(mean), "orange", opacity=0.12, width=2.4)
    for kind, b in FOUR:
        _glyph(left, kind, b)
        right.polygon(_corners(_cell(b)), "blue", opacity=0.35, width=1.6)
        _glyph(right, kind, b)
        right.polygon(_corners(b), "green", opacity=0, width=2)
    return row(left, right, captions=[WORDS[lang]["mean"], WORDS[lang]["each"]], gap=36)

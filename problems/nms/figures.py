"""The two rounds of NMS on four boxes of two objects. The problem has no variants: the function gets p = None.

A box goes by its score. The middle box is there for the trap: it overlaps both kept boxes by more than the
threshold, but it is dropped in the first round, so in the second it can drop nothing.
"""
from draw import Plane, row

W, H = 10, 14
BOXES = {"0.9": (0, 1), "0.8": (4.4, 0), "0.7": (8.8, 1.5), "0.6": (10.6, 2.7)}  # score: top left corner
OBJECTS = [(5, 8), (14, 8.6)]  # the centre of each object
LIMIT = 0.3


def _corners(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _box(score):
    x, y = BOXES[score]
    return x, y, x + W, y + H


def _overlap(a, b):
    """The box that two boxes share, and their IoU."""
    a, b = _box(a), _box(b)
    shared = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    area = max(0, shared[2] - shared[0]) * max(0, shared[3] - shared[1])
    return shared, area / (2 * W * H - area)


def _round(best, iou_at, before=(), gone=()):
    """One round: `best` is kept; `before` were kept and `gone` dropped in earlier rounds. `iou_at` is the x of the
    IoU inside the shared area, clear of the edges of other boxes."""
    f = Plane(x=(0, 21), y=(-1.6, 18), y_down=True, scale=15, pad=8)
    for x, y in OBJECTS:
        f.ellipse((x, y), (4.3, 0), (0, 6.2), "gray", opacity=0.13, width=0)
    for score in BOXES:
        x0, y0, x1, y1 = _box(score)
        color, dashed = "blue", False
        if score == best or score in before:
            color = "green"
        elif score in gone:
            color, dashed = "light", True
        else:
            shared, iou = _overlap(best, score)
            if iou > LIMIT:
                color, dashed = "gray", True
                f.polygon(_corners(*shared), "green", opacity=0.2, stroke=False)
                f.label((iou_at, (shared[1] + shared[3]) / 2), f"IoU {iou:.2f}", upright=True)
        f.polygon(_corners(x0, y0, x1, y1), color, opacity=0, width=2.6 if color == "green" else 1.8, dashed=dashed)
        name = "gray" if dashed else color
        if score == "0.6":  # the right corners of the last two: the left ones lie among other edges
            f.label((x1, y1), score, name, offset=(0, 13), anchor="end")
        elif score == "0.7":
            f.label((x1, y0), score, name, offset=(0, -10), anchor="end")
        else:
            f.label((x0, y0), score, name, offset=(0, -10), anchor="start")
    return f


def two_rounds(p):
    return row(_round("0.9", 6.6), _round("0.7", 16.6, before=["0.9"], gone=["0.8"]), gap=26)

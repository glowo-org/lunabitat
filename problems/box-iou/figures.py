"""The two pairs of boxes of the Example: one that overlaps, with its IoU as a fraction of areas, and one apart."""
from draw import Plane, row

A, B0, B1 = (0, 0, 2, 2), (1, 1, 3, 3), (5, 5, 6, 6)  # the boxes of the Example
S = 36  # one scale for all parts: an area is as large in one as in the other


def _corners(box):
    x1, y1, x2, y2 = box
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def _shared(a, b):
    """The sides of the intersection: where it starts, its width and its height (negative across a gap)."""
    x, y = max(a[0], b[0]), max(a[1], b[1])
    return x, y, min(a[2], b[2]) - x, min(a[3], b[3]) - y


def _pair(size):
    f = Plane(x=(0, size), y=(0, size), y_down=True, scale=S, pad=22)
    f.grid()
    f.numbers()
    f.polygon(_corners(A), "blue")
    return f


def one_seventh(p):
    x, y, w, h = _shared(A, B0)
    shared = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    union = 4 + 4 - w * h

    both = _pair(3)
    both.polygon(_corners(B0), "orange")
    both.polygon(shared, "#fff", opacity=1, stroke=False)
    both.polygon(shared, "green", opacity=0.45)
    both.label((0.5, 0.5), "a[0]", "blue")
    both.label((2.5, 2.5), "b[0]", "orange")

    f = Plane(x=(-1.9, 4.9), y=(-1.7, 3.2), y_down=True, scale=S, pad=4)
    f.polygon([(1, -1.4), (2, -1.4), (2, -0.4), (1, -0.4)], "green", opacity=0.45)
    f.label((1.5, -0.9), str(w * h))
    f.segment((-0.1, 0), (3.1, 0), "ink", 1.6)
    top = 0.2
    outline = [(0, 0), (2, 0), (2, 1), (3, 1), (3, 3), (1, 3), (1, 2), (0, 2)]
    f.polygon([(u, v + top) for u, v in outline], "purple", opacity=0.2)
    for a, b in [((1, 0), (1, 2)), ((0, 1), (2, 1)), ((2, 1), (2, 3)), ((1, 2), (3, 2))]:
        f.segment((a[0], a[1] + top), (b[0], b[1] + top), "#d8b4fe", 1)
    f.label((1.5, 1.5 + top), str(union))
    f.label((-0.3, 0), "IoU =", anchor="end", upright=True)
    f.label((3.3, 0), f"= {w * h}/{union}", anchor="start", upright=True)

    apart = _pair(6)
    apart.polygon(_corners(B1), "orange")
    apart.label((1, 1), "a[0]", "blue")
    apart.label((5.5, 5.5), "b[1]", "orange")
    x, y, w, h = _shared(A, B1)
    apart.arrow((x, y), (x, y + h), "red", width=1.8)
    apart.arrow((x, y + h), (x + w, y + h), "red", width=1.8)
    apart.label((x, y + h / 2), str(h), "red", offset=(8, 0), anchor="start")
    apart.label((x + w / 2, y + h), str(w), "red", offset=(0, -12))
    return row(both, f, apart, gap=22)

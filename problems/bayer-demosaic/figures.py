"""The figure of bayer-demosaic (D-020, D-022). The problem has no variants: the function gets p = None.

Colour is data here: a cell is tinted by the filter over its pixel, and everything else is in ink. The
estimates come from MOSAIC and the kernel K of the page.
"""
from draw import canvas, row

K = [[1, 2, 1], [2, 4, 2], [1, 2, 1]]
MOSAIC = [[0.9, 0.6, 0.8, 0.5, 0.7, 0.4],
          [0.8, 0.2, 0.7, 0.3, 0.3, 0.1],
          [0.7, 0.4, 0.9, 0.5, 0.8, 0.6],
          [0.6, 0.3, 0.5, 0.2, 0.6, 0.2]]
A, B = (2, 4), (0, 0)  # two red pixels (row, column), where green is missing: inside, at the corner
TINT = {"R": "#f9c6c6", "G": "#bfe8c8", "B": "#c3d6fb"}

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"mosaic": "the mosaic", "A": "green in the middle of $A$", "B": "green in the middle of $B$"},
    "vi": {"mosaic": "ảnh khảm", "A": "xanh lá ở giữa $A$", "B": "xanh lá ở giữa $B$"},
}


def _filter(i, j):
    """The colour measured at row i, column j."""
    return "G" if (i + j) % 2 else "B" if i % 2 else "R"


def _box(f, x, y, w, h, **look):
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **look)


def _mosaic():
    """The whole mosaic, with the windows of A and B."""
    cell, left, top = 38, 44, 44
    f = canvas(left + 6 * cell + 6, top + 4 * cell + 26)
    for i, line in enumerate(MOSAIC):
        for j, v in enumerate(line):
            x, y = left + j * cell, top + i * cell
            _box(f, x, y, cell, cell, color=TINT[_filter(i, j)], opacity=1, stroke=False)
            _box(f, x, y, cell, cell, color="#ffffff", opacity=0, width=1)
            f.label((x + cell / 2, y + cell / 2), f"{v}", upright=True)
    for name, (i, j) in (("A", A), ("B", B)):
        x, y = left + (j - 1) * cell, top + (i - 1) * cell
        _box(f, x, y, 3 * cell, 3 * cell, color="ink", opacity=0, width=2.2)
        if name == "B":  # its corner lies outside the mosaic
            f.label((x + cell / 2, y + cell / 2), name)
        else:
            f.label((x + 1.5 * cell, y + 3 * cell + 14), name)
    return f


def _window(at):
    """The 3 x 3 window around `at`: the weight of every pixel, strong where green was measured, and
    under it the weighted sum over the sum of the weights that hit."""
    cell, width, top = 50, 214, 6
    left = (width - 3 * cell) / 2
    f = canvas(width, top + 3 * cell + 62)
    hits = []
    for a in range(3):
        for b in range(3):
            i, j = at[0] + a - 1, at[1] + b - 1
            x, y = left + b * cell, top + a * cell
            if not (0 <= i < len(MOSAIC) and 0 <= j < len(MOSAIC[0])):
                _box(f, x, y, cell, cell, color="light", opacity=0, width=1, dashed=True)
                continue
            green = _filter(i, j) == "G"
            _box(f, x, y, cell, cell, color=TINT["G"] if green else "#f3f4f6", opacity=1, stroke=False)
            _box(f, x, y, cell, cell, color="light", opacity=0, width=1)
            if green:
                hits.append((K[a][b], MOSAIC[i][j]))
                f.label((x + cell / 2, y + 17), f"{MOSAIC[i][j]}", upright=True)
                f.note((x + cell / 2, y + 36), f"× {K[a][b]}", "ink")
            else:
                f.note((x + cell / 2, y + 36), f"× {K[a][b]}", "#9ca3af")
    _box(f, left, top, 3 * cell, 3 * cell, color="ink", opacity=0, width=2.2)

    over = " + ".join(f"{k}·{v}" for k, v in hits)
    under = " + ".join(str(k) for k, _ in hits)
    value = sum(k * v for k, v in hits) / sum(k for k, _ in hits)
    half = 3.1 * len(over) - 4 * len(hits) + 4
    x, y = width / 2 - 20, top + 3 * cell + 36
    f.note((x, y - 11), over, "ink")
    f.segment((x - half, y), (x + half, y), "ink", width=1)
    f.note((x, y + 12), under, "ink")
    f.label((x + half + 7, y), f"= {value:.4g}", anchor="start", upright=True)
    return f


def missing_green(p, lang="en"):
    words = WORDS[lang]
    return row(_mosaic(), _window(A), _window(B), gap=26,
               captions=[words["mosaic"], words["A"], words["B"]])

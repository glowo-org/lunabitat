"""The figure of connected-components (D-020, D-022). The problem has no variants: the function gets p = None.

One colour per component, as the picture of a labelled mask has it; the numbers are the labels.
"""
from draw import canvas

LABELS = [[1, 1, 0, 2],  # the answer of the Example
          [0, 0, 0, 2],
          [3, 0, 4, 0]]
INKS = {1: "blue", 2: "orange", 3: "green", 4: "purple"}


def labels(p):
    """The Example's labels, the first pixel of each component outlined, and the corner where 2 and 4 touch."""
    cell, edge = 52, 3
    cells = [(i, j) for i in range(len(LABELS)) for j in range(len(LABELS[0]))]  # in raster order
    first = {}
    for i, j in cells:
        if LABELS[i][j]:
            first.setdefault(LABELS[i][j], (i, j))
    f = canvas(len(LABELS[0]) * cell + 2 * edge, len(LABELS) * cell + 2 * edge)
    f.matrix(LABELS, at=(edge, edge), cell=cell, brackets=False, shade=0.22,
             fills={(i, j): INKS[LABELS[i][j]] for i, j in cells if LABELS[i][j]},
             dim=[(i, j) for i, j in cells if not LABELS[i][j]])
    for label, (i, j) in first.items():
        x0, y0, x1, y1 = edge + j * cell + 2, edge + i * cell + 2, edge + (j + 1) * cell - 2, edge + (i + 1) * cell - 2
        f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], INKS[label], opacity=0, width=2.4)
    f.ellipse((edge + 3 * cell, edge + 2 * cell), (10, 0), (0, 10), "red", opacity=0, width=2)
    return f

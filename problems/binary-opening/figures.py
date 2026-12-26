"""The figure of binary-opening (D-020, D-022). The problem has no variants: the function gets p = None.

The Example in three steps: the mask, after the erosion (red: removed), after the dilation (green: added).
The colours are those of the concept's widget. The purple box is the one place where the square fits; the
dashed cells are the tail, which does not come back.
"""
from draw import bitmap, row

MASK = [[0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 1]]
R, CELL = 1, 34
N = len(MASK)
CELLS = [(i, j) for i in range(N) for j in range(N)]

# The words drawn under the steps, by the page's language (D-021).
WORDS = {"en": ["the mask", "erosion removes red", "dilation adds green"],
         "vi": ["mặt nạ ban đầu", "co: xoá phần đỏ", "giãn: thêm phần xanh lá"]}


def _step(mask, op):
    """`op` (all or any) over the part of each window that is inside the image."""
    return [[int(op(mask[i][j] for i in range(max(0, y - R), min(N, y + R + 1))
                    for j in range(max(0, x - R), min(N, x + R + 1)))) for x in range(N)] for y in range(N)]


def three_steps(p, lang="en"):
    """The mask, what the erosion leaves of it, and what the dilation grows back."""
    eroded = _step(MASK, all)
    opened = _step(eroded, any)
    on = lambda m: {c for c in CELLS if m[c[0]][c[1]]}
    [(y, x)] = on(eroded)  # the square fits in one place

    last = bitmap(opened, CELL, new=on(opened) - on(eroded))
    for i, j in on(MASK) - on(opened):
        x0, y0 = 4 + j * CELL + 4, 4 + i * CELL + 4
        x1, y1 = x0 + CELL - 8, y0 + CELL - 8
        last.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#f87171", opacity=0, width=1.6, dashed=True)
    return row(bitmap(MASK, CELL, outline=((y - R, x - R), (y + R, x + R))),
               bitmap(eroded, CELL, gone=on(MASK) - on(eroded)), last,
               captions=WORDS[lang], between="→", gap=44)

"""The figure of segmentation-iou (D-020, D-022). The problem has no variants: the function gets p = None.

The two maps of the Example, and the IoU of one class as a fraction of pixels. The colours are those of
its neighbours: a prediction orange and the truth blue (confusion-matrix), shared green and union purple
(box-iou).
"""
from draw import canvas

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"both": "{c} in both: {n}", "either": "{c} in at least one: {n}"},
    "vi": {"both": "{c} ở cả hai: {n}", "either": "{c} ở ít nhất một bên: {n}"},
}

PRED, GT = [[0, 0, 1], [1, 1, 1]], [[0, 1, 1], [1, 1, 0]]  # the Example
CLASS = 0

ROWS, COLS = 2, 3
CELL, SMALL = 46, 32            # a pixel of a map, and of the fraction
WIDTH, HEIGHT = 616, 212
MIDDLE = HEIGHT / 2 + 1         # the line of the fraction
MAPS, FRACTION = (10, 186), 430  # the left edges of the two maps and of the fraction


def one_class(p, lang="en"):
    """Prediction and truth side by side, and for CLASS its pixels in both over its pixels in either."""
    f, w = canvas(WIDTH, HEIGHT), WORDS[lang]
    cells = [(i, j) for i in range(ROWS) for j in range(COLS)]
    top = MIDDLE - ROWS * CELL / 2
    for left, name, values, colour in zip(MAPS, ("pred", "gt"), (PRED, GT), ("orange", "blue")):
        mine = {(i, j): colour for i, j in cells if values[i][j] == CLASS}
        f.matrix(values, at=(left, top), cell=CELL, fills=mine, shade=0.3, brackets=False)
        f.label((left + COLS * CELL / 2, top - 16), name, colour, upright=True)

    both = [(i, j) for i, j in cells if PRED[i][j] == CLASS and GT[i][j] == CLASS]
    either = [(i, j) for i, j in cells if PRED[i][j] == CLASS or GT[i][j] == CLASS]
    tall, wide, gap = ROWS * SMALL, COLS * SMALL, 9
    empty = [[""] * COLS for _ in range(ROWS)]
    f.matrix(empty, at=(FRACTION, MIDDLE - gap - tall), cell=SMALL, fills=dict.fromkeys(both, "green"), shade=0.45,
             brackets=False)
    f.matrix(empty, at=(FRACTION, MIDDLE + gap), cell=SMALL, fills=dict.fromkeys(either, "purple"), shade=0.3,
             brackets=False)
    f.segment((FRACTION - 8, MIDDLE), (FRACTION + wide + 8, MIDDLE), "ink", 1.6)
    centre = FRACTION + wide / 2
    f.note((centre, MIDDLE - gap - tall - 14), w["both"].format(c=CLASS, n=len(both)), "green")
    f.note((centre, MIDDLE + gap + tall + 15), w["either"].format(c=CLASS, n=len(either)), "purple")
    f.label((FRACTION - 18, MIDDLE), f"IoU$_{CLASS}$ =", anchor="end", upright=True)
    f.label((FRACTION + wide + 18, MIDDLE), f"= {len(both)}/{len(either)}", anchor="start", upright=True)
    return f

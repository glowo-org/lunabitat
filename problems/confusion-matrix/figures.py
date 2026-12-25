"""The figure of confusion-matrix (D-020, D-022). The problem has no variants: the function gets p = None.

The samples of the Example on the left, the confusion matrix they add up to on the right; the letter of
a sample stands in the cell that counts it, and one mistake is boxed in both. As in the
concept of the same name: a true class is blue, a predicted one orange, a correct prediction green.
"""
from draw import canvas

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"sample": "sample", "true": "true class", "pred": "predicted class"},
    "vi": {"sample": "mẫu", "true": "lớp thật", "pred": "lớp dự đoán"},
}

TRUE, PRED, CLASSES = [0, 0, 1, 2, 2], [0, 1, 1, 2, 0], 3  # the Example
NAMES = "abcde"
PICK = 4                             # the sample that is boxed on both sides

CELL = 54
LEFT, ROWS = 104, (87, 129, 171)     # the table of samples: its first column, the heights of its lines
STEP = 34
GRID, TOP = 392, 48                  # the matrix: its top left corner


def pairs(p, lang="en"):
    """The five samples of the Example, and the cell of the matrix that counts each."""
    f, w = canvas(GRID + CLASSES * CELL + 14, TOP + CLASSES * CELL + 10), WORDS[lang]

    for y, word, colour in zip(ROWS, (w["sample"], w["true"], w["pred"]), ("gray", "blue", "orange")):
        f.note((LEFT - 12, y), word, colour, anchor="end")
    for k, (name, t, q) in enumerate(zip(NAMES, TRUE, PRED)):
        x = LEFT + (k + 0.5) * STEP
        f.label((x, ROWS[0]), name, "green" if t == q else "ink")
        f.label((x, ROWS[1]), str(t), "blue")
        f.label((x, ROWS[2]), str(q), "orange")
    x, half = LEFT + (PICK + 0.5) * STEP, STEP / 2 - 2
    low, high = ROWS[0] - 18, ROWS[2] + 18
    f.polygon([(x - half, low), (x + half, low), (x + half, high), (x - half, high)], "ink", opacity=0, width=1.4)

    counts = [[0] * CLASSES for _ in range(CLASSES)]
    inside = {}
    for name, t, q in zip(NAMES, TRUE, PRED):
        counts[t][q] += 1
        inside.setdefault((t, q), []).append(name)
    row, col = TRUE[PICK], PRED[PICK]
    f.matrix(counts, at=(GRID, TOP), cell=CELL,
             fills={(i, i): "green" for i in range(CLASSES)}, strong=[(i, i) for i in range(CLASSES)],
             outline=((row, col), (row, col), "ink"))
    for (i, j), names in inside.items():
        f.label((GRID + (j + 1) * CELL - 12, TOP + i * CELL + 14), "".join(names), "green" if i == j else "ink")

    f.note((GRID + CLASSES * CELL / 2, 11), w["pred"], "orange")
    f.note((GRID - 34, TOP + CLASSES * CELL / 2), w["true"], "blue", anchor="end")
    for k in range(CLASSES):
        f.note((GRID + (k + 0.5) * CELL, TOP - 15), str(k), "orange")
        f.note((GRID - 18, TOP + (k + 0.5) * CELL), str(k), "blue")
    return f

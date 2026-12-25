"""region-stats, in short: what See why opens, with one region, its box and its four bounds."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Area and box of a region", "vi": "Diện tích và hộp bao của vùng"}
ALSO = ["region properties", "regionprops", "connectedComponentsWithStats", "bounding box of a label", "region measurements"]

TEXT = {
    "en": r"""**Region statistics** measure each region of a label map, where every pixel holds its region's number.

- **Area**: the number of pixels with that label, not the box's size.
- **Box** $[x_0, y_0, x_1, y_1]$: its smallest and largest column $x$ and row $y$.

![](figure:box)

**One pass** serves all labels: each pixel updates only its own label's numbers, with `np.minimum.at(x0, ids, x)` and `np.maximum.at(x1, ids, x)`.

**The trap.** A box that includes its last column is ${x_1 - x_0 + 1}$ wide. If $x_1$ is one past the end, as in a slice: ${x_1 - x_0}$.""",
    "vi": r"""**Số đo của vùng** được tính cho từng vùng trên bản đồ nhãn, nơi mỗi điểm ảnh mang số hiệu của vùng chứa nó.

- **Diện tích**: số điểm ảnh mang nhãn đó, không phải diện tích của hộp.
- **Hộp bao** $[x_0, y_0, x_1, y_1]$: cột $x$ và hàng $y$ nhỏ nhất, lớn nhất của vùng.

![](figure:box)

**Quét một lượt** là đủ cho mọi nhãn: mỗi điểm ảnh chỉ cập nhật các số của nhãn mình, bằng `np.minimum.at(x0, ids, x)` và `np.maximum.at(x1, ids, x)`.

**Chỗ dễ sai.** Hộp gồm cả cột cuối thì rộng ${x_1 - x_0 + 1}$. Nếu $x_1$ là cột ngay sau cột cuối, như trong lát cắt, thì rộng ${x_1 - x_0}$.""",
}

LABELS = [[1, 1, 0, 0, 0, 0],
          [1, 0, 0, 2, 0, 0],
          [0, 0, 2, 2, 2, 2],
          [0, 0, 2, 0, 0, 0],
          [0, 0, 0, 0, 0, 0]]
#: The region that is measured.
PICK = 2
WORDS = {
    "en": ("label {k}", "area: {a} pixels", "box: [{b}]", "width: {x1} - {x0} + 1 = {w}", "height: {y1} - {y0} + 1 = {h}"),
    "vi": ("nhãn {k}", "diện tích: {a} điểm ảnh", "hộp bao: [{b}]", "rộng: {x1} - {x0} + 1 = {w}", "cao: {y1} - {y0} + 1 = {h}"),
}


def figures(p, lang):
    """A label map with the box of one region, its bounds on the edges and its numbers beside it."""
    rows, cols, cell = len(LABELS), len(LABELS[0]), 27
    cells = [(i, j) for i in range(rows) for j in range(cols) if LABELS[i][j] == PICK]
    ys, xs = zip(*cells)
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    left, top = 34, 40
    f = canvas(left + cols * cell + 172, top + rows * cell + 8)
    f.matrix(LABELS, at=(left, top), cell=cell, brackets=False, fills={c: "green" for c in cells},
             dim=[(i, j) for i in range(rows) for j in range(cols) if not LABELS[i][j]], shade=0.3,
             outline=((y0, x0), (y1, x1)))
    for j in range(cols):
        f.note((left + (j + 0.5) * cell, top - 11), str(j), "purple" if j in (x0, x1) else "gray")
    for i in range(rows):
        f.note((left - 10, top + (i + 0.5) * cell), str(i), "purple" if i in (y0, y1) else "gray")
    for j, name in ((x0, "x_0"), (x1, "x_1")):
        f.label((left + (j + 0.5) * cell, top - 28), name, "purple")
    for i, name in ((y0, "y_0"), (y1, "y_1")):
        f.label((left - 25, top + (i + 0.5) * cell), name, "purple")
    numbers = {"k": PICK, "a": len(cells), "b": f"{x0}, {y0}, {x1}, {y1}", "x0": x0, "x1": x1, "y0": y0, "y1": y1,
               "w": x1 - x0 + 1, "h": y1 - y0 + 1}
    for n, line in enumerate(WORDS[lang]):
        f.note((left + cols * cell + 14, top + 14 + 25 * n), line.format(**numbers).replace(" - ", " − "),
               ("green", "green", "purple", "ink", "ink")[n], anchor="start")
    return {"box": f}

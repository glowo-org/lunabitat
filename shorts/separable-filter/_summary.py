"""separable-filter, in short: what See why opens, with a square of weights made from a column and a row."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Separable filter", "vi": "Bộ lọc tách được (separable)"}
ALSO = ["separable convolution", "separable kernel", "two-pass filter"]

TEXT = {
    "en": r"""A **separable filter** covers a $k \times k$ window with two 1D passes: along the rows, then along the columns of that result. Either order works. Each pixel costs $2k$ steps, not $k^2$.

![Column times row: $2 \cdot 4 = 8$.](figure:product)

- Every row of the 2D kernel is a multiple of one row, or it does not split.
- Its weights sum to the column's sum times the row's.
- Minimum, maximum and mean split too, a median does not.

**The trap.** Along the rows, the neighbours are in other **columns**: pad left and right, slice `p[:, i:i+w]`.""",
    "vi": r"""**Bộ lọc tách được** xử lý cửa sổ $k \times k$ bằng hai lượt 1D: theo hàng, rồi theo cột trên kết quả đó. Đổi thứ tự hai lượt cũng được. Mỗi điểm ảnh tốn $2k$ bước thay vì $k^2$.

![Cột nhân hàng: $2 \cdot 4 = 8$.](figure:product)

- Mọi hàng của kernel 2D đều là bội của cùng một hàng. Kernel không như vậy thì không tách được.
- Tổng các trọng số của nó bằng tổng của cột nhân với tổng của hàng.
- Giá trị nhỏ nhất, giá trị lớn nhất và trung bình cũng tách được, trung vị thì không.

**Chỗ dễ sai.** Ở lượt theo hàng, các điểm lân cận nằm ở **cột** khác: đệm bên trái và bên phải, cắt `p[:, i:i+w]`.""",
}

WORDS = {
    "en": {"row": "pass along the rows", "column": ["pass along", "the columns"], "kernel": "2D kernel"},
    "vi": {"row": "lượt theo hàng", "column": ["lượt", "theo cột"], "kernel": "kernel 2D"},
}

COLUMN, ROW = [1, 2, 3], [2, 1, 4]
SPOT = (1, 2)  # the weight that is followed


def figures(p, lang):
    """The row of weights above, the column on the left, and where they meet their products."""
    words, (i, j) = WORDS[lang], SPOT
    cell, gap, left, top = 34, 12, 92, 26
    x, y = left + cell + gap, top + cell + gap
    f = canvas(x + 3 * cell + 72, y + 3 * cell + 28)
    f.matrix([ROW], at=(x, top), cell=cell, brackets=False, fills={(0, b): "blue" for b in range(3)}, strong=[(0, j)])
    f.matrix([[v] for v in COLUMN], at=(left, y), cell=cell, brackets=False, fills={(a, 0): "orange" for a in range(3)}, strong=[(i, 0)])
    f.matrix([[c * r for r in ROW] for c in COLUMN], at=(x, y), cell=cell, brackets=False, fills={SPOT: "green"}, strong=[SPOT])
    f.note((x + 1.5 * cell, top - 13), words["row"], "ink")
    for k, line in enumerate(words["column"]):
        f.note((left - 10, y + 1.5 * cell + (k - 0.5) * 17), line, "ink", anchor="end")
    f.note((x + 1.5 * cell, y + 3 * cell + 15), words["kernel"], "ink")
    return {"product": f}

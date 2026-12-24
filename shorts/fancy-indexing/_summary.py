"""fancy-indexing, in short: what See why opens, with the same two lists read as pairs and as a grid."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Fancy indexing", "vi": "Lấy phần tử bằng mảng chỉ số (fancy indexing)"}
ALSO = ["advanced indexing", "index arrays", "integer array indexing", "gather", "np.ix_"]

TEXT = {
    "en": r"""**Fancy indexing** reads many pixels at once, in the order that arrays of indices give. A repeated index is read again.

- `image[rows]` takes whole rows.
- `image[rows, cols]` takes **pairs**, like `zip`: one pixel per pair.
- `image[rows][:, cols]` takes a **grid**: every chosen row with every chosen column.

![](figure:both)

**The trap.** Pairs need lists that [broadcast](concept:broadcasting): 2 rows with 3 columns is an error. A grid takes any two lengths.

After a crop, indices count from the crop's corner: in `image[2:]`, row 0 is the old row 2.""",
    "vi": r"""**Fancy indexing** đọc nhiều điểm ảnh cùng lúc, theo đúng thứ tự trong các mảng chỉ số. Chỉ số nào lặp lại thì được đọc lại.

- `image[rows]` lấy cả hàng.
- `image[rows, cols]` lấy theo **cặp**, như `zip`: mỗi cặp cho một điểm ảnh.
- `image[rows][:, cols]` lấy theo **lưới**: mọi hàng đã chọn với mọi cột đã chọn.

![](figure:both)

**Chỗ dễ sai.** Lấy theo cặp thì hai danh sách phải [broadcast](concept:broadcasting) được với nhau: 2 hàng với 3 cột sẽ báo lỗi. Lấy theo lưới thì hai độ dài bao nhiêu cũng được.

Sau khi cắt ảnh, chỉ số đếm từ góc của phần đã cắt: trong `image[2:]`, hàng 0 là hàng 2 cũ.""",
}

WORDS = {"en": {"pairs": "pairs", "grid": "grid"}, "vi": {"pairs": "theo cặp", "grid": "theo lưới"}}

IMAGE = [[7, 2, 3, 4],
         [1, 8, 5, 6],
         [3, 0, 7, 9]]
ROWS, COLS = [2, 0], [3, 1]


def figures(p, lang):
    """The same two lists on the same image: two pixels as pairs, four as a grid, results below."""
    cell, lead, top, gap = 32, 24, 74, 30
    side = lead + 4 * cell
    f = canvas(2 * side + gap + 8, top + 3 * cell + 40 + 2 * cell + 28)
    f.note((side + gap / 2 + 4, 12), f"rows = {ROWS},  cols = {COLS}", "ink")
    reads = {"pairs": ("image[rows, cols]", [list(zip(ROWS, COLS))]),
             "grid": ("image[rows][:, cols]", [[(r, c) for c in COLS] for r in ROWS])}
    colours = {(ROWS[0], COLS[0]): "purple", (ROWS[1], COLS[1]): "purple"}
    for n, (name, (code, taken)) in enumerate(reads.items()):
        x = 4 + n * (side + gap) + lead
        mid = x + 2 * cell
        f.note((mid, 36), code, "ink")
        spots = {s: colours.get(s, "green") for line in taken for s in line}
        f.matrix(IMAGE, at=(x, top), cell=cell, brackets=False, fills=spots, strong=list(spots),
                 dim=[(i, j) for i in range(3) for j in range(4) if (i, j) not in spots])
        for j in range(4):
            f.note((x + (j + 0.5) * cell, top - 11), str(j))
        for i in range(3):
            f.note((x - 10, top + (i + 0.5) * cell), str(i))
        under = top + 3 * cell + 32
        left = mid - len(COLS) * cell / 2
        f.arrow((mid, top + 3 * cell + 5), (mid, under - 7), "gray")
        f.matrix([[IMAGE[i][j] for i, j in line] for line in taken], at=(left, under), cell=cell, brackets=False,
                 fills={(a, b): spots[s] for a, line in enumerate(taken) for b, s in enumerate(line)})
        shape = "(2,)" if name == "pairs" else "(2, 2)"
        f.note((mid, under + len(taken) * cell + 14), f"{WORDS[lang][name]}: {shape}", "ink")
    return {"both": f}

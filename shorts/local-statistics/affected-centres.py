"""Which window centres see a single brighter pixel."""
from draw import canvas

KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    y, x = (int(v) for v in rng.integers(3, size=2))
    near = [(y, x + 1), (y + 1, x + 1)]
    far = [(y, x + 2), (y + 2, x + 1)]
    positions = near + far
    labels = [str(s) for s in rng.permutation(list("ABCD"))]
    flip_rows, flip_cols = (bool(v) for v in rng.integers(2, size=2))

    def transform(row, col):
        return (4 - row if flip_rows else row, 4 - col if flip_cols else col)

    return {"point": transform(y, x), "positions": [transform(*pos) for pos in positions], "labels": labels}


def check(p):
    import numpy as np

    image = np.zeros((5, 5))
    image[tuple(p["point"])] = 1
    found = []
    for y, x in p["positions"]:
        block = image[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
        found.append(block.mean() > 0)
    assert found == [True, True, False, False]


def figures(p, lang):
    f = canvas(248, 246)
    f.note((124, 15), "Input image" if lang == "en" else "Ảnh đầu vào")
    cells = [[""] * 5 for _ in range(5)]
    for (y, x), label in zip(p["positions"], p["labels"]):
        cells[y][x] = label
    y, x = p["point"]
    cells[y][x] = "+"
    f.matrix(cells, at=(19, 28), cell=42, brackets=False, fills={(y, x): "orange"})
    return {"image": f}


ASK = {
    "en": "Only the input pixel marked + gets brighter. Apply a radius-1 box filter, clipping at the image border. At which lettered positions does the filtered value increase? Tick all.\n\n![](figure:image)",
    "vi": "Chỉ điểm ảnh đánh dấu + sáng lên. Áp dụng bộ lọc hộp bán kính 1, cắt cửa sổ theo biên ảnh. Giá trị sau lọc tăng ở vị trí mang chữ cái nào? Chọn tất cả.\n\n![](figure:image)",
}
RIGHT = ["{{ labels[0] }}", "{{ labels[1] }}"]
WRONG = [
    ("{{ labels[2] }}", {"en": "The + is two columns away. A radius-1 window reaches at most one column from its centre.", "vi": "Dấu + cách hai cột. Cửa sổ bán kính 1 chỉ vươn tối đa một cột tính từ tâm."}),
    ("{{ labels[3] }}", {"en": "The + is two rows away. A radius-1 window reaches at most one row from its centre.", "vi": "Dấu + cách hai hàng. Cửa sổ bán kính 1 chỉ vươn tối đa một hàng tính từ tâm."}),
]
WHY = {
    "en": "The filtered value rises wherever the window covers +, including at + itself. Among the labelled positions, {{ labels[0] }} and {{ labels[1] }} are at most one row and one column from +.",
    "vi": "Giá trị sau lọc tăng ở mọi vị trí có cửa sổ chứa dấu +, kể cả chính vị trí đó. Trong các vị trí có chữ cái, chỉ {{ labels[0] }} và {{ labels[1] }} cách dấu + tối đa một hàng và một cột.",
}

HINTS = [
    {"en": "A window around each letter.", "vi": "Cửa sổ quanh từng chữ cái."},
]

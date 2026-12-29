"""Which window centres see a single brighter pixel."""
from draw import canvas

KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    y, x = (int(v) for v in rng.integers(3, size=2))
    near = [(y, x + 1), (y + 1, x + 1)]
    far = [(y, x + 2), (y + 2, x + 1)]
    positions = near + far
    labels = [str(s) for s in rng.permutation(list("ABCD"))]
    return {"point": [y, x], "positions": positions, "labels": labels}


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
    "en": "The input pixel marked + gets brighter. Apply a box filter of radius 1. Which labelled pixels get brighter in the filtered image? Tick all.\n\n![](figure:image)",
    "vi": "Điểm ảnh đầu vào có dấu + sáng lên. Áp dụng bộ lọc hộp bán kính 1. Điểm ảnh nào có chữ cái sẽ sáng lên trong ảnh đã lọc? Chọn tất cả.\n\n![](figure:image)",
}
RIGHT = ["{{ labels[0] }}", "{{ labels[1] }}"]
WRONG = [
    ("{{ labels[2] }}", {"en": "This window reaches just one column to either side, and + is two columns away.", "vi": "Cửa sổ này chỉ vươn sang mỗi bên một cột, còn dấu + cách hai cột."}),
    ("{{ labels[3] }}", {"en": "This window reaches just one row up, and + is two rows above it.", "vi": "Cửa sổ này chỉ vươn lên một hàng, còn dấu + nằm cao hơn hai hàng."}),
]
WHY = {
    "en": "The windows centred at {{ labels[0] }} and {{ labels[1] }} include +. Each gains from the brighter pixel, including the window that reaches it diagonally.",
    "vi": "Hai cửa sổ có tâm tại {{ labels[0] }} và {{ labels[1] }} đều chứa dấu +. Cả hai đều tăng giá trị trung bình, kể cả cửa sổ chạm dấu + theo đường chéo.",
}

HINTS = [
    {"en": "A window around each letter.", "vi": "Cửa sổ quanh từng chữ cái."},
]

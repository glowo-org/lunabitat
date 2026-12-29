"""Find which original grid locations align with centres after two reductions."""
from draw import canvas

KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    align = list(range(0, 9, 2**2))
    kept = [(int(rng.choice(align)), int(rng.choice(align))) for _ in range(2)]
    while kept[0] == kept[1]:
        kept[1] = int(rng.choice(align)), int(rng.choice(align))
    half_only = int(rng.choice(align)), int(rng.choice([2, 6]))
    odd = int(rng.choice([1, 3, 5, 7])), int(rng.choice(align))
    labels = [str(s) for s in rng.permutation(list("ABCD"))]
    return {"positions": kept + [half_only, odd], "labels": labels}


def check(p):
    import numpy as np

    labels = np.arange(81).reshape(9, 9)
    kept = labels[::2, ::2][::2, ::2].ravel()
    assert [labels[y, x] in kept for y, x in p["positions"]] == [True, True, False, False]


def figures(p, lang):
    f = canvas(258, 267)
    f.note((129, 14), "Level 0 grid" if lang == "en" else "Lưới ở mức 0")
    grid = [[""] * 9 for _ in range(9)]
    for (y, x), label in zip(p["positions"], p["labels"]):
        grid[y][x] = label
    f.matrix(grid, at=(21, 31), cell=24, brackets=False,
             fills={tuple(position): "blue" for position in p["positions"]})
    for i in range(9):
        f.note((33 + 24 * i, 24), str(i))
        f.note((12, 43 + 24 * i), str(i))
    return {"grid": f}


ASK = {
    "en": "Each Gaussian pyramid reduction blurs, then keeps even rows and columns, starting at 0. Which marked grid positions still line up with pixel centres after two reductions? Tick all.\n\n![](figure:grid)",
    "vi": "Mỗi lần giảm của kim tự tháp Gauss làm mờ rồi giữ hàng và cột chỉ số chẵn, tính từ 0. Sau hai lần giảm, vị trí nào được đánh dấu vẫn trùng với tâm điểm ảnh? Chọn tất cả.\n\n![](figure:grid)",
}
RIGHT = ["{{ labels[0] }}", "{{ labels[1] }}"]
WRONG = [
    ("{{ labels[2] }}", {"en": "This point aligns after the first reduction, but its column becomes odd on the new grid.", "vi": "Điểm này vẫn trùng tâm sau lần giảm đầu, nhưng cột của nó trên lưới mới có chỉ số lẻ."}),
    ("{{ labels[3] }}", {"en": "This point is in an odd row already, so it loses alignment in the first reduction.", "vi": "Điểm này nằm ở hàng lẻ ngay từ đầu, nên mất vị trí trùng tâm sau lần giảm đầu."}),
]
WHY = {
    "en": "After two reductions, each axis keeps indices 0, 4 and 8. All nine row-column combinations align. Among the marked positions, {{ labels[0] }} and {{ labels[1] }} are on that grid.",
    "vi": "Sau hai lần giảm, mỗi chiều giữ các chỉ số 0, 4 và 8. Cả chín cách ghép hàng với cột đều trùng tâm. Trong các vị trí đánh dấu, {{ labels[0] }} và {{ labels[1] }} nằm trên lưới đó.",
}

HINTS = [
    {"en": "The new indices on the level 1 grid.", "vi": "Các chỉ số mới trên lưới ở mức 1."},
]

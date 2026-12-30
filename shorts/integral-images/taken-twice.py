"""Which block of the image the two subtractions remove twice."""
from draw import matrix

KIND = "choice"
SECONDS = 20
SEED = "integral-image/taken-twice"
COMPOSER = "Opus 5.5"

COUNT = 8


def make(rng):
    while True:
        y0, x0 = [int(v) for v in rng.integers(1, 4, 2)]
        h, w = [int(v) for v in rng.integers(2, 4, 2)]
        if y0 + h <= 5 and x0 + w <= 6:
            return {"y0": y0, "x0": x0, "y1": y0 + h, "x1": x0 + w}


def blocks(p):
    """Rows and columns of each candidate: the corner, the strip above, the strip left, the window."""
    top, mid = range(p["y0"]), range(p["y0"], p["y1"])
    left, right = range(p["x0"]), range(p["x0"], p["x1"])
    return [(top, left), (top, right), (mid, left), (mid, right)]


def check(p):
    import numpy as np

    taken = np.zeros((5, 6), int)
    taken[:p["y0"], :p["x1"]] += 1
    taken[:p["y1"], :p["x0"]] += 1
    cells = {(i, j) for i, j in zip(*np.where(taken == 2))}
    assert [cells == {(i, j) for i in r for j in c} for r, c in blocks(p)] == [True, False, False, False]


def figures(p, lang):
    window = ((p["y0"], p["x0"]), (p["y1"] - 1, p["x1"] - 1))
    return {f"b{k}": matrix([[""] * 6 for _ in range(5)], cell=24, brackets=False, shade=0.5, outline=window,
                            fills={(i, j): "orange" for i in r for j in c}) for k, (r, c) in enumerate(blocks(p))}


ASK = {
    "en": "$S$ is the integral image with an extra zero row at the top and column at the left. For the sum of the purple window, `image[y0:y1, x0:x1]`, you take $S[y_1, x_1]$ and subtract $S[y_0, x_1]$ and $S[y_1, x_0]$. Which orange block was subtracted twice?",
    "vi": "$S$ là ảnh tích phân có thêm một hàng 0 ở trên cùng và một cột 0 ở bên trái. Để tính tổng trong cửa sổ viền tím, `image[y0:y1, x0:x1]`, bạn lấy $S[y_1, x_1]$ rồi trừ $S[y_0, x_1]$ và $S[y_1, x_0]$. Khối màu cam nào bị trừ hai lần?",
}
RIGHT = "![](figure:b0)"
WRONG = [
    ("![](figure:b1)", {"en": "Only $S[y_0, x_1]$ covers that part.", "vi": "Chỉ $S[y_0, x_1]$ phủ phần đó."}),
    ("![](figure:b2)", {"en": "Only $S[y_1, x_0]$ covers that part.", "vi": "Chỉ $S[y_1, x_0]$ phủ phần đó."}),
    ("![](figure:b3)", {"en": "That is the window itself: neither of the two covers it.", "vi": "Đó chính là cửa sổ: cả hai đều không phủ nó."}),
]
WHY = {
    "en": "Both start at the top left corner of the image, so both contain the block above and to the left of the window. That is why $S[y_0, x_0]$ is added back.",
    "vi": "Cả hai đều bắt đầu từ góc trên bên trái của ảnh, nên đều chứa khối nằm phía trên bên trái cửa sổ. Vì vậy phải cộng $S[y_0, x_0]$ trở lại.",
}


HINTS = [
    {"en": "What region does each prefix sum cover?", "vi": "Mỗi tổng tích lũy bao phủ vùng nào?"},
]

"""Which block of the image the two subtractions remove twice."""
from draw import matrix

KIND = "choice"
SECONDS = 20
SEED = "integral-image/taken-twice"
COMPOSER = "Opus 5.5"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    while True:
        y0, x0 = [int(v) for v in rng.integers(1, 4, 2)]
        h, w = [int(v) for v in rng.integers(2, 4, 2)]
        if y0 + h <= 5 and x0 + w <= 6:
            case = int(rng.integers(3))
            return {"y0": y0, "x0": x0, "y1": y0 + h, "x1": x0 + w, "case": case,
                    "others": [i for i in range(4) if i != case]}


def blocks(p):
    """Rows and columns of each candidate: the corner, the strip above, the strip left, the window."""
    top, mid = range(p["y0"]), range(p["y0"], p["y1"])
    left, right = range(p["x0"]), range(p["x0"], p["x1"])
    return [(top, left), (top, right), (mid, left), (mid, right)]


def check(p):
    import numpy as np

    grid = np.eye(30, dtype=int).reshape(5, 6, 30)
    integral = np.pad(grid, ((1, 0), (1, 0), (0, 0))).cumsum(0).cumsum(1)
    tl = integral[p["y0"], p["x0"]]
    tr = integral[p["y0"], p["x1"]]
    bl = integral[p["y1"], p["x0"]]
    mask = [(tr + bl == 2), (tr - tl == 1), (bl - tl == 1)][p["case"]].reshape(5, 6)
    cells = set(zip(*np.where(mask)))
    good = [i for i, (r, c) in enumerate(blocks(p)) if cells == {(y, x) for y in r for x in c}]
    assert good == [p["case"]]


def figures(p, lang):
    window = ((p["y0"], p["x0"]), (p["y1"] - 1, p["x1"] - 1))
    return {f"b{k}": matrix([[""] * 6 for _ in range(5)], cell=24, brackets=False, shade=0.5, outline=window,
                            fills={(i, j): "orange" for i in r for j in c}) for k, (r, c) in enumerate(blocks(p))}


ASK = {
    "en": "Integral image $S$ has a top zero row and a left zero column. The purple outline is `image[y0:y1, x0:x1]`. {% if case == 0 %}Which orange area is in both $S[y_0,x_1]$ and $S[y_1,x_0]$?{% elif case == 1 %}Which orange area does $S[y_0,x_1]-S[y_0,x_0]$ sum?{% else %}Which orange area does $S[y_1,x_0]-S[y_0,x_0]$ sum?{% endif %}",
    "vi": "Ảnh tích phân $S$ có thêm hàng 0 trên cùng và cột 0 bên trái. Khung tím là `image[y0:y1, x0:x1]`. {% if case == 0 %}Vùng cam nào nằm trong cả $S[y_0,x_1]$ và $S[y_1,x_0]$?{% elif case == 1 %}Hiệu $S[y_0,x_1]-S[y_0,x_0]$ là tổng của vùng cam nào?{% else %}Hiệu $S[y_1,x_0]-S[y_0,x_0]$ là tổng của vùng cam nào?{% endif %}",
}
RIGHT = "![](figure:b{{ case }})"
def wrong_block(index):
    block = "others[" + str(index) + "]"
    cases = [
        {
            "en": "The top-left block is the smaller prefix being subtracted.",
            "vi": "Khối trên bên trái chính là phần ứng với tổng tích lũy nhỏ hơn bị trừ đi.",
        },
        {
            "en": "{% if case == 0 %}Only $S[y_0,x_1]$ covers the strip above the window.{% else %}That strip lies to the right of both prefixes in this difference.{% endif %}",
            "vi": "{% if case == 0 %}Chỉ $S[y_0,x_1]$ phủ dải phía trên cửa sổ.{% else %}Dải đó nằm bên phải cả hai vùng được lấy tổng trong hiệu này.{% endif %}",
        },
        {
            "en": "{% if case == 0 %}Only $S[y_1,x_0]$ covers the strip left of the window.{% else %}That strip lies below both prefixes in this difference.{% endif %}",
            "vi": "{% if case == 0 %}Chỉ $S[y_1,x_0]$ phủ dải bên trái cửa sổ.{% else %}Dải đó nằm bên dưới cả hai vùng được lấy tổng trong hiệu này.{% endif %}",
        },
        {
            "en": "The purple window itself lies outside both prefixes.",
            "vi": "Cửa sổ viền tím nằm ngoài cả hai vùng được lấy tổng.",
        },
    ]
    slip = {
        lang: "".join("{% " + ("if " if i == 0 else "elif ") + block + " == " + str(i) + " %}" + case[lang]
                      for i, case in enumerate(cases)) + "{% endif %}"
        for lang in ("en", "vi")
    }
    return "![](figure:b{{ " + block + " }})", slip


WRONG = [wrong_block(i) for i in range(3)]
WHY = {
    "en": "{% if case == 0 %}One prefix stops above the window and the other stops to its left. Their common block lies above and left of the window.{% elif case == 1 %}Both prefixes stop above the window. Subtracting the narrower one leaves the strip directly above it.{% else %}Both prefixes stop at the window's left edge. Subtracting the shorter one leaves the strip directly to its left.{% endif %}",
    "vi": "{% if case == 0 %}Một tổng tích lũy dừng phía trên cửa sổ, tổng kia dừng bên trái. Phần chung nằm ở phía trên bên trái cửa sổ.{% elif case == 1 %}Cả hai tổng tích lũy dừng phía trên cửa sổ. Trừ vùng hẹp hơn thì còn dải ngay phía trên cửa sổ.{% else %}Cả hai tổng tích lũy dừng ở mép trái cửa sổ. Trừ vùng thấp hơn thì còn dải ngay bên trái cửa sổ.{% endif %}",
}
HINTS = [
    {"en": "What area does each prefix cover?", "vi": "Mỗi tổng tích lũy bao phủ vùng nào?"},
]

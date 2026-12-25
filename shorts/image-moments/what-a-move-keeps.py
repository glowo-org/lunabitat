"""Which measures of a shape stay the same when it moves."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

COUNT = 10
WAYS = {
    "right": ("x", "y", "columns to the right", "sang phải {k} cột"),
    "left": ("x", "y", "columns to the left", "sang trái {k} cột"),
    "down": ("y", "x", "rows down", "xuống dưới {k} hàng"),
    "up": ("y", "x", "rows up", "lên trên {k} hàng"),
}


def make(rng):
    way, k = str(rng.choice(list(WAYS))), int(rng.integers(3, 10))
    a, b, en, vi = WAYS[way]
    return {"way": way, "k": k, "a": a, "b": b, "en": f"{k} {en}", "vi": vi.format(k=k)}


def check(p):
    import numpy as np

    mask = np.zeros((40, 40), bool)
    mask[15:18, 14:24] = mask[18:21, 20:24] = True
    axis = 1 if p["a"] == "x" else 0
    moved = np.roll(mask, p["k"] if p["way"] in ("right", "down") else -p["k"], axis)

    def measures(m):
        y, x = np.nonzero(m)
        v = {"x": x, "y": y}
        dx, dy = x - x.mean(), y - y.mean()
        angle = 0.5 * np.arctan2(2 * (dx * dy).sum(), (dx * dx).sum() - (dy * dy).sum())
        a, b = v[p["a"]], v[p["b"]]
        return [((a - a.mean()) ** 2).sum(), b.mean(), angle, a.mean(), a.sum()]

    assert np.isclose(measures(mask), measures(moved)).tolist() == [True, True, True, False, False]


ASK = {
    "en": "A white shape is moved {{ en }} and stays inside the image. $x$ is the column of a white pixel, $y$ its row, and $(c_x, c_y)$ the centroid. Which of these stay the same? Tick all.",
    "vi": "Một hình trắng được dời {{ vi }} và vẫn nằm trọn trong ảnh. $x$ là cột của một điểm ảnh trắng, $y$ là hàng của nó, còn $(c_x, c_y)$ là trọng tâm (centroid). Những đại lượng nào không đổi? Chọn tất cả.",
}
RIGHT = [
    r"$\sum ({{ a }} - c_{{ a }})^2$",
    "$c_{{ b }}$",
    {"en": "the angle of its long axis", "vi": "góc của trục dài"},
]
WRONG = [
    ("$c_{{ a }}$", {"en": "$c_{{ a }}$ is the mean of ${{ a }}$, and every ${{ a }}$ changed by {{ k }}.", "vi": "$c_{{ a }}$ là trung bình của ${{ a }}$, mà mọi ${{ a }}$ đều thay đổi một lượng là {{ k }}."}),
    (r"$\sum {{ a }}$", {"en": r"$\sum {{ a }}$: every white pixel adds its own change of {{ k }}. Only distances from the centroid stay.", "vi": r"$\sum {{ a }}$: ${{ a }}$ của mỗi điểm ảnh trắng đều thay đổi {{ k }}, nên tổng cũng đổi. Chỉ khoảng cách tới trọng tâm giữ nguyên."}),
]
WHY = {
    "en": "The centroid moves with the shape, so ${{ a }} - c_{{ a }}$ is the same for every pixel. Whatever is built from such differences, the angle too, ignores where the shape is.",
    "vi": "Trọng tâm đi theo hình, nên ${{ a }} - c_{{ a }}$ của từng điểm ảnh vẫn như cũ. Những gì tính từ các hiệu này, kể cả góc, đều không phụ thuộc vị trí của hình.",
}
HINTS = [
    {"en": "Measured from the image, or from the shape?", "vi": "Đo theo ảnh, hay đo theo chính hình đó?"},
    {"en": "Moved {{ en }}: does $x$ or $y$ change?", "vi": "Dời {{ vi }} thì $x$ hay $y$ thay đổi?"},
]

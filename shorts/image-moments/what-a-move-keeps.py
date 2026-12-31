"""Which measures of a shape stay the same when it moves."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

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
        mixed_moment = (dx * dy).sum()
        a, b = v[p["a"]], v[p["b"]]
        return [((a - a.mean()) ** 2).sum(), b.mean(), mixed_moment, a.mean(), a.sum()]

    assert np.isclose(measures(mask), measures(moved)).tolist() == [True, True, True, False, False]


ASK = {
    "en": "Move a white shape {{ en }} without clipping. Each white pixel has column $x$, row $y$, and the shape has centroid $(c_x,c_y)$. What stays the same? Tick all.",
    "vi": "Dời hình trắng {{ vi }}, không cắt hình. $x,y$ là cột và hàng của điểm ảnh trắng, $(c_x,c_y)$ là trọng tâm. Đại lượng nào không đổi? Chọn tất cả.",
}
RIGHT = [
    r"$\mu_{{ '{20}' if a == 'x' else '{02}' }}$",
    "$c_{{ b }}$",
    r"$\mu_{11}$",
]
WRONG = [
    ("$c_{{ a }}$", {"en": "$c_{{ a }}$ is the mean of ${{ a }}$, and every ${{ a }}$ changed by {{ k }}.", "vi": "$c_{{ a }}$ là trung bình của ${{ a }}$, mà mọi ${{ a }}$ đều thay đổi một lượng là {{ k }}."}),
    (r"$\sum {{ a }}$", {"en": r"$\sum {{ a }}$: every white pixel adds its own change of {{ k }}. Only distances from the centroid stay.", "vi": r"$\sum {{ a }}$: ${{ a }}$ của mỗi điểm ảnh trắng đều thay đổi {{ k }}, nên tổng cũng đổi. Chỉ khoảng cách tới trọng tâm giữ nguyên."}),
]
WHY = {
    "en": "The centroid moves with the shape, so ${{ a }} - c_{{ a }}$ is the same for every pixel. The central moments use only those offsets. The centroid coordinate along the untouched axis also stays fixed.",
    "vi": "Trọng tâm đi theo hình, nên ${{ a }} - c_{{ a }}$ của từng điểm ảnh vẫn như cũ. Các momen trung tâm chỉ dùng các độ lệch này. Toạ độ trọng tâm trên trục không dịch chuyển cũng giữ nguyên.",
}


HINTS = [
    {"en": "Relative to the centroid or the origin?", "vi": "So với trọng tâm hay so với gốc toạ độ?"},
]

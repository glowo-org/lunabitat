"""Which four entries of the table a slice needs."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        y0, x0 = [int(v) for v in rng.integers(1, 5, 2)]
        y1, x1 = y0 + int(rng.integers(2, 5)), x0 + int(rng.integers(2, 5))
        corners = lambda t, l, b, r: f"S[{b}, {r}] - S[{t}, {r}] - S[{b}, {l}] + S[{t}, {l}]"  # noqa: E731
        box = [(y0, x0, y1, x1), (y0, x0, y1 - 1, x1 - 1), (y0 - 1, x0 - 1, y1, x1), (x0, y0, x1, y1)]
        if len(set(box)) == 4 and (y0, y1) != (x0, x1):
            return {"y0": y0, "x0": x0, "y1": y1, "x1": x1, "box": [list(b) for b in box], "texts": [corners(*b) for b in box]}


def check(p):
    import numpy as np

    image = np.random.default_rng(0).random((12, 12))
    S = np.zeros((13, 13))
    S[1:, 1:] = image.cumsum(0).cumsum(1)
    want = image[p["y0"]:p["y1"], p["x0"]:p["x1"]].sum()
    assert [bool(np.isclose(eval(t), want)) for t in p["texts"]] == [True, False, False, False]


ASK = {
    "en": "The table $S$ has an extra first row and column of zeros. Which gives the sum of `image[{{ y0 }}:{{ y1 }}, {{ x0 }}:{{ x1 }}]`?",
    "vi": "Bảng $S$ có thêm một hàng đầu và một cột đầu toàn số 0. Biểu thức nào cho tổng của `image[{{ y0 }}:{{ y1 }}, {{ x0 }}:{{ x1 }}]`?",
}
RIGHT = "${{ texts[0] }}$"
WRONG = [
    ("${{ texts[1] }}$", {"en": "That leaves out the last row and the last column of the slice.", "vi": "Cách đó bỏ sót hàng cuối và cột cuối của lát cắt."}),
    ("${{ texts[2] }}$", {"en": "That starts one row and one column too early. With the zeros in front, the slice bounds are the indices.", "vi": "Cách đó bắt đầu sớm một hàng và một cột. Nhờ hàng và cột 0 ở đầu, hai đầu của lát cắt chính là chỉ số."}),
    ("${{ texts[3] }}$", {"en": "Rows and columns changed places.", "vi": "Hàng và cột bị đổi chỗ."}),
]
WHY = {
    "en": "$S[y, x]$ is the sum of `image[:y, :x]`. So the bounds of a half-open slice go into $S$ as they are, with no $\\pm 1$.",
    "vi": "$S[y, x]$ là tổng của `image[:y, :x]`. Nên hai đầu của một lát cắt nửa mở được đưa thẳng vào $S$, không cần $\\pm 1$.",
}
HINTS = [
    {"en": "With the extra zeros, $S[y, x]$ is the sum of the first $y$ rows and the first $x$ columns. Do the slice bounds still need a $\\pm 1$?", "vi": "Nhờ hàng và cột 0 thêm vào, $S[y, x]$ là tổng của $y$ hàng đầu và $x$ cột đầu. Vậy hai đầu của lát cắt có cần $\\pm 1$ nữa không?"},
    {"en": "The big block ends with the window: the first {{ y1 }} rows and {{ x1 }} columns. Take off what lies above row {{ y0 }}, and what lies left of column {{ x0 }}.", "vi": "Khối lớn kết thúc cùng chỗ với cửa sổ: {{ y1 }} hàng đầu và {{ x1 }} cột đầu. Bỏ đi phần nằm trên hàng {{ y0 }}, và phần nằm bên trái cột {{ x0 }}."},
]

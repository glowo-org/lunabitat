"""The line of code that mixes up the two directions of a resize."""
KIND = "line"
SECONDS = 30
ALSO = ["interpolation"]
SEED = "nearest-interpolation/rows-and-columns"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_CODE = [
    "H, W = image.shape",
    "rows = (2 * np.arange(h) + 1) * H // (2 * h)",
    "cols = (2 * np.arange(w) + 1) * W // (2 * w)",
    "out = image[rows][:, cols]",
]
BUGS = [
    (0, "W, H = image.shape", "`shape` gives the number of rows first, then the number of columns.", "`shape` cho số hàng trước, rồi mới đến số cột."),
    (1, "rows = (2 * np.arange(h) + 1) * W // (2 * h)", "Row indices must spread over the {H} input rows, not over the columns.", "Chỉ số hàng phải trải đều trên {H} hàng của ảnh vào, không phải trên số cột."),
    (1, "rows = (2 * np.arange(w) + 1) * H // (2 * w)", "The output needs one row index for each of its {h} rows.", "Ảnh ra cần một chỉ số hàng cho mỗi hàng trong {h} hàng của nó."),
    (2, "cols = (2 * np.arange(w) + 1) * H // (2 * w)", "Column indices must spread over the {W} input columns, not over the rows.", "Chỉ số cột phải trải đều trên {W} cột của ảnh vào, không phải trên số hàng."),
    (2, "cols = (2 * np.arange(h) + 1) * W // (2 * h)", "The output needs one column index for each of its {w} columns.", "Ảnh ra cần một chỉ số cột cho mỗi cột trong {w} cột của nó."),
    (3, "out = image[cols][:, rows]", "The first index picks rows, the second picks columns.", "Chỉ số thứ nhất chọn hàng, chỉ số thứ hai chọn cột."),
]
SIZES = [(40, 60, 20, 90), (30, 50, 60, 25), (60, 80, 30, 120), (50, 20, 25, 80)]


def make(rng):
    bad, line, en, vi = BUGS[int(rng.integers(len(BUGS)))]
    size = dict(zip("HWhw", SIZES[int(rng.integers(len(SIZES)))]))
    return {**size, "lines": [line if k == bad else c for k, c in enumerate(RIGHT_CODE)], "bad": bad, "fixed": RIGHT_CODE[bad],
            "en": en.format(**size), "vi": vi.format(**size)}


def check(p):
    import numpy as np

    image = np.arange(p["H"] * p["W"]).reshape(p["H"], p["W"])

    def out(lines):
        scope = {"np": np, "image": image, "h": p["h"], "w": p["w"]}
        try:
            exec("\n".join(lines), scope)
        except IndexError:
            return None
        return scope["out"].tolist()

    # the nearest input centre in each direction, by search; at a tie the later one, as the floor does
    near = lambda n, m: [max(range(n), key=lambda j: (-round(abs((i + 0.5) * n / m - (j + 0.5)), 9), j)) for i in range(m)]  # noqa: E731
    want = [[int(image[r, c]) for c in near(p["W"], p["w"])] for r in near(p["H"], p["h"])]
    assert out(p["lines"]) != want
    assert out([p["fixed"] if k == p["bad"] else c for k, c in enumerate(p["lines"])]) == want


ASK = {
    "en": "`image` has {{ H }} rows and {{ W }} columns. This should resize it to `h` = {{ h }} rows and `w` = {{ w }} columns by nearest neighbour, with half-pixel centres. Which line has the bug?",
    "vi": "`image` có {{ H }} hàng và {{ W }} cột. Đoạn này phải đổi cỡ nó thành `h` = {{ h }} hàng và `w` = {{ w }} cột theo điểm gần nhất (nearest), với tâm lệch nửa điểm ảnh. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[%d] }}`" % k for k in range(4)]
BAD = "bad"
WHY = {"en": "It should be `{{ fixed }}`. {{ en }}", "vi": "Dòng đúng là `{{ fixed }}`. {{ vi }}"}
HINTS = [
    {"en": "Which names count rows, which count columns?", "vi": "Tên nào đếm hàng, tên nào đếm cột?"},
    {"en": "Follow the sizes through each line.", "vi": "Theo dõi các kích thước qua từng dòng."},
]

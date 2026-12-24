"""Count the copies made by repeated row and column indices in resize."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["nearest-interpolation"]


def make(rng):
    h, w = rng.integers(4, 10, 2).tolist()
    y, x = rng.integers(0, 2, 2).tolist()
    rows = [(2 * i + 1) // h for i in range(h)]
    cols = [(2 * j + 1) // w for j in range(w)]
    r, c = rows.count(y), cols.count(x)
    return {"rows": rows, "cols": cols, "y": y, "x": x, "r": r, "c": c, "answer": r * c, "row_only": r}


def check(p):
    import numpy as np

    image = np.arange(4).reshape(2, 2)
    result = image[p["rows"]][:, p["cols"]]
    assert np.count_nonzero(result == image[p["y"], p["x"]]) == p["answer"]


ASK = {
    "en": "A nearest-neighbour resize uses `image[rows][:, cols]`, with `rows={{ rows }}` and `cols={{ cols }}`. How many output pixels copy `image[{{ y }}, {{ x }}]`?",
    "vi": "Đổi cỡ theo điểm gần nhất bằng `image[rows][:, cols]`, với `rows={{ rows }}` và `cols={{ cols }}`. Có bao nhiêu điểm ảnh đầu ra chép `image[{{ y }}, {{ x }}]`?",
}
ANSWER = "answer"
SLIPS = [
    ("row_only", {"en": "That counts the chosen rows. Each of those rows also uses column {{ x }} a total of {{ c }} times.", "vi": "Đó là số hàng được chọn. Mỗi hàng ấy còn dùng cột {{ x }} tới {{ c }} lần."}),
]
WHY = {
    "en": "Row {{ y }} occurs {{ r }} times and column {{ x }} occurs {{ c }} times. Every combination copies the same input pixel, so there are {{ answer }} copies.",
    "vi": "Hàng {{ y }} xuất hiện {{ r }} lần và cột {{ x }} xuất hiện {{ c }} lần. Mỗi cách ghép đều chép cùng điểm ảnh vào, nên có {{ answer }} bản chép.",
}
HINTS = [
    {"en": "Pairs, or every row with every column?", "vi": "Ghép theo cặp, hay mọi hàng với mọi cột?"},
    {"en": "Repeated indices: how many of each?", "vi": "Chỉ số bị lặp: mỗi loại có mấy lần?"},
]

"""Spot a mismatched coordinate or minimum/maximum in a per-label update."""
KIND = "line"
SECONDS = 25
SEED = "region-stats/box-update-line"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["grouped-reductions"]

LINES_OF_CODE = [
    "np.minimum.at(x0, ids, x)", "np.minimum.at(y0, ids, y)",
    "np.maximum.at(x1, ids, x)", "np.maximum.at(y1, ids, y)",
]
BUGS = [
    (0, "np.minimum.at(x0, ids, y)"), (0, "np.maximum.at(x0, ids, x)"),
    (1, "np.minimum.at(y0, ids, x)"), (1, "np.maximum.at(y0, ids, y)"),
    (2, "np.maximum.at(x1, ids, y)"), (2, "np.minimum.at(x1, ids, x)"),
    (3, "np.maximum.at(y1, ids, x)"), (3, "np.minimum.at(y1, ids, y)"),
]


def make(rng):
    bad, replacement = BUGS[int(rng.integers(len(BUGS)))]
    lines = LINES_OF_CODE.copy()
    lines[bad] = replacement
    answers = [4, 0, 7, 2]
    return {"lines": lines, "bad": bad, "fixed": LINES_OF_CODE[bad],
            "bound": ["x0", "y0", "x1", "y1"][bad], "want": answers[bad]}


def check(p):
    import numpy as np

    locations = np.array([[4, 0], [7, 2], [5, 1], [6, 3]])
    ids = np.array([0, 0, 1, 1])
    want = [[], [], [], []]
    for label in range(2):
        x, y = locations[ids == label].T
        for bound, value in zip(want, [min(x), min(y), max(x), max(y)]):
            bound.append(value)

    def run(lines):
        scope = {"np": np, "ids": ids, "x": locations[:, 0], "y": locations[:, 1],
                 "x0": np.full(2, 8), "y0": np.full(2, 8),
                 "x1": np.full(2, -1), "y1": np.full(2, -1)}
        exec("\n".join(lines), scope)
        return [scope[name].tolist() for name in ("x0", "y0", "x1", "y1")]

    actual = run(p["lines"])
    assert [i for i, (a, b) in enumerate(zip(actual, want)) if a != b] == [p["bad"]]
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert run(fixed) == want and want[p["bad"]][0] == p["want"]


ASK = {
    "en": "`x` holds columns, `y` rows, and `ids` the box index of each pixel. With bounds initialised correctly, which line gets a bound wrong?",
    "vi": "`x` giữ chỉ số cột, `y` giữ chỉ số hàng, còn `ids` cho biết điểm ảnh thuộc hộp nào. Các biên đã được khởi tạo đúng. Dòng nào tính sai một biên?",
}
LINES = ["`{{ lines[" + str(i) + "] }}`" for i in range(4)]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. For example, two pixels at (column 4, row 0) and (column 7, row 2) give `{{ bound }} = {{ want }}`.",
    "vi": "Dùng `{{ fixed }}`. Chẳng hạn, với hai điểm ảnh ở (cột 4, hàng 0) và (cột 7, hàng 2), ta có `{{ bound }} = {{ want }}`.",
}
HINTS = [
    {"en": "`x0`, `y1`: what does each name tell you?", "vi": "`x0`, `y1`: mỗi cái tên cho biết điều gì?"},
    {"en": "`min` or `max`? Column or row?", "vi": "`min` hay `max`? Cột hay hàng?"},
]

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
    "en": "An image has several regions. For each region `k`, this code finds the bounding box: columns `x0[k]` to `x1[k]`, rows `y0[k]` to `y1[k]`. Pixel `i` is at column `x[i]`, row `y[i]`, in region `ids[i]`. Which line is wrong?",
    "vi": "Ảnh có nhiều vùng. Với mỗi vùng `k`, đoạn mã này tìm hộp bao: từ cột `x0[k]` đến cột `x1[k]`, từ hàng `y0[k]` đến hàng `y1[k]`. Điểm ảnh thứ `i` nằm ở cột `x[i]`, hàng `y[i]`, thuộc vùng `ids[i]`. Dòng nào sai?",
}
LINES = ["`{{ lines[" + str(i) + "] }}`" for i in range(4)]
BAD = "bad"
WHY = {
    "en": "`{{ bound }}` is the {{ ['first column', 'first row', 'last column', 'last row'][bad] }} of the region: the {{ ['smallest `x`', 'smallest `y`', 'largest `x`', 'largest `y`'][bad] }} among its pixels. So the line is `{{ fixed }}`.",
    "vi": "`{{ bound }}` là {{ ['cột đầu tiên', 'hàng đầu tiên', 'cột cuối cùng', 'hàng cuối cùng'][bad] }} của vùng, tức là {{ ['`x` nhỏ nhất', '`y` nhỏ nhất', '`x` lớn nhất', '`y` lớn nhất'][bad] }} trong các điểm ảnh của nó. Vậy dòng đúng là `{{ fixed }}`.",
}
HINTS = [
    {"en": "Take one region: where does its box begin, and where does it end?", "vi": "Lấy một vùng: hộp của nó bắt đầu ở đâu, kết thúc ở đâu?"},
    {"en": "`min` or `max`? Column or row?", "vi": "`min` hay `max`? Cột hay hàng?"},
]

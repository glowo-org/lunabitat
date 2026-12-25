"""How many output pixels copy one input pixel when an image is enlarged."""
KIND = "number"
SECONDS = 15
SEED = "nearest-interpolation/copies-of-a-pixel"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    a, b = [int(v) for v in rng.integers(2, 7, 2)]
    h, w = [int(v) for v in rng.choice([20, 30, 50, 100], 2, replace=False)]
    if (a, b) == (2, 2):  # there the sum and the product are the same
        b = 3
    return {"h": h, "w": w, "a": a, "b": b, "H": a * h, "W": b * w, "answer": a * b, "sum": a + b, "one": b}


def check(p):
    import numpy as np

    rows = ((2 * np.arange(p["H"]) + 1) * p["h"]) // (2 * p["H"])
    cols = ((2 * np.arange(p["W"]) + 1) * p["w"]) // (2 * p["W"])
    out = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])[np.ix_(rows, cols)]  # every pixel has its own value
    assert set(np.bincount(out.ravel()).tolist()) == {p["answer"]}


ASK = {
    "en": "An image of ${{ h }} \\times {{ w }}$ pixels (rows $\\times$ columns) is enlarged to ${{ H }} \\times {{ W }}$ by nearest neighbour. How many output pixels copy the same input pixel?",
    "vi": "Một ảnh ${{ h }} \\times {{ w }}$ điểm ảnh (hàng $\\times$ cột) được phóng to thành ${{ H }} \\times {{ W }}$ theo điểm gần nhất (nearest). Có bao nhiêu điểm ảnh ra cùng chép một điểm ảnh vào?",
}
ANSWER = "answer"
SLIPS = [
    ("sum", {"en": "The copies fill a rectangle of {{ a }} rows and {{ b }} columns. Multiply, do not add.", "vi": "Các bản sao lấp đầy một hình chữ nhật {{ a }} hàng, {{ b }} cột. Phải nhân, không cộng."}),
    ("one", {"en": "Those are the copies within one row. The row is repeated as well.", "vi": "Đó là số bản sao trong một hàng. Cả hàng đó cũng được lặp lại."}),
]
WHY = {
    "en": "Rows grow {{ a }} times and columns {{ b }} times. So each input pixel becomes a block of ${{ a }} \\times {{ b }} = {{ answer }}$ equal pixels.",
    "vi": "Số hàng tăng {{ a }} lần, số cột tăng {{ b }} lần. Nên mỗi điểm ảnh vào thành một khối ${{ a }} \\times {{ b }} = {{ answer }}$ điểm ảnh giống nhau.",
}
HINTS = [
    {"en": "How many times does each side grow?", "vi": "Mỗi chiều tăng mấy lần?"},
    {"en": "What shape do one pixel's copies make?", "vi": "Các bản sao của một điểm ảnh xếp thành hình gì?"},
]

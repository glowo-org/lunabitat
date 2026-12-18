"""The line of code that breaks a rectangle sum."""
KIND = "line"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

RIGHT_CODE = ["S = np.zeros((H + 1, W + 1))", "S[1:, 1:] = image.cumsum(0).cumsum(1)", "a, b = S[y1, x1], S[y0, x0]", "total = a - S[y0, x1] - S[y1, x0] + b"]
BUGS = [
    (1, "S[1:, 1:] = image.cumsum(0) + image.cumsum(1)"),
    (1, "S[1:, 1:] = image.cumsum(0)"),
    (2, "a, b = S[y1 - 1, x1 - 1], S[y0, x0]"),
    (2, "a, b = S[y1, x1], S[y0 - 1, x0 - 1]"),
    (3, "total = a - S[y0, x1] - S[y1, x0] - b"),
    (3, "total = a - S[y0, x1] - S[y1, x0]"),
]
COUNT = 6


def make(rng):
    bad, line = BUGS[int(rng.integers(len(BUGS)))]
    return {"lines": [line if k == bad else c for k, c in enumerate(RIGHT_CODE)], "bad": bad, "fixed": RIGHT_CODE[bad]}


def check(p):
    import numpy as np

    image = np.random.default_rng(1).random((7, 9))

    def total(lines):
        scope = {"np": np, "image": image, "H": 7, "W": 9, "y0": 2, "x0": 3, "y1": 5, "x1": 8}
        exec("\n".join(lines), scope)
        return scope["total"]

    want = image[2:5, 3:8].sum()
    assert not np.isclose(total(p["lines"]), want)
    assert np.isclose(total([p["fixed"] if k == p["bad"] else c for k, c in enumerate(p["lines"])]), want)


ASK = {
    "en": "This should compute `image[y0:y1, x0:x1].sum()`. Which line has the bug?",
    "vi": "Đoạn này phải tính `image[y0:y1, x0:x1].sum()`. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "It should be `{{ fixed }}`. {% if bad == 1 %}Add up down each column first, then add up that result along each row.{% elif bad == 2 %}With the extra zeros in front, the slice bounds are the indices.{% else %}The common corner was taken off twice, so it is added once.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if bad == 1 %}Cộng dồn dọc theo từng cột trước, rồi cộng dồn kết quả đó dọc theo từng hàng.{% elif bad == 2 %}Nhờ hàng và cột 0 ở đầu, hai đầu của lát cắt chính là chỉ số.{% else %}Góc chung bị trừ hai lần, nên phải cộng lại một lần.{% endif %}",
}
HINTS = [
    {"en": "`S[y, x]` should be the sum of `image[:y, :x]`. Does the code build such a table, and does it then read the right corners?", "vi": "`S[y, x]` phải là tổng của `image[:y, :x]`. Đoạn mã có dựng đúng bảng như vậy không, và sau đó có đọc đúng các góc không?"},
    {"en": "The table needs a running sum down the columns, and then along the rows of that result. The window needs four corners: two with plus, two with minus.", "vi": "Bảng cần cộng dồn dọc theo các cột, rồi cộng dồn kết quả đó dọc theo các hàng. Cửa sổ cần bốn góc: hai góc dấu cộng, hai góc dấu trừ."},
]

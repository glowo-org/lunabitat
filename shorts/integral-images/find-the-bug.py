"""The line of code that breaks a rectangle sum."""
KIND = "line"
SECONDS = 30
SEED = "integral-image/find-the-bug"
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
    "en": "`S` should be the integral image of an `H` × `W` image, with an extra row and column of zeros in front. `total` should then be the sum of `image[y0:y1, x0:x1]`. Which line has the bug?",
    "vi": "`S` phải là ảnh tích phân của một ảnh `H` × `W`, có thêm một hàng và một cột số 0 ở đầu. Sau đó, `total` phải là tổng của `image[y0:y1, x0:x1]`. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "It should be `{{ fixed }}`. {% if bad == 1 %}Add up down each column first, then add up that result along each row.{% elif bad == 2 %}With the extra zeros in front, the slice bounds are the indices.{% else %}The common corner was taken off twice, so it is added once.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if bad == 1 %}Cộng dồn dọc theo từng cột trước, rồi cộng dồn kết quả đó dọc theo từng hàng.{% elif bad == 2 %}Nhờ hàng và cột 0 ở đầu, hai đầu của lát cắt chính là chỉ số.{% else %}Góc chung bị trừ hai lần, nên phải cộng lại một lần.{% endif %}",
}
HINTS = [
    {"en": "What exactly should `S[y, x]` hold?", "vi": "`S[y, x]` phải giữ đúng cái gì?"},
    {"en": "Two cumsums, four corners: check indices and signs.", "vi": "Hai lượt cộng dồn, bốn góc: soi chỉ số và dấu."},
]

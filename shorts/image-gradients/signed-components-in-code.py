"""Spot the code line that gives a wrong signed Sobel component."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"

CODE = ["gx = (patch * K).sum()", "gy = (patch * K.T).sum()", "components = (gx, gy)"]
BUGS = [
    (0, "gx = (patch * K[:, ::-1]).sum()"),
    (0, "gx = (patch * K.T).sum()"),
    (1, "gy = (patch * K[:, ::-1].T).sum()"),
    (1, "gy = (patch * K).sum()"),
    (2, "components = (gy, gx)"),
    (2, "components = (abs(gx), abs(gy))"),
]


def make(rng):
    bad, replacement = BUGS[int(rng.integers(len(BUGS)))]
    lines = CODE.copy()
    lines[bad] = replacement
    return {"bad": bad, "lines": lines, "fixed": CODE[bad]}


def check(p):
    import numpy as np

    y, x = np.indices((3, 3))
    patch = 20 - x - 2 * y
    kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    expected = 4 * (patch[1, 2] - patch[1, 0]), 4 * (patch[2, 1] - patch[0, 1])

    def run(lines):
        scope = {"patch": patch, "K": kernel}
        exec("\n".join(lines), scope)
        return scope["components"]

    assert run(p["lines"]) != expected
    assert [i for i, line in enumerate(CODE) if run(p["lines"][:i] + [line] + p["lines"][i + 1:]) == expected] == [p["bad"]]


ASK = {
    "en": "At the centre of `patch`, compute the signed Sobel pair `(gx, gy)`. `K` is the horizontal Sobel kernel with positive weights on the right. Which line is wrong?",
    "vi": "Tính cặp thành phần Sobel có dấu `(gx, gy)` tại tâm của `patch`. `K` là kernel Sobel theo chiều ngang, có trọng số dương ở bên phải. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The signed pair goes across first (right minus left), then down (below minus above).",
    "vi": "Dùng `{{ fixed }}`. Trong cặp có dấu, thành phần ngang đứng trước (phải trừ trái), rồi đến thành phần dọc (dưới trừ trên).",
}

HINTS = [
    {
        "en": "{% if bad == 2 %}Brighter above, slightly brighter to the left.{% else %}Where do the positive weights land?{% endif %}",
        "vi": "{% if bad == 2 %}Sáng hơn ở phía trên, nhỉnh hơn một chút về bên trái.{% else %}Các trọng số dương nằm ở phía nào?{% endif %}",
    },
]

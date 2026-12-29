"""Spot the code line that gives a wrong signed Sobel component."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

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
    "en": "Find the signed Sobel pair `(gx, gy)` at the centre of the $3 \\times 3$ pixel array `patch`. `K` is the horizontal kernel. Positive weights go on the right for `gx` and below for `gy`. Which line is wrong?",
    "vi": "Tính cặp Sobel có dấu `(gx, gy)` tại tâm vùng ảnh `patch` cỡ $3 \\times 3$. `K` là kernel ngang. Trọng số dương nằm bên phải với `gx` và bên dưới với `gy`. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The signed pair goes across first (right minus left), then down (below minus above).",
    "vi": "Dùng `{{ fixed }}`. Trong cặp có dấu, thành phần ngang đứng trước (phải trừ trái), rồi đến thành phần dọc (dưới trừ trên).",
}

HINTS = [
    {"en": "{% if bad == 2 %}A patch brighter on the right and darker below.{% else %}Where do the positive weights land?{% endif %}", "vi": "{% if bad == 2 %}Một vùng ảnh sáng hơn về bên phải và tối hơn về phía dưới.{% else %}Các trọng số dương nằm ở phía nào?{% endif %}"},
]

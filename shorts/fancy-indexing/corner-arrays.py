"""Find the swapped query column when gathering one integral-image corner."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["integral-images"]


def make(rng):
    corner = rng.choice(["top-left", "top-right", "bottom-left", "bottom-right"]).item()
    expected_y = 2 if corner.startswith("bottom") else 0
    expected_x = 3 if corner.endswith("right") else 1
    bad = int(rng.integers(2))
    correct = [f"y = rects[:, {expected_y}]", f"x = rects[:, {expected_x}]"]
    lines = correct.copy()
    column = int(rng.choice([i for i in range(4) if i != (expected_y, expected_x)[bad]]))
    lines[bad] = f"{'yx'[bad]} = rects[:, {column}]"
    lines.append("corner = S[y, x]")
    names = {"top-left": "trên bên trái", "top-right": "trên bên phải", "bottom-left": "dưới bên trái", "bottom-right": "dưới bên phải"}
    return {"corner": corner, "corner_vi": names[corner], "lines": lines, "bad": bad, "fixed": correct[bad],
            "subscripts": ("y0", "x0", "y1", "x1")[expected_y] + ", " + ("y0", "x0", "y1", "x1")[expected_x]}


def check(p):
    import numpy as np

    rects = np.array([[0, 1, 2, 3], [1, 2, 3, 4], [0, 2, 1, 4]])
    table = np.arange(25).reshape(5, 5)

    def run(lines):
        scope = {"rects": rects, "S": table}
        exec("\n".join(lines), scope)
        return scope["corner"]

    points = {
        "top-left": [(0, 1), (1, 2), (0, 2)], "top-right": [(0, 3), (1, 4), (0, 4)],
        "bottom-left": [(2, 1), (3, 2), (1, 2)], "bottom-right": [(2, 3), (3, 4), (1, 4)],
    }
    expected = [table[y, x] for y, x in points[p["corner"]]]
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert np.array_equal(run(fixed), expected)
    assert not np.array_equal(run(p["lines"]), expected)


ASK = {
    "en": "Each row of `rects` is `[y0, x0, y1, x1]`, for the rectangle `image[y0:y1, x0:x1]`. Read the integral image `S` at the {{ corner }} corner of every rectangle, with these bounds as they are. Which line takes the wrong column of `rects`?",
    "vi": "Mỗi hàng của `rects` là `[y0, x0, y1, x1]`, ứng với hình chữ nhật `image[y0:y1, x0:x1]`. Cần đọc ảnh tích phân `S` tại góc {{ corner_vi }} của mọi hình, dùng nguyên các cận đó. Dòng nào lấy sai cột của `rects`?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "The {{ corner }} corner of a rectangle is `S[{{ subscripts }}]`, so use `{{ fixed }}`. The columns of `rects` hold `y0`, `x0`, `y1`, `x1`.",
    "vi": "Góc {{ corner_vi }} của một hình là `S[{{ subscripts }}]`, nên dùng `{{ fixed }}`. Các cột của `rects` lần lượt là `y0`, `x0`, `y1`, `x1`.",
}
HINTS = [
    {"en": "Which two bounds meet at the {{ corner }} corner?", "vi": "Góc {{ corner_vi }} nằm ở hai cận nào?"},
    {"en": "Columns of `rects` are counted from 0.", "vi": "Các cột của `rects` được đếm từ 0."},
]

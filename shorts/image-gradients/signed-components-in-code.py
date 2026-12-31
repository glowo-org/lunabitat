"""Spot the code line that gives a wrong signed Sobel component."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CODE = ["gx = (patch * K).sum()", "gy = (patch * K.T).sum()", "components = (gx, gy)"]
BUGS = [
    (0, "gx = (patch * K[:, ::-1]).sum()", "flip_x"),
    (0, "gx = (patch * K.T[::-1, :]).sum()", "swap_x"),
    (1, "gy = (patch * K[:, ::-1].T).sum()", "flip_y"),
    (1, "gy = (patch * K[::-1, :]).sum()", "swap_y"),
    (0, "gx = (patch[1, :] * K[1, :]).sum()", "middle_row"),
    (1, "gy = (patch[:, 1] * K[1, :]).sum()", "middle_column"),
]
REASONS = {
    "flip_x": ("Reversing K's columns puts the positive weights on the left.",
               "Đảo thứ tự cột của K đưa trọng số dương sang trái."),
    "swap_x": ("Transposing K puts the positive weights below. The row reversal then puts them above.",
               "Chuyển vị K đưa trọng số dương xuống dưới. Sau đó đảo thứ tự hàng lại đưa chúng lên trên."),
    "flip_y": ("Reversing K's columns before transposing puts the positive weights above.",
               "Đảo thứ tự cột của K trước khi chuyển vị đưa trọng số dương lên trên."),
    "middle_row": ("The outer rows also contribute to the horizontal Sobel component.",
                    "Hai hàng ngoài cũng góp vào thành phần Sobel theo chiều ngang."),
    "middle_column": ("The outer columns also contribute to the vertical Sobel component.",
                       "Hai cột ngoài cũng góp vào thành phần Sobel theo chiều dọc."),
    "swap_y": ("Reversing K's rows still measures the horizontal change. Transpose K to measure vertically.",
               "Đảo thứ tự hàng của K vẫn đo thay đổi theo chiều ngang. Cần chuyển vị K để đo theo chiều dọc."),
}


def make(rng):
    bad, replacement, reason = BUGS[int(rng.integers(len(BUGS)))]
    lines = CODE.copy()
    lines[bad] = replacement
    en, vi = REASONS[reason]
    return {"bad": bad, "lines": lines, "fixed": CODE[bad], "en": en, "vi": vi}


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
    "en": "Use `{{ fixed }}`. {{ en }}",
    "vi": "Dùng `{{ fixed }}`. {{ vi }}",
}
HINTS = [
    {"en": "Follow the weights through each flip and transpose.", "vi": "Theo dõi các trọng số qua mỗi lần lật và chuyển vị."},
]

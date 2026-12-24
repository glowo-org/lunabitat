"""Decide which two of four shapes can broadcast with a given matrix."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    x, y = rng.choice([2, 3, 4, 5, 6], 2, replace=False).tolist()
    rows, cols = [(x, y), (y, x), (x, x), (y, y)][int(rng.integers(4))]
    shapes = [(x, 1), (y, 1), (1, x), (1, y)]
    good, bad = [], []
    for h, w in shapes:
        (good if h in (1, rows) and w in (1, cols) else bad).append((h, w))
    return {"rows": rows, "cols": cols, "good": good, "bad": bad}


def check(p):
    import numpy as np

    a = np.zeros((p["rows"], p["cols"]))
    for shape in p["good"]:
        assert (a + np.zeros(shape)).shape == a.shape
    for shape in p["bad"]:
        try:
            a + np.zeros(shape)
        except ValueError:
            continue
        raise AssertionError("An incompatible shape was expected")


ASK = {
    "en": "Add an array to one of shape `({{ rows }}, {{ cols }})`. Which shapes can you add using NumPy broadcasting? Tick all.",
    "vi": "Bạn muốn cộng một mảng vào mảng có kích thước `({{ rows }}, {{ cols }})`. Broadcasting của NumPy cho phép cộng những kích thước nào? Chọn tất cả.",
}
RIGHT = ["`({{ good[0] | join(', ') }})`", "`({{ good[1] | join(', ') }})`"]
WRONG = [
    ("`({{ bad[0] | join(', ') }})`", {"en": "The row counts {{ bad[0][0] }} and {{ rows }} differ and neither is 1.", "vi": "Số hàng {{ bad[0][0] }} và {{ rows }} khác nhau, mà cả hai đều lớn hơn 1."}),
    ("`({{ bad[1] | join(', ') }})`", {"en": "The column counts {{ bad[1][1] }} and {{ cols }} differ and neither is 1.", "vi": "Số cột {{ bad[1][1] }} và {{ cols }} khác nhau, mà cả hai đều lớn hơn 1."}),
]
WHY = {
    "en": "`({{ rows }}, 1)` repeats across {{ cols }} columns. `(1, {{ cols }})` repeats down {{ rows }} rows.",
    "vi": "Mảng `({{ rows }}, 1)` lặp theo chiều ngang qua {{ cols }} cột. Mảng `(1, {{ cols }})` lặp theo chiều dọc qua {{ rows }} hàng.",
}
HINTS = [
    {"en": "Check rows and columns one at a time.", "vi": "Xét riêng số hàng, rồi số cột."},
    {"en": "When can two different lengths still fit?", "vi": "Khi nào hai độ dài khác nhau vẫn khớp được?"},
]

"""Find which box list has its singleton axis in the wrong spot."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n, m = rng.choice([2, 3, 5, 6, 7], 2, replace=False).tolist()
    correct = ["left = a[:, None]", "right = b[None, :]"]
    bad = int(rng.integers(2))
    lines = correct.copy()
    lines[bad] = ["left = a[None, :]", "right = b[:, None]"][bad]
    lines.append("gap = left - right")
    return {"n": n, "m": m, "lines": lines, "bad": bad, "fixed": correct[bad]}


def check(p):
    import numpy as np

    a, b = np.arange(p["n"]), 10 * np.arange(p["m"])

    def run(lines):
        scope = {"a": a, "b": b}
        exec("\n".join(lines), scope)
        return scope["gap"]

    expected = [[x - y for y in b] for x in a]
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert np.array_equal(run(fixed), expected)
    try:
        run(p["lines"])
    except ValueError:
        return
    raise AssertionError("The two box axes should clash")


ASK = {
    "en": "`a` and `b` hold the left edges of {{ n }} and {{ m }} boxes. `gap[i, j]` should be `a[i] - b[j]`. Which line puts a box list on the wrong axis?",
    "vi": "`a` và `b` lần lượt chứa mép trái của {{ n }} và {{ m }} hộp. `gap[i, j]` phải bằng `a[i] - b[j]`. Dòng nào đặt một danh sách hộp sai trục?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The inputs to subtraction should have shapes `({{ n }}, 1)` and `(1, {{ m }})`, so the result has {{ n }} rows and {{ m }} columns.",
    "vi": "Dùng `{{ fixed }}`. Hai mảng đem trừ cần có kích thước `({{ n }}, 1)` và `(1, {{ m }})`, để kết quả có {{ n }} hàng và {{ m }} cột.",
}
HINTS = [
    {"en": "`gap[i, j]`: which way does each list run?", "vi": "`gap[i, j]`: mỗi danh sách nằm theo chiều nào?"},
    {"en": "Where does `None` put the new axis?", "vi": "`None` đặt trục mới vào chỗ nào?"},
]

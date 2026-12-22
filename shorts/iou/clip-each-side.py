"""Spot the signed overlap length that still needs clipping."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


LINES_OK = [
    "w = max(0, min(ax2, bx2) - max(ax1, bx1))",
    "h = max(0, min(ay2, by2) - max(ay1, by1))",
    "overlap = w * h",
]


def make(rng):
    axis = int(rng.integers(2))
    gap = int(rng.integers(1, 5))
    lines = LINES_OK.copy()
    lines[axis] = lines[axis].replace("max(0, ", "").removesuffix(")")
    bad = next(i for i, (line, correct) in enumerate(zip(lines, LINES_OK)) if line != correct)
    return {"lines": lines, "bad": bad, "gap": gap, "axis": axis, "fixed": LINES_OK[bad]}


def check(p):
    stop = 2 + p["gap"]
    cases = [((0, 0, 2, 2), (stop, 1, stop + 2, 3)), ((0, 0, 2, 2), (1, stop, 3, stop + 2)),
             ((0, 0, 2, 2), (stop, stop, stop + 2, stop + 2))]

    def correct(lines):
        for a, b in cases:
            scope = dict(zip(("ax1", "ay1", "ax2", "ay2", "bx1", "by1", "bx2", "by2"), a + b))
            exec("\n".join(lines), scope)
            overlap = len(set(range(a[0], a[2])) & set(range(b[0], b[2])))
            overlap *= len(set(range(a[1], a[3])) & set(range(b[1], b[3])))
            if scope["overlap"] != overlap:
                return False
        return True

    assert not correct(p["lines"])
    assert [i for i, line in enumerate(LINES_OK)
            if correct(p["lines"][:i] + [line] + p["lines"][i + 1:])] == [p["bad"]]


ASK = {
    "en": "Two boxes have a gap of {{ gap }} on the {{ 'horizontal' if axis == 0 else 'vertical' }} axis and overlap on the other axis. Which line makes their intersection area negative?",
    "vi": "Hai hộp cách nhau {{ gap }} đơn vị theo chiều {{ 'ngang' if axis == 0 else 'dọc' }} và chồng nhau theo chiều còn lại. Dòng nào làm diện tích phần giao bị âm?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. Take zero for a gap on either axis before multiplying the two lengths.",
    "vi": "Dùng `{{ fixed }}`. Nếu có khoảng hở theo một chiều thì lấy độ dài 0 theo chiều đó trước khi nhân hai độ dài.",
}

"""Keep the unused division safe before choosing its output."""
KIND = "line"
SECONDS = 25
SEED = "vector-branches/safe-divisor-line"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
COUNT = 6

CORRECT = [
    "positive = d > 0",
    "safe = np.where(positive, d, 1)",
    "out = np.where(positive, n / safe, 0)",
]
BUGS = [
    (0, "positive = d >= 0"), (0, "positive = d == 0"),
    (1, "safe = np.where(positive, 1, d)"), (1, "safe = np.where(positive, d, 0)"),
    (2, "out = np.where(positive, n / d, 0)"), (2, "out = np.where(positive, n / safe, 1)"),
]


def make(rng):
    bad, replacement = BUGS[int(rng.integers(len(BUGS)))]
    lines = CORRECT.copy()
    lines[bad] = replacement
    fallback = replacement.endswith("/ safe, 1)")
    return {"lines": lines, "bad": bad, "fixed": CORRECT[bad], "fallback_only": fallback}


def check(p):
    import numpy as np

    n, d = np.array([0., 2., 6.]), np.array([0., 1., 3.])
    want = np.array([v / s if s else 0 for v, s in zip(n, d)])

    def run(lines):
        scope = {"np": np, "n": n, "d": d}
        with np.errstate(divide="raise", invalid="raise"):
            exec("\n".join(lines), scope)
        return scope["out"]

    try:
        wrong = run(p["lines"])
    except FloatingPointError:
        assert not p["fallback_only"]
    else:
        assert p["fallback_only"] and not np.array_equal(wrong, want)
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert np.array_equal(run(fixed), want)


ASK = {
    "en": "`d = [0, 1, 3]` and `n = [0, 2, 6]` are arrays. Return `n/d` where `d > 0` and 0 elsewhere, without ever dividing by zero. Which line has the bug?",
    "vi": "`d = [0, 1, 3]` và `n = [0, 2, 6]` là hai mảng. Cần trả về `n/d` ở nơi `d > 0`, còn lại trả 0, và không được chia cho 0 ở bất kỳ vị trí nào. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. {% if fallback_only %}The first position has divisor 0 and must return 0, not 1.{% else %}The division runs on the whole array before `where` picks values. The first position must divide by 1 and then return 0.{% endif %}",
    "vi": "Dùng `{{ fixed }}`. {% if fallback_only %}Vị trí đầu có mẫu số 0 nên phải trả về 0, không phải 1.{% else %}Phép chia chạy trên cả mảng trước khi `where` chọn kết quả. Vị trí đầu phải chia cho 1 rồi mới lấy kết quả 0.{% endif %}",
}
HINTS = [
    {"en": "The division and `where`: which runs first?", "vi": "Phép chia và `where`: cái nào chạy trước?"},
    {"en": "Where `d` is 0: what goes into the division, and what comes out?", "vi": "Ở chỗ `d` bằng 0: số nào đi vào phép chia, số nào đi ra?"},
]

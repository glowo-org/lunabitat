"""Find where the greyscale numerator is narrowed before division."""
KIND = "line"
SECONDS = 25
SEED = "dtype-care/narrow-after-division"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    whole = int(rng.integers(2, 13))
    remainder = int(rng.choice([100, 250, 500, 750]))
    total = whole * 1000 + remainder
    correct = ["total = weighted.astype(np.int32)", "grey = (total + 500) // 1000", "out = grey.astype(np.uint8)"]
    bad = int(rng.integers(2))
    lines = correct.copy()
    lines[bad] = ["total = weighted.astype(np.uint8)", "grey = (total + 500).astype(np.uint8) // 1000"][bad]
    return {"total": total, "bad": bad, "lines": lines, "fixed": correct[bad],
            "before": total + 500 * bad, "wrap": (total + 500 * bad) % 256, "answer": (total + 500) // 1000}


def check(p):
    from decimal import Decimal, ROUND_HALF_UP
    import numpy as np

    def run(lines):
        scope = {"weighted": np.array([p["total"]], dtype=np.int32), "np": np}
        try:
            exec("\n".join(lines), scope)
        except OverflowError:
            return None
        return scope["out"]

    expected = int((Decimal(p["total"]) / 1000).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    wrong = run(p["lines"])
    assert wrong is None or wrong.item() != expected
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    out = run(fixed)
    assert out.dtype == np.uint8 and out.item() == expected == p["answer"]


ASK = {
    "en": "`weighted` holds the integer {{ total }} in a wide type. The code should divide it by 1000, round to the nearest with halves going up, and save a `uint8` pixel. Which line is wrong?",
    "vi": "`weighted` chứa số nguyên {{ total }} trong kiểu số rộng. Đoạn mã cần chia cho 1000, đúng nửa thì làm tròn lên, rồi lưu điểm ảnh kiểu `uint8`. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "That cast turns {{ before }} into {{ wrap }}. Use `{{ fixed }}` and wait until the rounded value is {{ answer }} before putting it in `uint8`.",
    "vi": "Lệnh đổi kiểu đó biến {{ before }} thành {{ wrap }}. Dùng `{{ fixed }}` và chỉ đổi sang `uint8` khi giá trị làm tròn đã là {{ answer }}.",
}
HINTS = [
    {"en": "At each cast, how large is the number?", "vi": "Ở mỗi lần đổi kiểu, số đang lớn cỡ nào?"},
]

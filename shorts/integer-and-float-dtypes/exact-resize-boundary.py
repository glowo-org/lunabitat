"""Use integer arithmetic when a resize index is exactly at a boundary."""
KIND = "choice"
SECONDS = 20
SEED = "dtype-care/exact-resize-boundary"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    h, out_h, i = [(30, 11, 5), (26, 23, 11), (18, 33, 27),
                   (36, 33, 27), (6, 47, 23), (12, 47, 23),
                   (2, 49, 24), (4, 49, 24)][int(rng.integers(8))]
    num, den = (2 * i + 1) * h, 2 * out_h
    approx = (i + 0.5) * (h / out_h)
    return {"h": h, "out_h": out_h, "i": i, "num": num, "den": den,
            "answer": num // den, "loss": int(approx), "above": num // den + 1, "approx": repr(approx)}


def check(p):
    from fractions import Fraction
    from math import floor

    centre = Fraction(2 * p["i"] + 1, 2 * p["out_h"])
    exact = centre * p["h"]
    assert exact.denominator == 1 and exact == p["answer"]
    assert floor(float(p["approx"])) == p["loss"] < exact < p["above"]


ASK = {
    "en": "For nearest resize, the input row is ${{ num }}/{{ den }}$ rounded down. Computed in floats, in a few steps, it came out as {{ approx }}. Which row should the resize copy?",
    "vi": "Khi đổi cỡ theo điểm gần nhất, chỉ số hàng vào là ${{ num }}/{{ den }}$ làm tròn xuống. Tính bằng số thực qua vài bước thì được {{ approx }}. Cần chép hàng nào?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ loss }}", {"en": "That rounds down the float, which fell just below the exact whole number.", "vi": "Đó là kết quả làm tròn xuống từ số thực đã lệch xuống ngay dưới số nguyên chính xác."}),
    ("{{ above }}", {"en": "An exact boundary already belongs to the row at that index. There is no extra step to the next row.", "vi": "Tâm rơi đúng ranh giới thì lấy hàng có chỉ số bằng ranh giới đó, không bước thêm một hàng."}),
]
WHY = {
    "en": "{{ den }} × {{ answer }} equals {{ num }} exactly. Integer division gives row {{ answer }}, even though the floating-point result is a little smaller.",
    "vi": "{{ den }} × {{ answer }} bằng đúng {{ num }}. Phép chia nguyên cho hàng {{ answer }}, dù kết quả tính bằng số thực thấp hơn một chút.",
}
HINTS = [
    {"en": "`//` between integers: any rounding error?", "vi": "`//` giữa hai số nguyên có sai số làm tròn không?"},
]

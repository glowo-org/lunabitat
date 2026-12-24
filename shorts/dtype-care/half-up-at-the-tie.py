"""Round an exact half up after computing the weighted numerator."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    whole = 2 * int(rng.integers(1, 11))
    x = whole * 1000 + 500
    return {"x": x, "whole": whole, "answer": (x + 500) // 1000}


def check(p):
    from fractions import Fraction
    from math import floor

    value = Fraction(p["x"], 1000)
    low = floor(value)
    assert value - low == Fraction(1, 2)
    assert min((low, low + 1), key=lambda n: (abs(value - n), -n)) == p["answer"]
    assert round(value) == p["whole"]


ASK = {
    "en": "The weighted sum for a gray pixel is {{ x }} before dividing by 1000. Round to the nearest integer, taking the higher integer at an exact half. What value is stored?",
    "vi": "Tổng có trọng số của một điểm ảnh xám là {{ x }} trước khi chia cho 1000. Làm tròn đến số nguyên gần nhất, đúng nửa thì lấy số lớn hơn. Kết quả lưu bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("whole", {"en": "That is what `np.round` gives: it sends an exact half to the even number. Here a half goes up.", "vi": "Đó là kết quả của `np.round`: đúng nửa thì nó làm tròn về số chẵn. Ở đây đúng nửa thì làm tròn lên."}),
]
WHY = {
    "en": "{{ x }} / 1000 is {{ whole }}.5, so it goes up to {{ answer }}. With integers, `({{ x }} + 500) // 1000` gives the same result.",
    "vi": "{{ x }} / 1000 bằng {{ whole }}.5 nên làm tròn lên {{ answer }}. Tính bằng số nguyên, `({{ x }} + 500) // 1000` cho cùng kết quả.",
}
HINTS = [
    {"en": "{{ x }} / 1000: how far past a whole number?", "vi": "{{ x }} / 1000: vượt một số nguyên bao nhiêu?"},
]

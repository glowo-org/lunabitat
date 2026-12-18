"""The distance between two hues on the circle."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b = int(rng.integers(30, 36)) * 10, int(rng.integers(0, 10)) * 10
        around = 360 - (a - b)
        if 0 < around < 120 and a - b != around:
            return {"a": a, "b": b, "answer": around, "straight": a - b, "to_top": 360 - a}


def check(p):
    import cmath
    import math

    turn = cmath.exp(1j * math.radians(p["a"])) / cmath.exp(1j * math.radians(p["b"]))
    assert abs(abs(math.degrees(cmath.phase(turn))) - p["answer"]) < 1e-6


ASK = {
    "en": "Two pixels have hues ${{ a }}^\\circ$ and ${{ b }}^\\circ$. How many degrees are they apart?",
    "vi": "Hai điểm ảnh có sắc độ (hue) ${{ a }}^\\circ$ và ${{ b }}^\\circ$. Chúng cách nhau bao nhiêu độ?",
}
ANSWER = "answer"
SLIPS = [("straight", {"en": "That is the long way round. The hue is an angle on a circle.", "vi": "Đó là đi đường vòng. Sắc độ là một góc trên đường tròn."})]
WHY = {
    "en": "From {{ a }} it is {{ to_top }} up to 360, which is 0 again{% if b %}, and {{ b }} more: {{ answer }}{% endif %}. Two hues are never more than 180 apart.",
    "vi": "Từ {{ a }} đi {{ to_top }} nữa là tới 360, tức là lại về 0{% if b %}, rồi thêm {{ b }}: {{ answer }}{% endif %}. Hai sắc độ không bao giờ cách nhau quá 180.",
}
HINTS = [
    {"en": "Hues lie on a circle, so there are two ways round. Take the shorter.", "vi": "Sắc độ nằm trên đường tròn, nên có hai đường đi. Lấy đường ngắn hơn."},
    {"en": "From {{ a }} go up to 360, then on from 0 to {{ b }}.", "vi": "Từ {{ a }} đi lên 360, rồi đi tiếp từ 0 tới {{ b }}."},
]

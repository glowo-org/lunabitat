"""A resize centre read on two input rulers."""
KIND = "choice"
SECONDS = 25
SEED = "pixel-centres/two-origins"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(3, 2, 0), (3, 2, 1), (6, 4, 1), (6, 4, 2), (5, 2, 0), (5, 2, 1),
         (10, 4, 2), (6, 4, 3), (7, 2, 0), (7, 2, 1)]


def make(rng):
    n, m, i = SIZES[int(rng.integers(len(SIZES)))]
    a = (i + 0.5) * n / m
    return {"n": n, "m": m, "i": i, "a": a, "b": a - 0.5, "cell": int(a)}


def check(p):
    from fractions import Fraction

    centre = Fraction(2 * p["i"] + 1, 2 * p["m"])
    edges = [Fraction(j, p["n"]) for j in range(p["n"] + 1)]
    assert edges[p["cell"]] < centre < edges[p["cell"] + 1]
    assert Fraction(p["a"]) / p["n"] == Fraction(p["b"] + 0.5) / p["n"] == centre


ASK = {
    "en": "Shrink a row from {{ n }} to {{ m }} pixels with half-pixel centres. What are the input coordinates of output centre {{ i }} on two rulers? A starts at the left edge. B starts at the first input centre.",
    "vi": "Thu một hàng từ {{ n }} còn {{ m }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. Tâm điểm ảnh ra số {{ i }} có toạ độ nào trên hai thước đo của ảnh vào? Thước A bắt đầu ở mép trái, thước B bắt đầu ở tâm điểm ảnh vào số 0.",
}
RIGHT = "A: {{ a | num }}, B: {{ b | num }}"
WRONG = [
    ("A: {{ a | num }}, B: {{ (a + 0.5) | num }}", {"en": "The edge reading is right. The other zero is farther in, so subtract half a pixel.",
                                                   "vi": "Số đo từ mép đúng. Mốc 0 kia nằm sâu hơn nửa điểm ảnh, nên phải trừ nửa điểm ảnh."}),
    ("A: {{ (b - 0.5) | num }}, B: {{ b | num }}", {"en": "The centre-origin reading is right. Add half a pixel to measure from the left edge.",
                                                   "vi": "Số đo từ tâm đúng. Cộng nửa điểm ảnh để đổi sang số đo từ mép trái."}),
    ("A: {{ (a + 0.5) | num }}, B: {{ a | num }}", {"en": "The scaled centre is already measured from the edge. Adding half a pixel shifts both readings right.",
                                                   "vi": "Sau khi nhân tỉ lệ, vị trí tâm đã được tính từ mép. Cộng thêm nửa điểm ảnh làm cả hai số bị lệch sang phải."}),
]
WHY = {
    "en": r"The centre is $({{ i }}+0.5)\cdot {{ n }}/{{ m }}={{ a | num }}$ from the edge, inside input pixel {{ cell }}. The other ruler starts half a pixel later, so it reads {{ b | num }}.",
    "vi": r"Tâm cách mép $({{ i }}+0.5)\cdot {{ n }}/{{ m }}={{ a | num }}$, trong điểm ảnh vào số {{ cell }}. Thước kia bắt đầu lùi vào nửa điểm ảnh nên cho số {{ b | num }}.",
}

HINTS = [
    {"en": "How wide is one output pixel on ruler A?", "vi": "Trên thước A, một điểm ảnh ra rộng bao nhiêu?"},
    {"en": "Where is B’s zero on ruler A?", "vi": "Mốc 0 của B nằm ở đâu trên thước A?"},
]

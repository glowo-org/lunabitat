"""Distinguish three maps at an interior output centre when enlarging."""
KIND = "choice"
SECONDS = 20
SEED = "nearest-interpolation/enlarge-a-row"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8
SIZES = [(3, 5, 1), (3, 5, 3), (4, 5, 1), (4, 5, 3),
         (4, 10, 3), (4, 10, 6), (7, 10, 3), (7, 10, 6)]


def make(rng):
    n, m, i = SIZES[int(rng.integers(len(SIZES)))]
    return {"n": n, "m": m, "i": i, "at": (i + 0.5) * n / m - 0.5,
            "plain": i * n / m, "corners": i * (n - 1) / (m - 1)}


def check(p):
    from fractions import Fraction

    width = Fraction(p["n"], p["m"])
    left = p["i"] * width - Fraction(1, 2)
    right = left + width
    assert [abs(2 * p[k] - float(left + right)) < 1e-9
            for k in ("at", "plain", "corners")] == [True, False, False]


ASK = {
    "en": "Enlarge a row from {{ n }} to {{ m }} pixels with half-pixel centres. Where does output centre {{ i }} land? In both rows, pixel 0 has its centre at 0.",
    "vi": "Phóng một hàng từ {{ n }} lên {{ m }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. Tâm của điểm ảnh ra số {{ i }} rơi vào toạ độ nào? Ở cả hai hàng, điểm ảnh 0 có tâm tại 0.",
}
RIGHT = "{{ at | num }}"
WRONG = [
    ("{{ plain | num }}", {"en": "That scales the centre index directly and misses the half-pixel offsets.",
                           "vi": "Cách đó nhân thẳng chỉ số tâm với tỉ lệ, bỏ qua hai độ lệch nửa điểm ảnh."}),
    ("{{ corners | num }}", {"en": "That spaces the samples between the first and last input centres (align corners).",
                             "vi": "Cách đó chia đều các vị trí lấy mẫu từ tâm đầu đến tâm cuối của ảnh vào (align corners)."}),
]
WHY = {
    "en": r"The centre is at $({{ i }}+0.5)\cdot {{ n }}/{{ m }}={{ (at + 0.5) | num }}$ from the left edge. Subtract 0.5 to get {{ at | num }}.",
    "vi": r"Tâm cách mép trái $({{ i }}+0.5)\cdot {{ n }}/{{ m }}={{ (at + 0.5) | num }}$. Trừ 0.5 để được toạ độ {{ at | num }}.",
}

HINTS = [
    {"en": "The width of one output pixel.", "vi": "Bề rộng của một điểm ảnh ra."},
    {"en": "Two zeros: the edge and the first centre.", "vi": "Hai mốc 0: mép trái và tâm đầu tiên."},
]

"""Count the output centres that clip at one end when enlarging."""
KIND = "number"
SECONDS = 20
SEED = "pixel-centres/past-the-outer-centres"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 10


def make(rng):
    n = int(rng.integers(2, 6))
    m = int(rng.choice([3, 4, 5, 6, 7, 8, 9])) * n + int(rng.integers(2))
    s = m / n
    clipped = [i for i in range(m) if (2 * i + 1) * n < m]
    answer = len(clipped)
    return {"n": n, "s": s, "m": m, "answer": answer, "both": 2 * answer, "half": s / 2,
            "first": clipped[-1], "after": clipped[-1] + 1}


def check(p):
    from fractions import Fraction

    # In units of one output pixel, the first input centre is at s/2.
    assert p["answer"] == sum(Fraction(2 * i + 1, 2) < Fraction(p["m"], 2 * p["n"]) for i in range(p["m"]))


ASK = {
    "en": "Enlarge a row from {{ n }} to {{ m }} pixels with half-pixel centres. Before clipping, how many output centres land strictly to the left of the first input centre?",
    "vi": "Phóng một hàng từ {{ n }} lên {{ m }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. Trước khi kéo vị trí lấy mẫu về biên, có bao nhiêu tâm của ảnh ra nằm hẳn bên trái tâm đầu tiên của ảnh vào?",
}
ANSWER = "answer"
SLIPS = [
    ("both", {"en": "That counts both ends. Only the left end is asked for.",
              "vi": "Số đó tính cả hai đầu. Đề chỉ hỏi đầu bên trái."}),
]
WHY = {
    "en": "In output-pixel units, the first input centre is at {{ half | num }} from the edge. {% if first %}Output centres 0 through {{ first }} fall before it.{% else %}Only output centre 0 falls before it.{% endif %} Centre {{ after }} is at it or past it.",
    "vi": "Tính theo đơn vị điểm ảnh ra, tâm đầu tiên của ảnh vào cách mép trái {{ half | num }}. {% if first %}Các tâm ra từ số 0 đến số {{ first }} nằm trước đó.{% else %}Chỉ tâm ra số 0 nằm trước đó.{% endif %} Tâm số {{ after }} đã chạm hoặc qua vị trí ấy.",
}

HINTS = [
    {"en": "Both rows on the same left edge.", "vi": "Hai hàng đặt chung mép trái."},
    {"en": "The first input centre in output-pixel units.", "vi": "Tâm đầu tiên của ảnh vào, tính theo bề rộng điểm ảnh ra."},
]

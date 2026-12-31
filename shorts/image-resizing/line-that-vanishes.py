"""Find the first input column where a white line survives a nearest shrink."""
KIND = "number"
SECONDS = 20
SEED = "nearest-interpolation/line-that-vanishes"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 10
SIZES = [(9, 3), (12, 3), (15, 3), (18, 3), (16, 4), (25, 5), (20, 4), (12, 4),
         (24, 4), (35, 5), (27, 3), (32, 4), (40, 5)]


def make(rng):
    n, m = SIZES[int(rng.integers(len(SIZES)))]
    s = n // m
    return {"n": n, "m": m, "s": s, "answer": n // (2 * m), "left": 0, "far": s - 1}


def check(p):
    from fractions import Fraction

    used = []
    for i in range(p["m"]):
        at = Fraction(2 * i + 1, 2 * p["m"])
        used.append(next(j for j in range(p["n"]) if Fraction(j, p["n"]) <= at < Fraction(j + 1, p["n"])))
    assert min(used) == p["answer"]


ASK = {
    "en": "A black image, {{ n }} columns wide, shrinks to {{ m }} columns with half-pixel centres. Each output centre copies the input column it lands in, taking the right one at a boundary. What is the leftmost input column where a one-column white line survives? Count from 0.",
    "vi": "Một ảnh đen rộng {{ n }} cột được thu còn {{ m }} cột theo quy ước tâm lệch nửa điểm ảnh. Mỗi cột ra chép cột vào chứa tâm của nó, lấy cột bên phải nếu tâm nằm đúng ranh giới. Cột ngoài cùng bên trái nào có thể đặt một vạch trắng rộng một cột mà vạch vẫn hiện ra? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("left", {"en": "The first output centre lands inside the first block of input columns, away from its left edge.",
              "vi": "Tâm đầu tiên của ảnh ra rơi vào trong nhóm cột đầu tiên của ảnh vào, cách mép trái của nhóm."}),
    ("far", {"en": "That is the last column in the first block. Find the column at its midpoint.",
             "vi": "Đó là cột cuối của nhóm đầu tiên. Hãy tìm cột ở giữa nhóm."}),
]
WHY = {
    "en": "The first output column spans {{ s }} input columns. Its centre is {{ (s / 2) | num }} pixels from the left edge, so it reads column {{ answer }}.",
    "vi": "Cột đầu tiên của ảnh ra phủ {{ s }} cột vào. Tâm của nó cách mép trái {{ (s / 2) | num }} điểm ảnh nên đọc cột số {{ answer }}.",
}

HINTS = [
    {"en": "Input columns under the first output column.", "vi": "Các cột vào nằm dưới cột ra đầu tiên."},
]

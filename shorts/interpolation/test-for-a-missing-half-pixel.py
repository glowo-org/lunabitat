"""Find the first output column that reveals a half-pixel resize bug."""
KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(4, 2), (4, 3), (5, 4), (7, 6), (3, 5), (3, 7), (4, 7), (3, 8)]


def make(rng):
    width, target = SIZES[int(rng.integers(len(SIZES)))]
    for i in range(target):
        wrong = i * width // target
        right = (2 * i + 1) * width // (2 * target)
        if wrong != right:
            return {"width": width, "target": target, "first": i, "one_based": i + 1,
                    "wrong": wrong, "right": right}
    raise AssertionError("This size should reveal the resize bug")


def check(p):
    from bisect import bisect_right
    from fractions import Fraction

    borders = [Fraction(i, p["width"]) for i in range(1, p["width"])]
    correct = [bisect_right(borders, Fraction(2 * i + 1, 2 * p["target"])) for i in range(p["target"])]
    buggy = [bisect_right(borders, Fraction(i, p["target"])) for i in range(p["target"])]
    first = next(i for i, (a, b) in enumerate(zip(correct, buggy)) if a != b)
    assert (first, correct[first], buggy[first]) == (p["first"], p["right"], p["wrong"])


ASK = {
    "en": "Resize a row of {{ width }} distinct pixel values to {{ target }} by nearest neighbour. A bug samples at each output pixel's left edge. At a tie, both versions take the right pixel. Which output column differs first? Count from 0.",
    "vi": "Đổi một hàng {{ width }} giá trị khác nhau thành {{ target }} điểm ảnh bằng láng giềng gần nhất. Mã lỗi lấy theo mép trái. Gặp ranh giới, cả hai bản lấy điểm bên phải. Cột đầu ra đầu tiên bị sai là cột nào? Đếm từ 0.",
}
ANSWER = "first"
SLIPS = [
    ("one_based", {"en": "The first difference is at output column {{ first }} when numbering starts at zero.",
                   "vi": "Cột đầu ra đầu tiên bị sai là cột {{ first }} khi đếm từ 0."}),
]
WHY = {
    "en": "At output column {{ first }}, the centre reads input column {{ right }} but the left edge reads {{ wrong }}. {% if first %}Earlier centres and left edges select the same input columns.{% endif %}",
    "vi": "Tại cột đầu ra {{ first }}, tâm rơi vào cột đầu vào {{ right }}, còn mép trái rơi vào cột {{ wrong }}. {% if first %}Ở các cột trước đó, tâm và mép trái chọn cùng cột đầu vào.{% endif %}",
}
HINTS = [
    {"en": "The correct sample is half a pixel in.", "vi": "Mẫu đúng nằm cách mép trái nửa điểm ảnh."},
]

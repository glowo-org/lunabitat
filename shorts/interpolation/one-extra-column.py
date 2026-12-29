"""Which input pixel is copied twice when one column is added."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(3, 9))
    return {"width": width, "answer": width // 2, "first": 0, "last": width - 1}


def check(p):
    from collections import Counter
    from fractions import Fraction

    width = p["width"]
    tally = Counter(int(Fraction((2 * i + 1) * width, 2 * (width + 1))) for i in range(width + 1))
    assert sorted(tally.values()) == [1] * (width - 1) + [2]
    assert tally[p["answer"]] == 2


ASK = {
    "en": "A row grows from {{ width }} to {{ width + 1 }} pixels by nearest neighbour with half-pixel centres. At an exact tie, use the pixel on the right. Which input pixel is copied twice? Count from 0.",
    "vi": "Một hàng được tăng từ {{ width }} lên {{ width + 1 }} điểm ảnh bằng láng giềng gần nhất theo tâm. Tâm rơi đúng ranh giới thì lấy điểm ảnh bên phải. Điểm ảnh vào nào được chép hai lần? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("first", {"en": "The extra copy is near the middle. The first input pixel gets only the first output centre.", "vi": "Bản sao thêm nằm gần giữa. Chỉ có tâm đầu ra đầu tiên rơi vào điểm ảnh vào đầu tiên."}),
    ("last", {"en": "The last centre is inside the last input pixel, but the centre before it falls one pixel earlier.", "vi": "Tâm cuối cùng nằm trong điểm ảnh vào cuối cùng, còn tâm ngay trước đó rơi vào điểm ảnh trước nó."}),
]
WHY = {
    "en": "The output centres drift by a little less than one input pixel at a time. The two near the middle both land in input pixel {{ answer }}, counting a centre on its left border as inside.",
    "vi": "Mỗi bước giữa hai tâm đầu ra ngắn hơn một điểm ảnh vào. Hai tâm gần giữa cùng rơi vào điểm ảnh vào {{ answer }}, kể cả khi một tâm nằm đúng mép trái của nó.",
}

HINTS = [
    {"en": "Spacing between neighbouring output centres.", "vi": "Khoảng cách giữa hai tâm đầu ra liền nhau."},
    {"en": "Where do the centres nearest the midpoint land?", "vi": "Các tâm gần giữa hàng nhất rơi vào đâu?"},
]

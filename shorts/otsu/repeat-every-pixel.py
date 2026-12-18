"""Uniform pixel replication leaves the between-class variance unchanged."""
KIND = "number"
SECONDS = 10
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    gap = int(rng.choice([2, 4, 6, 8]))
    copies = int(rng.choice([2, 3, 4]))
    low, high = [0] * 2, [gap] * 2
    old = (sum(high) / len(high) - sum(low) / len(low)) ** 2 / 4
    low_weight = copies * len(low) / (copies * (len(low) + len(high)))
    score = low_weight * (1 - low_weight) * gap ** 2
    return {"old": old, "copies": copies, "gap": gap, "score": score,
            "linear": old * copies, "square": old * copies ** 2}


def check(p):
    import numpy as np

    before = np.array([0, 0, p["gap"], p["gap"]])
    after = np.tile(before, p["copies"])
    # At t=0, each pixel equals the mean of the class it lands in.
    assert before.var() == p["old"] and after.var() == p["score"]
    assert p["score"] not in (p["linear"], p["square"])


ASK = {
    "en": "At a fixed threshold, Otsu's score is {{ old | num }}. Replace every pixel by {{ copies }} identical copies. What is the score at the same threshold?",
    "vi": "Ở một ngưỡng cố định, điểm Otsu là {{ old | num }}. Thay mỗi điểm ảnh bằng {{ copies }} điểm ảnh giống hệt nó. Ở ngưỡng đó, điểm mới là bao nhiêu?",
}
ANSWER = "score"
SLIPS = [
    ("linear", {"en": "The score uses class fractions, so it does not grow in proportion to the number of pixels.",
                "vi": "Điểm dùng tỉ lệ của từng lớp, nên không tăng theo tổng số điểm ảnh."}),
    ("square", {"en": "Using raw counts for both weights would increase their product, but the class fractions stay fixed.",
                "vi": "Nếu dùng số lượng thay cho tỉ lệ thì tích hai trọng số sẽ tăng, còn tỉ lệ của hai lớp vẫn giữ nguyên."}),
]
WHY = {
    "en": "Every class gains pixels in the same proportion, and its mean stays the same. The weights and the mean gap are unchanged.",
    "vi": "Số điểm ảnh mỗi lớp tăng theo cùng một hệ số, còn trung bình mỗi lớp giữ nguyên. Vì vậy trọng số và độ chênh trung bình đều không đổi.",
}
HINTS = [
    {"en": "The score is made of the fraction of pixels in each class and the mean of each class. Which of these change when all pixels are copied?", "vi": "Điểm Otsu dựng từ tỉ lệ điểm ảnh của mỗi lớp và trung bình của mỗi lớp. Cái nào thay đổi khi mọi điểm ảnh đều được chép thêm?"},
]

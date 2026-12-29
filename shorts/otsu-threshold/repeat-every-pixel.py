"""Uniform pixel replication leaves the between-class variance unchanged."""
KIND = "number"
SECONDS = 10
SEED = "otsu/repeat-every-pixel"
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
    "en": "A threshold splits the pixels of an image into two classes, with a between-class variance of {{ old | num }}. Replace every pixel by {{ copies }} identical copies. What is this variance now, at the same threshold?",
    "vi": "Một ngưỡng chia các điểm ảnh của một ảnh thành hai lớp, với phương sai giữa hai lớp là {{ old | num }}. Thay mỗi điểm ảnh bằng {{ copies }} điểm ảnh giống hệt nó. Vẫn ở ngưỡng đó, phương sai giữa hai lớp giờ là bao nhiêu?",
}
ANSWER = "score"
SLIPS = [
    ("linear", {"en": "The classes count by their fractions of the pixels, so the variance does not grow with the number of pixels.",
                "vi": "Mỗi lớp được tính theo tỉ lệ điểm ảnh của nó, nên phương sai không tăng theo tổng số điểm ảnh."}),
    ("square", {"en": "Using raw counts for both weights would increase their product, but the class fractions stay fixed.",
                "vi": "Nếu dùng số lượng thay cho tỉ lệ thì tích hai trọng số sẽ tăng, còn tỉ lệ của hai lớp vẫn giữ nguyên."}),
]
WHY = {
    "en": "Every class gains pixels in the same proportion, and its mean stays the same. The weights and the mean gap are unchanged.",
    "vi": "Số điểm ảnh mỗi lớp tăng theo cùng một hệ số, còn trung bình mỗi lớp giữ nguyên. Vì vậy trọng số và độ chênh trung bình đều không đổi.",
}
HINTS = [
    {"en": "This variance: built from what?", "vi": "Phương sai này được dựng từ những gì?"},
    {"en": "Fractions or raw counts? And do the means move?", "vi": "Dùng tỉ lệ hay số lượng? Và hai trung bình có xê dịch không?"},
]

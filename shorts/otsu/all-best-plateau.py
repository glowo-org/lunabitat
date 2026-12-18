"""All integer thresholds that give the same best split."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    low = int(rng.integers(10, 240))
    high = low + 3
    candidates = range(low - 1, high + 1)
    return {"low": low, "high": high, "right": [t for t in candidates if low <= t < high],
            "wrong": [t for t in candidates if t < low or t >= high]}


def check(p):
    pixels = [p["low"]] * 2 + [p["high"]] * 3
    scores = {}
    for t in range(256):
        a = [x for x in pixels if x <= t]
        b = [x for x in pixels if x > t]
        scores[t] = len(a) * len(b) * (sum(a) / len(a) - sum(b) / len(b)) ** 2 if a and b else 0
    best = [t for t, score in scores.items() if score == max(scores.values())]
    assert best == p["right"] and all(t not in best for t in p["wrong"])


ASK = {
    "en": "An image contains only values {{ low }} and {{ high }}, both present. Class 0 takes the values up to and including the threshold. Which of these thresholds give the highest Otsu score? Tick all.",
    "vi": "Ảnh chỉ có hai mức xám {{ low }} và {{ high }}, cả hai đều xuất hiện. Lớp 0 gồm các giá trị không lớn hơn ngưỡng. Những ngưỡng nào cho điểm Otsu cao nhất? Chọn tất cả.",
}
RIGHT = ["{{ right[%d] }}" % i for i in range(3)]
WRONG = [
    ("{{ wrong[0] }}", {"en": "Below the lowest value, class 0 is empty and the score is 0.", "vi": "Ngưỡng thấp hơn mức xám nhỏ nhất làm lớp 0 rỗng, nên điểm bằng 0."}),
    ("{{ wrong[1] }}", {"en": "At the highest value, every pixel goes into class 0. Class 1 is empty and the score is 0.", "vi": "Ở ngưỡng bằng mức xám lớn nhất, mọi điểm ảnh đều vào lớp 0. Lớp 1 rỗng nên điểm bằng 0."}),
]
WHY = {
    "en": "Every threshold from {{ low }} to {{ high - 1 }} puts the {{ low }}s in class 0 and the {{ high }}s in class 1. The split is the same, so the score is too.",
    "vi": "Mọi ngưỡng từ {{ low }} đến {{ high - 1 }} đều đưa các điểm ảnh {{ low }} vào lớp 0 và các điểm ảnh {{ high }} vào lớp 1. Cách chia như nhau nên điểm cũng như nhau.",
}
HINTS = [
    {"en": "The score depends only on which pixels go into which class. How does each threshold split the {{ low }}s and the {{ high }}s?", "vi": "Điểm Otsu chỉ phụ thuộc vào việc điểm ảnh nào vào lớp nào. Mỗi ngưỡng chia các điểm ảnh {{ low }} và {{ high }} ra sao?"},
    {"en": "Class 0 takes every value up to the threshold, the threshold included. If one class is empty, the score is 0.", "vi": "Lớp 0 gồm mọi giá trị từ ngưỡng trở xuống, kể cả giá trị bằng ngưỡng. Nếu có một lớp rỗng thì điểm bằng 0."},
]

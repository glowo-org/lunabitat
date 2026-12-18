"""All integer thresholds that give the same best split."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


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
    "en": "An image contains only values {{ low }} and {{ high }}, both present. Which of these are valid Otsu thresholds? Tick all.",
    "vi": "Ảnh chỉ có hai mức xám {{ low }} và {{ high }}, cả hai đều xuất hiện. Trong các ngưỡng sau, ngưỡng nào hợp lệ với Otsu? Chọn tất cả.",
}
RIGHT = ["{{ right[%d] }}" % i for i in range(3)]
WRONG = [
    ("{{ wrong[0] }}", {"en": "Below the lowest value, the low class is empty.", "vi": "Ngưỡng thấp hơn mức xám nhỏ nhất làm lớp 0 rỗng."}),
    ("{{ wrong[1] }}", {"en": "At the highest value, even the brightest pixels go into the low class.", "vi": "Ở ngưỡng bằng mức xám lớn nhất, cả các điểm ảnh sáng nhất cũng rơi vào lớp 0."}),
]
WHY = {
    "en": "Every integer threshold from {{ low }} up to {{ high }} exclusive makes the same two nonempty classes and ties for the best score.",
    "vi": "Mọi ngưỡng nguyên từ {{ low }} đến ngay trước {{ high }} đều chia ảnh thành cùng hai lớp khác rỗng, nên cùng đạt điểm cao nhất.",
}

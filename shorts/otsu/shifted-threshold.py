"""The unique best threshold after a uniform brightness shift."""
KIND = "number"
SECONDS = 10
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    old = int(rng.integers(20, 160))
    shift = int(rng.choice([5, 10, 15, 20]))
    return {"old": old, "shift": shift, "threshold": old + shift, "subtract": old - shift}


def check(p):
    import numpy as np

    def best(pixels):
        scores = []
        for t in range(256):
            lo, hi = pixels[pixels <= t], pixels[pixels > t]
            scores.append(lo.size * hi.size * (lo.mean() - hi.mean()) ** 2 if lo.size and hi.size else 0)
        return np.flatnonzero(np.array(scores) == max(scores)).tolist()

    image = np.array([p["old"], p["old"], p["old"] + 1])
    assert best(image) == [p["old"]]
    assert best(image + p["shift"]) == [p["threshold"]]
    assert p["threshold"] not in (p["old"], p["subtract"])


ASK = {
    "en": "Otsu has a unique best threshold of {{ old }}. Every pixel gets {{ shift }} brighter, with no clipping. What is the new best threshold?",
    "vi": "Otsu có một ngưỡng tối ưu duy nhất là {{ old }}. Tăng giá trị mọi điểm ảnh thêm {{ shift }}, không điểm nào vượt 255. Ngưỡng tối ưu mới là bao nhiêu?",
}
ANSWER = "threshold"
SLIPS = [
    ("old", {"en": "The best split stays the same, but its threshold moves with the pixels.",
             "vi": "Cách chia điểm ảnh giữ nguyên, còn ngưỡng dịch theo giá trị điểm ảnh."}),
    ("subtract", {"en": "The pixel values go up, so the threshold moves up too.", "vi": "Giá trị điểm ảnh tăng nên ngưỡng cũng tăng."}),
]
WHY = {
    "en": "Adding {{ shift }} to both pixel values and the threshold preserves the split and the gap between the class means. The threshold moves to {{ threshold }}.",
    "vi": "Cộng {{ shift }} vào cả giá trị điểm ảnh lẫn ngưỡng thì cách chia lớp và độ chênh trung bình hai lớp đều giữ nguyên. Ngưỡng mới là {{ threshold }}.",
}
HINTS = [
    {"en": "The same pixels should end up together as before.", "vi": "Các điểm ảnh phải được chia nhóm y như trước."},
    {"en": "If every pixel moves up, where must the threshold go to stay between the same two values?", "vi": "Nếu mọi điểm ảnh cùng tăng, ngưỡng phải đi đâu để vẫn nằm giữa hai giá trị cũ?"},
]

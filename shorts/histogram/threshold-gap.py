"""Identify the entire Otsu threshold range for two occupied gray levels."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
ALSO = ["otsu"]


def make(rng):
    low = int(rng.integers(3, 10))
    high = low + int(rng.integers(3, 7))
    return {"low": low, "high": high, "last": max(t for t in range(256) if low <= t < high)}


def check(p):
    import numpy as np

    pixels = np.repeat([p["low"], p["high"]], [2, 3])
    scores = []
    for threshold in range(256):
        left, right = pixels[pixels <= threshold], pixels[pixels > threshold]
        scores.append(left.size * right.size * (left.mean() - right.mean()) ** 2 if left.size and right.size else 0)
    best = np.flatnonzero(np.array(scores) == max(scores)).tolist()
    assert best == list(range(p["low"], p["last"] + 1))
    assert p["last"] + 1 == p["high"]


ASK = {
    "en": "A gray-level histogram has two pixels at {{ low }}, three at {{ high }}, and zeros elsewhere. Class 0 holds the pixels at or below the threshold. Which is the full range of best integer Otsu thresholds?",
    "vi": "Biểu đồ tần suất có hai điểm ảnh ở mức xám {{ low }}, ba ở mức {{ high }}, các mức khác không có điểm ảnh nào. Lớp 0 gồm các điểm ảnh từ ngưỡng trở xuống. Toàn bộ các ngưỡng nguyên tốt nhất theo Otsu nằm trong khoảng nào?",
}
RIGHT = {
    "en": "{{ low }} through {{ last }}, inclusive.",
    "vi": "Từ {{ low }} đến hết {{ last }}.",
}
WRONG = [
    ({"en":"{{ low + 1 }} through {{ high }}, inclusive.","vi":"Từ {{ low + 1 }} đến hết {{ high }}."}, {"en":"A pixel equal to the threshold belongs to class 0. The split starts at {{ low }} and fails at {{ high }}.","vi":"Điểm ảnh bằng ngưỡng thuộc lớp 0. Tách được hai lớp từ ngưỡng {{ low }}, nhưng đến {{ high }} thì không còn tách được."}),
    ({"en":"{{ low }} through {{ high }}, inclusive.","vi":"Từ {{ low }} đến hết {{ high }}."}, {"en":"At {{ high }}, both occupied levels are in class 0.","vi":"Với ngưỡng {{ high }}, cả hai mức xám có điểm ảnh đều thuộc lớp 0."}),
]
WHY = {
    "en": "Every threshold from {{ low }} up to {{ last }} puts the dark and bright levels in different classes. All these splits have the same score.",
    "vi": "Mọi ngưỡng từ {{ low }} đến {{ last }} tách hai mức tối và sáng vào hai lớp khác nhau. Các cách tách này có cùng điểm.",
}
HINTS = [
    {"en": "Otsu's score depends only on which pixels go into which class. Which thresholds separate the {{ low }}s from the {{ high }}s?", "vi": "Điểm Otsu chỉ phụ thuộc vào việc điểm ảnh nào vào lớp nào. Những ngưỡng nào tách được mức {{ low }} khỏi mức {{ high }}?"},
    {"en": "Test {{ low }} and {{ high }} themselves as thresholds. Pixels at or below the threshold form one class, the rest the other. Is a class empty?", "vi": "Thử lấy chính {{ low }} và {{ high }} làm ngưỡng. Các điểm ảnh từ ngưỡng trở xuống là một lớp, phần còn lại là lớp kia. Có lớp nào rỗng không?"},
]

"""Choose the better split when the two mean gaps are equal."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    middle = int(rng.integers(1, 5))
    small = int(rng.integers(1, 4))
    counts = [middle + small, middle, small]
    if rng.integers(2):
        counts.reverse()
    a, b, c = counts
    split_sizes = [(a, b + c), (a + b, c)]
    products = [left * right for left, right in split_sizes]
    better = max(range(2), key=products.__getitem__)
    return {"a": split_sizes[0], "b": split_sizes[1], "counts": counts,
            "levels": [0, a + b, a + 2 * b + c],
            "right": "AB"[better], "wrong": "AB"[1 - better]}


def check(p):
    import numpy as np

    image = np.repeat(p["levels"], p["counts"])
    gaps, scores = [], []
    for t, sizes in zip(p["levels"], (p["a"], p["b"])):
        low, high = image[image <= t], image[image > t]
        assert [low.size, high.size] == list(sizes)
        gaps.append(high.mean() - low.mean())
        mean = image.mean()
        scores.append(np.mean(np.where(image <= t, low.mean() - mean, high.mean() - mean) ** 2))
    assert np.isclose(*gaps) and not np.isclose(*scores)
    assert "AB"[int(np.argmax(scores))] == p["right"] and p["right"] != p["wrong"]


ASK = {
    "en": "Two thresholds give the same gap between class means. Split A has {{ a[0] }} and {{ a[1] }} pixels. Split B has {{ b[0] }} and {{ b[1] }}. Which has the higher Otsu score?",
    "vi": "Hai ngưỡng cho cùng độ chênh giữa trung bình hai lớp. Cách chia A có {{ a[0] }} và {{ a[1] }} điểm ảnh, còn B có {{ b[0] }} và {{ b[1] }}. Cách chia nào có điểm Otsu cao hơn?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong }}", {"en": "With the same mean gap, isolating the smaller group lowers the product of the class fractions.",
                     "vi": "Khi độ chênh trung bình bằng nhau, tách riêng nhóm nhỏ hơn sẽ làm tích tỉ lệ của hai lớp giảm."}),
    ({"en": "They tie", "vi": "Hai cách bằng nhau"},
     {"en": "The mean gap alone misses the effect of class sizes.", "vi": "Chỉ nhìn độ chênh trung bình thì bỏ qua số điểm ảnh mỗi lớp."}),
]
WHY = {
    "en": "Split {{ right }} has the larger product of class fractions because its class sizes are closer. The squared mean gap is the same.",
    "vi": "Cách chia {{ right }} có số điểm ảnh hai lớp gần nhau hơn nên tích hai tỉ lệ lớn hơn. Bình phương độ chênh giữa hai trung bình vẫn như nhau.",
}

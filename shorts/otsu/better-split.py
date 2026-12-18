"""Choose the better split when the two mean gaps are equal."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    # Pixels at three gray levels, split after the first or after the second: for any counts, the
    # levels below give both splits the same mean gap. Neither split is even, or it would stand out.
    while True:
        counts = a, b, c = [int(n) for n in rng.integers(1, 7, size=3)]
        split_sizes = [(a, b + c), (a + b, c)]
        products = [left * right for left, right in split_sizes]
        if products[0] != products[1] and all(left != right for left, right in split_sizes):
            break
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
    "en": "Two thresholds on one image give the same gap between the class means. Split A has {{ a[0] }} and {{ a[1] }} pixels. Split B has {{ b[0] }} and {{ b[1] }}. Which has the higher Otsu score?",
    "vi": "Trên cùng một ảnh, hai ngưỡng cho cùng độ chênh giữa trung bình hai lớp. Cách chia A có {{ a[0] }} và {{ a[1] }} điểm ảnh, còn B có {{ b[0] }} và {{ b[1] }}. Cách chia nào có điểm Otsu cao hơn?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong }}", {"en": "Its class sizes are further apart, so the product of the class fractions is smaller.",
                     "vi": "Số điểm ảnh hai lớp của cách này lệch nhau hơn, nên tích tỉ lệ của hai lớp nhỏ hơn."}),
    ({"en": "They tie", "vi": "Hai cách bằng nhau"},
     {"en": "The mean gap alone misses the effect of class sizes.", "vi": "Chỉ nhìn độ chênh trung bình thì bỏ qua số điểm ảnh mỗi lớp."}),
]
WHY = {
    "en": "Split {{ right }} has the larger product of class fractions because its class sizes are closer. The squared mean gap is the same.",
    "vi": "Cách chia {{ right }} có số điểm ảnh hai lớp gần nhau hơn nên tích hai tỉ lệ lớn hơn. Bình phương độ chênh giữa hai trung bình vẫn như nhau.",
}
HINTS = [
    {"en": "Otsu's score has two parts: the gap between the class means, and the sizes of the classes. Does it prefer two classes of similar size, or one large and one small?", "vi": "Điểm Otsu có hai phần: độ chênh giữa hai trung bình, và số điểm ảnh của hai lớp. Nó thích hai lớp to gần bằng nhau, hay một lớp to một lớp nhỏ?"},
    {"en": "The gap and the total are the same, so compare the products of the sizes: ${{ a[0] }} \\cdot {{ a[1] }}$ and ${{ b[0] }} \\cdot {{ b[1] }}$.", "vi": "Độ chênh và tổng số điểm ảnh như nhau, nên chỉ cần so tích số điểm ảnh hai lớp: ${{ a[0] }} \\cdot {{ a[1] }}$ và ${{ b[0] }} \\cdot {{ b[1] }}$."},
]

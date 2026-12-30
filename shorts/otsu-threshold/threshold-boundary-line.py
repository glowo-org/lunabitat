"""Select the scored Otsu cut at an occupied gray level."""
KIND = "choice"
SECONDS = 25
SEED = "otsu/threshold-boundary-line"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(10, 50))
    levels = [low, low + 2, low + 4]
    counts = [2, 1, 1] if rng.integers(2) else [1, 1, 2]
    pixels = [v for v, n in zip(levels, counts) for _ in range(n)]
    scores = []
    for t in levels:
        a = [v for v in pixels if v <= t]
        b = [v for v in pixels if v > t]
        scores.append(len(a) * len(b) * (sum(a) / len(a) - sum(b) / len(b)) ** 2 if b else 0)
    right = max(range(len(levels)), key=scores.__getitem__)
    return {"levels": levels, "pixels": pixels, "right": levels[right], "other": levels[1 - right]}


def check(p):
    import numpy as np

    x = np.array(p["pixels"])
    losses = []
    for t in p["levels"]:
        groups = [x[x <= t], x[x > t]]
        losses.append(sum(g.size * g.var() for g in groups if g.size))
    assert [t for t, loss in zip(p["levels"], losses) if loss == min(losses)] == [p["right"]]


ASK = {
    "en": "An image has gray values $[{{ pixels | join(', ') }}]$. Class 0 includes values equal to the threshold. Of these three thresholds, which gives the highest Otsu score?",
    "vi": "Ảnh có các mức xám $[{{ pixels | join(', ') }}]$. Điểm ảnh bằng ngưỡng thuộc lớp 0. Trong ba ngưỡng sau, ngưỡng nào cho điểm Otsu cao nhất?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ other }}", {"en": "This separates one pixel from three. Its larger mean gap does not make up for the imbalance.",
                     "vi": "Ngưỡng này tách một điểm khỏi ba điểm còn lại. Chênh lệch trung bình lớn hơn vẫn không bù được sự mất cân đối."}),
    ("{{ levels[2] }}", {"en": "That puts every pixel in class 0, making the Otsu score zero.",
                         "vi": "Mọi điểm ảnh đều vào lớp 0, nên điểm Otsu bằng 0."}),
]
WHY = {
    "en": "At {{ right }}, two pixels fall in each class and the means differ by 3. The other nonempty split has fractions $1/4$ and $3/4$ and a mean gap of $10/3$, giving a slightly smaller score.",
    "vi": "Với ngưỡng {{ right }}, mỗi lớp có hai điểm ảnh và hai trung bình lệch nhau 3. Cách chia còn lại có tỉ lệ $1/4$ và $3/4$, chênh lệch trung bình $10/3$, nên điểm thấp hơn một chút.",
}


HINTS = [
    {"en": "Class sizes and the gap between means.", "vi": "Số điểm ảnh mỗi lớp và chênh lệch giữa hai mức xám trung bình."},
]

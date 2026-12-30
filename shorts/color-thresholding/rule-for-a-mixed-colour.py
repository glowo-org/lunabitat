"""Choose a contrast score that requires both target channels to stand out."""
KIND = "choice"
SECONDS = 20
SEED = "color-segmentation/rule-for-a-mixed-colour"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(3, 8)) / 10
    third = int(rng.integers(0, 2)) / 10
    # A positive score must admit the mixed sample and reject both pure colours and white.
    samples = [(1, low, third), (1, 0, 0), (0, 1, 0), (1, 1, 1)]
    scores = [[min(r, g) - b, max(r, g) - b, (r + g) / 2 - b, min(r, g)] for r, g, b in samples]
    keep = [[s > 0 for s in column] for column in zip(*scores)]
    right = keep.index([True, False, False, False])
    return {"mixed": samples[0], "right": right, "score": SCORES[right]}


SCORES = [r"$\min(R,G)-B$", r"$\max(R,G)-B$", "$(R+G)/2-B$", r"$\min(R,G)$"]


def check(p):
    import numpy as np

    pixels = np.array([p["mixed"], (1, 0, 0), (0, 1, 0), (1, 1, 1)])
    r, g, b = pixels.T
    expected = (r > b) & (g > b)
    options = [pixels[:, :2].min(axis=1) > b, pixels[:, :2].max(axis=1) > b,
               pixels[:, :2].mean(axis=1) > b, (r > 0) & (g > 0)]
    assert [i for i, o in enumerate(options) if np.array_equal(o, expected)] == [p["right"]]


ASK = {
    "en": "Keep yellow such as RGB $({{ mixed | join(', ') }})$. Reject pure red, pure green and white. Which score can do this by keeping only pixels with a positive score?",
    "vi": "Giữ màu vàng như điểm ảnh RGB $({{ mixed | join(', ') }})$, loại đỏ thuần, xanh lá thuần và trắng. Nếu chỉ giữ điểm ảnh có điểm số dương, nên dùng điểm số nào?",
}
RIGHT = "{{ score }}"
WRONG = [
    (SCORES[1], {"en": "One strong channel is enough for this score, so pure red and pure green get through.",
                 "vi": "Chỉ một kênh mạnh là đủ để điểm này dương, nên cả đỏ thuần và xanh lá thuần đều lọt."}),
    (SCORES[2], {"en": "Averaging still gives a positive score to pure red and pure green.",
                 "vi": "Lấy trung bình vẫn cho điểm dương với đỏ thuần và xanh lá thuần."}),
    (SCORES[3], {"en": "Both channels are high in white too. This score ignores blue.",
                 "vi": "Ở màu trắng, cả hai kênh này cũng cao. Điểm này bỏ qua kênh xanh dương."}),
]
WHY = {
    "en": "The smaller of $R$ and $G$ must be above $B$. This means both channels win against blue, even if one is weaker than the other.",
    "vi": "Kênh nhỏ hơn trong $R$ và $G$ phải cao hơn $B$. Như vậy cả hai kênh đều cao hơn xanh dương, dù một kênh thấp hơn kênh kia.",
}


HINTS = [
    {"en": "Try a colour with a missing channel.", "vi": "Thử một màu có một kênh bằng 0."},
]

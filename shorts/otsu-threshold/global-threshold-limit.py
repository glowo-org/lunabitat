'Determine which shared-intensity pixel the best Otsu split misses.'
KIND = 'choice'
SECONDS = 30
SEED = 'otsu/global-threshold-limit'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    start = int(rng.integers(10, 41))
    offsets, n0, n2 = [([0, 5, 11], 2, 1), ([0, 3, 6], 2, 1), ([0, 2, 6], 1, 2)][int(rng.integers(3))]
    if rng.integers(2):
        offsets = [offsets[-1] - x for x in reversed(offsets)]
        n0, n2 = n2, n0
    lo, shared, hi = [start + x for x in offsets]
    background = [lo] * n0 + [shared]
    object_pixels = [shared] + [hi] * n2
    values = background + object_pixels
    # Within-class sum of squared differences, divided by class size.
    def cost(xs):
        return sum((a-b)**2 for i, a in enumerate(xs) for b in xs[:i]) / len(xs)

    costs = [cost([x for x in values if x <= t]) + cost([x for x in values if x > t])
             for t in (lo, shared)]
    assert costs[0] != costs[1]
    low_cut = costs[0] < costs[1]
    return {"background": background, "object_pixels": object_pixels, "shared": shared,
            "lo": lo, "low_cut": low_cut, "costs": [round(c, 2) for c in costs]}


def check(p):
    import numpy as np

    gray = np.array(p["background"] + p["object_pixels"])
    n = len(gray)
    candidates = np.unique(gray)[:-1]
    scores = []
    for t in candidates:
        left, right = gray[gray <= t], gray[gray > t]
        scores.append(len(left) * len(right) * (left.mean() - right.mean())**2 / n**2)
    assert scores[0] != scores[1]
    assert (int(np.argmax(scores)) == 0) == p["low_cut"]


ASK = {
    'en': 'Background: {{ background | join(", ") }}. Object: {{ object_pixels | join(", ") }}. With Otsu, the class above the threshold is the object. Which label error does this cause?',
    'vi': 'Nền: {{ background | join(", ") }}. Vật: {{ object_pixels | join(", ") }}. Với Otsu, lớp trên ngưỡng là vật. Nhãn nào bị gán sai?',
}
FP = {"en": "A background pixel is labeled object.", "vi": "Một điểm nền bị gán nhãn vật."}
FN = {"en": "An object pixel is labeled background.", "vi": "Một điểm của vật bị gán nhãn nền."}
RIGHT = {lang: "{% if low_cut %}" + FP[lang] + "{% else %}" + FN[lang] + "{% endif %}" for lang in FP}
WRONG = [
    ({lang: "{% if low_cut %}" + FN[lang] + "{% else %}" + FP[lang] + "{% endif %}" for lang in FP},
     {"en": "That error goes with the other split, whose Otsu score is lower.",
      "vi": "Lỗi đó thuộc về cách chia còn lại, có điểm Otsu thấp hơn."}),
    ({"en": "All labels are correct.", "vi": "Mọi nhãn đều đúng."},
     {"en": "Equal gray levels cannot be split by one threshold.",
      "vi": "Một ngưỡng không thể tách các điểm ảnh có cùng mức xám."}),
]
WHY = {
    'en': 'Otsu minimizes total squared spread within the classes. The left and right splits give about {{ costs | join(", ") }}. All {{ shared }} pixels land on the same side, so at least one label is wrong.',
    'vi': 'Otsu chọn cách chia có tổng bình phương độ lệch trong hai lớp nhỏ nhất. Hai cách từ trái sang phải cho khoảng {{ costs | join(" và ") }}. Mọi điểm mức {{ shared }} vào cùng một lớp nên có nhãn sai.',
}

HINTS = [
    {'en': 'Compare splits on either side of the shared gray value.', 'vi': 'So sánh hai cách chia quanh mức xám có ở cả nền và vật.'},
    {'en': 'Count pixels as well as measuring separation.', 'vi': 'Xét cả số điểm ảnh lẫn độ tách giữa hai lớp.'},
]

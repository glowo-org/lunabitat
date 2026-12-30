"""Read a histogram, choose an Otsu split and count its low class."""
from draw import canvas

KIND = "number"
SECONDS = 25
SEED = "otsu/class-zero-from-bins"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(10, 30))
    counts = [1, int(rng.choice([1, 2])), 4]
    levels = [low, low + 1, low + 7]
    if rng.integers(2):
        counts.reverse()
        levels = [low, low + 6, low + 7]
    n = sum(counts)
    total = sum(v * c for v, c in zip(levels, counts))
    scores = []
    for end in (1, 2):
        size = sum(counts[:end])
        mass = sum(v * c for v, c in zip(levels[:end], counts[:end]))
        scores.append((n * mass - total * size) ** 2 / (size * (n - size)))
    cut = scores.index(max(scores)) + 1
    answer = sum(counts[:cut])
    return {"counts": counts, "levels": levels, "cut": cut, "answer": answer, "high": n - answer,
            "other": sum(counts[:3 - cut])}


def check(p):
    import numpy as np

    samples = np.repeat(p["levels"], p["counts"])
    losses = []
    for t in range(256):
        classes = [samples[samples <= t], samples[samples > t]]
        losses.append(sum(len(c) * c.var() for c in classes if len(c)))
    winners = [t for t, score in enumerate(losses) if np.isclose(score, min(losses))]
    assert {np.count_nonzero(samples <= t) for t in winners} == {p["answer"]}


def figures(p, lang):
    figure = canvas(310, 139)
    x_axis, y_axis = (("Gray value", "Count") if lang == "en" else ("Mức xám", "Số điểm ảnh"))
    figure.label((12, 13), y_axis, upright=True, anchor="start")
    figure.label((299, 125), x_axis, upright=True, anchor="end")
    figure.segment((18, 86), (292, 86))
    for value, n in zip(p["levels"], p["counts"]):
        x, top = 37 + 32 * (value - p["levels"][0]), 86 - 13 * n
        figure.polygon([(x - 12, 86), (x - 12, top), (x + 12, top), (x + 12, 86)], opacity=0.3)
        figure.label((x, top - 10), str(n))
        figure.label((x, 101), str(value))
    return {"hist": figure}


ASK = {
    "en": "![Gray levels {{ levels | join(', ') }} with counts {{ counts | join(', ') }}](figure:hist)\n\nOtsu chooses a threshold for this histogram. How many pixels go into class 0 (at or below the threshold)?",
    "vi": "![Các mức xám {{ levels | join(', ') }} có số điểm ảnh lần lượt là {{ counts | join(', ') }}](figure:hist)\n\nOtsu chọn ngưỡng từ biểu đồ tần suất này. Lớp 0 (các điểm ảnh không vượt ngưỡng) có bao nhiêu điểm ảnh?",
}
ANSWER = "answer"
SLIPS = [
    ("high", {"en": "That is the size of the brighter class.",
              "vi": "Đó là số điểm ảnh của lớp sáng hơn."}),
    ("other", {"en": "That cut breaks up the two close levels instead of separating the distant one.",
               "vi": "Cách chia đó tách hai mức xám nằm gần nhau thay vì tách riêng mức ở xa."}),
]
WHY = {
    "en": "Otsu scores this split higher: it keeps the two nearby gray levels together and isolates the distant one. The first {{ cut }} occupied level{% if cut > 1 %}s{% endif %} contain {{ answer }} pixels.",
    "vi": "Otsu cho điểm cao hơn khi gộp hai mức xám gần nhau và tách riêng mức ở xa. Lớp tối lấy {{ cut }} mức có điểm ảnh đầu tiên, tổng cộng {{ answer }} điểm.",
}


HINTS = [
    {"en": "Which split keeps each class more compact?", "vi": "Cách chia nào gom các mức xám trong mỗi lớp sát nhau hơn?"},
    {"en": "Bar heights on the darker side.", "vi": "Chiều cao các cột phía mức xám thấp."},
]

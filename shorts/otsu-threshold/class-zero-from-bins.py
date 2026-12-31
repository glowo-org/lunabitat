"""Read a histogram, choose an Otsu split and count its low class."""
from draw import canvas

KIND = "number"
SECONDS = 30
SEED = "otsu/class-zero-from-bins"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(10, 30))
    case = int(rng.integers(3))
    counts, offsets = [([3, 3, 1], [0, 3, 7]), ([3, 1, 1], [0, 2, 4]),
                       ([4, 1, 2], [0, 1, 7])][case]
    if rng.integers(2):
        counts.reverse()
        offsets = [offsets[-1] - x for x in reversed(offsets)]
    levels = [low + x for x in offsets]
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
            "other": sum(counts[:3 - cut]), "threshold": levels[cut - 1],
            "why_scores": [round(s / n**2, 2) for s in scores]}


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
    ("other", {"en": "That uses the other split, with the lower Otsu score.",
               "vi": "Đó là cách chia còn lại, có điểm Otsu thấp hơn."}),
]
WHY = {
    "en": "The two splits score about {{ why_scores | join(' and ') }}, from left to right. The better split puts levels up to {{ threshold }} in class 0, for {{ answer }} pixels.",
    "vi": "Điểm Otsu của hai cách chia từ trái sang phải xấp xỉ {{ why_scores | join(' và ') }}. Cách có điểm cao hơn đưa các mức đến {{ threshold }} vào lớp 0, gồm {{ answer }} điểm ảnh.",
}


HINTS = [
    {"en": "Compare the two splits between occupied levels.", "vi": "So sánh hai cách chia giữa các cột có điểm ảnh."},
    {"en": "Use class sizes as well as mean separation.", "vi": "Xét số điểm mỗi lớp cùng với độ chênh hai trung bình."},
]

"""Recover one missing count from the total number of pixels."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    n = int(rng.integers(8, 15))
    missing = int(rng.integers(4))
    counts = [int(v) for v in rng.integers(1, 3, 4)]
    answer = n - sum(c for i, c in enumerate(counts) if i != missing)
    counts[missing] = answer
    return {"n": n, "counts": counts, "missing": missing, "answer": answer}


def check(p):
    import numpy as np

    pixels = np.repeat([0, 64, 128, 192], p["counts"])
    assert pixels.size == p["n"]
    counts, _ = np.histogram(pixels, [0, 64, 128, 192, 256])
    assert counts[p["missing"]] == p["answer"]


ASK = {
    "en": "One channel has {{ n }} pixels. Its four bin counts are {% for c in counts %}{{ '?' if loop.index0 == missing else c }}{{ ', ' if not loop.last }}{% endfor %}. What is the missing count?",
    "vi": "Một kênh có {{ n }} điểm ảnh. Số đếm trong bốn khoảng (bin) lần lượt là {% for c in counts %}{{ '?' if loop.index0 == missing else c }}{{ ', ' if not loop.last }}{% endfor %}. Số đếm còn thiếu là bao nhiêu?",
}
ANSWER = "answer"
WHY = {
    "en": "Each pixel falls into exactly one bin. The four counts add up to {{ n }}.",
    "vi": "Mỗi điểm ảnh thuộc đúng một khoảng. Tổng bốn số đếm bằng {{ n }}.",
}
HINTS = [
    {"en": "No pixel is left out, and none is counted twice. So what must the four counts give together?", "vi": "Không điểm ảnh nào bị bỏ sót, cũng không điểm nào được đếm hai lần. Vậy bốn số đếm cộng lại phải bằng bao nhiêu?"},
]

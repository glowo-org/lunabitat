"""One coordinate of the centroid of four pixels."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        spots = sorted([int(k) // 10, int(k) % 10] for k in rng.choice(100, 4, replace=False))
        col = bool(rng.integers(2))
        along = [s[0 if col else 1] for s in spots]
        other = [s[1 if col else 0] for s in spots]
        answer, swapped, middle = sum(along) / 4, sum(other) / 4, (min(along) + max(along)) / 2
        if sum(along) % 2 == 0 and max(along) - min(along) > 3 and len({answer, swapped, middle}) == 3:
            return {"spots": spots, "col": col, "along": along, "total": sum(along), "answer": answer, "swapped": swapped, "middle": middle}


def check(p):
    import numpy as np

    mask = np.zeros((10, 10), bool)
    for x, y in p["spots"]:
        mask[y, x] = True
    counts = mask.sum(axis=0 if p["col"] else 1)  # white pixels in each column, or in each row
    assert counts.sum() == 4 and (counts * np.arange(10)).sum() / counts.sum() == p["answer"]


SPOTS = "{% for s in spots %}$({{ s[0] }}, {{ s[1] }})${{ ', ' if not loop.last }}{% endfor %}"
ASK = {
    "en": "A mask has four white pixels, at (column, row) = " + SPOTS + ". In which {{ 'column' if col else 'row' }} is their centroid? (It need not be a whole number.)",
    "vi": "Một mask có bốn điểm ảnh trắng, ở (cột, hàng) = " + SPOTS + ". Trọng tâm (centroid) của chúng nằm ở {{ 'cột' if col else 'hàng' }} nào? (Không nhất thiết là số nguyên.)",
}
ANSWER = "answer"
SLIPS = [
    ("middle", {"en": "That is halfway between the two outermost pixels. The other two count as well.", "vi": "Đó là điểm giữa hai điểm ảnh ngoài cùng. Hai điểm còn lại cũng được tính."}),
    ("swapped", {"en": "That is the {{ 'row' if col else 'column' }} of the centroid. The pairs are written (column, row).", "vi": "Đó là {{ 'hàng' if col else 'cột' }} của trọng tâm. Mỗi cặp được viết theo thứ tự (cột, hàng)."}),
]
WHY = {
    "en": r"The centroid is the mean over all white pixels: $\tfrac{ {{ along | join(' + ') }} }{4} = {{ answer | num }}$.",
    "vi": r"Trọng tâm là trung bình trên mọi điểm ảnh trắng: $\tfrac{ {{ along | join(' + ') }} }{4} = {{ answer | num }}$.",
}
HINTS = [
    {"en": "An average of which number in each pair?", "vi": "Trung bình của số nào trong mỗi cặp?"},
]

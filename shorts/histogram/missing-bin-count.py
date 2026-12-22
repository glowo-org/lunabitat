"""Recover one missing count from the total number of pixels."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    rows, columns = [(2, 4), (3, 3), (2, 5), (3, 4), (2, 7), (3, 5), (4, 4)][int(rng.integers(7))]
    n = rows * columns
    missing = int(rng.integers(4))
    while True:
        counts = [int(v) for v in rng.integers(0, 5, 4)]
        known = sum(c for i, c in enumerate(counts) if i != missing)
        if 0 < known < n and known != n - known:
            break
    counts[missing] = n - known
    return {"rows": rows, "columns": columns, "n": n, "counts": counts, "missing": missing, "answer": n - known, "known": known}


def check(p):
    import numpy as np

    pixels = np.repeat([0, 64, 128, 192], p["counts"])
    assert pixels.reshape(p["rows"], p["columns"]).size == p["n"]
    counts, _ = np.histogram(pixels, [0, 64, 128, 192, 256])
    assert counts[p["missing"]] == p["answer"]


ASK = {
    "en": "A gray-level image has {{ rows }} rows and {{ columns }} columns. Its histogram has four bins, with the counts {% for c in counts %}{{ '?' if loop.index0 == missing else c }}{{ ', ' if not loop.last }}{% endfor %}. What is the missing count?",
    "vi": "Ảnh xám có {{ rows }} hàng và {{ columns }} cột. Biểu đồ tần suất của nó có bốn khoảng (bin), với số đếm lần lượt là {% for c in counts %}{{ '?' if loop.index0 == missing else c }}{{ ', ' if not loop.last }}{% endfor %}. Số đếm còn thiếu là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("known", {"en": "That is the sum of the three known counts. The missing one is what they lack to reach the number of pixels.", "vi": "Đó là tổng ba số đếm đã biết. Số còn thiếu là phần phải thêm vào để đủ số điểm ảnh của ảnh."}),
]
WHY = {
    "en": "Each pixel falls into exactly one bin, so the four counts add up to the number of pixels, {{ rows }} times {{ columns }}.",
    "vi": "Mỗi điểm ảnh thuộc đúng một khoảng, nên tổng bốn số đếm bằng số điểm ảnh, tức {{ rows }} nhân {{ columns }}.",
}
HINTS = [
    {"en": "No pixel is left out, and none is counted twice. So what must the four counts give together?", "vi": "Không điểm ảnh nào bị bỏ sót, cũng không điểm nào được đếm hai lần. Vậy bốn số đếm cộng lại phải bằng bao nhiêu?"},
]

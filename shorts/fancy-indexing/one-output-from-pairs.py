"""Read one pixel from paired row and column index lists."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a = rng.choice(range(1, 10), 6, replace=False).reshape(2, 3).tolist()
    rows = rng.choice(2, 2, replace=False).tolist()
    cols = rng.choice(3, 2, replace=False).tolist()
    j = int(rng.integers(2))
    return {"a": a, "rows": rows, "cols": cols, "j": j, "y": rows[j], "x": cols[j],
            "answer": a[rows[j]][cols[j]], "other": a[rows[1 - j]][cols[1 - j]],
            "cross": a[rows[j]][cols[1 - j]]}


def check(p):
    import numpy as np

    image = np.array(p["a"])
    result = image[p["rows"], p["cols"]]
    assert result[p["j"]] == p["answer"] and result[1 - p["j"]] == p["other"]
    assert len({p["answer"], p["other"], p["cross"]}) == 3


ASK = {
    "en": "Image `a` has rows `{{ a[0] }}` and `{{ a[1] }}`. Set `out = a[{{ rows }}, {{ cols }}]`. What is `out[{{ j }}]`?",
    "vi": "Ảnh `a` có hai hàng `{{ a[0] }}` và `{{ a[1] }}`. Đặt `out = a[{{ rows }}, {{ cols }}]`. `out[{{ j }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "That uses the other pair. Use index {{ j }} in both lists.", "vi": "Cách này lấy cặp còn lại. Hãy lấy phần tử chỉ số {{ j }} trong cả hai danh sách."}),
    ("cross", {"en": "This takes the column from a different pair. Both lists use the same position.", "vi": "Cách này lấy cột từ cặp khác. Hai danh sách phải lấy phần tử ở cùng vị trí."}),
]
WHY = {
    "en": "Position {{ j }} of the lists gives row {{ y }} and column {{ x }}. That reads `a[{{ y }}, {{ x }}] = {{ answer }}`.",
    "vi": "Vị trí {{ j }} trong hai danh sách cho hàng {{ y }} và cột {{ x }}. Vậy ta đọc `a[{{ y }}, {{ x }}] = {{ answer }}`.",
}
HINTS = [
    {"en": "How do the two index lists combine?", "vi": "Hai danh sách chỉ số kết hợp thế nào?"},
    {"en": "Think of Python's `zip`.", "vi": "Nghĩ đến `zip` của Python."},
]

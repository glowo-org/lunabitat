"""Repeated class pairs need one count for every occurrence."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["grouped-reductions"]


def make(rng):
    old = int(rng.integers(2, 6))
    added = int(rng.choice([n for n in range(2, 6) if n != old + 1]))
    i = int(rng.integers(2))
    return {"old": old, "added": added, "i": i, "j": 1 - i,
            "answer": old + added, "once": old + 1}


def check(p):
    import numpy as np

    matrix = np.zeros((2, 2), dtype=int)
    matrix[p["i"], p["j"]] = p["old"]
    truth = np.full(p["added"], p["i"])
    pred = np.full(p["added"], p["j"])
    np.add.at(matrix, (truth, pred), 1)
    assert matrix[p["i"], p["j"]] == p["answer"]

    buffered = matrix.copy()
    buffered[p["i"], p["j"]] = p["old"]
    buffered[truth, pred] += 1
    assert buffered[p["i"], p["j"]] == p["once"] != p["added"]


ASK = {
    "en": "$M[{{ i }},{{ j }}]$ already holds {{ old }}. Each of {{ added }} new pixels has true class {{ i }} and predicted class {{ j }}. What does `np.add.at(M, (truth, pred), 1)` leave in that entry?",
    "vi": "$M[{{ i }},{{ j }}]$ đang bằng {{ old }}. Cả {{ added }} điểm ảnh mới đều có lớp thật {{ i }} và lớp dự đoán {{ j }}. Sau `np.add.at(M, (truth, pred), 1)`, ô đó bằng bao nhiêu?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ once }}", {"en": "`np.add.at` adds again at a repeated index instead of updating it only once.",
                    "vi": "`np.add.at` cứ gặp lại một chỉ số thì cộng thêm, không gộp thành một lần cập nhật."}),
    ("{{ added }}", {"en": "The increments are added to the old count, which was {{ old }}.",
                     "vi": "Các lượt cộng thêm dồn vào số đếm cũ là {{ old }}."}),
]
WHY = {
    "en": "All {{ added }} index pairs point to $M[{{ i }},{{ j }}]$. Each adds 1, taking it from {{ old }} to {{ answer }}.",
    "vi": "Cả {{ added }} cặp chỉ số đều trỏ vào $M[{{ i }},{{ j }}]$. Mỗi cặp cộng 1, nên ô đó tăng từ {{ old }} lên {{ answer }}.",
}
HINTS = [
    {"en": "Why `np.add.at` and not `M[truth, pred] += 1`?", "vi": "Sao lại dùng `np.add.at` mà không viết `M[truth, pred] += 1`?"},
]

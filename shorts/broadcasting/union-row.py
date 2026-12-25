"""Read one entry of the union areas of two lists of boxes, computed by broadcasting."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
ALSO = ["intersection-over-union"]


def make(rng):
    while True:
        a = rng.choice(range(3, 10), 2, replace=False).tolist()
        b = rng.choice(range(3, 10), 3, replace=False).tolist()
        inter = rng.integers(1, 3, (2, 3)).tolist()
        i, j = int(rng.integers(2)), int(rng.integers(3))
        both = a[i] + b[j]
        answer, other = both - inter[i][j], a[1 - i] + b[j] - inter[i][j]
        if other != both:
            return {"a": a, "b": b, "inter": inter, "i": i, "j": j, "both": both, "other": other, "answer": answer}


def check(p):
    import numpy as np

    i, j = p["i"], p["j"]
    u = np.array(p["a"])[:, None] + np.array(p["b"]) - np.array(p["inter"])
    assert u.shape == (2, 3) and u[i, j] == p["answer"]
    shared = p["inter"][i][j]
    first = set(range(p["a"][i]))
    second = set(range(p["a"][i] - shared, p["a"][i] - shared + p["b"][j]))
    assert len(first & second) == shared and len(first | second) == p["answer"]
    assert len({p["answer"], p["both"], p["other"]}) == 3


ASK = {
    "en": "Two lists of boxes have areas `a = {{ a }}` and `b = {{ b }}`. The pairs' overlap areas are `inter = {{ inter }}`. The union areas are `u = a[:, None] + b - inter`. What is `u[{{ i }}, {{ j }}]`?",
    "vi": "Hai danh sách hộp có diện tích `a = {{ a }}` và `b = {{ b }}`. Diện tích phần chồng lấn của từng cặp là `inter = {{ inter }}`. Diện tích hợp là `u = a[:, None] + b - inter`. `u[{{ i }}, {{ j }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("both", {"en": "That leaves out `- inter`, so the overlap is counted twice.", "vi": "Bạn quên trừ `inter`, nên phần chồng lấn bị đếm hai lần."}),
    ("other", {"en": "That takes the other area of `a`. Row {{ i }} of `u` belongs to `a[{{ i }}]`.", "vi": "Bạn lấy nhầm diện tích trong `a`. Hàng {{ i }} của `u` ứng với `a[{{ i }}]`."}),
]
WHY = {
    "en": "`a[:, None]` is a column: row {{ i }} uses `a[{{ i }}]`, and column {{ j }} uses `b[{{ j }}]`. So {{ a[i] }} + {{ b[j] }} − {{ inter[i][j] }} = {{ answer }}.",
    "vi": "`a[:, None]` là một cột: hàng {{ i }} dùng `a[{{ i }}]`, cột {{ j }} dùng `b[{{ j }}]`. Vậy {{ a[i] }} + {{ b[j] }} − {{ inter[i][j] }} = {{ answer }}.",
}
HINTS = [
    {"en": "What do all numbers in row {{ i }} of `u` share?", "vi": "Các số ở hàng {{ i }} của `u` có chung điều gì?"},
]

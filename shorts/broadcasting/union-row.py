"""Read one entry of the union table in either broadcast layout."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    while True:
        a = rng.choice(range(3, 10), 2, replace=False).tolist()
        b = rng.choice(range(3, 10), 2, replace=False).tolist()
        inter = rng.integers(1, 3, (2, 2)).tolist()
        i, j = rng.permutation(2).tolist()
        b_column = bool(rng.integers(2))
        ai, bi = (j, i) if b_column else (i, j)
        both = a[ai] + b[bi]
        swapped = a[bi] + b[ai] - inter[i][j]
        answer = both - inter[i][j]
        if len({both, swapped, answer}) == 3:
            expr = "a + b[:, None]" if b_column else "a[:, None] + b"
            return {"a": a, "b": b, "inter": inter, "i": i, "j": j, "ai": ai, "bi": bi,
                    "expr": expr, "both": both, "swapped": swapped, "answer": answer}


def check(p):
    import numpy as np

    a, b = np.array(p["a"]), np.array(p["b"])
    i, j = p["i"], p["j"]
    shared = p["inter"][i][j]
    u = eval(p["expr"], {"a": a, "b": b}) - np.array(p["inter"])
    assert u[i, j] == p["answer"] and u[j, i] + p["inter"][j][i] - shared == p["swapped"]


ASK = {
    "en": "The NumPy arrays `a = {{ a }}` and `b = {{ b }}` hold box areas. Pairwise overlap areas are `inter = {{ inter }}`. Union areas are `u = {{ expr }} - inter`. What is `u[{{ i }}, {{ j }}]`?",
    "vi": "Hai mảng NumPy `a = {{ a }}` và `b = {{ b }}` chứa diện tích các hộp. Diện tích phần chồng lấn của từng cặp là `inter = {{ inter }}`. Diện tích hợp là `u = {{ expr }} - inter`. `u[{{ i }}, {{ j }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("both", {"en": "Without subtracting `inter`, the overlap is counted twice.", "vi": "Nếu quên trừ `inter`, phần chồng lấn bị đếm hai lần."}),
    ("swapped", {"en": "That uses the row index for the wrong vector.", "vi": "Cách này dùng chỉ số hàng để chọn phần tử ở nhầm vectơ."}),
]
WHY = {
    "en": "The vector with `[:, None]` supplies the row. Here the areas are `a[{{ ai }}]` and `b[{{ bi }}]`, so {{ a[ai] }} + {{ b[bi] }} − {{ inter[i][j] }} = {{ answer }}.",
    "vi": "Vectơ có `[:, None]` ứng với chỉ số hàng của kết quả. Hai diện tích là `a[{{ ai }}]` và `b[{{ bi }}]`, nên {{ a[ai] }} + {{ b[bi] }} − {{ inter[i][j] }} = {{ answer }}.",
}
HINTS = [
    {"en": "Which vector varies down the rows?", "vi": "Vectơ nào thay đổi giá trị theo hàng?"},
]

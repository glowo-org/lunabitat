"""Find the broadcast that exceeds a memory budget."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"

EXPRESSIONS = [
    "x[:, None, :] - c[None, :, :]",
    "x[:, None, 0] - c[None, :, 0]",
    "x[:, None, :] - c[None, :1, :]",
]


def make(rng):
    n, k = rng.choice([4, 5, 6, 8], 2, replace=False).tolist()
    budget = n * k
    sizes = [3 * n * k, n * k, 3 * n]
    right = next(i for i, size in enumerate(sizes) if size > budget)
    return {"n": n, "k": k, "budget": budget, "sizes": sizes,
            "right": EXPRESSIONS[right]}


def check(p):
    import numpy as np

    arrays = {"x": np.zeros((p["n"], 3)), "c": np.zeros((p["k"], 3))}
    sizes = [eval(expr, arrays).size for expr in EXPRESSIONS]
    assert sizes == p["sizes"]
    assert [expr for expr, size in zip(EXPRESSIONS, sizes) if size > p["budget"]] == [p["right"]]


ASK = {
    "en": "For RGB distances, `x` has shape `({{ n }}, 3)` and `c` has shape `({{ k }}, 3)`. You have room for {{ budget }} numbers in a temporary array. Which subtraction creates an array that exceeds that limit?",
    "vi": "Để tính khoảng cách màu RGB, `x` có kích thước `({{ n }}, 3)` và `c` có kích thước `({{ k }}, 3)`. Mảng tạm chỉ chứa được tối đa {{ budget }} số. Phép trừ nào tạo mảng vượt giới hạn đó?",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`" + EXPRESSIONS[1] + "`", {"en": "Both operands select channel 0, so each pair produces just one number.", "vi": "Cả hai vế đều chọn kênh 0, nên mỗi cặp chỉ cho một số."}),
    ("`" + EXPRESSIONS[2] + "`", {"en": "The slice `:1` keeps only one centre, so the result has {{ sizes[2] }} numbers.", "vi": "Lát cắt `:1` chỉ giữ một tâm, nên kết quả có {{ sizes[2] }} số."}),
]
WHY = {
    "en": "The expression with both full lists broadcasts to `({{ n }}, {{ k }}, 3)`. Each pixel–centre pair keeps all three channels, giving {{ sizes[0] }} numbers.",
    "vi": "Biểu thức này broadcast thành mảng `({{ n }}, {{ k }}, 3)`. Mỗi cặp điểm ảnh và tâm giữ đủ ba kênh, tổng cộng {{ sizes[0] }} số.",
}


HINTS = [
    {"en": "The shapes after indexing.", "vi": "Kích thước của các mảng sau khi lấy chỉ số."},
    {"en": "How many numbers per pair?", "vi": "Mỗi cặp cho bao nhiêu số?"},
]

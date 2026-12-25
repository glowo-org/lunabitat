"""Identify the pixels whose difference needs a signed type."""
KIND = "multi"
SECONDS = 20
SEED = "dtype-care/unsigned-difference"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a = rng.integers(3, 7, 4).tolist()
    jumps = rng.permutation([-2, 0, 1, 2]).tolist()
    b = [x + d for x, d in zip(a, jumps)]
    differences = [x - y for x, y in zip(a, b)]
    return {"a": a, "b": b, "differences": differences,
            "good": [i for i, d in enumerate(differences) if d < 0],
            "bad": [i for i, d in enumerate(differences) if d >= 0]}


def check(p):
    import numpy as np

    a, b = np.array(p["a"], dtype=np.uint8), np.array(p["b"], dtype=np.uint8)
    wide = a.astype(np.int16) - b
    correct = (a - b) == wide
    assert wide.tolist() == p["differences"]
    assert np.flatnonzero(~correct).tolist() == p["good"]
    assert np.flatnonzero(correct).tolist() == p["bad"]


ASK = {
    "en": "Pixels `a={{ a }}` and `b={{ b }}` have type `uint8` (0 to 255). At which indices does `a - b` not store the exact difference? Tick all.",
    "vi": "Các điểm ảnh `a={{ a }}` và `b={{ b }}` có kiểu `uint8` (0 đến 255). Ở những chỉ số nào `a - b` không lưu được hiệu chính xác? Chọn tất cả.",
}
RIGHT = ["`{{ good[0] }}`", "`{{ good[1] }}`"]
WRONG = [
    ("`{{ bad[%d] }}`" % i, {
        "en": "This exact difference is {{ differences[bad[%d]] }}, which fits in `uint8`." % i,
        "vi": "Hiệu chính xác ở đây là {{ differences[bad[%d]] }}, vẫn chứa được bằng `uint8`." % i,
    })
    for i in range(2)
]
WHY = {
    "en": "The true differences are {{ differences | join(', ') }} in order. Only {{ differences[good[0]] }} and {{ differences[good[1]] }} are below 0 and wrap around.",
    "vi": "Các hiệu chính xác lần lượt là {{ differences | join(', ') }}. Chỉ {{ differences[good[0]] }} và {{ differences[good[1]] }} nhỏ hơn 0, nên bị quay vòng.",
}
HINTS = [
    {"en": "Think about the sign of each difference.", "vi": "Để ý dấu của từng hiệu."},
]

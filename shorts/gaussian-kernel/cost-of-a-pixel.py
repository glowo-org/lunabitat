"""Multiplications per pixel for a separable Gaussian."""
ALSO = ["separable-filter"]
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    n = int(rng.choice([5, 7, 9, 11, 13, 15, 21, 25, 31]))
    return {"n": n, "answer": 2 * n, "square": n * n}


def check(p):
    import numpy as np

    k = np.arange(1, p["n"] + 1, dtype=float)
    assert np.linalg.matrix_rank(np.outer(k, k)) == 1 and p["answer"] == k.size + k.size


ASK = {
    "en": "You blur with a{{ 'n' if n == 11 }} ${{ n }} \\times {{ n }}$ Gaussian the fast way, as two 1D passes. How many multiplications does each pixel cost?",
    "vi": "Bạn làm mờ bằng Gauss ${{ n }} \\times {{ n }}$ theo cách nhanh, gồm hai lượt 1D. Mỗi điểm ảnh tốn bao nhiêu phép nhân?",
}
ANSWER = "answer"
SLIPS = [
    ("square", {"en": "That is the direct way, one multiplication per entry of the 2D kernel.", "vi": "Đó là cách trực tiếp, mỗi phần tử của kernel 2D một phép nhân."}),
    ("n", {"en": "That is one pass. There are two.", "vi": "Đó là một lượt. Có hai lượt."}),
]
WHY = {
    "en": "{{ n }} along the row and {{ n }} along the column make ${{ answer }}$, instead of ${{ n }}^2 = {{ square }}$.",
    "vi": "{{ n }} phép theo hàng và {{ n }} phép theo cột, tất cả ${{ answer }}$, thay vì ${{ n }}^2 = {{ square }}$.",
}
HINTS = [
    {"en": "Each pass uses a 1D kernel. How long is it?", "vi": "Mỗi lượt dùng một kernel 1D. Nó dài bao nhiêu?"},
    {"en": "One pass along the row, one along the column: add the two.", "vi": "Một lượt theo hàng, một lượt theo cột: cộng hai lượt lại."},
]

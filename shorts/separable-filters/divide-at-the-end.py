"""The one division that normalises two passes with whole weights."""
KIND = "number"
SECONDS = 20
ALSO = ["gaussian-blur"]
SEED = "separable-filter/divide-at-the-end"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TAPS = [[1, 1, 1], [1, 2, 1], [1, 3, 1], [1, 1, 1, 1, 1], [1, 2, 4, 2, 1], [1, 4, 6, 4, 1]]


def make(rng):
    while True:
        r, c = [TAPS[int(k)] for k in rng.integers(len(TAPS), size=2)]
        a, b = sum(r), sum(c)
        if a * b <= 80:
            return {"r": r, "c": c, "a": a, "b": b, "answer": a * b, "added": a + b, "one": a}


def check(p):
    import numpy as np

    flat = np.ones((9, 9))
    rows = np.apply_along_axis(np.convolve, 1, flat, p["r"], "valid")
    both = np.apply_along_axis(np.convolve, 0, rows, p["c"], "valid")
    assert (both / p["answer"] == 1).all()


ASK = {
    "en": "You blur with whole-number weights, to divide only once: $({{ r | join(', ') }})$ along the rows, then $({{ c | join(', ') }})$ along the columns. What must you divide by at the end, so that a flat area keeps its value?",
    "vi": "Để chỉ phải chia một lần, bạn làm mờ bằng các trọng số nguyên: $({{ r | join(', ') }})$ theo hàng, rồi $({{ c | join(', ') }})$ theo cột. Cuối cùng phải chia cho bao nhiêu để vùng phẳng giữ nguyên giá trị?",
}
ANSWER = "answer"
SLIPS = [
    ("added", {"en": "The second pass multiplies what the first one already made larger, so the two sums multiply.", "vi": "Lượt sau nhân tiếp lên kết quả mà lượt đầu đã làm lớn lên, nên hai tổng nhân với nhau."}),
    ("one", {"en": "That undoes the pass along the rows only. The pass along the columns makes the values larger too.", "vi": "Số đó chỉ bù cho lượt theo hàng. Lượt theo cột cũng làm giá trị lớn lên."}),
]
WHY = {
    "en": "On a flat area, the first pass multiplies the value by ${{ a }}$, the sum of its weights, and the second by ${{ b }}$. Together: ${{ a }} \\cdot {{ b }} = {{ answer }}$.",
    "vi": "Trên vùng phẳng, lượt đầu nhân giá trị với ${{ a }}$, là tổng các trọng số của nó, và lượt sau nhân với ${{ b }}$. Tất cả là ${{ a }} \\cdot {{ b }} = {{ answer }}$.",
}
HINTS = [
    {"en": "What does each pass do to a flat area?", "vi": "Mỗi lượt làm gì với một vùng phẳng?"},
    {"en": "Pass two starts from what pass one gave.", "vi": "Lượt sau bắt đầu từ kết quả của lượt đầu."},
]

"""A white rectangle after only the first pass of an erosion."""
KIND = "number"
SECONDS = 25
ALSO = ["morphological-operations"]
SEED = "separable-filter/half-an-erosion"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        r = int(rng.integers(1, 4))
        k, w, h = 2 * r + 1, int(rng.integers(7, 13)), int(rng.integers(7, 13))
        out = {"k": k, "w": w, "h": h, "left": w - 2 * r, "answer": (w - 2 * r) * h, "both": (w - 2 * r) * (h - 2 * r), "columns": w * (h - 2 * r), "one_end": (w - r) * h}
        if w != h and w - 2 * r >= 3 and h in (8, 10, 12) and len({out[n] for n in ("answer", "both", "columns", "one_end")}) == 4:
            return out


def check(p):
    import numpy as np

    mask = np.zeros((p["h"] + 8, p["w"] + 8), int)
    mask[4:4 + p["h"], 4:4 + p["w"]] = 1
    windows = np.lib.stride_tricks.sliding_window_view(mask, p["k"], axis=1)
    assert windows.min(axis=2).sum() == p["answer"]


ASK = {
    "en": "You erode with a ${{ k }} \\times {{ k }}$ square in two passes: the smallest of {{ k }} pixels along the row, then of {{ k }} along the column. On black lies a white rectangle, {{ w }} wide and {{ h }} high. How many pixels are white after the **first** pass?",
    "vi": "Bạn thực hiện phép co (erosion) với hình vuông ${{ k }} \\times {{ k }}$ bằng hai lượt: lấy giá trị nhỏ nhất của {{ k }} điểm ảnh theo hàng, rồi của {{ k }} điểm ảnh theo cột. Trên nền đen có một hình chữ nhật trắng rộng {{ w }}, cao {{ h }}. Sau lượt **đầu**, còn bao nhiêu điểm ảnh trắng?",
}
ANSWER = "answer"
SLIPS = [
    ("both", {"en": "That is after both passes. The first one leaves the height alone.", "vi": "Đó là sau cả hai lượt. Lượt đầu chưa đụng tới chiều cao."}),
    ("columns", {"en": "That is a pass along the columns. The first pass here runs along the rows, so it takes away width.", "vi": "Đó là lượt theo cột. Ở đây lượt đầu chạy theo hàng, nên nó bớt chiều rộng."}),
    ("one_end", {"en": "Each row loses pixels at both ends, not at one.", "vi": "Mỗi hàng mất điểm ảnh ở cả hai đầu, không phải chỉ một đầu."}),
]
WHY = {
    "en": "Along a row, {{ (k - 1) // 2 }} white pixel{{ 's' if k > 3 }} at each end {{ 'have' if k > 3 else 'has' }} black in the window. That leaves ${{ w }} - {{ k - 1 }} = {{ left }}$ in each of the {{ h }} rows: ${{ left }} \\cdot {{ h }} = {{ answer }}$.",
    "vi": "Trong mỗi hàng, cửa sổ của {{ (k - 1) // 2 }} điểm ảnh trắng ở mỗi đầu chạm vào nền đen. Mỗi hàng còn ${{ w }} - {{ k - 1 }} = {{ left }}$ điểm, và có {{ h }} hàng: ${{ left }} \\cdot {{ h }} = {{ answer }}$.",
}
HINTS = [
    {"en": "A pass along rows: what can shrink?", "vi": "Lượt theo hàng: chiều nào co lại được?"},
    {"en": "At the two ends of a row, what does the window see?", "vi": "Ở hai đầu mỗi hàng, cửa sổ thấy gì?"},
]

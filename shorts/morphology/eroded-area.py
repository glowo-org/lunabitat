"""The area of a white rectangle after an erosion."""
from draw import bitmap

KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        r = int(rng.choice([1, 2]))
        w, h = int(rng.integers(2 * r + 2, 2 * r + 9)), int(rng.integers(2 * r + 2, 2 * r + 6))
        answer = (w - 2 * r) * (h - 2 * r)
        if w != h:
            return {"r": r, "k": 2 * r + 1, "w": w, "h": h, "nw": w - 2 * r, "nh": h - 2 * r, "answer": answer, "half": (w - r) * (h - r)}


def picture(p):
    """The rectangle two pixels from the border on the left, with room for the square on the right."""
    rows, cols = p["h"] + 4, p["w"] + p["k"] + 6
    return [[int(2 <= i < 2 + p["h"] and 2 <= j < 2 + p["w"]) for j in range(cols)] for i in range(rows)]


def check(p):
    import numpy as np

    m = np.array(picture(p), bool)
    windows = np.lib.stride_tricks.sliding_window_view(m, (p["k"], p["k"]))
    assert windows.all(axis=(2, 3)).sum() == p["answer"]


def figures(p, lang):
    m, r, k = picture(p), p["r"], p["k"]
    rows, cols = len(m), len(m[0])
    top = (rows - k) // 2
    beside = ((top, cols - k - 2), (top + k - 1, cols - 3))
    gone = {(i, j) for i in range(rows) for j in range(cols) if m[i][j] and not (2 + r <= i < 2 + p["h"] - r and 2 + r <= j < 2 + p["w"] - r)}
    return {"before": bitmap(m, cell=15, outline=beside), "after": bitmap(m, cell=15, gone=gone, outline=((2, 2), (1 + k, 1 + k)))}


ASK = {
    "en": "![](figure:before)\n\nThe white rectangle is ${{ w }} \\times {{ h }}$ pixels. You apply an **erosion** with the purple ${{ k }} \\times {{ k }}$ square. How many pixels stay white?",
    "vi": "![](figure:before)\n\nHình chữ nhật trắng có ${{ w }} \\times {{ h }}$ điểm ảnh. Bạn dùng **phép co (erosion)** với hình vuông ${{ k }} \\times {{ k }}$ màu tím. Còn lại bao nhiêu điểm ảnh trắng?",
}
ANSWER = "answer"
SLIPS = [("half", {"en": "It loses {{ r }} on every side, so {{ 2 * r }} in each direction.", "vi": "Nó mất {{ r }} ở mỗi phía, tức là {{ 2 * r }} theo mỗi chiều."})]
WHY = {
    "en": "![](figure:after)\n\nThe red pixels go: a square centred there sticks out of the white. Each side moves in by {{ r }}, which leaves ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
    "vi": "![](figure:after)\n\nCác điểm ảnh đỏ bị mất: hình vuông đặt ở đó thò ra ngoài phần trắng. Mỗi cạnh lùi vào {{ r }}, còn lại ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
}

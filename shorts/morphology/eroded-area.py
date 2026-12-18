"""The area of a rectangle after an erosion."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        r = int(rng.choice([1, 2, 3]))
        w, h = [int(v) for v in rng.integers(2 * r + 2, 2 * r + 12, 2)]
        answer, half = (w - 2 * r) * (h - 2 * r), (w - r) * (h - r)
        if w != h and answer <= 60:
            return {"r": r, "k": 2 * r + 1, "w": w, "h": h, "nw": w - 2 * r, "nh": h - 2 * r, "answer": answer, "half": half}


def check(p):
    import numpy as np

    m = np.zeros((40, 40), bool)
    m[10:10 + p["h"], 10:10 + p["w"]] = True
    k = p["k"]
    windows = np.lib.stride_tricks.sliding_window_view(m, (k, k))
    assert windows.all(axis=(2, 3)).sum() == p["answer"]


ASK = {
    "en": "A solid rectangle of ${{ w }} \\times {{ h }}$ pixels lies well inside a mask. How many pixels are left after an erosion with a ${{ k }} \\times {{ k }}$ square?",
    "vi": "Một hình chữ nhật đặc ${{ w }} \\times {{ h }}$ điểm ảnh nằm hẳn bên trong mask. Sau phép co (erosion) với hình vuông ${{ k }} \\times {{ k }}$ còn lại bao nhiêu điểm ảnh?",
}
ANSWER = "answer"
SLIPS = [("half", {"en": "It loses {{ r }} on every side, so {{ 2 * r }} in each direction.", "vi": "Nó mất {{ r }} ở mỗi phía, tức là {{ 2 * r }} theo mỗi chiều."})]
WHY = {
    "en": "Each side moves in by {{ r }}: ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
    "vi": "Mỗi cạnh lùi vào {{ r }}: ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
}

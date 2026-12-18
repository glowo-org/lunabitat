"""The area of a white rectangle after an erosion."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        r = int(rng.choice([1, 2]))
        w, h = int(rng.integers(2 * r + 2, 2 * r + 9)), int(rng.integers(2 * r + 2, 2 * r + 6))
        answer = (w - 2 * r) * (h - 2 * r)
        if w != h:
            return {"r": r, "k": 2 * r + 1, "w": w, "h": h, "nw": w - 2 * r, "nh": h - 2 * r, "answer": answer, "half": (w - r) * (h - r)}


def check(p):
    import numpy as np

    m = np.zeros((p["h"] + 20, p["w"] + 20), bool)
    m[10:10 + p["h"], 10:10 + p["w"]] = True
    windows = np.lib.stride_tricks.sliding_window_view(m, (p["k"], p["k"]))
    assert windows.all(axis=(2, 3)).sum() == p["answer"]


ASK = {
    "en": "A white rectangle of ${{ w }} \\times {{ h }}$ pixels lies on black. You apply an **erosion** with a ${{ k }} \\times {{ k }}$ square. How many pixels stay white?",
    "vi": "Trên nền đen có một hình chữ nhật trắng ${{ w }} \\times {{ h }}$ điểm ảnh. Bạn dùng **phép co (erosion)** với hình vuông ${{ k }} \\times {{ k }}$. Còn lại bao nhiêu điểm ảnh trắng?",
}
ANSWER = "answer"
SLIPS = [("half", {"en": "It loses {{ r }} on every side, so {{ 2 * r }} in each direction.", "vi": "Nó mất {{ r }} ở mỗi phía, tức là {{ 2 * r }} theo mỗi chiều."})]
WHY = {
    "en": "A pixel near the edge goes, because the square around it sticks out of the white. Each side moves in by {{ r }}, which leaves ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
    "vi": "Điểm ảnh gần mép bị mất, vì hình vuông quanh nó thò ra ngoài phần trắng. Mỗi cạnh lùi vào {{ r }}, còn lại ${{ nw }} \\times {{ nh }} = {{ answer }}$.",
}
HINTS = [
    {"en": "A pixel stays white only if the whole ${{ k }} \\times {{ k }}$ square around it is white. Which pixels of the rectangle fail?", "vi": "Một điểm ảnh chỉ còn trắng nếu cả hình vuông ${{ k }} \\times {{ k }}$ quanh nó đều trắng. Những điểm nào của hình chữ nhật không đạt?"},
    {"en": "The square reaches {{ r }} pixel{{ 's' if r > 1 }} out from its centre, so every side of the rectangle moves in by that much. Find the new width and height.", "vi": "Từ tâm, hình vuông vươn ra {{ r }} điểm ảnh, nên mỗi cạnh của hình chữ nhật lùi vào chừng đó. Hãy tìm chiều rộng và chiều cao mới."},
]

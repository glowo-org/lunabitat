"""What zero padding makes a Sobel kernel see at the border of a flat image."""
KIND = "number"
SECONDS = 25
ALSO = ["convolution-2d"]
SEED = "cross-correlation/edge-that-is-not-there"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]
SIDES = {"left": (GX, 1, "cột ngoài cùng bên trái", "leftmost column"), "right": (GX, -1, "cột ngoài cùng bên phải", "rightmost column"),
         "top": (GY, 1, "hàng trên cùng", "top row"), "bottom": (GY, -1, "hàng dưới cùng", "bottom row")}


def make(rng):
    side = str(rng.choice(list(SIDES)))
    K, sign, vi, en = SIDES[side]
    v = int(rng.choice([1, 2, 5, 10, 20]))
    return {"K": K, "v": v, "side": side, "where_en": en, "where_vi": vi, "sign": sign, "answer": sign * 4 * v, "flipped": -sign * 4 * v, "flat": 0}


def check(p):
    import numpy as np

    padded, K = np.pad(np.full((5, 5), p["v"]), 1), np.array(p["K"])
    y, x = {"left": (2, 0), "right": (2, 4), "top": (0, 2), "bottom": (4, 2)}[p["side"]]
    assert (padded[y:y + 3, x:x + 3] * K).sum() == p["answer"]


ASK = {
    "en": "Every pixel of an image is {{ v }}. You cross-correlate it with ${{ K | tex }}$, no flipping, with **zero** padding. What comes out in the {{ where_en }}, away from the corners?",
    "vi": "Mọi điểm ảnh của một ảnh đều bằng {{ v }}. Bạn tính tương quan chéo (cross-correlation) với ${{ K | tex }}$, không lật kernel, **đệm 0**. Kết quả ở {{ where_vi }}, không kể hai góc, là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("flat", {"en": "That is right inside the image, or with replicate padding. Here one side of the kernel lies on zeros.", "vi": "Điều đó đúng ở bên trong ảnh, hoặc khi đệm lặp biên. Ở đây một phía của kernel nằm trên các số 0."}),
    ("flipped", {"en": "The sign is the other way: here the {{ 'positive' if sign > 0 else 'negative' }} weights lie on the image, the others on the zeros.", "vi": "Dấu bị ngược: ở đây các trọng số {{ 'dương' if sign > 0 else 'âm' }} nằm trên ảnh, các trọng số còn lại nằm trên số 0."}),
]
WHY = {
    "en": "The {{ 'negative' if sign > 0 else 'positive' }} weights lie on padded zeros, so only ${{ sign }}, {{ 2 * sign }}, {{ sign }}$ count: ${{ 4 * sign }} \\cdot {{ v }} = {{ answer }}$. Zero padding makes an edge that is not in the image.",
    "vi": "Các trọng số {{ 'âm' if sign > 0 else 'dương' }} nằm trên các số 0 của phần đệm, nên chỉ còn ${{ sign }}, {{ 2 * sign }}, {{ sign }}$: ${{ 4 * sign }} \\cdot {{ v }} = {{ answer }}$. Đệm 0 tạo ra một cạnh không có thật trong ảnh.",
}
HINTS = [
    {"en": "Part of the kernel hangs outside the image.", "vi": "Một phần kernel thò ra ngoài ảnh."},
    {"en": "Which weights still meet a {{ v }}?", "vi": "Trọng số nào còn gặp số {{ v }}?"},
]

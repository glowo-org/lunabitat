"""The centroid of a lopsided region against the middle of its bounding box."""
ALSO = ["region-properties"]
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

#: where the tail points: that side in words, the opposite side
SIDES = {"right": ("right", "left", "phải", "trái"), "left": ("left", "right", "trái", "phải"),
         "top": ("top", "bottom", "trên", "dưới"), "bottom": ("bottom", "top", "dưới", "trên")}
OFF = {"right": ("to the right of it", "ở bên phải điểm đó"), "left": ("to the left of it", "ở bên trái điểm đó"),
       "top": ("above it", "ở phía trên điểm đó"), "bottom": ("below it", "ở phía dưới điểm đó")}


def make(rng):
    side = str(rng.choice(list(SIDES)))
    en, back, vi, _ = SIDES[side]
    return {"side": side, "back": back, "en": en, "vi": vi, "n": int(rng.choice([9, 11, 15])), "tail": int(rng.choice([10, 12, 20])),
            "toward": OFF[back], "away": OFF[side]}


def check(p):
    import numpy as np

    n, t = p["n"], p["tail"]
    mask = np.zeros((n + 2 * t, n + 2 * t), bool)
    mask[t:t + n, t:t + n] = True
    mid = t + n // 2
    mask[{"right": (mid, slice(t + n, None)), "left": (mid, slice(0, t)), "top": (slice(0, t), mid), "bottom": (slice(t + n, None), mid)}[p["side"]]] = True
    assert mask.sum() == n * n + t
    y, x = np.nonzero(mask)
    dx, dy = x.mean() - (x.min() + x.max()) / 2, y.mean() - (y.min() + y.max()) / 2
    lies = {"right": dx > 1, "left": dx < -1, "top": dy < -1, "bottom": dy > 1}
    assert [k for k, v in lies.items() if v] == [p["back"]]


ASK = {
    "en": "A white region is a filled ${{ n }} \\times {{ n }}$ square with a tail: a line 1 pixel thick and {{ tail }} pixels long, straight out from the middle of its {{ en }} side. Where is the centroid of the region, compared with the middle of its bounding box?",
    "vi": "Một vùng trắng gồm một hình vuông đặc ${{ n }} \\times {{ n }}$ và một cái đuôi: một đường dày 1 điểm ảnh, dài {{ tail }} điểm ảnh, đi thẳng ra từ giữa cạnh {{ vi }}. So với điểm giữa của hộp bao, trọng tâm (centroid) của vùng nằm ở đâu?",
}
RIGHT = {"en": "{{ toward[0] }}", "vi": "{{ toward[1] }}"}
WRONG = [
    ({"en": "{{ away[0] }}", "vi": "{{ away[1] }}"}, {"en": "The tail is long but has only {{ tail }} pixels. The square has {{ n * n }}.", "vi": "Cái đuôi dài nhưng chỉ có {{ tail }} điểm ảnh. Hình vuông có tới {{ n * n }}."}),
    ({"en": "at the same point", "vi": "trùng với điểm đó"}, {"en": "The box depends only on the outermost pixels. The centroid counts every pixel.", "vi": "Hộp bao chỉ phụ thuộc các điểm ảnh ngoài cùng. Trọng tâm thì tính mọi điểm ảnh."}),
]
WHY = {
    "en": "The tail makes the box {{ tail }} pixels longer, so its middle moves half of that. The centroid moves much less: {{ n * n }} of the {{ n * n + tail }} pixels are in the square.",
    "vi": "Cái đuôi làm hộp bao dài thêm {{ tail }} điểm ảnh, nên điểm giữa hộp dời đi một nửa số đó. Trọng tâm thì dời ít hơn nhiều: {{ n * n }} trong {{ n * n + tail }} điểm ảnh thuộc hình vuông.",
}
HINTS = [
    {"en": "What moves the box, and what moves the centroid?", "vi": "Cái gì làm hộp bao đổi, cái gì kéo trọng tâm?"},
    {"en": "{{ tail }} pixels against {{ n * n }}.", "vi": "{{ tail }} điểm ảnh so với {{ n * n }}."},
]

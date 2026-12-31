"""Count zero Sobel responses across a stripe and its immediate neighbours."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    level = int(rng.integers(1, 4))
    stripe = level + int(rng.choice([-1, 1, 2]))
    width = int(rng.choice([1, 2, 3, 4, 5]))
    answer = 1 if width == 1 else width - 2
    return {"level": level, "stripe": stripe, "width": width, "vertical": bool(rng.integers(2)),
            "answer": answer, "outside_zero": answer + 2}


def check(p):
    import numpy as np

    image = np.full((5, p["width"] + 4), p["level"])
    image[:, 2:-2] = p["stripe"]
    if not p["vertical"]:
        image = image.T
    gx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    windows = np.lib.stride_tricks.sliding_window_view(image, (3, 3))
    magnitude = np.hypot(np.sum(windows * gx, axis=(-2, -1)), np.sum(windows * gx.T, axis=(-2, -1)))
    across = magnitude[1, :] if p["vertical"] else magnitude[:, 1]
    assert np.count_nonzero(across == 0) == p["answer"]
    assert np.all(across[[0, -1]] > 0)


ASK = {
    "en": "A {{ width }}-pixel-wide stripe of value {{ stripe }} crosses a background of {{ level }} from {{ 'top to bottom' if vertical else 'left to right' }}. Away from the border, take a {{ 'row' if vertical else 'column' }} across it, with one background pixel on each side. How many pixels have zero Sobel magnitude?",
    "vi": "Một sọc rộng {{ width }} điểm ảnh, giá trị {{ stripe }}, chạy suốt ảnh theo chiều {{ 'dọc' if vertical else 'ngang' }} trên nền {{ level }}. Xa biên, xét một {{ 'hàng' if vertical else 'cột' }} cắt qua sọc, gồm cả một điểm nền sát sọc mỗi bên. Bao nhiêu điểm có độ lớn Sobel bằng 0?",
}
ANSWER = "answer"
SLIPS = [
    ("outside_zero", {"en": "Each of the two background pixels has stripe on one side and background on the other.",
                      "vi": "Mỗi điểm nền có sọc ở một bên và nền ở bên kia."}),
]
WHY = {
    "en": "{% if width == 1 %}The stripe pixel has background on both sides, so its response is zero.{% elif width == 2 %}Both stripe pixels sit at an edge, with different values on their two sides.{% else %}The {{ answer }} between the two edges have stripe on both sides, so their responses are zero.{% endif %} Each neighbouring background pixel has different values on its two sides.",
    "vi": "{% if width == 1 %}Điểm trên sọc có nền ở cả hai bên nên đáp ứng bằng 0.{% elif width == 2 %}Cả hai điểm trên sọc đều ở mép, có giá trị hai bên khác nhau.{% else %}{{ answer }} điểm nằm giữa hai mép sọc có cùng giá trị ở cả hai bên nên đáp ứng bằng 0.{% endif %} Ở mỗi điểm nền kề sọc, giá trị hai bên khác nhau.",
}
HINTS = [
    {"en": "Compare the two sides of each Sobel window.", "vi": "So hai bên của mỗi cửa sổ Sobel."},
]

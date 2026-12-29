"""Compare the zero response on a thin stripe with its two edge responses."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    level = int(rng.integers(1, 4))
    stripe = level + int(rng.choice([-1, 1, 2]))
    cross_section = [level, level, stripe, level, level]
    responses = [4 * (cross_section[i + 2] - cross_section[i]) for i in range(3)]
    return {"level": level, "stripe": stripe, "vertical": bool(rng.integers(2)),
            "answer": responses.count(0), "only_neighbours": 2, "none": 0,
            "side_magnitude": abs(responses[0])}


def check(p):
    import numpy as np

    image = np.full((5, 5), p["level"])
    image[:, 2] = p["stripe"]
    if not p["vertical"]:
        image = image.T
    gx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    windows = np.lib.stride_tricks.sliding_window_view(image, (3, 3))
    magnitude = np.hypot(np.sum(windows * gx, axis=(-2, -1)), np.sum(windows * gx.T, axis=(-2, -1)))
    across = magnitude[1, :] if p["vertical"] else magnitude[:, 1]
    assert np.count_nonzero(across == 0) == p["answer"]
    assert across[0] == across[2] == p["side_magnitude"]


ASK = {
    "en": "A one-pixel-wide {{ 'vertical' if vertical else 'horizontal' }} stripe has value {{ stripe }} on a background of {{ level }}. Away from the image border, take a stripe pixel and its two immediate {{ 'horizontal' if vertical else 'vertical' }} neighbours. How many have zero Sobel magnitude?",
    "vi": "Một sọc {{ 'dọc' if vertical else 'ngang' }} rộng một điểm ảnh có giá trị {{ stripe }} trên nền {{ level }}. Xa biên ảnh, xét một điểm trên sọc cùng hai điểm kề nó theo chiều {{ 'ngang' if vertical else 'dọc' }}. Có bao nhiêu điểm có độ lớn Sobel bằng 0?",
}
ANSWER = "answer"
SLIPS = [
    ("only_neighbours", {"en": "The neighbours still see the stripe within their Sobel windows.", "vi": "Cửa sổ Sobel của hai điểm bên cạnh vẫn chứa sọc."}),
    ("none", {"en": "At the stripe itself, the two sides have the same value, so their weights cancel.", "vi": "Ngay trên sọc, hai bên có cùng giá trị nên các trọng số triệt tiêu nhau."}),
]
WHY = {
    "en": "On the stripe, both sides are {{ level }}, so the gradient is zero. At each neighbour, one side is {{ stripe }} and the other is {{ level }}, giving magnitude {{ side_magnitude }}.",
    "vi": "Ngay trên sọc, hai bên đều có giá trị {{ level }}, nên gradient bằng 0. Tại mỗi điểm kề sọc, một bên là {{ stripe }} và bên kia là {{ level }}, nên độ lớn gradient là {{ side_magnitude }}.",
}

HINTS = [
    {"en": "Both sides of each Sobel window.", "vi": "Hai bên của mỗi cửa sổ Sobel."},
]

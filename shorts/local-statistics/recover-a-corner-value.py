"""Recover the only edited input from the shift in a corner mean."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    before = int(rng.integers(4, 8))
    start = int(rng.integers(4, 8))
    step = int(rng.choice([-1, 1]))
    return {"before": before, "start": start, "after_mean": before + step,
            "gain": 4 * step, "answer": start + 4 * step, "move_by_mean": start + step,
            "full_window": start + 9 * step}


def check(p):
    import numpy as np

    other = (4 * p["before"] - p["start"]) / 3
    image = np.full((4, 4), other)
    image[0, 0] = p["start"]
    assert np.isclose(image[:2, :2].mean(), p["before"])
    image[0, 0] = p["answer"]
    assert np.isclose(image[:2, :2].mean(), p["after_mean"])


ASK = {
    "en": "You change only the top-left pixel of a $4 \\times 4$ image, from {{ start }} to a new value. With a radius-1 box filter, the clipped top-left window's mean goes from {{ before }} to {{ after_mean }}. What is the new input value?",
    "vi": "Bạn chỉ đổi điểm ảnh góc trên trái của một ảnh $4 \\times 4$, từ {{ start }} sang một giá trị mới. Với bộ lọc hộp bán kính 1, giá trị trung bình của cửa sổ đã cắt ở góc đó đi từ {{ before }} đến {{ after_mean }}. Giá trị đầu vào mới là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("move_by_mean", {"en": "Only one of the four pixels changes, so its change must be four times the mean's change.", "vi": "Chỉ một trong bốn điểm ảnh thay đổi, nên nó phải đổi gấp bốn lần mức thay đổi của giá trị trung bình."}),
    ("full_window", {"en": "The corner window contains four image pixels, so multiply the mean's change by 4.", "vi": "Cửa sổ ở góc chứa bốn điểm ảnh, nên nhân mức thay đổi của giá trị trung bình với 4."}),
]
WHY = {
    "en": "The corner window has four pixels. Its mean changes by {{ after_mean - before }}, so its sum and the one edited pixel both change by {{ gain }}, bringing the pixel to {{ answer }}.",
    "vi": "Cửa sổ ở góc có bốn điểm ảnh. Giá trị trung bình thay đổi {{ after_mean - before }}, nên tổng và điểm ảnh duy nhất được sửa cùng thay đổi {{ gain }}, đưa điểm ảnh đó đến {{ answer }}.",
}

HINTS = [
    {"en": "The change in the corner window's total.", "vi": "Mức thay đổi của tổng trong cửa sổ ở góc."},
    {"en": "How many pixels does that mean cover?", "vi": "Giá trị trung bình đó tính trên bao nhiêu điểm ảnh?"},
]

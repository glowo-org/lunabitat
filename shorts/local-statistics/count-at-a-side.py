"""Normalize a box sum at an edge."""
KIND = "number"
SECONDS = 25
SEED = "border-handling/count-at-a-side"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 6


def make(rng):
    side = int(rng.choice([3, 5]))
    inside = side * (side // 2 + 1)
    total = int(rng.integers(1, 4)) * inside * side
    pad = total // (side * side)
    clipped = total // inside
    zero = bool(rng.integers(2))
    return {"side": side, "total": total, "inside": inside, "size": side * side,
            "zero": zero, "answer": pad if zero else clipped, "other": clipped if zero else pad}


def check(p):
    import numpy as np

    side = p["side"]
    r = side // 2
    image = np.full((9, 9), p["total"] // p["inside"])
    kept = image[:r + 1, 4 - r:5 + r]
    padded = np.pad(image, r)[:side, 4:4 + side]
    here, other = (padded, kept) if p["zero"] else (kept, padded)
    assert here.sum() == p["total"] and here.mean() == p["answer"]
    assert other.mean() == p["other"] and p["answer"] != p["other"]


ASK = {
    "en": "A {{ side }} × {{ side }} box filter is centred on the top row, far from every other edge. The in-image part sums to {{ total }}. The filter {% if zero %}pads with zeros{% else %}clips at the edge{% endif %}. What value does it output?",
    "vi": "Tâm bộ lọc hộp {{ side }} × {{ side }} nằm ở hàng trên cùng, cách xa các biên khác. Phần cửa sổ trong ảnh có tổng {{ total }}. Bộ lọc {% if zero %}đệm số 0{% else %}cắt cửa sổ theo biên{% endif %}. Kết quả bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("total", {"en": "That is the window sum. The box filter returns a mean.", "vi": "Đó là tổng trong cửa sổ. Bộ lọc hộp trả về trung bình."}),
    ("other", {"en": "{% if zero %}The padding zeros also count towards the window size.{% else %}A clipped window counts only pixels inside the image.{% endif %}",
               "vi": "{% if zero %}Các số 0 ở phần đệm cũng được tính vào số điểm ảnh của cửa sổ.{% else %}Cửa sổ cắt theo biên chỉ tính các điểm ảnh còn nằm trong ảnh.{% endif %}"}),
]
WHY = {
    "en": "The window has {{ inside }} in-image pixels. {% if zero %}The zeros bring its size to {{ size }}, so divide by {{ size }}.{% else %}Clipping keeps that count as the divisor.{% endif %} The mean is {{ answer }}.",
    "vi": "Cửa sổ có {{ inside }} điểm ảnh nằm trong ảnh. {% if zero %}Đệm 0 đưa kích thước lên {{ size }} điểm ảnh, nên chia cho {{ size }}.{% else %}Cắt theo biên thì chia cho {{ inside }}.{% endif %} Trung bình bằng {{ answer }}.",
}
HINTS = [
    {"en": "Which pixels count towards the divisor?", "vi": "Những điểm ảnh nào được tính vào mẫu số?"},
]

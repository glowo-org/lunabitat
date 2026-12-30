"""Choose the table and the divisor for a clipped box-filter mean."""
KIND = "choice"
SECONDS = 20
ALSO = ["integral-images"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    radius = int(rng.integers(1, 4))
    col = int(rng.choice([0, 3, 6]))
    h = radius + 1
    w = h if col in (0, 6) else 2 * radius + 1
    return {"radius": radius, "col": col, "h": h, "w": w, "area": h * w, "full": (2 * radius + 1)**2}


def check(p):
    import numpy as np

    r = p["radius"]
    pixels = np.arange(1, 50).reshape(7, 7)
    table = np.pad(pixels.cumsum(axis=0).cumsum(axis=1), ((1, 0), (1, 0)))
    lo, hi = max(0, p["col"] - r), min(7, p["col"] + r + 1)
    clipped = pixels[:r + 1, lo:hi]
    clipped_sum = table[r + 1, hi] - table[r + 1, lo]
    assert clipped.shape == (p["h"], p["w"]) and clipped.size == p["area"]
    assert clipped_sum / p["area"] == clipped.mean()
    assert clipped_sum / p["full"] != clipped.mean()


ASK = {
    "en": "You built an integral image for a 7 by 7 image. A radius-{{ radius }} box filter now needs the output in the top row at column {{ col }}, counting from 0. Do you need a new table, and what is the divisor?",
    "vi": "Bạn đã lập ảnh tích phân cho ảnh 7 hàng, 7 cột. Giờ cần tính đầu ra của bộ lọc hộp bán kính {{ radius }} ở hàng trên cùng, cột {{ col }} (đếm từ 0). Có cần lập bảng mới không, và chia cho bao nhiêu?",
}
RIGHT = {"en": "The same table, divide by {{ area }}.", "vi": "Bảng cũ, chia cho {{ area }}."}
WRONG = [
    ({"en": "The same table, divide by {{ full }}.", "vi": "Bảng cũ, chia cho {{ full }}."},
     {"en": "The divisor counts only the input pixels inside the clipped window.",
      "vi": "Số chia chỉ đếm các điểm ảnh nằm trong phần cửa sổ còn lại sau khi cắt theo biên."}),
    ({"en": "A new table is needed, divide by {{ area }}.", "vi": "Cần bảng mới, chia cho {{ area }}."},
     {"en": "The existing table can already sum any rectangle in the image.",
      "vi": "Bảng đã có tính được tổng của bất kỳ vùng chữ nhật nào trong ảnh."}),
    ({"en": "A new table is needed, divide by {{ full }}.", "vi": "Cần bảng mới, chia cho {{ full }}."},
     {"en": "The existing table gives the clipped sum. Divide by the clipped window's pixel count.",
      "vi": "Bảng cũ cho tổng của phần cửa sổ trong ảnh. Chia tổng cho số điểm ảnh trong phần đó."}),
]
WHY = {
    "en": "The same integral image gives the sum of the clipped {{ h }} by {{ w }} window. The mean divides by the {{ area }} pixels inside.",
    "vi": "Ảnh tích phân đã có cho tổng của cửa sổ đã cắt còn {{ h }} hàng và {{ w }} cột. Chia tổng cho {{ area }} điểm ảnh trong cửa sổ.",
}
HINTS = [
    {"en": "The part of the window inside the image.", "vi": "Phần cửa sổ nằm trong ảnh."},
    {"en": "Which rectangles can the old table sum?", "vi": "Bảng cũ tính được tổng của những vùng chữ nhật nào?"},
]

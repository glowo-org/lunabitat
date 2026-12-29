"""Compare the outputs of a full and a clipped window with equal totals."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    # Corner means of 9, 18, ... and interior means of 4, 8, ...
    unit = int(rng.integers(1, 7))
    total = 36 * unit
    corner, interior = total // 4, total // 9
    return {"corner": corner, "interior": interior, "total": total, "answer": corner - interior,
            "same": 0, "backwards": interior - corner}


def check(p):
    import numpy as np

    image = np.zeros((6, 6))
    image[0, 0] = image[4, 4] = p["total"]
    corner = image[:2, :2].mean()
    interior = image[3:6, 3:6].mean()
    assert corner - interior == p["answer"]


ASK = {
    "en": "In a radius-1 box filter, a clipped corner window and a full inner window each sum to {{ total }}. What is the corner mean minus the full-window mean?",
    "vi": "Với bộ lọc hộp bán kính 1, tổng ở cửa sổ bị cắt tại góc và ở một cửa sổ nguyên vẹn bên trong đều là {{ total }}. Lấy giá trị trung bình ở góc trừ giá trị trung bình của cửa sổ nguyên vẹn thì được bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("same", {"en": "Equal sums can give different means here because the windows include different numbers of pixels.", "vi": "Hai tổng bằng nhau vẫn có thể cho hai giá trị trung bình khác nhau vì số điểm ảnh trong hai cửa sổ khác nhau."}),
    ("backwards", {"en": "The corner has fewer pixels and the same positive sum, so its mean is the larger one.", "vi": "Cửa sổ góc có ít điểm ảnh hơn với cùng một tổng dương, nên giá trị trung bình của nó lớn hơn."}),
]
WHY = {
    "en": "The corner divides {{ total }} by 4, giving {{ corner }}. The full window divides by 9, giving {{ interior }}, so the difference is {{ answer }}.",
    "vi": "Cửa sổ góc chia {{ total }} cho 4, được {{ corner }}. Cửa sổ nguyên vẹn chia cho 9, được {{ interior }}, nên hiệu là {{ answer }}.",
}

HINTS = [
    {"en": "How many pixels in each window?", "vi": "Mỗi cửa sổ có bao nhiêu điểm ảnh?"},
]

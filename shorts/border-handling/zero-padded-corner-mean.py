"""Find a corner mean when the padded zeros count in the window."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    level = 9 * int(rng.integers(1, 10))
    return {"level": level, "answer": 4 * level / 9, "side": 6 * level / 9}


def check(p):
    import numpy as np

    image = np.full((3, 3), p["level"])
    assert np.pad(image, 1)[:3, :3].mean() == p["answer"]


ASK = {
    "en": "Every pixel in a large image is {{ level }}. Average all nine values in a 3 by 3 window, using zeros outside the image. What is the result at the top-left corner?",
    "vi": "Mọi điểm ảnh trong một ảnh lớn đều bằng {{ level }}. Lấy trung bình cả chín giá trị của cửa sổ 3 × 3, điền 0 ở ngoài ảnh. Kết quả tại góc trên bên trái là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("level", {"en": "That is the mean of the real pixels alone. Here the zeros count too, so you divide by nine.", "vi": "Đó là trung bình của riêng các điểm ảnh thật. Ở đây các số 0 cũng được tính, nên phải chia cho chín."}),
    ("side", {"en": "That fits a pixel in the middle of a side, with six real pixels in its window. A corner has fewer.", "vi": "Kết quả đó ứng với điểm ảnh ở giữa một cạnh, cửa sổ có sáu điểm ảnh thật. Ở góc thì ít hơn."}),
]
WHY = {
    "en": "Four positions hold real pixels and five hold zeros. The zeros add nothing to the sum, but they still count when you divide by nine.",
    "vi": "Bốn vị trí chứa điểm ảnh thật, năm vị trí chứa số 0. Các số 0 không góp vào tổng, nhưng vẫn tính khi chia cho chín.",
}
HINTS = [
    {"en": "Put the centre of the window on the corner pixel. How many of its nine positions are real pixels?", "vi": "Đặt tâm cửa sổ lên điểm ảnh ở góc. Trong chín vị trí của cửa sổ, bao nhiêu vị trí là điểm ảnh thật?"},
    {"en": "The real pixels form a 2 by 2 block. You still divide by nine, so it is easiest to divide {{ level }} by nine first.", "vi": "Các điểm ảnh thật tạo thành một khối 2 × 2. Vẫn phải chia cho chín, nên dễ nhất là lấy {{ level }} chia cho chín trước."},
]

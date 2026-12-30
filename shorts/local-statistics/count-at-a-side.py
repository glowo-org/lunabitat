"""Compare edge means with clipped and fixed-size windows."""
KIND = "choice"
SECONDS = 20
SEED = "border-handling/count-at-a-side"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    radius = int(rng.integers(1, 3))
    side = 2 * radius + 1
    level = side * int(rng.integers(1, 4))
    padded = (radius + 1) * level // side
    return {"side": side, "radius": radius, "level": level, "padded": padded}


def check(p):
    import numpy as np

    image = np.full((9, 9), p["level"])
    r = p["radius"]
    clipped = image[:r + 1, 4 - r:5 + r].mean()
    padded = np.pad(image, r)[:p["side"], 4:4 + p["side"]].mean()
    assert [clipped, padded] == [p["level"], p["padded"]]
    assert clipped != padded


ASK = {
    "en": "Every pixel is {{ level }}. A {{ side }} × {{ side }} box filter is centred on the top row, away from the corners. Filter A clips the window. Filter B keeps its size with zero padding. What are the two outputs, A then B?",
    "vi": "Mọi điểm ảnh đều bằng {{ level }}. Đặt tâm bộ lọc hộp {{ side }} × {{ side }} ở hàng trên cùng, cách xa hai góc. A cắt cửa sổ theo biên ảnh. B đệm số 0 để giữ nguyên kích thước cửa sổ. Kết quả của A rồi B là bao nhiêu?",
}
RIGHT = "{{ level }}, {{ padded }}"
WRONG = [
    ("{{ padded }}, {{ level }}", {"en": "Clipping leaves the mean unchanged on a flat image. Counting the extra zeros lowers it.", "vi": "Cắt theo biên giữ nguyên trung bình trên ảnh có giá trị đồng nhất. Tính thêm các số 0 làm trung bình giảm."}),
    ("{{ level }}, {{ level }}", {"en": "The fixed-size window counts padded zeros in its mean.", "vi": "Cửa sổ giữ nguyên kích thước tính cả phần đệm 0 vào trung bình."}),
    ("{{ padded }}, {{ padded }}", {"en": "The clipped mean divides only by the number of pixels still inside the image.", "vi": "Trung bình của cửa sổ đã cắt chỉ chia cho số điểm ảnh còn nằm trong ảnh."}),
]
WHY = {
    "en": "A averages only pixels of value {{ level }}. In B, only {{ radius + 1 }} of the {{ side }} rows have that value, reducing the mean to {{ padded }}.",
    "vi": "A chỉ lấy trung bình các điểm ảnh có giá trị {{ level }}. Ở B, chỉ {{ radius + 1 }} trong {{ side }} hàng có giá trị đó, nên trung bình giảm còn {{ padded }}.",
}


HINTS = [
    {"en": "Which pixels count in each average?", "vi": "Mỗi phép lấy trung bình tính những điểm ảnh nào?"},
]

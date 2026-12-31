"""A dtype that can hold the last entry of the table."""
ALSO = ["integer-and-float-dtypes"]
KIND = "choice"
SECONDS = 30
SEED = "integral-image/big-enough"
COMPOSER = "Opus 5.5"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    side = int(rng.choice([1000, 2000, 2500, 3000, 4000, 5000, 6000, 8000]))
    return {"side": side, "billions": round(side * side * 255 / 1e9, 2), "wide": side * side * 255 > 2**31 - 1}


def check(p):
    import numpy as np

    top = p["side"] ** 2 * 255
    assert (top > np.iinfo(np.int32).max) == p["wide"] and top < np.iinfo(np.int64).max
    assert int(np.float32(top - 1)) != top - 1


ASK = {
    "en": "An unsigned 8-bit image has ${{ side }} \\times {{ side }}$ pixels. Which of these dtypes uses the fewest bits and holds every integral-image entry exactly for any such image?",
    "vi": "Một ảnh 8 bit không dấu có ${{ side }} \\times {{ side }}$ điểm ảnh. Trong các kiểu dưới đây, kiểu nào dùng ít bit nhất mà vẫn lưu chính xác mọi phần tử của ảnh tích phân với mọi ảnh như vậy?",
}
RIGHT = "{% if wide %}`int64`{% else %}`int32`{% endif %}"
WRONG = [
    ("{% if wide %}`int32`{% else %}`int64`{% endif %}", {"en": "`int32` stops at about 2.15 billion. The bottom-right entry can reach {{ billions }} billion{% if not wide %}, so it fits{% endif %}.", "vi": "`int32` dừng ở khoảng 2.15 tỉ. Ô dưới cùng bên phải có thể lên tới {{ billions }} tỉ{% if not wide %}, nên vẫn vừa{% endif %}."}),
    ("`float32`", {"en": "`float32` reaches that far, but above 16.7 million it skips whole numbers.", "vi": "`float32` với tới được, nhưng trên 16.7 triệu nó bỏ sót các số nguyên."}),
    ("`uint8`", {"en": "`uint8` wraps around after 255, so already the first few pixels break it.", "vi": "`uint8` quay vòng sau 255, nên chỉ vài điểm ảnh đầu đã hỏng."}),
]
WHY = {
    "en": "The bottom-right entry sums the whole image, up to ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ billion. `int32` ends at about 2.15 billion.",
    "vi": "Ô dưới cùng bên phải là tổng của cả ảnh, tới ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ tỉ. `int32` dừng ở khoảng 2.15 tỉ.",
}


HINTS = [
    {"en": "The largest possible prefix sum.", "vi": "Tổng tích lũy lớn nhất có thể có."},
    {"en": "Exact integers near the largest sum.", "vi": "Các số nguyên gần tổng lớn nhất có được lưu chính xác không?"},
]

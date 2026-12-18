"""A dtype that can hold the last entry of the table."""
ALSO = ["dtype-care"]
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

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
    "en": "An 8-bit image has ${{ side }} \\times {{ side }}$ pixels. Which is the smallest dtype that holds every entry of its integral image exactly?",
    "vi": "Một ảnh 8 bit có ${{ side }} \\times {{ side }}$ điểm ảnh. Dtype nhỏ nhất nào giữ chính xác mọi phần tử của ảnh tích phân?",
}
RIGHT = "{% if wide %}`int64`{% else %}`int32`{% endif %}"
WRONG = [
    ("{% if wide %}`int32`{% else %}`int64`{% endif %}", {"en": "`int32` stops at about 2.15 billion. The last entry can reach {{ billions }} billion{% if not wide %}, so it fits{% endif %}.", "vi": "`int32` dừng ở khoảng 2.15 tỉ. Phần tử cuối có thể lên tới {{ billions }} tỉ{% if not wide %}, nên vẫn vừa{% endif %}."}),
    ("`float32`", {"en": "`float32` reaches that far, but above 16.7 million it skips whole numbers.", "vi": "`float32` với tới được, nhưng trên 16.7 triệu nó bỏ sót các số nguyên."}),
    ("`uint8`", {"en": "`uint8` wraps around after 255, so already the first few pixels break it.", "vi": "`uint8` quay vòng sau 255, nên chỉ vài điểm ảnh đầu đã hỏng."}),
]
WHY = {
    "en": "The last entry is the sum of all pixels, up to ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ billion. `int32` ends at about 2.15 billion.",
    "vi": "Phần tử cuối là tổng của mọi điểm ảnh, tới ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ tỉ. `int32` dừng ở khoảng 2.15 tỉ.",
}
HINTS = [
    {"en": "The last entry is the sum of all pixels. How large can it get when every pixel is white?", "vi": "Phần tử cuối là tổng của mọi điểm ảnh. Nó lớn tới đâu khi mọi điểm ảnh đều trắng?"},
    {"en": "That is {{ (side * side / 1000000) | num }} million pixels of 255 each. `int32` ends at about 2.15 billion. `float32` is exact only up to about 16.7 million.", "vi": "Đó là {{ (side * side / 1000000) | num }} triệu điểm ảnh, mỗi điểm 255. `int32` dừng ở khoảng 2.15 tỉ. `float32` chỉ chính xác tới khoảng 16.7 triệu."},
]

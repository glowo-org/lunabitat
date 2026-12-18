"""A dtype that can hold the last entry of the table."""
ALSO = ["dtype-care"]
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"

COUNT = 6


def make(rng):
    side = int(rng.choice([3000, 4000, 5000, 6000, 7000, 8000]))
    return {"side": side, "billions": round(side * side * 255 / 1e9, 1)}


def check(p):
    import numpy as np

    top = p["side"] ** 2 * 255
    assert np.iinfo(np.int32).max < top < np.iinfo(np.int64).max
    assert int(np.float32(top - 1)) != top - 1


ASK = {
    "en": "An 8-bit image has ${{ side }} \\times {{ side }}$ pixels. Which dtype holds every entry of its integral image exactly?",
    "vi": "Một ảnh 8 bit có ${{ side }} \\times {{ side }}$ điểm ảnh. Dtype nào giữ chính xác mọi phần tử của ảnh tích phân?",
}
RIGHT = "`int64`"
WRONG = [
    ("`int32`", {"en": "`int32` stops at about 2.1 billion. The last entry can reach {{ billions }} billion.", "vi": "`int32` dừng ở khoảng 2,1 tỉ. Phần tử cuối có thể lên tới {{ billions }} tỉ."}),
    ("`float32`", {"en": "`float32` reaches that far, but above 16.7 million it skips whole numbers.", "vi": "`float32` với tới được, nhưng trên 16,7 triệu nó bỏ sót các số nguyên."}),
    ("`uint8`", {"en": "`uint8` wraps around after 255, so already the first few pixels break it.", "vi": "`uint8` quay vòng sau 255, nên chỉ vài điểm ảnh đầu đã hỏng."}),
]
WHY = {
    "en": "The last entry is the sum of all pixels, up to ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ billion. `float64` would do too: it is exact up to about $9 \\cdot 10^{15}$.",
    "vi": "Phần tử cuối là tổng của mọi điểm ảnh, tới ${{ side }}^2 \\cdot 255 \\approx {{ billions }}$ tỉ. `float64` cũng được: nó chính xác tới khoảng $9 \\cdot 10^{15}$.",
}

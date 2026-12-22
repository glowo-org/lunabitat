"""Choose neutral padding values for both steps of binary opening."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["morphology"]


def make(rng):
    r = int(rng.integers(1, 7))
    return {"k": 2 * r + 1, "erosion": int(all([True] * r)), "dilation": int(any([False] * r))}


def check(p):
    from itertools import product

    for operation, key in ((min, "erosion"), (max, "dilation")):
        working = [pad for pad in (0, 1)
                   if all(operation(real + (pad,) * p["k"]) == operation(real)
                          for real in product((0, 1), repeat=3))]
        assert working == [p[key]]


ASK = {
    "en": "Binary opening uses a square window, {{ k }} by {{ k }}, and ignores positions outside the image. Which padding values give the same results as ignoring those positions? Tick all.",
    "vi": "Phép mở nhị phân dùng cửa sổ {{ k }} × {{ k }} và bỏ qua vị trí ngoài ảnh. Những cách đệm nào cho kết quả như khi bỏ qua các vị trí đó? Chọn tất cả.",
}
RIGHT = [
    {"en":"Pad with {{ erosion }} for erosion.","vi":"Đệm {{ erosion }} khi co."},
    {"en":"Pad with {{ dilation }} for dilation.","vi":"Đệm {{ dilation }} khi giãn."},
]
WRONG = [
    ({"en":"Pad with {{ 1 - erosion }} for erosion.","vi":"Đệm {{ 1 - erosion }} khi co."}, {"en":"A padded zero would make erosion return zero even when all real pixels are one.","vi":"Số 0 từ phần đệm sẽ làm phép co trả về 0 dù mọi điểm ảnh thật đều bằng 1."}),
    ({"en":"Pad with {{ 1 - dilation }} for dilation.","vi":"Đệm {{ 1 - dilation }} khi giãn."}, {"en":"A padded one would make dilation return one even when all real pixels are zero.","vi":"Số 1 từ phần đệm sẽ làm phép giãn trả về 1 dù mọi điểm ảnh thật đều bằng 0."}),
]
WHY = {
    "en": "Erosion checks whether all values are one, so extra ones change nothing. Dilation checks for any one, so extra zeros change nothing.",
    "vi": "Phép co cần mọi giá trị đều bằng 1, nên thêm số 1 không đổi kết quả. Phép giãn chỉ cần một giá trị bằng 1, nên thêm số 0 không đổi kết quả.",
}
HINTS = [
    {"en": "The padding must never decide the result. When does erosion give 1, and when does dilation give 1?", "vi": "Phần đệm không được làm thay đổi kết quả. Khi nào phép co cho 1, và khi nào phép giãn cho 1?"},
    {"en": "Test two windows at the edge: erode one whose real pixels are all 1, and dilate one whose real pixels are all 0. Which padding spoils the result?", "vi": "Thử hai cửa sổ ở mép ảnh: co khi mọi điểm ảnh thật đều bằng 1, và giãn khi mọi điểm ảnh thật đều bằng 0. Giá trị đệm nào làm sai kết quả?"},
]

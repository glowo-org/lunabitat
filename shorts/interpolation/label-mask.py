"""Spot a resized mask that cannot have come from nearest neighbour."""
KIND = "choice"
SECONDS = 15
SEED = "nearest-interpolation/label-mask"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    lo = int(rng.integers(1, 5))
    step = int(rng.integers(1, 4))
    hi = lo + 2 * step
    absent = int(rng.choice([lo - 1, (lo + hi) // 2, hi + 1]))
    return {"lo": lo, "hi": hi, "absent": absent}


def check(p):
    import numpy as np

    row = np.array([p["lo"], p["hi"]])
    choices = (p["lo"], p["absent"], p["hi"])
    for size in range(2, 8):
        source = (2 * np.arange(size) + 1) // size
        output = np.take(row, source)
        assert [label for label in choices if label not in output] == [p["absent"]]


ASK = {
    "en": "A class mask contains exactly two IDs: {{ lo }} and {{ hi }}. Which output ID would prove that the resize used something other than nearest neighbour?",
    "vi": "Một mask nhãn chỉ chứa hai mã lớp {{ lo }} và {{ hi }}. Sau khi đổi kích thước, nhãn nào cho thấy ảnh ra không được tạo theo cách lấy điểm gần nhất (nearest)?",
}
RIGHT = "{{ absent }}"
WRONG = [
    ("{{ lo }}", {"en": "An output pixel can inherit this ID directly from an input pixel.", "vi": "Một điểm ảnh ra có thể lấy mã này trực tiếp từ một điểm ảnh vào."}),
    ("{{ hi }}", {"en": "An output pixel can inherit this ID directly from an input pixel.", "vi": "Một điểm ảnh ra có thể lấy mã này trực tiếp từ một điểm ảnh vào."}),
]
WHY = {
    "en": "Nearest neighbour takes one input label for each output pixel. The input has no label {{ absent }} to copy.",
    "vi": "Cách lấy điểm gần nhất chép một nhãn có sẵn cho mỗi điểm ảnh ra. Ảnh vào không có nhãn {{ absent }} để chép.",
}
HINTS = [
    {"en": "What can happen where the labels meet?", "vi": "Ở ranh giới giữa hai nhãn có thể xảy ra gì?"},
]

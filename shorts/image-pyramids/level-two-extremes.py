"""Check whether the next level's pixels stay within the previous range."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(3, 9))
    mid = low + int(rng.integers(1, 4))
    high = mid + int(rng.integers(1, 4))
    outside = sorted(int(x) for x in rng.choice([low - 2, low - 1, high + 1, high + 2], 2, replace=False))
    return {"low": low, "mid": mid, "high": high, "outside": outside}


def check(p):
    import numpy as np

    row = np.repeat([p["low"], p["mid"], p["high"]], 8)
    image = np.tile(row, (5, 1))
    k = np.array([1, 4, 6, 4, 1]) / 16
    windows = np.lib.stride_tricks.sliding_window_view(np.pad(image, 2, mode="reflect"), (5, 5))
    reduced = (windows[::2, ::2] * np.outer(k, k)).sum(axis=(-2, -1))
    assert reduced.min() == p["low"] and reduced.max() == p["high"]
    assert p["mid"] in reduced
    assert all(x < reduced.min() or x > reduced.max() for x in p["outside"])


ASK = {
    "en": "A Gaussian pyramid uses reflect padding. Level 1 has minimum {{ low }} and maximum {{ high }}. From that alone, which listed values can you rule out at level 2? Tick all.",
    "vi": "Kim tự tháp Gauss dùng đệm phản chiếu. Mức 1 có giá trị nhỏ nhất {{ low }} và lớn nhất {{ high }}. Chỉ từ đó, có thể loại trừ giá trị nào ở mức 2? Chọn tất cả.",
}
RIGHT = ["{{ outside[0] }}", "{{ outside[1] }}"]
WRONG = [
    ("{{ low }}", {"en": "A flat patch large enough for the blur window can keep the darkest value at a retained pixel.", "vi": "Một vùng phẳng đủ lớn để chứa cửa sổ làm mờ có thể giữ giá trị tối nhất tại một điểm được lấy mẫu."}),
    ("{{ mid }}", {"en": "A value between the extremes is possible, either from a flat patch or from mixing pixel values.", "vi": "Giá trị ở giữa hai mức có thể đến từ một vùng phẳng hoặc từ việc trộn giá trị các điểm ảnh."}),
]
WHY = {
    "en": "With reflection, the blur averages values between {{ low }} and {{ high }}. Any value in that interval can survive in a large constant patch. Of the options, only {{ outside[0] }} and {{ outside[1] }} are outside it.",
    "vi": "Với đệm phản chiếu, phép làm mờ lấy trung bình các giá trị từ {{ low }} đến {{ high }}. Một vùng đủ lớn có giá trị đồng nhất có thể giữ nguyên bất kỳ giá trị nào trong khoảng đó. Chỉ {{ outside[0] }} và {{ outside[1] }} nằm ngoài khoảng.",
}

HINTS = [
    {"en": "A weighted average of nearby values.", "vi": "Trung bình có trọng số của các giá trị lân cận."},
]

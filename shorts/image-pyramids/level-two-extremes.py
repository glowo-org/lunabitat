"""Check whether the next level's pixels stay within the previous range."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(1, 5))
    mid = low + int(rng.integers(1, 4))
    high = mid + int(rng.integers(1, 4))
    return {"low": low, "mid": mid, "high": high, "below": low - 1, "above": high + 1}


def check(p):
    import numpy as np

    row = np.repeat([p["low"], p["mid"], p["high"]], 8)
    image = np.tile(row, (5, 1))
    k = np.array([1, 4, 6, 4, 1]) / 16
    windows = np.lib.stride_tricks.sliding_window_view(np.pad(image, 2, mode="reflect"), (5, 5))
    reduced = (windows[::2, ::2] * np.outer(k, k)).sum(axis=(-2, -1))
    assert reduced.min() == p["low"] and reduced.max() == p["high"]
    assert p["mid"] in reduced
    assert p["below"] < reduced.min() and p["above"] > reduced.max()


ASK = {
    "en": "The darkest value at level 1 is {{ low }} and the brightest is {{ high }}. Which reported pixel values at level 2 are impossible for a Gaussian pyramid? Tick all.",
    "vi": "Ở mức 1, giá trị tối nhất là {{ low }} và sáng nhất là {{ high }}. Giá trị điểm ảnh nào ở mức 2 là không thể có trong kim tự tháp Gauss? Chọn tất cả.",
}
RIGHT = ["{{ below }}", "{{ above }}"]
WRONG = [
    ("{{ low }}", {"en": "A flat patch large enough for the blur window can keep the darkest value at a retained pixel.", "vi": "Một vùng phẳng đủ lớn để chứa cửa sổ làm mờ có thể giữ giá trị tối nhất tại một điểm được lấy mẫu."}),
    ("{{ mid }}", {"en": "A value between the extremes is possible, either from a flat patch or from mixing pixel values.", "vi": "Giá trị ở giữa hai mức có thể đến từ một vùng phẳng hoặc từ việc trộn giá trị các điểm ảnh."}),
]
WHY = {
    "en": "The blur forms an average with nonnegative weights that sum to one. The pixels retained from that average stay between {{ low }} and {{ high }}.",
    "vi": "Phép làm mờ lấy trung bình với các trọng số không âm có tổng bằng 1. Các điểm ảnh được giữ sau bước đó vẫn nằm trong khoảng từ {{ low }} đến {{ high }}.",
}

HINTS = [
    {"en": "A weighted average of nearby values.", "vi": "Trung bình có trọng số của các giá trị lân cận."},
]

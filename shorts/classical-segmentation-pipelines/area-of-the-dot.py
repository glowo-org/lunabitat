"""Choose a cleanup and measurement for a dot with isolated specks."""
KIND = "order"
SECONDS = 23
ALSO = ['morphological-operations']
SEED = "color-segmentation/area-of-the-dot"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    radius = int(rng.integers(7, 14))
    k = int(rng.choice([3, 5]))
    return {"radius": radius, "diameter": 2 * radius + 1, "k": k}


def check(p):
    from itertools import permutations

    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    radius, k = p["radius"], p["k"]
    y, x = np.mgrid[-3 * radius:3 * radius + 1, -3 * radius:3 * radius + 1]
    disk = y * y + x * x <= radius * radius
    specks = (abs(y) == 2 * radius) & (x == 0)
    mask = disk | specks

    def morph(m, step):
        windows = sliding_window_view(np.pad(m, k // 2), (k, k))
        return windows.all(axis=(-1, -2)) if step == "erode" else windows.any(axis=(-1, -2))

    errors = {}
    for order in permutations(("erode", "dilate", "count")):
        current = mask
        for step in order:
            if step == "count":
                if not (specks & current).any():
                    errors[order] = abs(int(current.sum()) - int(disk.sum()))
                break
            current = morph(current, step)
    best = min(errors.values())
    assert [order for order, error in errors.items() if error == best] == [("erode", "dilate", "count")]


ASK = {
    "en": "On a black mask are a white disk {{ diameter }} pixels wide and white single-pixel specks. All are far apart and away from the border. Order the steps to remove the specks and measure the disk as closely as possible.",
    "vi": "Trên mask đen có một đĩa trắng rộng {{ diameter }} điểm ảnh và vài đốm trắng lẻ, mỗi đốm một điểm ảnh. Chúng cách xa nhau và xa biên. Xếp các bước để xoá đốm nhiễu và ước lượng diện tích đĩa sát nhất.",
}
STEPS = [
    {"en": "erode with a {{ k }} × {{ k }} square", "vi": "co bằng cửa sổ vuông {{ k }} × {{ k }}"},
    {"en": "dilate with a {{ k }} × {{ k }} square", "vi": "giãn bằng cửa sổ vuông {{ k }} × {{ k }}"},
    {"en": "count the white pixels", "vi": "đếm các điểm ảnh trắng"},
]
WHY = {
    "en": "Erosion removes the specks and shrinks the disk. Dilation restores most of the disk area before counting. Starting with dilation would keep the specks.",
    "vi": "Phép co xoá đốm nhiễu và làm đĩa nhỏ đi. Phép giãn khôi phục phần lớn diện tích đĩa trước khi đếm. Nếu giãn trước thì các đốm nhiễu vẫn còn.",
}
HINTS = [
    {"en": "Can a single pixel survive either first step?", "vi": "Một đốm đơn lẻ sẽ ra sao sau mỗi phép co hoặc giãn?"},
    {"en": "Compare the disk’s area before and after dilation.", "vi": "So diện tích đĩa trước và sau phép giãn."},
]

"""Reduce a stack of offset slices along the axis that holds the offsets."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/median-across-slices"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["median-and-bilateral-filters"]


def make(rng):
    h, w = rng.choice([3, 4, 5, 6, 7], 2, replace=False).tolist()
    axis = int(rng.integers(3))
    shape = [h, w]
    shape.insert(axis, 9)
    return {"h": h, "w": w, "shape": shape, "axis": shape.index(9), "others": [i for i in range(3) if i != axis]}


def check(p):
    import numpy as np

    image = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])
    padded = np.pad(image, 1, mode="edge")
    slices = np.stack([padded[y:y + p["h"], x:x + p["w"]] for y in range(3) for x in range(3)], axis=p["axis"])
    reference = [[np.median(padded[y:y + 3, x:x + 3]) for x in range(p["w"])] for y in range(p["h"])]
    assert list(slices.shape) == p["shape"]
    assert np.array_equal(np.median(slices, axis=p["axis"]), reference)
    assert all(not np.array_equal(np.median(slices, axis=i), reference) for i in p["others"])


ASK = {
    "en": "A 3 × 3 median filter stacks 9 offset slices of a {{ h }} × {{ w }} image. The stack has shape `({{ shape | join(', ') }})`. Which axis should the median use, counting from 0?",
    "vi": "Bộ lọc trung vị 3 × 3 xếp 9 lát cắt lệch của ảnh {{ h }} × {{ w }} thành mảng `({{ shape | join(', ') }})`. Lấy trung vị theo trục nào, đếm từ 0?",
}
RIGHT = "`axis={{ axis }}`"
WRONG = [
    ("`axis={{ others[0] }}`", {"en": "That combines different output rows. One median uses the nine values for a single pixel.", "vi": "Cách này gộp các hàng khác nhau của ảnh ra. Trung vị phải lấy từ chín giá trị của cùng một điểm ảnh."}),
    ("`axis={{ others[1] }}`", {"en": "That combines different output columns. Keep the column of the pixel fixed.", "vi": "Cách này gộp các cột khác nhau của ảnh ra. Cần giữ nguyên cột của điểm ảnh."}),
]
WHY = {
    "en": "Axis {{ axis }} holds the 9 values from one 3 × 3 window. Taking the median there leaves the {{ h }} × {{ w }} positions.",
    "vi": "Trục {{ axis }} chứa 9 giá trị của một cửa sổ 3 × 3. Lấy trung vị theo trục đó thì còn {{ h }} × {{ w }} vị trí.",
}
HINTS = [
    {"en": "After the median, which axis should be gone?", "vi": "Lấy trung vị xong, trục nào phải biến mất?"},
]

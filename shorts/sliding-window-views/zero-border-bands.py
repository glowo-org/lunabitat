"""Find the rows and columns zero padding removes from one diagonal contribution."""
KIND = "multi"
SECONDS = 20
SEED = "shifted-slices/zero-border-bands"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["boundary-handling"]


def make(rng):
    h, w = rng.choice([4, 5, 6, 7], 2, replace=False).tolist()
    dy, dx = rng.choice([-1, 1], 2, replace=True).tolist()
    return {"h": h, "w": w, "dy": dy, "dx": dx, "zero_row": h - 1 if dy > 0 else 0,
            "zero_col": w - 1 if dx > 0 else 0, "other_row": 0 if dy > 0 else h - 1,
            "other_col": 0 if dx > 0 else w - 1}


def check(p):
    import numpy as np

    h, w = p["h"], p["w"]
    image = np.pad(np.ones((h, w), dtype=int), 1)
    y, x = p["dy"] + 1, p["dx"] + 1
    shifted = image[y:y + h, x:x + w]
    assert np.flatnonzero((shifted == 0).all(axis=1)).tolist() == [p["zero_row"]]
    assert np.flatnonzero((shifted == 0).all(axis=0)).tolist() == [p["zero_col"]]


ASK = {
    "en": "For a {{ h }} × {{ w }} image, one shifted slice reads `image[y + ({{ dy }}), x + ({{ dx }})]` at output position `[y, x]`. Outside pixels are zero. Which entire row or column reads only outside pixels? Tick all.",
    "vi": "Với ảnh {{ h }} × {{ w }}, một lát cắt lệch đọc `image[y + ({{ dy }}), x + ({{ dx }})]` ở vị trí ra `[y, x]`. Điểm ảnh ngoài biên bằng 0. Hàng hoặc cột nào chỉ đọc điểm ảnh ngoài biên? Chọn tất cả.",
}
RIGHT = [
    {"en": "Row {{ zero_row }}", "vi": "Hàng {{ zero_row }}"},
    {"en": "Column {{ zero_col }}", "vi": "Cột {{ zero_col }}"},
]
WRONG = [
    (
        {"en": "Row {{ other_row }}", "vi": "Hàng {{ other_row }}"},
        {"en": "This row reads input row {{ other_row + dy }}, which is inside. Some of its columns are also inside.", "vi": "Hàng này đọc hàng {{ other_row + dy }} nằm trong ảnh. Một số cột của hàng đó cũng nằm trong ảnh."},
    ),
    (
        {"en": "Column {{ other_col }}", "vi": "Cột {{ other_col }}"},
        {"en": "This column reads input column {{ other_col + dx }}, which is inside. Some of its rows are also inside.", "vi": "Cột này đọc cột {{ other_col + dx }} nằm trong ảnh. Một số hàng của cột đó cũng nằm trong ảnh."},
    ),
]
WHY = {
    "en": "Output row {{ zero_row }} would read row {{ zero_row + dy }} and output column {{ zero_col }} would read column {{ zero_col + dx }}. Both source indices are outside.",
    "vi": "Hàng ra {{ zero_row }} đọc hàng {{ zero_row + dy }}, còn cột ra {{ zero_col }} đọc cột {{ zero_col + dx }}. Cả hai chỉ số nguồn đều nằm ngoài ảnh.",
}
HINTS = [
    {"en": "Which `y` sends `y + ({{ dy }})` off the image?", "vi": "`y` nào làm `y + ({{ dy }})` rơi ra ngoài ảnh?"},
]

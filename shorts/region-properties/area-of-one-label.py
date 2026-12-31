"""Count the area that a box crop would include beyond the target label."""
KIND = "number"
SECONDS = 20
SEED = "region-stats/area-of-one-label"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 9


def make(rng):
    import numpy as np

    label = int(rng.choice([1, 2]))
    h, w = rng.choice([2, 3, 4], 2, replace=False).tolist()
    grid = np.zeros((4, 4), dtype=int)
    grid[0, :w] = grid[:h, 0] = label
    grid[1:h, 1:w] = rng.choice([0, 3 - label], size=(h - 1, w - 1))
    grid = np.rot90(grid, int(rng.integers(4)))
    return {"label": label, "grid": grid.tolist(), "box": h * w, "area": h + w - 1,
            "answer": (h - 1) * (w - 1)}


def check(p):
    import numpy as np

    labels = np.array(p["grid"])
    y, x = np.where(labels == p["label"])
    crop = labels[y.min():y.max() + 1, x.min():x.max() + 1]
    assert np.count_nonzero(crop != p["label"]) == p["answer"]
    assert crop.size == p["box"] and len(y) == p["area"]


ASK = {
    "en": "A label map is ${{ grid | tex }}$. You crop to the tight bounding box of label {{ label }}. How many pixels in the crop do not belong to label {{ label }}?",
    "vi": "Bản đồ nhãn là ${{ grid | tex }}$. Bạn cắt ảnh theo hộp bao sát nhãn {{ label }}. Vùng cắt chứa bao nhiêu điểm ảnh không mang nhãn {{ label }}?",
}
ANSWER = "answer"
SLIPS = [
    ("box", {"en": "That is the whole box area, including the pixels of the target label.", "vi": "Đó là diện tích cả hộp, tính luôn các điểm ảnh mang nhãn cần tìm."}),
]
WHY = {
    "en": "The first and last rows and columns of label {{ label }} bound a crop of {{ box }} pixels. Only {{ area }} have that label, leaving {{ answer }} others.",
    "vi": "Các hàng và cột ngoài cùng của nhãn {{ label }} tạo thành vùng cắt có {{ box }} điểm ảnh. Trong đó chỉ {{ area }} điểm ảnh mang nhãn này, còn lại {{ answer }}.",
}
HINTS = [
    {"en": "Find the box before counting.", "vi": "Tìm hộp bao trước khi đếm."},
]

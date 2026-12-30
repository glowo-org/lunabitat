"""Compare a region's area with its bounding-box area."""
KIND = "number"
SECONDS = 20
SEED = "region-stats/area-of-one-label"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(3, 6))
    height = int(rng.integers(2, 5))
    box = width * height
    area = width + height - 1
    return {"w": width, "h": height, "area": area, "box": box,
            "answer": box - area, "double": box - width - height}


def check(p):
    import numpy as np

    grid = np.zeros((p["h"], p["w"]), dtype=int)
    grid[0, :] = grid[:, 0] = 1
    y, x = np.nonzero(grid)
    crop = grid[y.min():y.max() + 1, x.min():x.max() + 1]
    assert np.count_nonzero(crop == 0) == p["answer"]
    assert crop.size == p["box"] and np.count_nonzero(grid) == p["area"]


ASK = {
    "en": "A one-pixel-thick L has {{ w }} pixels along its horizontal arm and {{ h }} along its vertical arm, including the shared corner in both. The rest is background. How many background pixels are inside its tight bounding box?",
    "vi": "Một vùng hình chữ L dày một điểm ảnh có nhánh ngang dài {{ w }} điểm ảnh và nhánh dọc dài {{ h }} điểm ảnh, cả hai đều tính ô góc chung. Phần còn lại là nền. Hộp bao sát vùng này chứa bao nhiêu điểm ảnh nền?",
}
ANSWER = "answer"
SLIPS = [
    ("box", {"en": "That is the area of the whole box, including the L.", "vi": "Đó là diện tích cả hộp, tính luôn vùng chữ L."}),
    ("double", {"en": "Subtract the shared corner only once when removing the L from the box.", "vi": "Khi trừ vùng chữ L khỏi hộp, chỉ trừ ô góc chung một lần."}),
]
WHY = {
    "en": "The tight box has {{ box }} pixels. The L occupies {{ area }} of them because the arms share one pixel, leaving {{ answer }} background pixels.",
    "vi": "Hộp bao sát có {{ box }} điểm ảnh. Vùng chữ L chiếm {{ area }} điểm ảnh vì hai nhánh chung một ô, còn lại {{ answer }} điểm ảnh nền.",
}


HINTS = [
    {"en": "The L inside the whole box.", "vi": "Vùng chữ L trong cả hộp bao."},
    {"en": "How many times does the corner count?", "vi": "Ô góc chung được tính mấy lần?"},
]

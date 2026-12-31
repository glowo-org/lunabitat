"""Decide whether an exact Gaussian blur fits a multiplication budget."""
KIND = "number"
SECONDS = 20
SEED = "gaussian-kernel/cost-of-a-pixel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 9


def make(rng):
    n = int(rng.choice([3, 5, 7, 9, 11, 13, 15]))
    m = int(rng.choice([3, 5, 7]))
    return {"n": n, "m": m, "direct": n * m, "answer": n + m}


def check(p):
    import numpy as np

    x = np.arange(p["n"]) - p["n"] // 2
    y = np.arange(p["m"]) - p["m"] // 2
    grid = np.exp(-(y[:, None] ** 2 + x[None, :] ** 2) / 20)
    left, singular, right = np.linalg.svd(grid)
    assert np.count_nonzero(singular > 1e-10) == 1
    assert np.count_nonzero(left[:, 0]) + np.count_nonzero(right[0]) == p["answer"]


ASK = {
    "en": "You need an exact isotropic Gaussian blur with a {{ m }} × {{ n }} kernel. What is the fewest multiplications per pixel using filter passes? Count one multiplication per weight in each pass.",
    "vi": "Cần làm mờ Gauss đẳng hướng chính xác bằng kernel {{ m }} × {{ n }}. Số phép nhân ít nhất cho mỗi điểm ảnh là bao nhiêu? Mỗi trọng số trong mỗi lượt lọc tính một phép nhân.",
}
ANSWER = "answer"
SLIPS = [
    ("direct", {"en": "That uses the full 2D grid in one pass.", "vi": "Số đó tính một lượt dùng cả lưới trọng số 2D."}),
    ("n", {"en": "That counts only the row pass.", "vi": "Số đó chỉ tính lượt theo hàng."}),
]
WHY = {
    "en": "The Gaussian factors along the axes. The row pass takes {{ n }} multiplications and the column pass takes {{ m }}, for {{ answer }} in all.",
    "vi": "Kernel Gauss tách được theo hai trục. Lượt theo hàng cần {{ n }} phép nhân, lượt theo cột cần {{ m }}, tổng cộng {{ answer }}.",
}
HINTS = [
    {"en": "Can the same blur use separate axes?", "vi": "Có thể làm mờ như vậy theo từng trục riêng không?"},
]

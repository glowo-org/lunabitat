"""Recognize pixel blocks after nearest-neighbour enlargement."""
KIND = "multi"
SECONDS = 20
SEED = "nearest-interpolation/what-it-does"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    top, bottom = rng.choice([1, 2, 4, 6, 8], 2, replace=False).tolist()
    y = int(rng.integers(1, 3))
    x = int(rng.integers(1, 3))
    diagonal = bool(rng.integers(2))
    image = [[top, bottom], [bottom, top if diagonal else bottom]]
    a = image[y // 2][x // 2]
    b = image[1][1]
    return {"image": image, "y": y, "x": x, "a": a, "b": b,
            "other_a": top + bottom - a, "other_b": top + bottom - b}


def check(p):
    import numpy as np

    image = np.array(p["image"])
    out = image[(2 * np.arange(4) + 1) // 4][:, (2 * np.arange(4) + 1) // 4]
    assert out[p["y"], p["x"]] == p["a"] != p["other_a"]
    assert out[3, 3] == p["b"] != p["other_b"]


ASK = {
    "en": "A grayscale image `{{ image }}` is enlarged from 2 × 2 to 4 × 4 by nearest neighbour. Which two entries of the output `out` are correct? Use zero-based row and column indices.",
    "vi": "Phóng ảnh xám `{{ image }}` từ 2 × 2 lên 4 × 4 theo cách lấy điểm gần nhất (nearest). Hai giá trị nào của ảnh ra `out` là đúng? Chỉ số hàng và cột bắt đầu từ 0.",
}
RIGHT = ["`out[{{ y }}, {{ x }}] == {{ a }}`", "`out[3, 3] == {{ b }}`"]
WRONG = [
    ("`out[{{ y }}, {{ x }}] == {{ other_a }}`", {"en": "This entry belongs to a block copied from a different input pixel.", "vi": "Ô này thuộc khối chép từ một điểm ảnh nguồn khác."}),
    ("`out[3, 3] == {{ other_b }}`", {"en": "The bottom-right output pixel copies the bottom-right input pixel.", "vi": "Điểm ảnh ra ở góc dưới bên phải chép điểm ảnh ở góc dưới bên phải của ảnh vào."}),
]
WHY = {
    "en": "Each input pixel becomes a 2 × 2 block of the same value. The two entries take values {{ a }} and {{ b }} from their respective blocks.",
    "vi": "Mỗi điểm ảnh vào thành một khối 2 × 2 có cùng giá trị. Hai ô được hỏi lấy giá trị {{ a }} và {{ b }} từ hai khối tương ứng.",
}
HINTS = [
    {"en": "The border between copied blocks.", "vi": "Ranh giới giữa các khối được chép."},
]

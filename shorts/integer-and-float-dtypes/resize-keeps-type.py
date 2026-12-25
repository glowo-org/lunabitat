"""Nearest-neighbour copies both the pixel value and its numeric type."""
KIND = "choice"
SECONDS = 20
SEED = "dtype-care/resize-keeps-type"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["interpolation"]


def make(rng):
    dtype, other = rng.choice(["uint8", "uint16", "int16", "int32", "float32", "float64"], 2, replace=False).tolist()
    v = int(rng.integers(2, 9))
    return {"dtype": dtype, "other": other, "v": v, "copy": int(v), "empty": 0}


def check(p):
    import numpy as np

    pixel = np.array([[p["v"]]], dtype=p["dtype"])
    grown = pixel[[0, 0]][:, [0, 0]]
    assert grown[1, 1] == p["copy"] != p["empty"]
    assert grown.dtype.name == p["dtype"] != p["other"]


ASK = {
    "en": "Nearest-neighbour resize with `image[rows][:, cols]` makes a 2 × 2 image from one pixel of type `{{ dtype }}` and value {{ v }}. What are the value and the type of the lower-right pixel?",
    "vi": "Đổi cỡ theo điểm gần nhất bằng `image[rows][:, cols]`, từ một điểm ảnh kiểu `{{ dtype }}` có giá trị {{ v }} thành ảnh 2 × 2. Điểm ảnh dưới cùng bên phải có giá trị và kiểu nào?",
}
RIGHT = "{{ copy }}, `{{ dtype }}`"
WRONG = [
    ("{{ copy }}, `{{ other }}`", {"en": "The value matches, but copying a pixel does not change its type.", "vi": "Giá trị đúng, nhưng chép điểm ảnh thì kiểu không đổi."}),
    ("{{ empty }}, `{{ dtype }}`", {"en": "That fills only the first pixel and leaves the new ones empty. Each output pixel copies the nearest input pixel.", "vi": "Như vậy là chỉ điền điểm ảnh đầu tiên, còn các điểm mới bỏ trống. Mỗi điểm ảnh ra đều chép điểm ảnh vào gần nhất."}),
    ("{{ empty }}, `{{ other }}`", {"en": "A copy loses neither: each output pixel takes the value and the type of the nearest input pixel.", "vi": "Chép thì không mất gì: mỗi điểm ảnh ra lấy cả giá trị lẫn kiểu của điểm ảnh vào gần nhất."}),
]
WHY = {
    "en": "The only input pixel is {{ v }} of type `{{ dtype }}`. All four output pixels copy that value and keep that type.",
    "vi": "Điểm ảnh duy nhất của ảnh vào có giá trị {{ v }}, kiểu `{{ dtype }}`. Cả bốn điểm ảnh ra đều chép giá trị ấy và giữ nguyên kiểu số.",
}
HINTS = [
    {"en": "Nearest-neighbour: compute new pixels, or copy?", "vi": "Điểm gần nhất: tính điểm ảnh mới, hay chép lại?"},
]

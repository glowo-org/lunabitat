"""Nearest-neighbour copies both the pixel value and its numeric type."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    dtype, other = rng.choice(["uint8", "uint16", "int16", "int32", "float32", "float64"], 2, replace=False).tolist()
    v = int(rng.integers(2, 9))
    return {"dtype": dtype, "other": other, "v": v, "copy": int(v), "near": v + 1}


def check(p):
    import numpy as np

    pixel = np.array([[p["v"]]], dtype=p["dtype"])
    grown = pixel[[0, 0]][:, [0, 0]]
    assert grown[1, 1] == p["copy"] != p["near"]
    assert grown.dtype.name == p["dtype"] != p["other"]


ASK = {
    "en": "Nearest-neighbour resize makes a 2 × 2 image from one pixel of type `{{ dtype }}` and value {{ v }}. Which lower-right pixel and output type meet the task?",
    "vi": "Đổi cỡ theo điểm gần nhất từ một điểm ảnh kiểu `{{ dtype }}`, có giá trị {{ v }}, thành ảnh 2 × 2. Điểm ảnh dưới cùng bên phải và kiểu số đầu ra nào đúng?",
}
RIGHT = "{{ copy }}, `{{ dtype }}`"
WRONG = [
    ("{{ copy }}, `{{ other }}`", {"en": "The value matches, but the output must also keep the input type.", "vi": "Giá trị đúng, nhưng đầu ra còn phải giữ nguyên kiểu số của đầu vào."}),
    ("{{ near }}, `{{ dtype }}`", {"en": "The type matches, but this changes the pixel. Nearest-neighbour copies its value exactly.", "vi": "Kiểu số đúng, nhưng giá trị điểm ảnh bị đổi. Đổi cỡ theo điểm gần nhất chép đúng giá trị gốc."}),
]
WHY = {
    "en": "The only input pixel is {{ v }} of type `{{ dtype }}`. All four output pixels copy that value and keep that type.",
    "vi": "Điểm ảnh duy nhất của ảnh vào có giá trị {{ v }}, kiểu `{{ dtype }}`. Cả bốn điểm ảnh ra đều chép giá trị ấy và giữ nguyên kiểu số.",
}
HINTS = [
    {"en": "Nearest-neighbour: compute new pixels, or copy?", "vi": "Điểm gần nhất: tính điểm ảnh mới, hay chép lại?"},
]

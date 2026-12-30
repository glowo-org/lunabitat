"""Compare zero and replicated padding at a median-filter corner."""
KIND = "choice"
SECONDS = 17
SEED = "sliding-windows/filter-keeps-border"
COMPOSER = "GPT-6.2 Sol"

def make(rng):
    v = int(rng.integers(1, 20))
    valid = 4
    window = 9
    zero = sorted([v] * valid + [0] * (window - valid))[window // 2]
    return {"v": v, "zero": zero, "replicate": v}


def check(p):
    import numpy as np

    image = np.full((2, 3), p["v"])
    black = np.pad(image, 1, mode="constant")[:3, :3]
    edge = np.pad(image, 1, mode="edge")[:3, :3]
    assert (np.median(black), np.median(edge)) == (p["zero"], p["replicate"])


ASK = {
    "en": "Every pixel in a 2 × 3 image is {{ v }}. A centred 3 × 3 median filter reads the top-left corner. What is the output there with zero padding and with replicate padding?",
    "vi": "Mọi điểm ảnh của ảnh 2 × 3 đều có giá trị {{ v }}. Đặt tâm cửa sổ trung vị 3 × 3 ở góc trên bên trái. Kết quả ở đó là bao nhiêu khi đệm 0 và khi lặp điểm ảnh biên?",
}
RIGHT = {"en": "Zero: {{ zero }}. Replicate: {{ replicate }}.", "vi": "Đệm 0: {{ zero }}. Lặp biên: {{ replicate }}."}
WRONG = [
    ({"en": "Zero: {{ v }}. Replicate: {{ v }}.", "vi": "Đệm 0: {{ v }}. Lặp biên: {{ v }}."},
     {"en": "A zero-padded window includes its five outside zeros in the median.",
      "vi": "Khi đệm 0, trung vị tính cả năm số 0 nằm ngoài ảnh."}),
    ({"en": "Zero: 0. Replicate: 0.", "vi": "Đệm 0: 0. Lặp biên: 0."},
     {"en": "Replicate padding copies the border value into all five missing positions.",
      "vi": "Lặp biên nghĩa là chép giá trị biên vào cả năm vị trí còn thiếu."}),
]
WHY = {
    "en": "Only four of the nine positions lie inside the image. Zero padding makes 0 the majority; replicate padding fills the rest with {{ v }}, so the median stays {{ v }}.",
    "vi": "Chỉ bốn trong chín vị trí nằm trong ảnh. Khi đệm 0, số 0 chiếm đa số. Khi lặp biên, các chỗ còn thiếu đều nhận {{ v }}, nên trung vị vẫn là {{ v }}.",
}

HINTS = [
    {"en": "The part of the window outside the image.", "vi": "Phần cửa sổ nằm ngoài ảnh."},
    {"en": "The middle value in the sorted window.", "vi": "Giá trị đứng giữa khi xếp các giá trị trong cửa sổ."},
]

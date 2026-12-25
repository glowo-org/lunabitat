"""How far a step at a small level reaches in the first image."""
KIND = "number"
SECONDS = 15
SEED = "image-pyramid/step-at-a-level"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    level, step = int(rng.integers(2, 5)), int(rng.integers(1, 6))
    return {"level": level, "step": step, "scale": 2**level, "answer": step * 2**level, "less": step * 2 ** (level - 1), "area": step * 4**level}


def check(p):
    import numpy as np

    columns = np.arange(400)  # each pixel remembers its column in the first image
    for _ in range(p["level"]):
        columns = columns[::2]
    assert columns[3 + p["step"]] - columns[3] == p["answer"]


ASK = {
    "en": "In a pyramid, the image itself is level 0, and each level has half the height and half the width of the one before. At level {{ level }}, an object moves {{ step }} pixel{{ 's' if step > 1 }} to the right. How many pixels is that in the image itself?",
    "vi": "Trong một kim tự tháp ảnh (image pyramid), ảnh gốc là tầng 0, và mỗi tầng cao bằng một nửa, rộng bằng một nửa tầng trước. Ở tầng {{ level }}, một vật dịch sang phải {{ step }} điểm ảnh. Trong ảnh gốc, nó dịch bao nhiêu điểm ảnh?",
}
ANSWER = "answer"
SLIPS = [
    ("less", {"en": "That is one halving too few. The image itself is level 0, so level {{ level }} has been halved {{ level }} times.", "vi": "Như vậy là thiếu một lần giảm nửa. Ảnh gốc là tầng 0, nên tầng {{ level }} đã giảm nửa {{ level }} lần."}),
    ("area", {"en": "The number of pixels shrinks 4 times per level, but a length only 2 times.", "vi": "Số điểm ảnh giảm 4 lần sau mỗi tầng, nhưng độ dài chỉ giảm 2 lần."}),
]
WHY = {
    "en": "Each level halves every length, so one pixel at level {{ level }} is $2^{{ level }} = {{ scale }}$ pixels wide in the image: ${{ step }} \\cdot {{ scale }} = {{ answer }}$.",
    "vi": "Mỗi tầng giảm mọi độ dài đi một nửa, nên một điểm ảnh ở tầng {{ level }} rộng bằng $2^{{ level }} = {{ scale }}$ điểm ảnh trong ảnh gốc: ${{ step }} \\cdot {{ scale }} = {{ answer }}$.",
}
HINTS = [
    {"en": "How wide is one pixel of level {{ level }}?", "vi": "Một điểm ảnh ở tầng {{ level }} rộng bằng bao nhiêu?"},
    {"en": "Count the halvings from level 0.", "vi": "Đếm số lần giảm nửa kể từ tầng 0."},
]

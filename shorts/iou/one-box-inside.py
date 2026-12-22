"""Find IoU when one box lies wholly inside the other."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    widths_and_heights = [(1, 2), (1, 4), (2, 1), (2, 2), (2, 3),
                          (2, 4), (3, 2), (3, 4), (4, 1), (4, 2), (4, 3)]
    w, h = widths_and_heights[int(rng.integers(len(widths_and_heights)))]
    return {"w": w, "h": h, "answer": w * h / 16, "added": w * h / (16 + w * h)}


def check(p):
    import numpy as np

    outer = np.ones((4, 4), dtype=bool)
    inner = np.zeros_like(outer)
    inner[-p["h"]:, -p["w"]:] = True
    assert np.count_nonzero(outer & inner) / np.count_nonzero(outer | inner) == p["answer"]


ASK = {
    "en": "A {{ w }} by {{ h }} box lies wholly inside a 4 by 4 box. What is their IoU?",
    "vi": "Hộp {{ w }} × {{ h }} nằm trọn trong hộp 4 × 4. IoU của hai hộp bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("added", {"en": "That divides by the sum of the two areas. The small box adds nothing to the area of the large one.", "vi": "Cách đó chia cho tổng hai diện tích. Hộp nhỏ không làm diện tích của hộp lớn tăng thêm."}),
]
WHY = {
    "en": "The smaller box is the whole intersection. The larger box is the whole union.",
    "vi": "Hộp nhỏ chính là phần giao. Hộp lớn chính là phần hợp.",
}
HINTS = [
    {"en": "Which area do the two boxes share? And which area do they cover together?", "vi": "Hai hộp có chung phần diện tích nào? Và cùng nhau phủ phần diện tích nào?"},
    {"en": "No part of the small box sticks out of the large one. Does the small box then add anything to the union?", "vi": "Hộp nhỏ không thò ra ngoài hộp lớn chút nào. Vậy hộp nhỏ có làm phần hợp lớn thêm không?"},
]

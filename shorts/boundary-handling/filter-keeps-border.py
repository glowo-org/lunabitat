"""Compare zero and replicated padding at a median-filter corner."""
KIND = "number"
SECONDS = 17
SEED = "sliding-windows/filter-keeps-border"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

def make(rng):
    v = int(rng.integers(1, 20))
    corner = bool(rng.integers(2))
    return {"v": v, "corner": corner, "answer": v if corner else 0,
            "other": 0 if corner else v}


def check(p):
    import numpy as np

    image = np.full((2, 3), p["v"])
    j = 0 if p["corner"] else 1
    zeros = np.pad(image, 1, mode="constant")[:3, j:j+3]
    repeated = np.pad(image, 1, mode="edge")[:3, j:j+3]
    assert np.median(repeated) - np.median(zeros) == p["answer"] != p["other"]


ASK = {
    "en": "A 2 × 3 image is all {{ v }}. Centre a 3 × 3 window at its {{ 'top-left' if corner else 'top-middle' }} pixel. How much higher is its median (middle sorted value) with replicate padding than with zero padding?",
    "vi": "Ảnh 2 × 3 có mọi điểm ảnh bằng {{ v }}. Đặt tâm cửa sổ 3 × 3 ở ô {{ 'trên cùng bên trái' if corner else 'giữa hàng trên' }}. Trung vị (giá trị giữa khi xếp theo thứ tự) với đệm lặp biên cao hơn đệm 0 bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "The window has {{ 5 if corner else 3 }} positions outside the image. Check whether that is a majority.",
               "vi": "Cửa sổ có {{ 5 if corner else 3 }} vị trí ngoài ảnh. Xem chúng có chiếm đa số không."}),
]
WHY = {
    "en": "Replicate padding fills every missing position with {{ v }}. With zero padding there are {{ 5 if corner else 3 }} zeros out of nine entries, so its median is {{ 0 if corner else v }}.",
    "vi": "Đệm lặp biên điền {{ v }} vào mọi ô còn thiếu. Đệm 0 cho {{ 5 if corner else 3 }} số 0 trong chín ô, nên trung vị bằng {{ 0 if corner else v }}.",
}
HINTS = [
    {"en": "How many window positions are outside?", "vi": "Có bao nhiêu vị trí trong cửa sổ nằm ngoài ảnh?"},
]

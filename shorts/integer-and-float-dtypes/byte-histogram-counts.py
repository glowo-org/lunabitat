"""Read histogram counts after narrowing to unsigned bytes."""
KIND = "number"
SECONDS = 20
SEED = "dtype-care/byte-histogram-counts"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

def make(rng):
    count = int(rng.choice([256, 512, 768])) + int(rng.choice([-2, 0, 1, 2, 3, 5, 7, 9, 10]))
    if count < 256:
        count += 256
    return {"count": count, "answer": count % 256, "cap": 255}


def check(p):
    import numpy as np

    pixels = np.ones(p["count"], dtype=np.uint8)
    histogram = np.bincount(pixels).astype(np.uint8)
    assert histogram[1] == p["answer"] != p["cap"]


ASK = {
    "en": "A histogram bin has a count of {{ count }}. NumPy casts the integer count array with `counts.astype('uint8')`. What value is stored for that bin?",
    "vi": "Một khoảng của biểu đồ tần suất có số đếm {{ count }}. NumPy đổi kiểu mảng số đếm nguyên bằng `counts.astype('uint8')`. Khoảng đó lưu giá trị bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("cap", {"en": "The cast wraps rather than clipping the count.",
             "vi": "Khi đổi kiểu, số đếm quay vòng chứ không bị chặn ở 255."}),
]
WHY = {
    "en": "The cast keeps the remainder modulo 256. For {{ count }}, that is {{ answer }}.",
    "vi": "Phép đổi kiểu giữ số dư khi chia cho 256. Số {{ count }} cho số dư {{ answer }}.",
}
HINTS = [
    {"en": "What happens past the byte’s range?", "vi": "Điều gì xảy ra khi vượt miền giá trị của một byte?"},
]

"""Read the stored result of an overflowing uint8 addition."""
KIND = "number"
SECONDS = 15
SEED = "dtype-care/byte-addition"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a = int(rng.choice([180, 190, 200, 210, 220, 230]))
    b = int(rng.choice([n for n in range(30, 101, 5) if a + n >= 260]))
    total = a + b
    return {"a": a, "b": b, "total": total, "answer": total % 256, "clamped": 255, "off": total - 255}


def check(p):
    import numpy as np

    a, b = np.array([p["a"]], dtype=np.uint8), np.array([p["b"]], dtype=np.uint8)
    assert (a + b).item() == p["answer"]


ASK = {
    "en": "Two NumPy arrays of type `uint8` contain {{ a }} and {{ b }}, one value each. Add the arrays as `uint8`, which holds 0 to 255. What value is stored?",
    "vi": "Hai mảng NumPy kiểu `uint8`, mỗi mảng có một giá trị: {{ a }} và {{ b }}. Cộng hai mảng, kết quả vẫn có kiểu `uint8`, chỉ chứa được từ 0 đến 255. Số được lưu là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("total", {"en": "That is the exact sum. A `uint8` cannot store it.", "vi": "Đó là tổng chính xác, nhưng kiểu `uint8` không chứa được số ấy."}),
    ("clamped", {"en": "`uint8` addition wraps around instead of stopping at 255.", "vi": "Phép cộng `uint8` không dừng ở 255: vượt quá 255 thì quay vòng, đếm tiếp từ 0."}),
    ("off", {"en": "That takes away 255. From 0 to 255 there are 256 values, so the sum wraps at 256.", "vi": "Bạn đã trừ 255. Từ 0 đến 255 có 256 giá trị, nên phải trừ 256."}),
]
WHY = {
    "en": "{{ a }} + {{ b }} = {{ total }}. The `uint8` sum wraps at 256, leaving {{ total }} − 256 = {{ answer }}.",
    "vi": "{{ a }} + {{ b }} = {{ total }}. Tổng kiểu `uint8` quay vòng ở 256, còn {{ total }} − 256 = {{ answer }}.",
}
HINTS = [
    {"en": "In `uint8`, what comes after 255?", "vi": "Trong `uint8`, sau 255 là số nào?"},
]

"""Read a negative difference stored in a NumPy unsigned-byte array."""
KIND = "number"
SECONDS = 15
SEED = "dtype-care/unsigned-difference"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

def make(rng):
    a, gap = int(rng.integers(1, 10)), int(rng.integers(1, 10))
    b = a + gap
    return {"a": a, "b": b, "answer": (a - b) % 256, "signed": a - b, "zero": 0, "gap": gap}


def check(p):
    import numpy as np

    a, b = (np.array([p[k]], dtype=np.uint8) for k in ("a", "b"))
    result = a - b
    assert result.dtype == np.uint8 and int(result[0]) == p["answer"]


ASK = {
    "en": "Two NumPy arrays are `a = [{{ a }}]` and `b = [{{ b }}]`, both `uint8`. What value does `a - b` store?",
    "vi": "Hai mảng NumPy `a = [{{ a }}]` và `b = [{{ b }}]` đều có kiểu `uint8`. Kết quả `a - b` lưu giá trị bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("signed", {"en": "That is the exact signed difference. NumPy keeps this result in uint8.",
                "vi": "Đó là hiệu có dấu chính xác. NumPy vẫn lưu kết quả này bằng uint8."}),
    ("zero", {"en": "NumPy wraps a negative byte result instead of clipping it to zero.",
              "vi": "Với byte không dấu, NumPy cho kết quả âm quay vòng chứ không kéo về 0."}),
    ("gap", {"en": "That is the absolute difference. Subtraction does not take the absolute value.",
             "vi": "Đó là trị tuyệt đối của hiệu. Phép trừ không tự lấy trị tuyệt đối."}),
]
WHY = {
    "en": "The true difference is {{ signed }}. It wraps modulo 256 in `uint8`, giving {{ answer }}.",
    "vi": "Hiệu chính xác là {{ signed }}. Trong `uint8`, nó quay vòng theo môđun 256 thành {{ answer }}.",
}

HINTS = [
    {"en": "Below zero in an unsigned byte.", "vi": "Xuống dưới 0 trong một byte không dấu."},
]

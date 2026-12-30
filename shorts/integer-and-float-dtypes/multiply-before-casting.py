"""Distinguish a wide pixel product from a cast after wrapping."""
KIND = "choice"
SECONDS = 20
SEED = "histogram/multiply-before-casting"
COMPOSER = "GPT-6.2 Sol"

def make(rng):
    v = int(rng.choice([90, 110, 120, 130, 150, 170, 200]))
    b = int(rng.integers(3, 6))
    wide = v * b
    return {"v": v, "b": b, "want": wide // 256, "wrapped": (wide % 256) // 256,
            "product": wide, "byte": wide % 256}


def check(p):
    import numpy as np

    pixels = np.array([p["v"]], dtype=np.uint8)
    a = (pixels.astype(np.int32) * p["b"]) // 256
    b = (pixels * p["b"]).astype(np.int32) // 256
    assert (int(a[0]), int(b[0])) == (p["want"], p["wrapped"])
    assert a[0] != b[0]


ASK = {
    "en": "`p` is a NumPy `uint8` array with one pixel, {{ v }}. What do A and B store?\n\n`A = (p.astype('int32') * {{ b }}) // 256`\n\n`B = (p * {{ b }}).astype('int32') // 256`",
    "vi": "Mảng NumPy `p` có kiểu `uint8` và chứa một điểm ảnh giá trị {{ v }}. A và B lưu giá trị nào?\n\n`A = (p.astype('int32') * {{ b }}) // 256`\n\n`B = (p * {{ b }}).astype('int32') // 256`",
}
RIGHT = "A: {{ want }}, B: {{ wrapped }}"
WRONG = [
    ("A: {{ want }}, B: {{ want }}", {"en": "B converts the result after the byte multiplication has already overflowed.",
                                     "vi": "B đổi kiểu sau khi phép nhân bằng byte đã bị tràn."}),
    ("A: {{ wrapped }}, B: {{ wrapped }}", {"en": "A converts the array before multiplying, so the full product fits.",
                                           "vi": "A đổi kiểu mảng trước khi nhân nên chứa được tích đầy đủ."}),
]
WHY = {
    "en": "A widens first and divides {{ product }} by 256. B multiplies in `uint8` and wraps to {{ byte }} before casting, so its quotient is 0.",
    "vi": "A đổi sang kiểu rộng trước rồi chia nguyên {{ product }} cho 256. B nhân bằng `uint8` nên tích quay vòng thành {{ byte }} trước khi đổi kiểu. Thương của B là 0.",
}

HINTS = [
    {"en": "The dtype at the multiplication.", "vi": "Kiểu số ngay lúc nhân."},
    {"en": "What fits in an unsigned byte?", "vi": "Một byte không dấu chứa được những số nào?"},
]

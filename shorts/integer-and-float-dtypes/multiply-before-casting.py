"""Distinguish a wide pixel product from a cast after wrapping."""
KIND = "number"
SECONDS = 20
SEED = "histogram/multiply-before-casting"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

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
    "en": "`p` is a NumPy `uint8` array with one pixel, {{ v }}. What value does `A - B` store?\n\n`A = (p.astype('int32') * {{ b }}) // 256`\n\n`B = (p * {{ b }}).astype('int32') // 256`",
    "vi": "Mảng NumPy `p` có kiểu `uint8` và chứa một điểm ảnh giá trị {{ v }}. `A - B` lưu giá trị nào?\n\n`A = (p.astype('int32') * {{ b }}) // 256`\n\n`B = (p * {{ b }}).astype('int32') // 256`",
}
ANSWER = "want"
SLIPS = [
    ("wrapped", {"en": "Equal results would give zero. The order of casting and multiplying changes the product here.",
                 "vi": "Hai kết quả bằng nhau mới cho hiệu bằng 0. Ở đây thứ tự đổi kiểu và nhân làm tích khác đi."}),
]
WHY = {
    "en": "A widens first, so its product {{ product }} gives quotient {{ want }}. B wraps to {{ byte }} before casting, so its quotient is 0. The difference is {{ want }}.",
    "vi": "A đổi kiểu trước, nên tích {{ product }} cho thương {{ want }}. B bị quay vòng về {{ byte }} trước khi đổi kiểu, nên thương bằng 0. Hiệu là {{ want }}.",
}
HINTS = [
    {"en": "The dtype at the multiplication.", "vi": "Kiểu số ngay lúc nhân."},
    {"en": "What fits in an unsigned byte?", "vi": "Một byte không dấu chứa được những số nào?"},
]

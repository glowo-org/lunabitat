"""Read histogram counts after narrowing to unsigned bytes."""
KIND = "choice"
SECONDS = 20
SEED = "dtype-care/byte-histogram-counts"
COMPOSER = "GPT-6.2 Sol"

def make(rng):
    below = int(rng.integers(245, 255))
    extra = int(rng.integers(2, 10))
    counts = [below, 256 + extra, 512 + extra + 1]
    counts = rng.permutation(counts).tolist()
    return {"counts": counts, "answer": [c % 256 for c in counts],
            "cap": [min(c, 255) for c in counts], "once": [c - 256 if c >= 256 else c for c in counts]}


def check(p):
    import numpy as np

    pixels = np.repeat(np.arange(3), p["counts"])
    histogram = np.bincount(pixels).astype(np.uint8).tolist()
    assert [p[k] == histogram for k in ("answer", "cap", "once")] == [True, False, False]


ASK = {
    "en": "Histogram bins 0, 1 and 2 have counts {{ counts | join(', ') }}, in that order. NumPy stores the array with `counts.astype('uint8')`. What values are stored?",
    "vi": "Các khoảng 0, 1 và 2 của biểu đồ tần suất có số đếm lần lượt là {{ counts | join(', ') }}. NumPy lưu mảng bằng `counts.astype('uint8')`. Mảng sau khi đổi kiểu chứa những giá trị nào?",
}
RIGHT = "{{ answer | join(', ') }}"
WRONG = [
    ("{{ cap | join(', ') }}", {"en": "Casting to uint8 wraps large counts instead of capping them at 255.",
                               "vi": "Đổi sang uint8 làm các số đếm lớn quay vòng chứ không chặn ở 255."}),
    ("{{ once | join(', ') }}", {"en": "A count of 512 or more wraps at least twice. Keep the remainder after division by 256.",
                                "vi": "Số đếm từ 512 trở lên quay vòng ít nhất hai lần. Hãy lấy số dư khi chia cho 256."}),
]
WHY = {
    "en": "An unsigned byte stores the remainder modulo 256, so the three counts become {{ answer | join(', ') }}.",
    "vi": "Một byte không dấu lưu số dư khi chia cho 256, nên ba số đếm trở thành {{ answer | join(', ') }}.",
}

HINTS = [
    {"en": "Past the range of an unsigned byte.", "vi": "Vượt miền giá trị của một byte không dấu."},
]

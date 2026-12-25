"""Identify histogram counts that a byte cannot store."""
KIND = "multi"
SECONDS = 15
SEED = "dtype-care/byte-histogram-counts"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["histograms-and-tone-curves"]


def make(rng):
    counts = rng.permutation([int(rng.integers(245, 255)), 255,
                              int(rng.integers(256, 260)), int(rng.integers(260, 271))]).tolist()
    return {"counts": counts, "good": [i for i, c in enumerate(counts) if c > 255],
            "bad": [i for i, c in enumerate(counts) if c <= 255]}


def check(p):
    import numpy as np

    pixels = np.repeat(np.arange(4), p["counts"])
    histogram = np.bincount(pixels)
    equal = histogram == histogram.astype(np.uint8)
    assert np.flatnonzero(~equal).tolist() == p["good"]
    assert np.flatnonzero(equal).tolist() == p["bad"]


ASK = {
    "en": "Four histogram bins count {{ counts | join(', ') }} pixels, in order. Counts are stored as `uint8` (0 to 255). Which bins lose their true count? Tick all.",
    "vi": "Bốn khoảng của biểu đồ tần suất lần lượt đếm được {{ counts | join(', ') }} điểm ảnh. Số đếm được lưu bằng `uint8` (0 đến 255). Khoảng nào không giữ được số đếm thật? Chọn tất cả.",
}
RIGHT = [
    {"en": "Bin {{ good[0] + 1 }}", "vi": "Khoảng {{ good[0] + 1 }}"},
    {"en": "Bin {{ good[1] + 1 }}", "vi": "Khoảng {{ good[1] + 1 }}"},
]
WRONG = [
    (
        {"en": "Bin {{ bad[%d] + 1 }}" % i, "vi": "Khoảng {{ bad[%d] + 1 }}" % i},
        {"en": "Its count of {{ counts[bad[%d]] }} still fits in `uint8`." % i,
         "vi": "Số đếm {{ counts[bad[%d]] }} của khoảng này vẫn nằm trong miền của `uint8`." % i},
    )
    for i in range(2)
]
WHY = {
    "en": "{{ counts[good[0]] }} and {{ counts[good[1]] }} exceed 255. The stored counts would be {{ counts[good[0]] - 256 }} and {{ counts[good[1]] - 256 }}.",
    "vi": "{{ counts[good[0]] }} và {{ counts[good[1]] }} vượt 255. Khi lưu, chúng quay vòng thành {{ counts[good[0]] - 256 }} và {{ counts[good[1]] - 256 }}.",
}
HINTS = [
    {"en": "Compare each count with the `uint8` range.", "vi": "Đối chiếu từng số đếm với miền của `uint8`."},
]

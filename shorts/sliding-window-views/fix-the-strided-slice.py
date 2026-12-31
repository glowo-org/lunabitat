"""Find the smallest exclusive stop for a strided offset slice."""
KIND = "number"
SECONDS = 20
SEED = "sliding-windows/fix-the-strided-slice"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    s = int(rng.integers(2, 4))
    offset = int(rng.integers(1, 3))
    k = offset + s + 1
    n_windows = int(rng.integers(3, 5))
    n = k + (n_windows - 1) * s + int(rng.integers(s))
    last = offset + (n_windows - 1) * s
    return {"s": s, "offset": offset, "k": k, "n": n, "last": last,
            "stop": last + 1, "extra": last + s + 1}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    row = np.arange(p["n"])
    expected = sliding_window_view(row, p["k"])[::p["s"], p["offset"]]
    start, step = p["offset"], p["s"]
    stops = [end for end in range(len(row) + 1)
             if np.array_equal(row[start:end:step], expected)]
    assert min(stops) == p["stop"]
    assert row[start:p["last"]:step].tolist() == expected[:-1].tolist()
    assert len(row[start:p["extra"]:step]) == len(expected) + 1


ASK = {
    "en": "A row `r` has {{ n }} pixels. Full windows of width {{ k }} start at 0 with stride {{ s }}. `r[{{ offset }}:stop:{{ s }}]` should read offset {{ offset }} from each window, counting from 0. What is the smallest nonnegative `stop` that works?",
    "vi": "Hàng `r` có {{ n }} điểm ảnh. Cửa sổ trọn vẹn rộng {{ k }}, bắt đầu ở 0 với bước trượt {{ s }}. `r[{{ offset }}:stop:{{ s }}]` lấy vị trí {{ offset }} tính từ 0 trong mỗi cửa sổ. `stop` không âm nhỏ nhất là bao nhiêu?",
}
ANSWER = "stop"
SLIPS = [
    ("last", {"en": "A slice excludes its stop, so this misses the last required pixel.", "vi": "Lát cắt không lấy vị trí dừng, nên cách này bỏ sót điểm ảnh cuối cần đọc."}),
    ("extra", {"en": "This reads one more pixel, from a window that would extend past the row.", "vi": "Cách này đọc thừa một điểm ảnh, ứng với cửa sổ tràn ra ngoài hàng."}),
]
WHY = {
    "en": "The last full window contributes pixel {{ last }}. The smallest exclusive stop that includes it is {{ stop }}.",
    "vi": "Cửa sổ trọn vẹn cuối cùng góp điểm ảnh ở chỉ số {{ last }}. Chỉ số dừng nhỏ nhất để vẫn lấy điểm ảnh đó là {{ stop }}.",
}
HINTS = [
    {"en": "The read in the last full window.", "vi": "Vị trí đọc trong cửa sổ trọn vẹn cuối cùng."},
]

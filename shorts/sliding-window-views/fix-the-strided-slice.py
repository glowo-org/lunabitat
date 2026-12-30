"""Choose the stop and step for a strided read at a nonzero window offset."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/fix-the-strided-slice"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    s = int(rng.integers(2, 4))
    offset = int(rng.integers(1, 3))
    k = offset + s + 1
    n_windows = int(rng.integers(3, 5))
    n = k + (n_windows - 1) * s
    last = offset + (n_windows - 1) * s
    return {"s": s, "offset": offset, "k": k, "n": n, "last": last, "stop": last + 1,
            "options": [(last + 1, s), (last, s), (last + 1, 1), (last + s + 1, s)]}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    row = np.arange(p["n"])
    expected = sliding_window_view(row, p["k"])[::p["s"], p["offset"]]
    good = [stop for stop, step in p["options"]
            if np.array_equal(row[p["offset"]:stop:step], expected)]
    assert good == [p["stop"]]


ASK = {
    "en": "A row `r` has {{ n }} pixels. Use full windows of width {{ k }} with stride {{ s }}, starting at index 0. Which slice reads index {{ offset }} inside each window, counting from 0?",
    "vi": "Hàng `r` có {{ n }} điểm ảnh. Dùng cửa sổ trọn vẹn rộng {{ k }}, bước trượt {{ s }}, bắt đầu từ chỉ số 0. Lát cắt nào đọc điểm ảnh ở chỉ số {{ offset }} bên trong mỗi cửa sổ, đếm từ 0?",
}
RIGHT = "`r[{{ offset }}:{{ stop }}:{{ s }}]`"
WRONG = [
    ("`r[{{ offset }}:{{ last }}:{{ s }}]`", {"en": "The stop index is excluded, so this misses the last window's pixel.", "vi": "Lát cắt không lấy chỉ số dừng, nên cách này bỏ sót điểm ảnh của cửa sổ cuối."}),
    ("`r[{{ offset }}:{{ stop }}:1]`", {"en": "This also reads pixels between the wanted positions.", "vi": "Cách này đọc thêm các điểm ảnh nằm giữa những vị trí cần lấy."}),
    ("`r[{{ offset }}:{{ stop + s }}:{{ s }}]`", {"en": "This reads one extra pixel that has no full window at its start.", "vi": "Cách này đọc thừa một điểm ảnh ứng với cửa sổ tràn ra ngoài hàng."}),
]
WHY = {
    "en": "The first read is at {{ offset }}, and each next window moves the read by {{ s }}. The last read is at {{ last }}, so a stop at {{ stop }} includes it.",
    "vi": "Lần đọc đầu ở chỉ số {{ offset }}, rồi mỗi cửa sổ dịch vị trí đọc thêm {{ s }}. Lần cuối đọc ở chỉ số {{ last }}, nên dừng ở {{ stop }} thì lấy được nó.",
}


HINTS = [
    {"en": "The last window that fits.", "vi": "Cửa sổ cuối cùng còn nằm trọn trong hàng."},
    {"en": "Does the slice include its stop index?", "vi": "Lát cắt có lấy chỉ số dừng không?"},
]

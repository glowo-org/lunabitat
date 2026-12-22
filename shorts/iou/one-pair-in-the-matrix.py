"""Select the two boxes compared by one entry of the pairwise IoU matrix."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["broadcasting"]


def make(rng):
    i, j = rng.choice(7, 2, replace=False).tolist()
    return {"i": i, "j": j, "row": i, "col": j}


def check(p):
    import numpy as np

    a, b = np.arange(7), np.arange(8)
    rows, cols = np.broadcast_arrays(a[:, None], b[None, :])
    at = p["i"], p["j"]
    assert (rows[at], cols[at]) == (p["row"], p["col"])
    assert p["row"] != p["col"]


ASK = {
    "en": "`a` holds 7 boxes and `b` holds 8. Broadcasting `a[:, None, :]` with `b[None, :, :]` gives the matrix of their IoUs, `out`. Which pair does `out[{{ i }}, {{ j }}]` compare?",
    "vi": "`a` chứa 7 hộp, `b` chứa 8 hộp. Dùng broadcasting trên `a[:, None, :]` và `b[None, :, :]` để tính ma trận IoU `out`. Ô `out[{{ i }}, {{ j }}]` so sánh cặp nào?",
}
RIGHT = "`(a[{{ row }}], b[{{ col }}])`"
WRONG = [
    ("`(a[{{ col }}], b[{{ row }}])`", {"en":"That swaps the row and column indices. The row selects from `a`.","vi":"Cách này đổi chỗ chỉ số hàng và cột. Hàng dùng để chọn hộp trong `a`."}),
    ("`(a[{{ row }}], b[{{ row }}])`", {"en":"The column selects the box from `b`, separately from the row.","vi":"Cột dùng để chọn hộp trong `b`, độc lập với chỉ số hàng."}),
]
WHY = {
    "en": "Rows select from the first set of boxes. Columns select independently from the second set.",
    "vi": "Hàng chọn một hộp trong tập thứ nhất. Cột chọn độc lập một hộp trong tập thứ hai.",
}
HINTS = [
    {"en": "In `a[:, None, :]`, which axis runs over the boxes of `a`, the first or the second? And in `b[None, :, :]`?", "vi": "Trong `a[:, None, :]`, trục nào chạy qua các hộp của `a`, trục đầu hay trục thứ hai? Còn trong `b[None, :, :]` thì sao?"},
    {"en": "An axis made by `None` has length 1 and only repeats, so the index there chooses nothing. Which index of `out` is left for `a`, and which for `b`?", "vi": "Trục do `None` tạo ra có độ dài 1 và chỉ lặp lại, nên chỉ số ở đó không chọn gì. Chỉ số nào của `out` còn lại cho `a`, chỉ số nào cho `b`?"},
]

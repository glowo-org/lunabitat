"""Select the two boxes compared by one entry of the pairwise IoU matrix."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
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
    "en": "`a` holds 7 boxes and `b` holds 8. Broadcast `a[:, None, :]` with `b[None, :, :]` to compute IoU. Which pair does `out[{{ i }}, {{ j }}]` compare?",
    "vi": "`a` chứa 7 hộp, `b` chứa 8 hộp. Dùng broadcasting trên `a[:, None, :]` và `b[None, :, :]` để tính IoU. Ô `out[{{ i }}, {{ j }}]` so sánh cặp nào?",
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

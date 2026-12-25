"""Select the two boxes compared by one entry of the pairwise IoU matrix."""
KIND = "choice"
SECONDS = 20
SEED = "iou/one-pair-in-the-matrix"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    i, j = rng.choice(7, 2, replace=False).tolist()
    # which set lies on the first axis changes, so that copying the indices in order is not always right
    first = bool(rng.integers(2))
    keeps, repeats = "[:, None, :]", "[None, :, :]"
    return {"i": i, "j": j, "first": first, "a": "a" + (keeps if first else repeats), "b": "b" + (repeats if first else keeps),
            "ia": i if first else j, "ib": j if first else i}


def check(p):
    import numpy as np

    boxes = {"a": np.arange(7)[:, None], "b": np.arange(8)[:, None]}  # each box holds its own index
    of_a, of_b = np.broadcast_arrays(eval(p["a"], boxes), eval(p["b"], boxes))
    at = p["i"], p["j"], 0
    assert (of_a[at], of_b[at]) == (p["ia"], p["ib"])
    assert p["ia"] != p["ib"]


ASK = {
    "en": "`a` holds 7 boxes and `b` holds 8. Broadcasting `{{ a }}` with `{{ b }}` gives the matrix of their IoUs, `out`. Which pair does `out[{{ i }}, {{ j }}]` compare?",
    "vi": "`a` chứa 7 hộp, `b` chứa 8 hộp. Dùng broadcasting trên `{{ a }}` và `{{ b }}` để tính ma trận IoU `out`. Ô `out[{{ i }}, {{ j }}]` so sánh cặp nào?",
}
RIGHT = "`(a[{{ ia }}], b[{{ ib }}])`"
WRONG = [
    ("`(a[{{ ib }}], b[{{ ia }}])`", {"en": "That swaps the two indices. The boxes of `a` lie along the {{ 'first' if first else 'second' }} axis of `out`.", "vi": "Cách này đổi chỗ hai chỉ số. Các hộp của `a` nằm dọc theo trục {{ 'đầu' if first else 'thứ hai' }} của `out`."}),
    ("`(a[{{ ia }}], b[{{ ia }}])`", {"en": "That uses one index for both boxes. The other index of `out` chooses the box from `b`.", "vi": "Cách này dùng một chỉ số cho cả hai hộp. Chỉ số còn lại của `out` mới chọn hộp trong `b`."}),
]
WHY = {
    "en": "In `{{ a }}` the boxes lie on the {{ 'first' if first else 'second' }} axis, so the {{ 'first' if first else 'second' }} index of `out` chooses from `a`. The other index chooses from `b`.",
    "vi": "Trong `{{ a }}`, các hộp nằm trên trục {{ 'đầu' if first else 'thứ hai' }}, nên chỉ số {{ 'đầu' if first else 'thứ hai' }} của `out` chọn hộp trong `a`. Chỉ số còn lại chọn hộp trong `b`.",
}
HINTS = [
    {"en": "Which axis did `None` make?", "vi": "`None` tạo ra trục nào?"},
]

"""Select the two boxes compared by one entry of the pairwise IoU matrix."""
KIND = "choice"
SECONDS = 20
SEED = "iou/one-pair-in-the-matrix"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    n = int(rng.integers(4, 8))
    i, j = rng.choice(n, 2, replace=False).tolist()
    # which set lies on the first axis changes, so that copying the indices in order is not always right
    first = bool(rng.integers(2))
    keeps, repeats = "[:, None, :]", "[None, :, :]"
    return {"n": n, "i": i, "j": j, "first": first, "a": "a" + (keeps if first else repeats), "b": "b" + (repeats if first else keeps),
            "ia": i if first else j, "ib": j if first else i}


def check(p):
    import numpy as np

    boxes = {"a": np.arange(p["n"])[:, None], "b": np.arange(p["n"])[:, None]}  # each box holds its own index
    of_a, of_b = np.broadcast_arrays(eval(p["a"], boxes), eval(p["b"], boxes))
    at = p["i"], p["j"], 0
    assert (of_a[at], of_b[at]) == (p["ia"], p["ib"])
    assert p["ia"] != p["ib"]


ASK = {
    "en": "`a` and `b` each hold {{ n }} boxes, one per row. Broadcasting `{{ a }}` with `{{ b }}` gives the pairwise overlap scores `out`. Which pair does `out[{{ i }}, {{ j }}]` compare?",
    "vi": "`a` và `b` đều chứa {{ n }} hộp, mỗi hàng một hộp. Dùng broadcasting trên `{{ a }}` và `{{ b }}` để tính bảng điểm chồng lấn `out`. Ô `out[{{ i }}, {{ j }}]` so sánh cặp nào?",
}
RIGHT = "`(a[{{ ia }}], b[{{ ib }}])`"
WRONG = [
    ("`(a[{{ ib }}], b[{{ ia }}])`", {"en": "That swaps the two indices. The boxes of `a` lie along the {{ 'first' if first else 'second' }} axis of `out`.", "vi": "Cách này đổi chỗ hai chỉ số. Các hộp của `a` nằm dọc theo trục {{ 'đầu' if first else 'thứ hai' }} của `out`."}),
    ("`(a[{{ ia }}], b[{{ ia }}])`", {"en": "This uses the index of the box in `a` twice.", "vi": "Cách này dùng chỉ số của hộp trong `a` hai lần."}),
    ("`(a[{{ ib }}], b[{{ ib }}])`", {"en": "This uses the index of the box in `b` twice.", "vi": "Cách này dùng chỉ số của hộp trong `b` hai lần."}),
]
WHY = {
    "en": "In `{{ a }}` the boxes lie on the {{ 'first' if first else 'second' }} axis, so the {{ 'first' if first else 'second' }} index of `out` chooses from `a`. The other index chooses from `b`.",
    "vi": "Trong `{{ a }}`, các hộp nằm trên trục {{ 'đầu' if first else 'thứ hai' }}, nên chỉ số {{ 'đầu' if first else 'thứ hai' }} của `out` chọn hộp trong `a`. Chỉ số còn lại chọn hộp trong `b`.",
}


HINTS = [
    {"en": "Which axis still indexes boxes from `a`?", "vi": "Trục nào vẫn dùng để chọn hộp trong `a`?"},
]

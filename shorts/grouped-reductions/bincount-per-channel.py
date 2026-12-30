"""Pack channel and bin indices into one histogram per channel."""
KIND = "choice"
SECONDS = 25
SEED = "scatter-add/bincount-per-channel"
COMPOSER = "GPT-6.2 Sol"

EXPRESSIONS = ["ch * B + idx", "idx * 3 + ch", "ch + idx"]


def make(rng):
    bins = int(rng.integers(4, 8))
    idx = rng.choice(bins - 1, size=3, replace=False).tolist()
    ch = [0, 1, 0, 2]
    idx = [idx[0], idx[1], idx[0], idx[2]]
    expected = [[0] * bins for _ in range(3)]
    for c, b in zip(ch, idx):
        expected[c][b] += 1
    return {"bins": bins, "ch": ch, "idx": idx, "expected": expected}


def check(p):
    import numpy as np

    scope = {"ch": np.array(p["ch"]), "idx": np.array(p["idx"]), "B": p["bins"]}
    results = [np.bincount(eval(expr, scope), minlength=3 * p["bins"]).reshape(3, p["bins"]).tolist()
               for expr in EXPRESSIONS]
    assert results[0] == p["expected"]
    assert p["expected"] not in results[1:]


ASK = {
    "en": "`ch = {{ ch }}` gives RGB channel indices and `idx = {{ idx }}` gives their bins. There are `B = {{ bins }}` bins per channel. What should `key` be so `np.bincount(key, minlength=3*B).reshape(3, B)` gives one histogram per row?",
    "vi": "`ch = {{ ch }}` chứa chỉ số kênh RGB, còn `idx = {{ idx }}` chứa chỉ số khoảng (bin) tương ứng. Mỗi kênh có `B = {{ bins }}` khoảng. Dùng `key` nào để `np.bincount(key, minlength=3*B).reshape(3, B)` cho mỗi hàng một histogram?",
}
RIGHT = "`key = " + EXPRESSIONS[0] + "`"
WRONG = [
    ("`key = " + EXPRESSIONS[1] + "`", {"en": "This groups by bin first, putting three channels next to each other inside each bin.", "vi": "Cách này gom theo khoảng trước, đặt ba kênh cạnh nhau trong mỗi khoảng."}),
    ("`key = " + EXPRESSIONS[2] + "`", {"en": "Adding the indices can send two different channel–bin pairs to the same place.", "vi": "Cộng hai chỉ số có thể đưa hai cặp kênh và khoảng khác nhau vào cùng một ô."}),
]
WHY = {
    "en": "Each channel owns a block of {{ bins }} counters, and `idx` selects a counter inside that block. The minimum length keeps even the empty counters.",
    "vi": "Mỗi kênh có một khối {{ bins }} bộ đếm, và `idx` chọn một ô trong khối đó. Độ dài tối thiểu giữ cả những ô có số đếm bằng 0.",
}


HINTS = [
    {"en": "The start of each channel's row.", "vi": "Vị trí đầu hàng của mỗi kênh."},
]

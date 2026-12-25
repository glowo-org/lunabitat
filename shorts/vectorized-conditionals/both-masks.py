"""Combine two pixel conditions with elementwise and."""
KIND = "multi"
SECONDS = 20
SEED = "vector-branches/both-masks"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    patterns = [(True, True), (True, True), (True, False), (False, True)]
    order = rng.permutation(len(patterns))
    pairs = [patterns[i] for i in order]
    a = [x for x, _ in pairs]
    b = [y for _, y in pairs]
    right = ["ABCD"[i] for i, (x, y) in enumerate(pairs) if x and y]
    a_only = "ABCD"[pairs.index((True, False))]
    b_only = "ABCD"[pairs.index((False, True))]
    return {"a": a, "b": b, "right": right, "a_only": a_only, "b_only": b_only}


def check(p):
    import numpy as np

    a, b = np.array(p["a"]), np.array(p["b"])
    labels = np.array(list("ABCD"))
    assert labels[np.logical_and(a, b)].tolist() == p["right"]
    assert labels[a & ~b].tolist() == [p["a_only"]]
    assert labels[b & ~a].tolist() == [p["b_only"]]


ASK = {
    "en": "The masks for pixels A, B, C, D are `a = {{ a }}` and `b = {{ b }}`. Which pixels have `True` in `a & b` (both masks true)? Tick all.",
    "vi": "Hai mask theo thứ tự điểm ảnh A, B, C, D là `a = {{ a }}` và `b = {{ b }}`. Điểm nào có `True` trong `a & b` (cả hai mask cùng đúng)? Chọn tất cả.",
}
RIGHT = ["{{ right[0] }}", "{{ right[1] }}"]
WRONG = [
    ("{{ a_only }}", {"en": "For {{ a_only }}, only `a` is true. The `&` needs both.",
                       "vi": "Ở {{ a_only }}, chỉ `a` là `True`. Toán tử `&` cần cả hai cùng đúng."}),
    ("{{ b_only }}", {"en": "For {{ b_only }}, only `b` is true. The `&` needs both.",
                       "vi": "Ở {{ b_only }}, chỉ `b` là `True`. Toán tử `&` cần cả hai cùng đúng."}),
]
WHY = {
    "en": "Only {{ right[0] }} and {{ right[1] }} have two true entries. {{ a_only }} is false in `b` and {{ b_only }} is false in `a`.",
    "vi": "Chỉ {{ right[0] }} và {{ right[1] }} có `True` ở cả hai mask. Điểm {{ a_only }} có `False` trong `b`, còn {{ b_only }} có `False` trong `a`.",
}
HINTS = [
    {"en": "`a` and `b`, one position at a time.", "vi": "`a` và `b`: xét từng vị trí một."},
]

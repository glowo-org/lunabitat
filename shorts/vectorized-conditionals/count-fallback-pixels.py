"""Count entries that reach the fallback of two nested choices."""
KIND = "number"
SECONDS = 20
SEED = "vector-branches/count-fallback-pixels"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    count = int(rng.integers(0, 3))
    pairs = [(True, True), (False, True), (True, False), (True, False)]
    pairs += [(False, False)] * count + [(True, True)] * (2 - count)
    order = rng.permutation(6)
    a = [pairs[i][0] for i in order]
    b = [pairs[i][1] for i in order]
    fallback = [i + 1 for i, (first, second) in enumerate(zip(a, b)) if not first and not second]
    return {"a": a, "b": b, "answer": len(fallback), "fallback": fallback,
            "skip_a": b.count(False), "skip_b": a.count(False)}


def check(p):
    import numpy as np

    chosen = np.where(p["a"], 1, np.where(p["b"], 2, 3))
    assert np.count_nonzero(chosen == 3) == p["answer"]
    assert (np.flatnonzero(chosen == 3) + 1).tolist() == p["fallback"]
    assert len({p["answer"], p["skip_a"], p["skip_b"]}) == 3


ASK = {
    "en": "`a = {{ a }}` and `b = {{ b }}` are masks for the same six pixels. How many 3s does `np.where(a, 1, np.where(b, 2, 3))` return?",
    "vi": "`a = {{ a }}` và `b = {{ b }}` là hai mask cho cùng sáu điểm ảnh. `np.where(a, 1, np.where(b, 2, 3))` trả về bao nhiêu số 3?",
}
ANSWER = "answer"
SLIPS = [
    ("skip_a", {"en": "You counted every false entry of `b`, including entries already given 1 by `a`.",
                "vi": "Bạn đếm mọi ô `False` của `b`, kể cả các ô đã nhận giá trị 1 vì `a` là `True`."}),
    ("skip_b", {"en": "You counted every false entry of `a`, including the entries given 2 by `b`.",
                "vi": "Bạn đếm mọi ô `False` của `a`, kể cả các ô nhận giá trị 2 vì `b` là `True`."}),
]
WHY = {
    "en": "{% if answer %}Both masks are false at {{ 'position' if answer == 1 else 'positions' }} {{ fallback | join(', ') }}, counting from 1. Only there does the result take 3.{% else %}At every position at least one mask is true, so none of the six results takes 3.{% endif %}",
    "vi": "{% if answer %}Cả hai mask đều là `False` ở vị trí {{ fallback | join(', ') }}, đếm từ 1. Chỉ ở đó kết quả mới bằng 3.{% else %}Ở mỗi vị trí đều có ít nhất một mask là `True`, nên cả sáu kết quả đều khác 3.{% endif %}",
}
HINTS = [
    {"en": "When does a pixel fall through to 3?", "vi": "Khi nào một điểm ảnh rơi xuống tới số 3?"},
]

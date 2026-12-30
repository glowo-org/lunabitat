"""Pick a weighted combination that cancels a shared brightness offset."""
KIND = "choice"
SECONDS = 20
SEED = "linear-combination/blend-pixel"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    level = int(rng.choice([20, 30, 40, 50, 60, 80]))
    offset = int(rng.choice([4, 10, 20]))
    pixels = [2 * level, level]
    weights = [[1, -1], [0, 1], [0.5, 0], [1.5, -2]]
    if rng.integers(2):
        pixels.reverse()
        weights = [w[::-1] for w in weights]
    sums = [sum(w) for w in weights]
    good = sums.index(0)
    return {"a": pixels[0], "b": pixels[1], "target": level, "offset": offset, "key": weights[good],
            "wrong": weights[1:], "sums": sums[1:]}


def check(p):
    import numpy as np

    w = np.array([p["key"], *p["wrong"]])
    pixels = np.array([p["a"], p["b"]])
    assert (w @ pixels == p["target"]).all()
    assert (w @ (pixels + p["offset"]) == p["target"]).tolist() == [True, False, False, False]
    assert np.array_equal((w @ (pixels + p["offset"]) - p["target"])[1:], np.array(p["sums"]) * p["offset"])


ASK = {
    "en": "At one pixel, $A = {{ a }}$ and $B = {{ b }}$. Every listed weight pair gives {{ target }} in $aA + bB$. Add {{ offset }} to both input values. Which $(a,b)$ still gives {{ target }}?",
    "vi": "Tại một điểm ảnh, $A = {{ a }}$ và $B = {{ b }}$. Mọi cặp hệ số dưới đây đều cho giá trị {{ target }} trong $aA + bB$. Cộng {{ offset }} vào cả hai giá trị đầu vào. Cặp $(a,b)$ nào vẫn cho {{ target }}?",
}
RIGHT = "$({{ key | join(', ') }})$"
WRONG = [
    ("$({{ wrong[%d] | join(', ') }})$" % i, {
        "en": "These weights sum to {{ sums[%d] }}, so the common shift does not cancel." % i,
        "vi": "Tổng hai hệ số là {{ sums[%d] }}, nên phần tăng chung không triệt tiêu." % i,
    })
    for i in range(3)
]
WHY = {
    "en": "The added part is $ {{ offset }}(a+b)$. With weights {{ key | join(' and ') }}, the sum is zero, so the result stays {{ target }}.",
    "vi": "Phần cộng thêm là $ {{ offset }}(a+b)$. Hai hệ số {{ key | join(' và ') }} có tổng bằng 0, nên kết quả vẫn là {{ target }}.",
}


HINTS = [
    {"en": "Where does the shared increase go?", "vi": "Phần tăng chung đi đâu trong tổ hợp?"},
]

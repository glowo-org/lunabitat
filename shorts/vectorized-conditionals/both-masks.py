"""Combine two pixel thresholds and a glare exception."""
KIND = "choice"
SECONDS = 22
SEED = "vector-branches/both-masks"
COMPOSER = "GPT-6.2 Sol"

from itertools import product


def make(rng):
    low = int(rng.integers(2, 7))
    high = int(rng.integers(2, 7))
    tests = [
        ("(r > %d) & (v > %d) & ~g" % (low, high), lambda a, b, glare: a and b and not glare),
        ("((r > %d) | (v > %d)) & ~g" % (low, high), lambda a, b, glare: (a or b) and not glare),
        ("(r > %d) & ((v > %d) | ~g)" % (low, high), lambda a, b, glare: a and (b or not glare)),
        ("(r > %d) & (v > %d) & g" % (low, high), lambda a, b, glare: a and b and glare),
    ]
    cases = list(product((False, True), repeat=3))
    wanted = {(True, True, False)}
    matching = [i for i, (_, predicate) in enumerate(tests) if {c for c in cases if predicate(*c)} == wanted]
    answer, = matching
    return {"low": low, "high": high, "options": [code for code, _ in tests], "answer": answer}


def check(p):
    import numpy as np

    # One pixel for every combination of the two threshold results and glare.
    r, v, g = np.array(list(product((0, 1), repeat=3))).T
    r, v = r + p["low"], v + p["high"]
    scope = {"r": r, "v": v, "g": g.astype(bool)}
    actual = [np.flatnonzero(eval(code, {}, scope)).tolist() for code in p["options"]]
    assert [indices == [6] for indices in actual] == [i == p["answer"] for i in range(len(actual))]


ASK = {
    "en": "NumPy arrays `r` and `v` hold redness and brightness per pixel. Boolean mask `g` marks glare. Keep pixels with redness over {{ low }} and brightness over {{ high }}, excluding glare. Which mask does that?",
    "vi": "Hai mảng NumPy `r` và `v` chứa độ đỏ và độ sáng của từng điểm ảnh. Mask Boolean `g` đánh dấu vùng loá. Hãy giữ những điểm ảnh có độ đỏ trên {{ low }}, độ sáng trên {{ high }} và không bị loá. Mask nào làm đúng?",
}
RIGHT = "`{{ options[answer] }}`"
WRONG = [
    ("`{{ options[1] }}`", {"en": "That accepts a pixel with only one high score. Both scores must pass.",
                           "vi": "Cách đó nhận cả điểm ảnh chỉ đạt một ngưỡng. Điểm ảnh phải đạt cả hai."}),
    ("`{{ options[2] }}`", {"en": "A red pixel could pass with low brightness, or with glare if it is bright.",
                           "vi": "Điểm đỏ có thể lọt qua dù thiếu sáng, hoặc dù bị loá nếu đủ sáng."}),
    ("`{{ options[3] }}`", {"en": "That requires glare as well as the high scores. Invert the glare mask.",
                           "vi": "Cách đó chỉ giữ điểm bị loá mà đạt cả hai ngưỡng. Cần đảo mask vùng loá."}),
]
WHY = {
    "en": "Use elementwise `&` to enforce both thresholds and `~g` to require that the pixel has no glare.",
    "vi": "Dùng `&` theo từng phần tử để áp cả hai ngưỡng, rồi kết hợp với `~g` để loại những điểm ảnh bị loá.",
}

HINTS = [
    {"en": "A pixel above both thresholds, with glare.", "vi": "Một điểm ảnh vượt cả hai ngưỡng và bị loá."},
]

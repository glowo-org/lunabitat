"""Find when copying the matching minima across rows loses a pair."""
KIND = "choice"
SECONDS = 26
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

CODE = "out = np.zeros((2, 2))\nout[:] = np.minimum(a, b)"


def make(rng):
    lo = int(rng.integers(2, 6))
    cases = [
        ([lo, lo + 2], [lo + 1, lo - 1], "mixed"),
        ([lo, lo], [lo + 1, lo - 1], "repeat"),
        ([lo + 1, lo], [lo, lo - 1], "smaller"),
    ]
    options = []
    for a, b, slip in cases:
        a, b = (a[::-1], b[::-1]) if rng.integers(2) else (a, b)
        options.append({"a": a, "b": b, "slip": slip})
    right, = [v for v in options if len(set(v["a"])) == 2 and max(v["b"]) > min(v["a"])]
    j = right["b"].index(max(right["b"]))
    i = 1 - j
    return {"code": CODE, "right": right, "wrong": [v for v in options if v != right],
            "i": i, "j": j, "want": min(right["a"][i], right["b"][j]),
            "got": min(right["a"][j], right["b"][j])}


def check(p):
    import numpy as np

    for option, fails in [(p["right"], True), *((v, False) for v in p["wrong"])]:
        a, b = np.array(option["a"]), np.array(option["b"])
        scope = {"np": np, "a": a, "b": b}
        exec(p["code"], scope)
        expected = np.minimum(a[:, None], b[None, :])
        assert (not np.array_equal(scope["out"], expected)) == fails
        if fails:
            i, j = p["i"], p["j"]
            assert scope["out"][i, j] == p["got"] != p["want"] == expected[i, j]


ASK = {
    "en": "For 1-D arrays `a` and `b`, `out[i, j]` should be `min(a[i], b[j])`. Which input gives a wrong value?\n\n```python\n{{ code }}\n```",
    "vi": "Với hai mảng một chiều `a` và `b`, ô `out[i, j]` phải bằng `min(a[i], b[j])`. Đầu vào nào cho giá trị sai?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`a={{ right.a }}`, `b={{ right.b }}`"
WRONG = [
    ("`a={{ wrong[0].a }}`, `b={{ wrong[0].b }}`",
     {"en": "Both entries of `a` are equal, so copying the first row gives the right second row too.",
      "vi": "Hai phần tử của `a` bằng nhau, nên chép hàng đầu sang hàng sau vẫn đúng."}),
    ("`a={{ wrong[1].a }}`, `b={{ wrong[1].b }}`",
     {"en": "Every entry of `b` is at most the smallest entry of `a`, so every row should be `b` anyway.",
      "vi": "Mọi phần tử của `b` đều không lớn hơn phần tử nhỏ nhất của `a`, nên hàng nào cũng phải bằng `b`."}),
]
WHY = {
    "en": "`np.minimum(a, b)` pairs entries with the same index, and its one row fills both rows of `out`. So `out[{{ i }}, {{ j }}]` is {{ got }}, but `min(a[{{ i }}], b[{{ j }}])` is {{ want }}.",
    "vi": "`np.minimum(a, b)` chỉ ghép các phần tử cùng chỉ số, rồi một hàng đó được chép vào cả hai hàng của `out`. Vì vậy `out[{{ i }}, {{ j }}]` bằng {{ got }}, trong khi `min(a[{{ i }}], b[{{ j }}])` bằng {{ want }}.",
}
HINTS = [
    {"en": "What shape is `np.minimum(a, b)`?", "vi": "`np.minimum(a, b)` có kích thước thế nào?"},
    {"en": "`out` gets two equal rows. Should it?", "vi": "`out` nhận hai hàng giống hệt nhau. Có nên như vậy không?"},
]

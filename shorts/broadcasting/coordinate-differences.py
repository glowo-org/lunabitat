"""The shape of all coordinate differences between two sets of boxes."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n, m = rng.choice([2, 3, 5, 6, 7], 2, replace=False).tolist()
    a, b = (n, 1, 4), (1, m, 4)
    shape = tuple(max(x, y) for x, y in zip(a, b))
    return {"a": a, "b": b, "shape": shape, "swapped": (m, n, 4), "dropped": (n, m), "extra": (n, m, 4, 4)}


def check(p):
    import numpy as np

    shape = (np.zeros(p["a"]) - np.zeros(p["b"])).shape
    assert shape == tuple(p["shape"])
    assert all(shape != tuple(p[name]) for name in ("swapped", "dropped", "extra"))


ASK = {
    "en": "In a box comparison, `a` has shape `({{ a | join(', ') }})` and `b` has shape `({{ b | join(', ') }})`. What is the shape of `a - b`?",
    "vi": "Khi so sánh các hộp, `a` có kích thước `({{ a | join(', ') }})` và `b` có kích thước `({{ b | join(', ') }})`. Mảng `a - b` có kích thước nào?",
}
RIGHT = "`({{ shape | join(', ') }})`"
WRONG = [
    ("`({{ swapped | join(', ') }})`", {"en": "That swaps the first two axes. Only `a` has more than one entry on the first axis.", "vi": "Cách này đổi chỗ hai trục đầu. Chỉ `a` có nhiều hơn một phần tử trên trục đầu."}),
    ("`({{ dropped | join(', ') }})`", {"en": "There is still a difference for each of the four coordinates, so the last axis stays.", "vi": "Mỗi toạ độ trong bốn toạ độ vẫn cho một hiệu, nên trục cuối còn nguyên."}),
    ("`({{ extra | join(', ') }})`", {"en": "The four coordinates match one by one. They do not form another set of pairs.", "vi": "Bốn toạ độ được ghép tương ứng từng cặp, không ghép mọi toạ độ với nhau."}),
]
WHY = {
    "en": "The first axis grows to {{ a[0] }} and the second to {{ b[1] }}. The last stays at 4 because both arrays already have four coordinates there.",
    "vi": "Trục đầu được kéo dài thành {{ a[0] }}, trục thứ hai thành {{ b[1] }}. Trục cuối vẫn là 4 vì cả hai mảng đều có bốn toạ độ trên trục này.",
}
HINTS = [
    {"en": "Line the two shapes up, axis by axis.", "vi": "Đặt hai kích thước thẳng hàng, so từng trục."},
    {"en": "What happens to an axis of length 1?", "vi": "Trục dài 1 thì được xử lý thế nào?"},
]

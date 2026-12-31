"""Find the coordinate axis of a pairwise broadcast."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

EXPRESSIONS = [
    ("a.T[:, :, None]", "b.T[:, None, :]"),
    ("a[:, :, None]", "b.T[None, :, :]"),
    ("a[:, None, :]", "b[None, :, :]"),
]


def make(rng):
    axis = int(rng.integers(3))
    n, m = rng.choice([3, 4, 5], size=2, replace=False).tolist()
    a, b = EXPRESSIONS[axis]
    return {"n": n, "m": m, "a": a, "b": b, "axis": axis,
            "wrong": [i for i in range(3) if i != axis]}


def check(p):
    import numpy as np

    rng = np.random.default_rng(5)
    a, b = rng.integers(0, 10, (p["n"], 4)), rng.integers(0, 10, (p["m"], 4))
    d = np.abs(eval(p["a"], {"a": a}) - eval(p["b"], {"b": b}))
    expected = np.array([[max(abs(x - y)) for y in b] for x in a])
    assert [i for i in range(3) if np.array_equal(d.max(axis=i), expected)] == [p["axis"]]


ASK = {
    "en": "`a` and `b` hold {{ n }} and {{ m }} boxes, one row of four coordinates per box. Let `d = abs({{ a }} - {{ b }})`. Which axis should `d.max` use for the largest coordinate gap in each pair?",
    "vi": "`a` và `b` lần lượt chứa {{ n }} và {{ m }} hộp, mỗi hộp là một hàng có bốn tọa độ. Đặt `d = abs({{ a }} - {{ b }})`. Lấy `d.max` theo trục nào để có chênh lệch tọa độ lớn nhất của từng cặp?",
}
RIGHT = "`axis={{ axis }}`"
WRONG = [
    ("`axis={{ wrong[0] }}`", {"en": "This combines different boxes in `a`.", "vi": "Trục này gộp các hộp khác nhau trong `a`."}),
    ("`axis={{ wrong[1] }}`", {"en": "This combines different boxes in `b`.", "vi": "Trục này gộp các hộp khác nhau trong `b`."}),
]
WHY = {
    "en": "The existing coordinate axis meets the coordinate axis from the other array at axis {{ axis }}. The two other axes index boxes.",
    "vi": "Hai trục tọa độ ban đầu gặp nhau ở trục {{ axis }}. Hai trục còn lại dùng để chọn hộp.",
}


HINTS = [
    {"en": "The coordinate axis before and after indexing.", "vi": "Trục tọa độ trước và sau khi lấy chỉ số."},
]

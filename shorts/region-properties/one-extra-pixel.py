"""Choose two coordinates of the tight box enclosing two merged labels."""
KIND = "multi"
SECONDS = 20
SEED = "region-stats/one-extra-pixel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    x, y = rng.integers(0, 5, size=2).tolist()
    a, b = [x, y + 1, x + 2, y + 4], [x + 1, y, x + 3, y + 3]
    if rng.integers(2):
        a, b = [a[0], b[1], a[2], b[3]], [b[0], a[1], b[2], a[3]]
    if rng.integers(2):
        a, b = b, a
    bounds = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
    i, j = rng.choice(4, size=2, replace=False).tolist()
    return {"a": a, "b": b, "i": i, "j": j, "bounds": bounds,
            "names": ["x_0", "y_0", "x_1", "y_1"], "other_i": a[i] + b[i] - bounds[i],
            "other_j": a[j] + b[j] - bounds[j]}


def check(p):
    import numpy as np

    mask = np.zeros((10, 10), dtype=bool)
    for x0, y0, x1, y1 in (p["a"], p["b"]):
        mask[y0:y1 + 1, x0:x1 + 1] = True
    y, x = np.nonzero(mask)
    assert [x.min(), y.min(), x.max(), y.max()] == p["bounds"]
    for name in ("i", "j"):
        assert p["other_" + name] != p["bounds"][p[name]]


ASK = {
    "en": "Merge two regions whose tight boxes are $[{{ a | join(', ') }}]$ and $[{{ b | join(', ') }}]$. Which two statements about their new tight box are true? Use inclusive $[x_0,y_0,x_1,y_1]$.",
    "vi": "Gộp hai vùng có hộp bao sát $[{{ a | join(', ') }}]$ và $[{{ b | join(', ') }}]$. Hai nhận xét nào về hộp bao sát mới là đúng? Dùng $[x_0,y_0,x_1,y_1]$, tính cả hai đầu.",
}
RIGHT = ["${{ names[i] }}={{ bounds[i] }}$", "${{ names[j] }}={{ bounds[j] }}$"]
WRONG = [
    ("${{ names[i] }}={{ other_i }}$", {"en": "This edge would cut into one of the two regions.", "vi": "Biên này sẽ cắt mất một phần của một trong hai vùng."}),
    ("${{ names[j] }}={{ other_j }}$", {"en": "This edge would cut into one of the two regions.", "vi": "Biên này sẽ cắt mất một phần của một trong hai vùng."}),
]
WHY = {
    "en": "The outer edges are the smaller starting coordinates and the larger ending coordinates. The box is $[{{ bounds | join(', ') }}]$.",
    "vi": "Lấy tọa độ bắt đầu nhỏ hơn và tọa độ kết thúc lớn hơn trên mỗi trục. Hộp bao là $[{{ bounds | join(', ') }}]$.",
}
HINTS = [
    {"en": "Which edge encloses both regions?", "vi": "Biên nào bao được cả hai vùng?"},
]

"""The matrix that undoes a rotation."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 8


def make(rng):
    c, s = [("0.6", "0.8"), ("0.8", "0.6"), ("0.96", "0.28"), ("0.28", "0.96")][int(rng.integers(4))]
    left = bool(rng.integers(2))
    neg = lambda v: v[1:] if v[0] == "-" else "-" + v  # noqa: E731
    t = s if left else neg(s)
    return {"R": [[c, neg(t)], [t, c]], "undo": [[c, t], [neg(t), c]],
            "wrong": [[[neg(c), t], [neg(t), neg(c)]], [[t, c], [c, neg(t)]], [[c, neg(t)], [neg(t), c]]]}


def check(p):
    import numpy as np

    R = np.array(p["R"], float)
    hits = [np.allclose(np.array(M, float) @ R, np.eye(2)) for M in [p["undo"], *p["wrong"]]]
    assert hits == [True, False, False, False]


ASK = {
    "en": r"An image was turned by $R = {{ R | tex }}$. Which matrix turns it back?",
    "vi": r"Một ảnh đã bị quay bởi $R = {{ R | tex }}$. Ma trận nào quay nó trở lại?",
}
RIGHT = "${{ undo | tex }}$"
WRONG = [
    ("${{ wrong[0] | tex }}$", {"en": "That is $-R$: the same turn plus a half turn.", "vi": "Đó là $-R$: cùng phép quay đó, cộng thêm nửa vòng."}),
    ("${{ wrong[1] | tex }}$", {"en": "That one flips the image.", "vi": "Ma trận này lật ảnh."}),
    ("${{ wrong[2] | tex }}$", {"en": "Both off-diagonal entries must change sign, not one.", "vi": "Cả hai phần tử ngoài đường chéo phải đổi dấu, không phải chỉ một."}),
]
WHY = {
    "en": "Turning back is turning by the opposite angle: the cosine stays, the sine changes sign. For a rotation that is simply the transpose, $R^\\top$.",
    "vi": "Quay trở lại là quay góc ngược lại: cosin giữ nguyên, sin đổi dấu. Với phép quay, đó chính là ma trận chuyển vị $R^\\top$.",
}
HINTS = [
    {"en": "Turning back means the same angle the other way. What happens to the cosine and to the sine of an angle when its sign changes?", "vi": "Quay trở lại là quay đúng góc đó theo chiều ngược lại. Khi một góc đổi dấu thì cosin và sin của nó thế nào?"},
    {"en": "In $R$ the cosine stands on the diagonal, twice. The sine stands in the two other places, once with a minus.", "vi": "Trong $R$, cosin nằm ở hai chỗ trên đường chéo. Sin nằm ở hai chỗ còn lại, một chỗ có dấu trừ."},
]

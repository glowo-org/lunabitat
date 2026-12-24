"""Ax as one cosine per row: which row of A points most like x."""
KIND = "choice"
SECONDS = 20
ALSO = ["matrix-vector"]
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    best = float(rng.choice([0.5, 0.6, 0.7]))
    against = float(rng.choice([-0.8, -0.9]))
    small = float(rng.choice([0.2, 0.3, 0.4]))
    rows = [int(v) + 1 for v in rng.permutation(4)]  # where the best, the opposite, the zero and the small one stand
    y = [0.0] * 4
    for r, v in zip(rows, (best, against, 0.0, small)):
        y[r - 1] = v
    return {"y": y, "rows": rows, "against": against, "small": small, "best": best}


def check(p):
    import numpy as np

    # four rows of length 1 that give these entries, and their angles to x
    rng = np.random.default_rng(3)
    x = np.array([2.0, 1, -2, 4]) / 5
    A = []
    for v in p["y"]:
        side = rng.normal(size=4)
        side -= (side @ x) * x
        A.append(v * x + np.sqrt(1 - v * v) * side / np.linalg.norm(side))
    A = np.array(A)
    assert np.allclose(np.linalg.norm(A, axis=1), 1) and np.allclose(A @ x, p["y"])
    assert np.arccos(A @ x).argmin() + 1 == p["rows"][0]


ASK = {
    "en": r"The matrix $A$ has four rows. Each row is a vector of length 1, and $x$ has length 1 too. $Ax = {{ y | tex }}$. Which row makes the smallest angle with $x$?",
    "vi": r"Ma trận $A$ có bốn hàng. Mỗi hàng là một vectơ có độ dài 1, và $x$ cũng có độ dài 1. $Ax = {{ y | tex }}$. Hàng nào tạo với $x$ góc nhỏ nhất?",
}
RIGHT = {"en": "row {{ rows[0] }}", "vi": "hàng {{ rows[0] }}"}
WRONG = [
    ({"en": "row {{ rows[1] }}", "vi": "hàng {{ rows[1] }}"}, {"en": "The minus sign counts: ${{ against | num }}$ means an angle far above $90^\\circ$.", "vi": "Dấu trừ có ý nghĩa: ${{ against | num }}$ cho biết góc lớn hơn $90^\\circ$ nhiều."}),
    ({"en": "row {{ rows[2] }}", "vi": "hàng {{ rows[2] }}"}, {"en": "0 is not a distance or an angle here. It is the cosine, so this row is at a right angle to $x$.", "vi": "Số 0 ở đây không phải khoảng cách hay góc. Nó là cosin, nên hàng này vuông góc với $x$."}),
    ({"en": "row {{ rows[3] }}", "vi": "hàng {{ rows[3] }}"}, {"en": "The cosine of this row is only {{ small | num }}. A smaller cosine means a larger angle.", "vi": "Cosin của hàng này chỉ là {{ small | num }}. Cosin nhỏ hơn nghĩa là góc lớn hơn."}),
]
WHY = {
    "en": "Each entry of $Ax$ is the dot product of one row with $x$: their two lengths times the cosine of the angle. Both lengths are 1, so the entry is the cosine. The largest cosine, {{ best | num }}, belongs to the smallest angle.",
    "vi": "Mỗi phần tử của $Ax$ là tích vô hướng của một hàng với $x$, tức là hai độ dài nhân với cosin của góc. Cả hai độ dài đều bằng 1, nên phần tử đó chính là cosin. Cosin lớn nhất, {{ best | num }}, ứng với góc nhỏ nhất.",
}
HINTS = [
    {"en": "What does each entry of $Ax$ tell you about one row and $x$?",
     "vi": "Mỗi phần tử của $Ax$ cho bạn biết gì về một hàng và $x$?"},
    {"en": "All lengths are 1, so each entry is the cosine of one row's angle with $x$. Which cosine means the smallest angle?",
     "vi": "Mọi độ dài đều bằng 1, nên mỗi phần tử là cosin của góc giữa một hàng và $x$. Cosin nào ứng với góc nhỏ nhất?"},
]

"""The matrix that projects every vector of the plane onto one direction."""
KIND = "choice"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "GPT-6.2 Sol"
COUNT = 10


def make(rng):
    d = [[1, 1], [1, 2], [2, 1], [1, 3], [3, 1]][int(rng.integers(5))]
    d = [d[0], int(rng.choice([-1, 1])) * d[1]]
    dd = d[0] ** 2 + d[1] ** 2
    onto = [[a * b / dd for b in d] for a in d]
    same = lambda i, j: 1 if i == j else 0  # noqa: E731
    build = lambda f: [[round(f(i, j), 2) + 0.0 for j in (0, 1)] for i in (0, 1)]  # noqa: E731
    return {"d": d, "dd": dd, "onto": build(lambda i, j: onto[i][j]), "rest": build(lambda i, j: same(i, j) - onto[i][j]),
            "mirror": build(lambda i, j: 2 * onto[i][j] - same(i, j)),
            "tilted": build(lambda i, j: onto[i][j] + (0.2 if i == j == 0 else -0.2 if i == j == 1 else 0)),
            "first": [round(d[0] * x / dd, 2) + 0.0 for x in d]}


def check(p):
    import numpy as np

    # a projection keeps d and sends what is at a right angle to d to zero
    d, side = np.array(p["d"]), np.array([-p["d"][1], p["d"][0]])
    fits = lambda M: np.allclose(np.array(M) @ d, d) and np.allclose(np.array(M) @ side, 0)  # noqa: E731
    assert [bool(fits(p[k])) for k in ("onto", "rest", "mirror", "tilted")] == [True, False, False, False]


ASK = {
    "en": "Which matrix projects onto the line along $d = ({{ d | join(', ') }})$? Its columns are the orthogonal projections of $(1,0)$ and $(0,1)$.",
    "vi": "Ma trận nào chiếu vuông góc lên đường thẳng qua gốc theo hướng $d = ({{ d | join(', ') }})$? Hai cột lần lượt là hình chiếu của $(1,0)$ và $(0,1)$.",
}
RIGHT = "${{ onto | tex }}$"
WRONG = [
    ("${{ rest | tex }}$", {"en": "This one sends $d$ to zero. It gives the rest $v - p$, not the projection $p$.", "vi": "Ma trận này đưa $d$ về 0. Nó cho phần còn lại $v - p$, không phải hình chiếu $p$."}),
    ("${{ mirror | tex }}$", {"en": "This one gives the mirror image $2p - v$: its columns are as long as $(1, 0)$ and $(0, 1)$. A projection makes them shorter.", "vi": "Ma trận này cho ảnh đối xứng $2p - v$: hai cột của nó vẫn dài như $(1, 0)$ và $(0, 1)$. Hình chiếu thì làm chúng ngắn đi."}),
    ("${{ tilted | tex }}$", {"en": "Its columns do not both point along $d$. An orthogonal projection onto this line must land on it.", "vi": "Có cột không cùng phương với $d$. Hình chiếu vuông góc lên đường thẳng này phải nằm trên chính đường đó."}),
]
WHY = {
    "en": "The columns show where $(1, 0)$ and $(0, 1)$ land. The projection of $(1, 0)$ is $\\tfrac{ {{ d[0] }} }{ {{ dd }} }\\,d = ({{ first[0] | num }}, {{ first[1] | num }})$. That is the first column.",
    "vi": "Các cột cho biết $(1, 0)$ và $(0, 1)$ rơi vào đâu. Hình chiếu của $(1, 0)$ là $\\tfrac{ {{ d[0] }} }{ {{ dd }} }\\,d = ({{ first[0] | num }}, {{ first[1] | num }})$. Đó là cột thứ nhất.",
}


HINTS = [
    {"en": "Project the horizontal unit vector first.", "vi": "Thử chiếu vectơ đơn vị nằm ngang trước."},
]

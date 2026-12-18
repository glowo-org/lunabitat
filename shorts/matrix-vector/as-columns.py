"""A matrix times a vector, read as a walk along its columns."""
from shorts import mix

KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        A = [[int(v) for v in r] for r in rng.integers(-3, 5, (2, 2))]
        x = [int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3], 2, replace=False)]
        v = lambda t: r"\begin{bmatrix} " + f"{t[0]} \\\\ {t[1]}" + r" \end{bmatrix}"  # noqa: E731
        cols, rows = [[A[0][j], A[1][j]] for j in (0, 1)], A
        ways = [(x, cols), (x, rows), (x[::-1], cols), ([1, 1], cols)]
        out = [[w[0] * a + w[1] * b for a, b in zip(*vs)] for w, vs in ways]
        if len({tuple(o) for o in out}) == 4 and A[0][1] != A[1][0]:
            return {"A": A, "x": x, "out": out, "texts": [mix((w[0], v(vs[0])), (w[1], v(vs[1]))) for w, vs in ways]}


def check(p):
    y = [sum(a * b for a, b in zip(r, p["x"])) for r in p["A"]]
    assert [o == y for o in p["out"]] == [True, False, False, False]


ASK = {
    "en": r"Which of these is ${{ A | tex }}{{ x | tex }}$?",
    "vi": r"Biểu thức nào bằng ${{ A | tex }}{{ x | tex }}$?",
}
RIGHT = "${{ texts[0] }}$"
WRONG = [
    ("${{ texts[1] }}$", {"en": "Those are the rows of $A$. The walk goes along its columns.", "vi": "Đó là các hàng của $A$. Đường đi dọc theo các cột."}),
    ("${{ texts[2] }}$", {"en": "The entries of $x$ changed places.", "vi": "Các phần tử của $x$ bị đổi chỗ."}),
    ("${{ texts[3] }}$", {"en": "$x$ is missing: it says how far to walk along each column.", "vi": "Thiếu $x$: nó cho biết phải đi bao xa dọc theo mỗi cột."}),
]
WHY = {
    "en": "$Ax = x_1 a_1 + x_2 a_2$: the first entry of $x$ goes with the first column, the second with the second.",
    "vi": "$Ax = x_1 a_1 + x_2 a_2$: phần tử thứ nhất của $x$ đi với cột thứ nhất, phần tử thứ hai đi với cột thứ hai.",
}

"""The two ways to read a matrix times a vector: a walk along columns, and rows meeting x."""
from shorts import mix

KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        A = [[int(v) for v in r] for r in rng.integers(-3, 5, (2, 2))]
        x = [int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3], 2, replace=False)]
        col = lambda t: r"\begin{bmatrix} " + f"{t[0]} \\\\ {t[1]}" + r" \end{bmatrix}"  # noqa: E731
        sign = lambda v: f"({v})" if v < 0 else str(v)  # noqa: E731
        cols, rows = [[A[0][j], A[1][j]] for j in (0, 1)], A
        ways = [(x, cols), (x, rows), (x[::-1], cols), ([1, 1], cols)]
        out = [[w[0] * a + w[1] * b for a, b in zip(*vs)] for w, vs in ways]
        if len({tuple(o) for o in out}) == 4 and A[0][1] != A[1][0]:
            texts = [mix((w[0], col(vs[0])), (w[1], col(vs[1]))) for w, vs in ways]
            entries = col([" + ".join(f"{sign(a)} \\cdot {sign(b)}" for a, b in zip(r, x)) for r in A])
            turned = col([" + ".join(f"{sign(a)} \\cdot {sign(b)}" for a, b in zip(c, x)) for c in cols])
            return {"A": A, "x": x, "out": out, "texts": texts, "entries": entries, "turned": turned}


def check(p):
    y = [sum(a * b for a, b in zip(r, p["x"])) for r in p["A"]]
    assert [o == y for o in p["out"]] == [True, False, False, False]


ASK = {
    "en": r"Which of these equal ${{ A | tex }}{{ x | tex }}$? Tick all.",
    "vi": r"Những biểu thức nào bằng ${{ A | tex }}{{ x | tex }}$? Chọn tất cả.",
}
RIGHT = ["${{ texts[0] }}$", "${{ entries }}$"]
WRONG = [
    ("${{ texts[1] }}$", {"en": "One of them walks along the rows of $A$. The walk goes along its columns.", "vi": "Có một biểu thức đi dọc theo các hàng của $A$. Đường đi dọc theo các cột."}),
    ("${{ texts[2] }}$", {"en": "In one of them the entries of $x$ changed places.", "vi": "Có một biểu thức mà các phần tử của $x$ bị đổi chỗ."}),
    ("${{ turned }}$", {"en": "One of them lets the columns of $A$ meet $x$. It is the rows that meet $x$.", "vi": "Có một biểu thức cho các cột của $A$ gặp $x$. Phải là các hàng gặp $x$."}),
]
WHY = {
    "en": "Two ways to read the same product: a walk along the columns, $x_1 a_1 + x_2 a_2$, or each row of $A$ meeting $x$.",
    "vi": "Hai cách đọc cùng một phép nhân: đi dọc theo các cột, $x_1 a_1 + x_2 a_2$, hoặc từng hàng của $A$ gặp $x$.",
}
HINTS = [
    {"en": "There are two kinds of options: some mix two vectors, others work out each entry. In each one, do the numbers come from rows or from columns of $A$?", "vi": "Có hai kiểu biểu thức: kiểu trộn hai vectơ, và kiểu tính từng phần tử. Trong mỗi biểu thức, các số được lấy theo hàng hay theo cột của $A$?"},
    {"en": "A mix takes the columns of $A$, with the first entry of $x$ on the first column. A single entry takes one row of $A$ and the whole $x$.", "vi": "Kiểu trộn lấy các cột của $A$, phần tử thứ nhất của $x$ đi với cột thứ nhất. Kiểu tính từng phần tử lấy một hàng của $A$ và cả $x$."},
]

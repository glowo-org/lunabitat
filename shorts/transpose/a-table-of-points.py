"""The one product that moves a whole table of points."""
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10

ROWS = ["P @ M.T", "P @ M", "M @ P", "M @ P.T"]
COLUMNS = ["M @ P", "M.T @ P", "P @ M.T", "P.T @ M.T"]


def make(rng):
    rows, n = bool(rng.integers(2)), int(rng.choice([50, 100, 200, 400, 500, 1000]))
    return {"rows": rows, "n": n, "lines": ROWS if rows else COLUMNS}


def check(p):
    import numpy as np

    rng = np.random.default_rng(4)
    M, points = rng.integers(-4, 5, (2, 2)), rng.integers(-9, 10, (p["n"], 2))
    want = np.array([[M[0] @ q, M[1] @ q] for q in points])  # one point after the other
    P, want = (points, want) if p["rows"] else (points.T, want.T)

    def right(line):
        try:
            return np.array_equal(eval(line, {"P": P, "M": M}), want)
        except ValueError:
            return False

    assert [right(line) for line in p["lines"]] == [True, False, False, False]


ASK = {
    "en": "A map sends a point $p$, written as a column, to $Mp$. The table `P` has {{ n }} {% if rows %}rows, one point $(x, y)$ per row{% else %}columns, one point $(x, y)$ per column{% endif %}. Which line moves all the points and keeps this layout?",
    "vi": "Một ánh xạ đưa điểm $p$, viết thành cột, tới $Mp$. Bảng `P` có {{ n }} {% if rows %}hàng, mỗi hàng một điểm $(x, y)${% else %}cột, mỗi cột một điểm $(x, y)${% endif %}. Dòng nào đưa mọi điểm qua ánh xạ mà vẫn giữ cách xếp này?",
}
RIGHT = "`{{ lines[0] }}`"
WRONG = [
    ("`{{ lines[1] }}`", {"en": "This runs, and the shape is right. But every point goes through $M^\\top$, which is a different map.", "vi": "Dòng này chạy được và kích thước cũng đúng. Nhưng mọi điểm lại đi qua $M^\\top$, một ánh xạ khác."}),
    ("`{{ lines[2] }}`", {"en": "This does not run: {% if rows %}a row of `M` has 2 entries, a column of `P` has {{ n }}{% else %}a row of `P` has {{ n }} entries, a column of `M.T` has 2{% endif %}.", "vi": "Dòng này không chạy: {% if rows %}một hàng của `M` có 2 phần tử, một cột của `P` có {{ n }}{% else %}một hàng của `P` có {{ n }} phần tử, một cột của `M.T` có 2{% endif %}."}),
    ("`{{ lines[3] }}`", {"en": "The points are right, but the table is transposed: now there is one point per {% if rows %}column{% else %}row{% endif %}.", "vi": "Các điểm thì đúng, nhưng bảng bị chuyển vị: giờ mỗi {% if rows %}cột{% else %}hàng{% endif %} là một điểm."}),
]
WHY = {
    "en": "{% if rows %}Each row of the table is $p^\\top$, and $(Mp)^\\top = p^\\top M^\\top$. So the matrix goes to the right of the table, transposed.{% else %}Each column of the table is a point $p$, and column by column the product gives $Mp$. Nothing has to be transposed.{% endif %}",
    "vi": "{% if rows %}Mỗi hàng của bảng là $p^\\top$, và $(Mp)^\\top = p^\\top M^\\top$. Vậy ma trận đứng bên phải bảng, ở dạng chuyển vị.{% else %}Mỗi cột của bảng là một điểm $p$, và tích cho ra $Mp$ theo từng cột. Không phải chuyển vị gì cả.{% endif %}",
}
HINTS = [
    {"en": "{% if rows %}The map wants a column, but each point here is a row. How is that row related to $p$?{% else %}How is one point written in this table: the way $Mp$ expects it, or turned over?{% endif %}",
     "vi": "{% if rows %}Ánh xạ cần một cột, còn mỗi điểm ở đây là một hàng. Hàng đó liên hệ thế nào với $p$?{% else %}Trong bảng này, một điểm được viết đúng như $Mp$ cần, hay bị xoay ngang thành hàng?{% endif %}"},
    {"en": "{% if rows %}A row of `P` is $p^\\top$. Transpose $Mp$ to see what must be done to that row.{% else %}In a matrix product, each column of the right factor is multiplied by the left factor, on its own.{% endif %}",
     "vi": "{% if rows %}Một hàng của `P` là $p^\\top$. Chuyển vị $Mp$ để thấy phải làm gì với hàng đó.{% else %}Trong một tích ma trận, mỗi cột của thừa số bên phải được nhân riêng với thừa số bên trái.{% endif %}"},
]

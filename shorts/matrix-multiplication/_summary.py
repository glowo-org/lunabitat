"""matrix-product, in short: what See why opens, with one shape through both orders of two maps."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Product of two matrices", "vi": "Tích của hai ma trận"}
ALSO = ["matrix multiplication", "matrix-matrix product", "np.matmul", "composition of linear maps"]

TEXT = {
    "en": r"""The product $AB$ is one matrix for two maps, first $B$, then $A$: $(AB)x = A(Bx)$. The matrix beside the vector acts first.

![The same F, stretched sideways by $S$ and turned by $R$, in both orders.](figure:orders)

- **Entry** in row $i$, column $j$: row $i$ of $A$ times column $j$ of $B$. Sizes must fit: ${(m \times n)(n \times k)}$ gives $m \times k$.
- **Column** $j$: $A$ times column $j$ of $B$, a [mix of the columns](concept:matrix-vector-product) of $A$.
- Brackets may move, factors may not: usually $AB \ne BA$. For one $x$, $A(Bx)$ is usually cheaper than $(AB)x$.""",
    "vi": r"""Tích $AB$ là một ma trận thay cho hai ánh xạ, $B$ trước, rồi $A$: $(AB)x = A(Bx)$. Ma trận đứng sát vectơ tác động trước.

![Cùng một chữ F, được $S$ kéo giãn theo chiều ngang và được $R$ quay, theo cả hai thứ tự.](figure:orders)

- **Phần tử** ở hàng $i$, cột $j$: hàng $i$ của $A$ nhân với cột $j$ của $B$. Vì vậy kích thước phải khớp: ${(m \times n)(n \times k)}$ cho ra $m \times k$.
- **Cột** $j$: $A$ nhân với cột $j$ của $B$, tức là một [tổ hợp các cột](concept:matrix-vector-product) của $A$.
- Dấu ngoặc dời được, thừa số thì không đổi chỗ được: nói chung $AB \ne BA$. Với một $x$, $A(Bx)$ thường tốn ít phép tính hơn $(AB)x$.""",
}

F = [(0, 0), (0.4, 0), (0.4, 0.8), (1, 0.8), (1, 1.2), (0.4, 1.2), (0.4, 1.6), (1.3, 1.6), (1.3, 2), (0, 2)]
MAPS = {"S": [[2, 0], [0, 1]], "R": [[0, -1], [1, 0]]}  # twice as wide; a quarter turn, y up


def figures(p, lang):
    """Two rows, one for each order: the F, after the first map, after both."""
    unit, floor = 22, (84, 184)  # pixels to a unit; where the x axis of each row is
    f = canvas(350, 212)
    for y, steps in zip(floor, ("SR", "RS")):
        shape, name = F, "x"
        for k, (left, right) in enumerate(((8, 58), (106, 184), (232, 342))):  # the room of each picture
            if k:
                M = MAPS[steps[k - 1]]
                shape = [(M[0][0] * a + M[0][1] * b, M[1][0] * a + M[1][1] * b) for a, b in shape]
                name = steps[k - 1] + name
                f.arrow((left - 38, y - 24), (left - 10, y - 24), "gray", width=1.8)
                f.label((left - 24, y - 36), steps[k - 1], "ink")
            xs = [a for a, _ in shape]
            origin = (left + right) / 2 - unit * (min(xs) + max(xs)) / 2
            f.segment((left, y), (right, y), "light", width=1.2)
            f.segment((origin, y + 6), (origin, y - 64), "light", width=1.2)
            f.polygon([(origin + unit * a, y - unit * b) for a, b in shape], ("gray", "blue", "green")[k], opacity=0.25)
            f.label(((left + right) / 2, y + 16), name, "ink")
    return {"orders": f}

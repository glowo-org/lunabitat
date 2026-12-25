"""rank-nullspace: the pivots count what is independent, the columns without one what is free, and both how many solutions."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Rank and null space", "vi": "Hạng và không gian null (rank, null space)"}
ALSO = ["null space", "matrix rank", "kernel of a matrix", "free variable", "number of solutions", "rank-nullity theorem",
        "np.linalg.matrix_rank"]

TEXT = {
    "en": r"""The **rank** $r$ of a matrix is how many of its rows are [independent](concept:basis-and-dimension): the rest are combinations of those. Columns give the same number. The **null space** is every $x$ with $Ax = 0$.

[Elimination](concept:gaussian-elimination) finds both: $r$ is the number of pivots. A column with only zeros left, from the current row down, gets none: go on to the next column in the same row.

![Row 3 is row 1 plus row 2, so it ends as zeros. Two pivots (blue): the rank is 2. Column 2 has none (orange).](figure:pivots)

An unknown whose column has no pivot is **free**: it takes any value, the rows give the others. Here $x = x_2 \, (-2, 1, 0)$, a line. With $n$ columns, the null space has dimension $n - r$.

**Solutions of $Ax = b$**, with $b$ going along:

- **none**, if a row ends as $0 = 5$, say;
- otherwise **one**, if $r = n$;
- otherwise **a family**: one solution plus any vector of the null space.

**The trap.** Three equations for three unknowns do not promise one solution: count pivots.""",
    "vi": r"""**Hạng (rank)** $r$ của một ma trận là số hàng [độc lập (independent)](concept:basis-and-dimension) của nó: các hàng còn lại đều là tổ hợp của những hàng đó. Đếm theo cột cũng ra cùng một số. **Không gian null (null space)** gồm mọi $x$ có $Ax = 0$.

[Phép khử](concept:gaussian-elimination) tìm được cả hai: $r$ là số phần tử trụ (pivot). Cột nào chỉ còn số 0, tính từ hàng đang xét trở xuống, thì không có phần tử trụ: chuyển sang cột kế tiếp, vẫn ở hàng đó.

![Hàng 3 là hàng 1 cộng hàng 2, nên cuối cùng chỉ còn số 0. Có hai phần tử trụ (xanh dương): hạng bằng 2. Cột 2 không có (cam).](figure:pivots)

Ẩn ứng với cột không có phần tử trụ là **biến tự do (free variable)**: nó nhận giá trị nào cũng được, và các hàng cho ra những ẩn còn lại. Ở đây $x = x_2 \, (-2, 1, 0)$, một đường thẳng. Với $n$ cột, không gian null có số chiều $n - r$.

**Nghiệm của $Ax = b$**, khi $b$ cũng đi qua phép khử:

- **vô nghiệm**, nếu có hàng trở thành, chẳng hạn, $0 = 5$;
- nếu không, **đúng một nghiệm** khi $r = n$;
- còn lại là **cả một họ nghiệm**: một nghiệm cộng với một vectơ bất kỳ của không gian null.

**Chỗ dễ sai.** Ba phương trình cho ba ẩn chưa chắc có đúng một nghiệm: hãy đếm phần tử trụ.""",
}


def figures(p, lang):
    """The example before and after elimination: the pivots, and the column without one."""
    f = canvas(330, 146)
    y, cell = 36, 32
    heads = ["x_1", "x_2", "x_3"]
    f.matrix([[1, 2, 1], [2, 4, 3], [3, 6, 4]], at=(16, y), cell=cell, heads=heads)
    f.arrow((130, y + 1.5 * cell), (192, y + 1.5 * cell), "gray", width=1.8)
    f.matrix([[1, 2, 1], [0, 0, 1], [0, 0, 0]], at=(212, y), cell=cell, cols={1: "orange"},
             fills={(0, 0): "blue", (1, 2): "blue"}, strong=[(0, 0), (1, 2)], dim=[(1, 0), (1, 1), (2, 0), (2, 1), (2, 2)],
             heads=["x_1", ("x_2", "orange"), "x_3"])
    return {"pivots": f}

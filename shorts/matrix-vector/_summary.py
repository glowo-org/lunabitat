"""matrix-vector, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Matrix times vector", "vi": "Ma trận nhân vector"}
ALSO = ["matrix-vector product", "matrix multiplication"]

TEXT = {
    "en": r"""$Ax$ can be read in two ways:

- **By columns**: $Ax = x_1 a_1 + x_2 a_2 + \dots$, a mix of the columns with the entries of $x$ as weights.
- **By rows**: entry $i$ of $Ax$ is row $i$ of $A$ times $x$.

So $x$ has one entry per column of $A$, and $Ax$ is as tall as a column. And $A$ keeps combinations: $A(c\,u + d\,v) = c\,Au + d\,Av$.

![](figure:try)""",
    "vi": r"""$Ax$ đọc được theo hai cách:

- **Theo cột**: $Ax = x_1 a_1 + x_2 a_2 + \dots$, một tổ hợp của các cột với hệ số là các phần tử của $x$.
- **Theo hàng**: phần tử $i$ của $Ax$ là hàng $i$ của $A$ nhân với $x$.

Nên $x$ có một phần tử cho mỗi cột của $A$, và $Ax$ cao bằng một cột. $A$ còn giữ nguyên các tổ hợp: $A(c\,u + d\,v) = c\,Au + d\,Av$.

![](figure:try)""",
}

LABELS = {
    "en": {"hint": "The arrows are the columns of A. Move x and see the mix of the columns."},
    "vi": {"hint": "Hai mũi tên là hai cột của A. Kéo x và xem tổ hợp của các cột."},
}


def figures(p, lang):
    return {"try": Widget("mix", {"a": [2, 1], "b": [1, -2], "c": [1.5, 1], "names": ["a₁", "a₂"], "weights": ["x₁", "x₂"], "end": "Ax", "matrix": True, "labels": LABELS[lang]})}

"""matrix-vector, in short: what See why opens."""

TEXT = {
    "en": r"""$Ax$ can be read in two ways:

- **By columns**: $Ax = x_1 a_1 + x_2 a_2 + \dots$, a mix of the columns with the entries of $x$ as weights.
- **By rows**: entry $i$ of $Ax$ is row $i$ of $A$ times $x$.

So $x$ has one entry per column of $A$, and $Ax$ is as tall as a column. And $A$ keeps combinations: $A(c\,u + d\,v) = c\,Au + d\,Av$.""",
    "vi": r"""$Ax$ đọc được theo hai cách:

- **Theo cột**: $Ax = x_1 a_1 + x_2 a_2 + \dots$, một tổ hợp của các cột với hệ số là các phần tử của $x$.
- **Theo hàng**: phần tử $i$ của $Ax$ là hàng $i$ của $A$ nhân với $x$.

Nên $x$ có một phần tử cho mỗi cột của $A$, và $Ax$ cao bằng một cột. $A$ còn giữ nguyên các tổ hợp: $A(c\,u + d\,v) = c\,Au + d\,Av$.""",
}

## One product for the whole table

$$
Q = {{ Q | tex }}
$$

Take your first point, $p_1 = ({{ first_point | join(", ") }})$. Computed by rows, $M p_1$ is one dot product per row of $M$:

$$
M p_1 = \begin{bmatrix} {{ first_by_rows[0] }} \\ {{ first_by_rows[1] }} \end{bmatrix} = {{ first_image | tex }}
$$

In the table this point lies on its side, and so does its image. The first row of $Q$ holds $p_1^\top$ dotted with row 1 of $M$, then $p_1^\top$ dotted with row 2 of $M$. Now recall how a product of two matrices is filled in: a row of the left factor meets the **columns** of the right factor. For the row $p_1^\top$ to meet the rows of $M$, those rows have to stand as columns. The right factor is $M^\top$:

$$
Q = P\,M^\top = {{ P | tex }} {{ Mt | tex }} = {{ Q | tex }}
$$

In numpy this is the line `Q = P @ M.T`, where `@` is the product of two matrices and `.T` the transpose. For a single point it says

$$
(M p)^\top = p^\top M^\top
$$

Lay the column $Mp$ on its side and the matrix ends up on the other side of the point, transposed.

## The product that looks as good

$P$ has two columns and $M$ has two rows, so $P M$ exists as well, and it has the shape of $Q$:

$$
P\,M = {{ PM | tex }}
$$

No error, no warning, six believable numbers. But here each row of $P$ meets the columns of $M$. For your first point,

$$
p_1^\top M = \begin{bmatrix} {{ first_by_columns[0] }} & {{ first_by_columns[1] }} \end{bmatrix} = \begin{bmatrix} {{ first_slip | join(" & ") }} \end{bmatrix}
$$

which is the point $M^\top p_1$ on its side. `P @ M` sends the whole table through the transposed map. It is the slip of *Where the Basis Lands* again, and this time the shapes do nothing to stop it, because $M$ is square.

## Next

Points as columns take their map on the left. Points as rows take it on the right, transposed. The next question is what that does to two maps, one after the other.

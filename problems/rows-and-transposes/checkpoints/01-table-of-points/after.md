## One product for the whole table

Look at where your points went. Each point moved on its own, and the triangle they make moved with them.

![Hollow: your points $p_1, p_2, p_3$. Filled: where the map sends them. Each row of $Q$ has the colour of its point.](figure:table_moved)

$$
Q = {{ Q | tex }}
$$

Take your first point, $p_1 = ({{ first_point | join(", ") }})$. Computed by rows, $M p_1$ is one dot product for each row of $M$:

$$
M p_1 = \begin{bmatrix} {{ first_by_rows[0] }} \\ {{ first_by_rows[1] }} \end{bmatrix} = {{ first_image | tex }}
$$

In the table, this point lies on its side, and so does its image. So the first row of $Q$ is $p_1^\top$ dotted with row 1 of $M$, then $p_1^\top$ dotted with row 2 of $M$.

Now remember the grid of a product: a row of the left factor meets the **columns** of the right factor. For the row $p_1^\top$ to meet the rows of $M$, those rows must stand up as columns. So the right factor is $M^\top$:

![$P\,M^\top = Q$ on the grid. Row 1 of $P$ (blue) meets column 1 of $M^\top$ (orange), which is row 1 of $M$.](figure:one_product)

$$
Q = P\,M^\top = {{ P | tex }} {{ Mt | tex }} = {{ Q | tex }}
$$

In numpy this is the line `Q = P @ M.T`, where `@` is the product of two matrices and `.T` is the transpose. For a single point it says

$$
(M p)^\top = p^\top M^\top
$$

Lay the column $Mp$ on its side, and the matrix moves to the other side of the point, transposed.

## A product that looks just as right

$P$ has two columns and $M$ has two rows, so $P M$ exists too, and it has the shape of $Q$:

$$
P\,M = {{ PM | tex }}
$$

No error, no warning, six believable numbers. But here each row of $P$ meets the columns of $M$. For your first point,

$$
p_1^\top M = \begin{bmatrix} {{ first_by_columns[0] }} & {{ first_by_columns[1] }} \end{bmatrix} = \begin{bmatrix} {{ first_slip | join(" & ") }} \end{bmatrix}
$$

and that is the point $M^\top p_1$, on its side. So `P @ M` sends the whole table through the transposed map, which is a different map.

![Filled: the right table $P\,M^\top$. Hollow, red dashed: the table $P\,M$. The colours say which row each point comes from.](figure:slip)

It is the mistake of *Where the Basis Lands* again. This time the shapes do not stop it, because $M$ is square.

## Next

Points as columns take their map on the left. Points as rows take it on the right, transposed. The next question: what does that do to two maps, one after the other?

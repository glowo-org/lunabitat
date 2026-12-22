## One product for the whole table

$$
Q = P\,M^\top = {{ P | tex }} {{ Mt | tex }} = {{ Q | tex }}
$$

When the points are rows, the matrix of the map stands on their right, transposed. In numpy this is `Q = P @ M.T`.

![Row 1 of $P$ (blue) is your point $p_1$. It meets column 1 of $M^\top$ (orange), which is row 1 of $M$.](figure:one_product)

Why transposed? Each entry of $M p_1$ is a **row** of $M$ dotted with $p_1$. But in a product, the row $p_1^\top$ meets the **columns** of the matrix on its right. So the rows of $M$ must be written as columns, and that is $M^\top$. For a single point:

$$
(M p)^\top = p^\top M^\top
$$

## The product that looks just as right

$M$ is square, so `P @ M` runs too, and its table has the shape of $Q$:

$$
P\,M = {{ PM | tex }}
$$

No error, no warning, six believable numbers. But here the rows of $P$ meet the columns of $M$, so row $i$ is the point $M^\top p_i$: your points went through a different map.

## Next

What happens when two maps act on the table, one after the other?

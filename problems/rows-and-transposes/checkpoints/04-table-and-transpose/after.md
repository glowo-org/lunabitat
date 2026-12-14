## Every column with every column

$$
D^\top D = {{ Dt | tex }} {{ D | tex }} = {{ G | tex }}
$$

$D^\top$ has two rows and three columns, $D$ has three rows and two columns, so the product has two rows and two columns. The rows of $D^\top$ are the columns of $D$. Call those columns $d_1 = ({{ d1 | join(", ") }})$ and $d_2 = ({{ d2 | join(", ") }})$, written as rows to save space. Then

$$
D^\top D = \begin{bmatrix} d_1 \cdot d_1 & d_1 \cdot d_2 \\ d_2 \cdot d_1 & d_2 \cdot d_2 \end{bmatrix}
$$

On the diagonal are the squared lengths of the two columns, ${{ G[0][0] }}$ and ${{ G[1][1] }}$. Off the diagonal is their dot product, ${{ G[0][1] }}$, and it is there twice, because $d_1 \cdot d_2 = d_2 \cdot d_1$. So $D^\top D$ is symmetric, and the rule of checkpoint 2 says so without any numbers:

$$
(D^\top D)^\top = D^\top (D^\top)^\top = D^\top D
$$

A matrix that holds all the dot products among a set of vectors is called their **Gram matrix**. $D^\top D$ is the Gram matrix of the columns of $D$, and it is symmetric for every table $D$.

## The other product

$D D^\top$ exists too, and it has three rows and three columns:

$$
D\,D^\top = {{ DDt | tex }}
$$

Here every row of $D$ meets every row: it is the Gram matrix of the three samples. Both products are symmetric, and they are not the same matrix. $D^\top D$ compares the measured quantities and stays two by two however many samples the table holds. $D D^\top$ compares the samples and grows with the table. With a square $D$ the two would have the same shape, and once more nothing would warn you.

## What $D^\top D$ is for

Use the rule of checkpoint 3, with $D$ as the matrix that changes sides:

$$
(Du) \cdot (Dv) = u \cdot (D^\top D\,v)
$$

So $D^\top D$ knows every dot product that $D$ will produce, before $D$ is applied. With $v = u$ it knows every length:

$$
\lVert Du \rVert^2 = u \cdot (D^\top D\,u)
$$

Try $u = ({{ u | join(", ") }})$. The long way, $Du = ({{ Du | join(", ") }})$, and its squared length is ${{ norm2_by_Du }} = {{ norm2 }}$. The short way, $D^\top D\,u = ({{ Gu | join(", ") }})$, and $u \cdot (D^\top D\,u) = {{ norm2_by_G }} = {{ norm2 }}$. The table has left the room: the four numbers of $D^\top D$ stand in for it, and four numbers would stand in for a table of a thousand rows.

<!-- page -->

## Where vision meets the transpose

**Batches of points.** A point cloud in numpy is a table with one point per row, and a rotation $R$ is written for columns. *Pinhole Camera Projection* says it in its note: $RX$ for all the points at once is `points @ R.T`. That is checkpoint 1. The line `points @ R` runs just as well, because $R$ is square, and what it computes is treacherous: the transpose of a rotation is the rotation by the same angle the other way, as a later block shows. The points come out neatly rotated, backwards.

**Chains of maps.** For row-points a chain reads from left to right, `points @ B.T @ A.T` for "$B$, then $A$", and the one matrix that does both is `(A @ B).T`. That is checkpoint 2.

**Two views.** The fundamental matrix answers a point of one photo with a line of the other: $F x$ in the second photo, $F^\top x'$ in the first. That is checkpoint 3.

**Corners.** At every pixel an image has a gradient $(I_x, I_y)$: how fast the brightness changes to the right and downwards. Take a small window and stack the gradients of its pixels as the rows of a table $D$, one pixel per row. Then

$$
D^\top D = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}
$$

with the sums running over the window. This is the **structure tensor** of *Harris Corner Response* and of *Lucas–Kanade Flow*: the three sums that those problems accumulate are the entries of a Gram matrix, two on its diagonal and one that appears twice. And $\lVert Du \rVert^2 = u \cdot (D^\top D\,u)$ is what it is for. $Du$ lists, pixel by pixel, about how much the brightness changes when the window slides by a small step $u$, so $\lVert Du \rVert^2$ measures how different the window looks after the step. On a corner that is large whichever way you step. Along an edge there is one direction of $u$ for which it is almost zero. The detector reads this off two rows and two columns, however large the window is.

**Least squares.** The same product $A^\top A$ is the heart of fitting a line or a model to more measurements than unknowns. A later block is about it.

## One line to keep

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

The transpose carries a matrix across a dot product. Row-points take $A^\top$ on their right because of it, a product is transposed in the opposite order because of it, the lines of the other photo are $F^\top x'$ because of it, and $A^\top A$ holds the dot products after $A$ because of it.

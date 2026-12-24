## Eliminate once

![$L$ times $U$ gives back $M$. Each multiplier sits in $L$ (orange) in the place where $U$ has the zero it made.](figure:lu_product)

Elimination writes $M$ as a product of two triangular matrices, and $L$ is its record: every multiplier stands in the place of the zero it made. Row 3 took two steps, so it has two multipliers:

$$
\text{row 3 of } M = \ell_{31} \cdot \text{row 1 of } U + \ell_{32} \cdot \text{row 2 of } U + \text{row 3 of } U
$$

The slip is to store $-\ell_{ij}$, because the step was a subtraction. But $LU$ puts back what was subtracted. With $-\ell_{21}$ in $L$, row 2 of the product would be ${{ show.L_negative_row2 }}$ and not ${{ show.row2 }}$.

## What the record is worth

Forward substitution gave ${z_1 = {{ ys[0] }}}$, then

$$
z_2 = {{ show.zy_work[0] }} = {{ show.zy[1] }} \qquad z_3 = {{ show.zy_work[1] }} = {{ show.zy[2] }}
$$

These are the three steps that took $x'$ to its $z$, now on $y'$. So $L$ and $U$ are all you need from the elimination: every new right-hand side costs two triangular solves, and $M$ is never eliminated again. With 1000 unknowns, elimination takes some 300 million multiplications, and the two solves about one million.

## The map

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = {{ show.A | tex }} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

![Your map at work, each side at its own scale. It carries your three points onto their landing points, and the squared paper with them.](figure:your_warp)

In numpy, `np.linalg.solve(M, dst).T` is this matrix, when the rows of `dst` are the three landing points. `solve` factorises $M$ once, then runs the two triangular solves for each column of `dst`: the $x'$, then the $y'$.

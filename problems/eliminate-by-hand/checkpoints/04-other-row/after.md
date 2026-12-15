## Elimination is a factorisation

$$
L\,U = {{ show.L | tex }} {{ show.U | tex }} = {{ M | tex }} = M
$$

Multiply it out once. Row 2 of the product is $\ell_{21}$ times row 1 of $U$ plus row 2 of $U$: it undoes the first subtraction you made. With $-\ell_{21}$ in that place the row would come out as ${{ show.L_negative_row2 }}$ and not as ${{ show.row2 }}$. The minus sign belongs to the operation, "subtract", and $L$ stores the multiplier itself.

## The second row of the map

$$
z = {{ show.zy | tex }} \qquad \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ show.def | tex }}
$$

Forward substitution gave $z_1 = {{ ys[0] }}$, then

$$
z_2 = {{ show.zy_work[0] }} = {{ show.zy[1] }} \qquad z_3 = {{ show.zy_work[1] }} = {{ show.zy[2] }}
$$

Compare with checkpoint 3: these are the three row operations again, on another right-hand side. Taking a right-hand side $b$ through the elimination *is* solving $Lz = b$, and the $z$ of checkpoint 3 was the solution of $Lz = x'$. The three multipliers are a full record of the elimination, and $L$ is where they are kept.

Both rows together:

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = {{ show.A | tex }} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

that is, $x' = {{ show.x_formula }}$ and $y' = {{ show.y_formula }}$. The map sends your three points where their matches ask, and it now says where every other point goes. The origin, for one, lands on $({{ show.origin | join(", ") }})$, the last column of the matrix. A matrix of this shape is what *Affine Warp* is handed as its map, and with the row $(0, 0, 1)$ below it, it is the three-by-three matrix of *Order of Composition*.

## What was saved

The elimination is the expensive part, and it never looked at a right-hand side. For $n$ unknowns it takes about $n^3 / 3$ multiplications. A triangular system takes about $n^2 / 2$, so with $L$ and $U$ on the table a new right-hand side costs about $n^2$. For $n = 3$ that saves a few lines of arithmetic. For $n = 1000$, the factorisation is some 300 million multiplications and every further right-hand side one million.

<!-- page -->

## Where vision does this

**Three matches.** `cv2.getAffineTransform(src, dst)` takes three points and the three places where they land, and returns the two-by-three matrix of the map. Inside, it writes the six equations of checkpoint 1 as one system in six unknowns and solves it by elimination with row exchanges (`cv::solve` with `DECOMP_LU`), without splitting it into your two systems.

**One matrix, several right-hand sides.** The systems for $x'$ and for $y'$ share $M$ because a point enters both coordinates of its image in the same way. numpy takes all the right-hand sides at once. Keep the landing points as the rows of a table `dst`, one point per row as in *Points as Rows*, and

```python
A = np.linalg.solve(M, dst).T
```

is your map. `solve` factorises $M$ once, then runs the two triangular solves on each column of `dst`: the first column holds the $x'$, the second the $y'$. What it returns has $(a, b, c)$ and $(d, e, f)$ as its columns,

$$
{{ show.table | tex }}
$$

and the `.T` lays them down as the rows of the map.

When the right-hand sides arrive one at a time, `scipy.linalg.lu_factor` does the elimination once and `scipy.linalg.lu_solve` the two triangular solves for each of them. Pasting a patch into a photo without a visible seam (Poisson blending) has that form: one large matrix that depends only on the shape of the patch, and one right-hand side for each colour channel. That matrix is mostly zeros, so it is factorised by a sparse LU (`scipy.sparse.linalg.splu`), once, and the factors serve every channel.

**Not the inverse.** Code solves with `np.linalg.solve(M, b)`, not `np.linalg.inv(M) @ b`. What the inverse is, and why it is rarely formed, come in a later problem of this block.

**Row exchanges.** Your matches were listed in an order that never put a zero where a pivot had to stand. List the same three matches in another order and $M$, $L$ and $U$ all change, while the map stays what it is. So code is free to reorder the equations, and it does: `solve` and `lu_factor` exchange rows as they go, and not only when they meet a zero. A later problem of this block is about that.

**More than three matches.** Matches found by a feature detector come in hundreds, and each is a little wrong. Then there are more equations than unknowns, no map satisfies them all, and the best one is found by least squares, in a later block. *Homography from Point Matches* is that situation, for a map with eight free numbers.

## One line to keep

$$
M = LU
$$

Eliminate once. After that, every right-hand side costs two triangular solves.

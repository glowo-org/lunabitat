## Elimination is a factorisation

![$L$ times $U$ gives back $M$. Each multiplier sits in $L$ (orange) in the place where $U$ has the zero it made; the pivots of $U$ are blue.](figure:lu_product)

$$
L\,U = {{ show.L | tex }} {{ show.U | tex }} = {{ M | tex }} = M
$$

Multiply it out once. Row 2 of the product is $\ell_{21}$ times row 1 of $U$ plus row 2 of $U$: it undoes the first subtraction you made. With $-\ell_{21}$ in that place, the row would come out as ${{ show.L_negative_row2 }}$ and not as ${{ show.row2 }}$. The minus sign belongs to the operation, "subtract", and $L$ stores the multiplier itself.

## The second row of the map

$$
z = {{ show.zy | tex }} \qquad \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ show.def | tex }}
$$

Forward substitution gave $z_1 = {{ ys[0] }}$, then

$$
z_2 = {{ show.zy_work[0] }} = {{ show.zy[1] }} \qquad z_3 = {{ show.zy_work[1] }} = {{ show.zy[2] }}
$$

Compare with the $z$ of the first row: these are the same three steps again, on another right-hand side. Taking a right-hand side $r$ through the elimination *is* solving $Lz = r$, and the $z$ you found for $x'$ was the solution of $Lz = x'$. The three multipliers are a full record of the elimination, and $L$ is where they are kept.

Both rows together:

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = {{ show.A | tex }} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

that is, $x' = {{ show.x_formula }}$ and $y' = {{ show.y_formula }}$.

![Your map at work, each side at its own scale. Left: your three points on a patch of squared paper, with lines of constant $x$ (teal) and constant $y$ (gray). Right: the map carries the triangle onto the landing points, and the patch with it. Its lines stay straight, parallel and evenly spaced, so every square becomes the same parallelogram.](figure:your_warp)

The map sends your three points where their matches ask, and now it says where every other point goes too. The origin, for one, lands on $({{ show.origin | join(", ") }})$, the last column of the matrix. A matrix of this shape is what *Affine Warp* is given as its map. With the row $(0, 0, 1)$ below it, it is the three-by-three matrix of *Order of Composition*.

## What was saved

Elimination is the expensive part, and it never looks at a right-hand side. For $n$ unknowns it takes about $n^3 / 3$ multiplications. A triangular system takes about $n^2 / 2$, so once you have $L$ and $U$, each new right-hand side costs about $n^2$. For $n = 3$ that saves a few lines of arithmetic. For $n = 1000$, the factorisation is some 300 million multiplications, and each further right-hand side about one million.

<!-- page -->

## Where vision does this

**Three matches.** `cv2.getAffineTransform(src, dst)` takes three points and the three places where they land, and returns the two-by-three matrix of the map. Inside, it writes the six equations from the start of this problem as one system in six unknowns. It solves that system by elimination with row exchanges (`cv::solve` with `DECOMP_LU`), without splitting it into two systems as you did.

**One matrix, several right-hand sides.** The systems for $x'$ and for $y'$ share $M$, because a point enters both coordinates of its image in the same way. numpy takes all the right-hand sides at once. Keep the landing points as the rows of a table `dst`, one point per row as in *Points as Rows*. Then

```python
A = np.linalg.solve(M, dst).T
```

is your map. `solve` factorises $M$ once, then runs the two triangular solves on each column of `dst`: the first column holds the $x'$, the second the $y'$. It returns $(a, b, c)$ and $(d, e, f)$ as its columns,

$$
{{ show.table | tex }}
$$

and the `.T` lays them down as the rows of the map.

Sometimes the right-hand sides arrive one at a time. Then `scipy.linalg.lu_factor` does the elimination once, and `scipy.linalg.lu_solve` does the two triangular solves for each new one. Pasting a patch into a photo without a visible seam (Poisson blending) works like this: one large matrix that depends only on the shape of the patch, and one right-hand side for each colour channel. That matrix is mostly zeros, so it is factorised once by a sparse LU (`scipy.sparse.linalg.splu`), and the factors serve every channel.

**Not the inverse.** Code solves with `np.linalg.solve(M, b)`, not with `np.linalg.inv(M) @ b`. A later problem of this block shows what the inverse is, and why code rarely computes it.

**Row exchanges.** Your matches came in an order that never put a zero where a pivot had to stand. List the same three matches in another order, and $M$, $L$ and $U$ all change, but the map stays the same. So code is free to reorder the equations, and it does: `solve` and `lu_factor` exchange rows as they go, and not only when they meet a zero. A later problem of this block is about that.

**More than three matches.** A feature detector finds matches by the hundred, and each one is a little wrong. Then there are more equations than unknowns, and no map satisfies them all. The best one is found by least squares, in a later block. *Homography from Point Matches* is that situation, for a map with eight free numbers.

## One line to keep

$$
M = LU
$$

Eliminate once. After that, every right-hand side costs two triangular solves.

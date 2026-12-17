---
title: Rows That Swap Places
subject: linalg
rating: 1400
tags: [linear-algebra, vectorization]
similar: [eliminate-by-hand, homography-dlt]
skills: [elimination]
gist: "LU factorisation with partial pivoting of a square matrix up to 600x600: a row permutation, a unit lower-triangular L whose multipliers are at most 1 in size, and an upper-triangular U, with A[perm] = LU."
composer: Fable 5.2
reviewer: Opus 5.5
samples: [0, 1, 2]
---
`np.linalg.solve` and `cv2.solve` with `DECOMP_LU` solve their systems by the elimination you did in *Three Matches, One Affine Map*. So does the code that fits a homography to four matches. But they add one rule: before each step, two rows may change places. In *Three Matches, One Affine Map* the matches came in an order that never put a zero where a pivot had to stand, so you never needed the rule. Here you write it in code.

## Why rows have to move

Recall one step of elimination. To clear column $j$ below the diagonal, you subtract a multiple of row $j$ from each row $i$ below it. That multiple is the multiplier $\ell_{ij}$: the entry you want to clear, divided by the **pivot**, the entry of row $j$ in column $j$.

**A zero pivot stops you.** You cannot divide by it. This happens with ordinary data. `cv2.getPerspectiveTransform` writes its four matches as a system of 8 equations, and the top left entry of its matrix is the $x$ coordinate of the first point. The first corner of an image is $(0, 0)$.

**A tiny pivot is worse, because nothing stops you.** Take

$$
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}
$$

Nothing is wrong with this matrix: the system $Ax = b$ has a solution about as large as $b$. Now eliminate without moving a row. The multiplier is $1 / 10^{-20} = 10^{20}$, and the last entry becomes $1 - 10^{20} \cdot 1$. In float64 that is just $-10^{20}$. Near $10^{20}$, two neighbouring floats are thousands apart, so the 1 is lost.

![Top, no exchange: the multiplier $10^{20}$ (red) makes the 1 disappear, and $L\,U$ has a 0 where $A$ has a 1. Bottom, the two rows exchanged first: the multiplier is $10^{-20}$, and $L\,U$ is exactly $A$ with its rows exchanged.](figure:tiny_pivot)

Look at the top row of the figure: multiply the two factors back together. You get the factors of another matrix, with a 0 where $A$ has a 1. Every system you solve with them is the wrong system, and no warning is raised on the way.

Now exchange the two rows first, as in the bottom row. The pivot is 1, the multiplier is $10^{-20}$, and the last entry is $1 - 10^{-20} \cdot 1$, which rounds to 1. The product of the factors is $A$ with its rows exchanged, exact to the last bit that float64 has.

## Partial pivoting

Libraries exchange rows at every step, not only when the pivot looks small. Look at one step in the middle of an elimination:

![Step 2 of a 5×5 elimination. Left: rows 0 and 1 are finished (gray). Search column 2 on and below the diagonal (pale blue): $-7$ is the largest in size, so rows 2 and 4 change places. Right: $-7$ is now the pivot (blue). The entries it clears (orange) give the multipliers $-3 / (-7) = 3/7$ and $2 / (-7) = -2/7$, both at most 1 in size.](figure:pivot_search)

The rule is:

**Before you clear column $j$**, look at the entries of column $j$ on and below the diagonal, in the matrix as it is at that moment. Exchange row $j$ with the row that holds the one **largest in absolute value**. Then clear the column as before.

Now the pivot is at least as large in size as every entry it clears, so every multiplier has $|\ell_{ij}| \le 1$. No row is multiplied by a large number before it is subtracted, and that keeps the rounding errors small.

## What comes out

The rows end in a new order, so the factors describe $A$ with its rows reordered. Three things come out:

- `perm`, the order of the rows: row $i$ of the reordered matrix is row `perm[i]` of $A$. In numpy, the reordered matrix is `A[perm]`.
- $U$, upper triangular: what the elimination leaves.
- $L$, with ones on its diagonal and zeros above it. Below the diagonal, $L_{ij}$ is the multiplier with which the row that **ends** in place $i$ was cleared in column $j$. When a row is exchanged at a later step, it takes the multipliers it has collected so far with it.

Together they satisfy

$$
A[\texttt{perm}] = L\,U
$$

This is the factorisation $M = LU$ of *Three Matches, One Affine Map*, for the reordered matrix. You return the three stacked in one array:

![The array you return, drawn for $n = 4$: `perm` in row 0, then $L$ with its multipliers $\ell$ below the diagonal (orange), then $U$ with the pivots on its diagonal (blue). The gray cells are always 0.](figure:output_layout)

## Task

```python
def solve(A: np.ndarray) -> np.ndarray
```

- `A` is a float64 array of shape `(n, n)`, $1 \le n \le 600$. It is invertible, so with the exchanges of the rule no pivot is zero.
- Return a float64 array of shape `(2n + 1, n)`, that is `np.vstack([perm, L, U])`: row 0 is `perm`, a permutation of $0, \dots, n - 1$; rows $1$ to $n$ are $L$; rows $n + 1$ to $2n$ are $U$.
- When several entries of the column are equally large in size, any of them may become the pivot.
- Solutions run with numpy alone, and numpy has no function that returns these factors.
- The largest tests are there for the time limit: see the Note.

## Judging

Your factors are not compared with the reference's, because ties allow several answers. With $s$ the largest $|a_{ij}|$ of the test's matrix, an answer is accepted when all of these hold:

- `perm` holds each of $0, \dots, n - 1$ exactly once.
- $L$ has ones on its diagonal and zeros above it, each within $10^{-9}$.
- $U$ has zeros below its diagonal, within $10^{-9} \cdot s$.
- Every entry of $L$ is at most $1 + 10^{-9}$ in size. Together with the right product, this is exactly what choosing the largest entry of each column gives.
- Every entry of `A[perm] - L @ U` is at most $10^{-9} \cdot s$ in size.

## Example

```python
A = np.array([[0, 4, 1], [2, 1, 3], [-4, 2, 2]], float)
solve(A)
# [[ 2.   0.   1. ]    perm
#  [ 1.   0.   0. ]    L
#  [ 0.   1.   0. ]
#  [-0.5  0.5  1. ]
#  [-4.   2.   2. ]    U
#  [ 0.   4.   1. ]
#  [ 0.   0.   3.5]]
```

Rows and columns are counted from 0 here, as numpy counts them. Follow the figure from left to right.

![The gray tag left of each row says where that row was in $A$. In each step, the pale blue part of the column is searched, its largest entry in size (blue) is the pivot, and the arc exchanges two rows. Gray numbers belong to a finished row. A cleared cell shows the multiplier that cleared it (orange): $U$ has 0 there, and $L$ keeps the multiplier. A multiplier moves with its row.](figure:example_steps)

**Step 0.** Column 0 holds $0$, $2$ and $-4$. The largest in size is $-4$, so rows 0 and 2 change places. The multipliers are $2 / (-4) = -\tfrac{1}{2}$ for the row $(2, 1, 3)$ and $0$ for the row $(0, 4, 1)$, and the matrix becomes

$$
\begin{bmatrix} -4 & 2 & 2 \\ 0 & 2 & 4 \\ 0 & 4 & 1 \end{bmatrix}
$$

**Step 1.** Column 1 holds $2$ and $4$ on and below the diagonal, so rows 1 and 2 change places, and each takes its multiplier along. The last multiplier is $2 / 4 = \tfrac{1}{2}$, and the last entry becomes $4 - \tfrac{1}{2} \cdot 1 = 3.5$.

The tags of the last matrix, from top to bottom, read 2, 0, 1: that is `perm`. Check the last row of the product: $-\tfrac{1}{2} \cdot (-4, 2, 2) + \tfrac{1}{2} \cdot (0, 4, 1) + (0, 0, 3.5) = (2, 1, 3)$. That is row 1 of $A$, as `perm[2] = 1` says.

The second sample is the matrix of *Why rows have to move*. The third is the system `cv2.getPerspectiveTransform` writes for the four corners of a 640×480 image, which begins with a zero. Two entries of its first column tie, so your factors may differ from the ones shown and still be right.

## Note

- **One rule is new.** Everything else is the elimination you did by hand: the multipliers, the row operations, and $L$, which keeps the multipliers unchanged. "Largest *in size*" means that $-4$ wins over $2$.
- **Speed.** One step clears a whole column. Every row below the pivot row changes, each by its own multiple of the pivot row. A column of multipliers times a row is a block of the matrix, and numpy subtracts a whole block in one operation. So a step is a few numpy calls, and the whole factorisation is a single Python loop over the columns. A loop over the rows inside it is a few times slower and still passes. A third loop, over the entries, is too slow for the largest tests.

![One step, drawn at step 1 of a 5×5 matrix: the column of multipliers (orange) times the pivot row (blue) is subtracted from the block below and to the right (purple). The gray parts do not change.](figure:block_update)

- **Exchanging two rows of an array.** `W[j], W[p] = W[p], W[j]` exchanges two rows of a list of lists, but not of a numpy array. There `W[j]` and `W[p]` are views into the array, not copies: once the first one is overwritten, the old row is gone.
- **Zeros that are zeros.** In floats, $a - (a / p) \cdot p$ is not always exactly 0. You know that the entries a step clears are zero, so write the zeros instead of computing them.
- **What the factors are for.** To solve $Ax = b$, reorder $b$ the way the rows were reordered: $L\,U x = b[\texttt{perm}]$. Then do the two triangular solves of *Three Matches, One Affine Map*. The determinant of *Undoing a Warp* is the product of the diagonal of $U$, with its sign changed once for every exchange of two rows. `scipy.linalg.lu_factor` returns these factors, with $L$ and $U$ packed into one array and the exchanges as a list of swaps, and `np.linalg.solve` factors with the same LAPACK routine underneath.
- **Why "partial".** Only one column is searched, and only rows move. *Complete* pivoting searches the whole block that is left and moves columns too. It is slower and rarely needed: on the matrices that turn up in practice, partial pivoting is enough.

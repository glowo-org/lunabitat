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
`np.linalg.solve`, `cv2.solve` with `DECOMP_LU`, and through them the code that fits a homography to four matches, all solve their systems by the elimination of *Three Matches, One Affine Map*, with one rule added. That problem listed its matches in an order that never put a zero where a pivot had to stand, and said in passing that libraries exchange rows as they go, and not only when they meet a zero. This problem is that rule, and this time in code.

## Why rows have to move

Elimination clears column $j$ below the diagonal: from each row $i$ below row $j$ it subtracts $\ell_{ij}$ times row $j$. The multiplier $\ell_{ij}$ is the entry to clear divided by the **pivot**, the entry of row $j$ in column $j$.

**A zero pivot stops it.** That takes no strange data. `cv2.getPerspectiveTransform` writes its four matches as a system of 8 equations, and the top left entry of its matrix is the $x$ coordinate of the first point. The first corner of an image is $(0, 0)$.

**A tiny pivot is worse, because nothing stops.** Take

$$
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}
$$

a harmless matrix: the system $Ax = b$ has a solution of the size of $b$. Eliminate without moving a row. The multiplier is $\ell_{21} = 10^{20}$, and the last entry becomes $1 - 10^{20} \cdot 1$. In float64 that is $-10^{20}$: neighbouring floats of that size are thousands apart, and the 1 is lost. Multiply the two factors back together:

$$
\begin{bmatrix} 1 & 0 \\ 10^{20} & 1 \end{bmatrix} \begin{bmatrix} 10^{-20} & 1 \\ 0 & -10^{20} \end{bmatrix} = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 0 \end{bmatrix}
$$

These are the factors of another matrix, with a 0 where $A$ has a 1, and every system solved with them is the wrong system. No warning is raised on the way.

Now exchange the two rows first. The pivot is 1, the multiplier $10^{-20}$, the last entry $1 - 10^{-20} \cdot 1$, which rounds to 1, and the product of the factors is $A$ with its rows exchanged, exact to the last bit that float64 has.

## Partial pivoting

The rule that libraries follow is to do this at every step, whether the pivot looks small or not:

**Before clearing column $j$**, look at the entries of column $j$ on and below the diagonal, in the matrix as it stands at that moment. Exchange row $j$ with the row that holds the one **largest in absolute value**. Then clear the column as before.

The pivot is then at least as large in size as every entry it clears, so every multiplier has $|\ell_{ij}| \le 1$: no row is blown up before it is subtracted, and that is what keeps the rounding errors small.

The result describes $A$ with its rows reordered. Three things come out:

- `perm`, the order of the rows: row $i$ of the reordered matrix is row `perm[i]` of $A$. In numpy, the reordered matrix is `A[perm]`.
- $U$, upper triangular: what the elimination leaves.
- $L$, with ones on its diagonal and zeros above it. Below the diagonal, $L_{ij}$ is the multiplier with which the row that **ends** in place $i$ was cleared in column $j$. A row that is exchanged at a later step keeps the multipliers it has collected so far.

Together they satisfy

$$
A[\texttt{perm}] = L\,U
$$

the factorisation $M = LU$ of *Three Matches, One Affine Map*, for the reordered matrix.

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

Your factors are not compared with the reference's, since ties allow several answers. With $s$ the largest $|a_{ij}|$ of the test's matrix, an answer is accepted when all of these hold:

- `perm` holds each of $0, \dots, n - 1$ exactly once.
- $L$ has ones on its diagonal and zeros above it, each within $10^{-9}$.
- $U$ has zeros below its diagonal, within $10^{-9} \cdot s$.
- Every entry of $L$ is at most $1 + 10^{-9}$ in size. With the right product, this is exactly what choosing the largest entry of each column gives.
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

Rows and columns are counted from 0 here, as numpy counts them. Column 0 holds $0$, $2$ and $-4$. The largest in size is $-4$, so rows 0 and 2 change places. The multipliers are $2 / (-4) = -\tfrac{1}{2}$ for the row $(2, 1, 3)$ and $0$ for the row $(0, 4, 1)$, and the matrix becomes

$$
\begin{bmatrix} -4 & 2 & 2 \\ 0 & 2 & 4 \\ 0 & 4 & 1 \end{bmatrix}
$$

Column 1 holds $2$ and $4$ on and below the diagonal, so rows 1 and 2 change places, and each takes its multiplier along. The last multiplier is $2 / 4 = \tfrac{1}{2}$, and the last entry becomes $4 - \tfrac{1}{2} \cdot 1 = 3.5$.

The rows of $A$ end in the order 2, 0, 1. Check the last row of the product: $-\tfrac{1}{2} \cdot (-4, 2, 2) + \tfrac{1}{2} \cdot (0, 4, 1) + (0, 0, 3.5) = (2, 1, 3)$, which is row 1 of $A$, as `perm[2] = 1` says.

The second sample is the matrix of *Why rows have to move*. The third is the system `cv2.getPerspectiveTransform` writes for the four corners of a 640×480 image, which begins with a zero; two entries of its first column tie, so your factors may differ from the ones shown and still be right.

## Note

- **One rule is new.** Everything else is the elimination you did by hand: the multipliers, the row operations, $L$ holding the multipliers as they are. Largest *in size* means that $-4$ wins over $2$.
- **Speed.** A step clears a whole column: every row below the pivot row changes, each by its own multiple of that one row. A column of multipliers times a row is a block of the matrix, and numpy subtracts a block in one operation. So a step is a handful of numpy calls and the whole factorisation a single Python loop over the columns. A loop over the rows inside it is a few times slower and still passes. A third loop, over the entries, is too slow for the largest tests.
- **Exchanging two rows of an array.** `W[j], W[p] = W[p], W[j]` exchanges two rows of a list of lists. On a numpy array it does not: `W[j]` and `W[p]` are views into the array, not copies, and once the first of them is overwritten the old row is gone.
- **Zeros that are zeros.** In floats, $a - (a / p) \cdot p$ need not be exactly 0. The entries a step clears are known to be zero, so write the zeros rather than compute them.
- **What the factors are for.** $Ax = b$ becomes $L\,U x = b[\texttt{perm}]$: reorder the right-hand side as the rows were reordered, then the two triangular solves of *Three Matches, One Affine Map*. The determinant of *Undoing a Warp* is the product of the diagonal of $U$, with its sign changed once for every exchange of two rows. `scipy.linalg.lu_factor` returns these factors, with $L$ and $U$ packed into one array and the exchanges as a list of swaps, and `np.linalg.solve` factors with the same LAPACK routine underneath.
- **Why "partial".** Only one column is searched and only rows move. *Complete* pivoting searches the whole block that is left and moves columns too. It is slower and rarely needed: on the matrices that turn up in practice, partial pivoting is enough.

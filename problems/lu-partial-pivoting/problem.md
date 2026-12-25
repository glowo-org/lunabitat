---
title: Rows That Swap Places
subject: linalg
rating: 1400
tags: [linear-algebra, vectorization]
similar: [eliminate-by-hand, homography-dlt]
skills: [gaussian-elimination]
assumes: [gaussian-elimination]
gist: "LU factorisation with partial pivoting of a square matrix up to 600x600: a row permutation, a unit lower-triangular L whose multipliers are at most 1 in size, and an upper-triangular U, with A[perm] = LU."
composer: Fable 5.2
reviewer: Opus 5.5
samples: [0, 1, 2]
---
`np.linalg.solve` and `cv2.solve` with `DECOMP_LU` solve their systems by [elimination](concept:gaussian-elimination), and so does the code that fits a homography to four matches. But they add one rule: before each step, two rows may change places. Without it, a pivot of zero stops the elimination, and a tiny one makes the result wrong without a warning. Here you write elimination with this rule in code.

## Why rows have to move

One step clears column $j$ below the diagonal: from each row $i$ below row $j$, it subtracts $\ell_{ij}$ times row $j$. This **multiplier** $\ell_{ij}$ is the entry to clear, divided by the **pivot**, the entry of row $j$ in column $j$. The multipliers go into $L$, what the elimination leaves is $U$, and $A = LU$, as in *Three Matches, One Affine Map*. There, no row had to move.

**A zero pivot stops you.** You cannot divide by it. This happens with ordinary data: `cv2.getPerspectiveTransform` writes its four matches as a system of 8 equations, and the top left entry of its matrix is the $x$ coordinate of the first point. The first corner of an image is $(0, 0)$.

**A tiny pivot is worse, because nothing stops you.** Take

$$
A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}
$$

The multiplier is $1 / 10^{-20} = 10^{20}$, and the last entry becomes $1 - 10^{20} \cdot 1$. In `float64` that is [rounded](concept:float-precision) to $-10^{20}$: the 1 is lost. Multiply the two factors back together:

$$
L\,U = \begin{bmatrix} 1 & 0 \\ 10^{20} & 1 \end{bmatrix} \begin{bmatrix} 10^{-20} & 1 \\ 0 & -10^{20} \end{bmatrix} = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 0 \end{bmatrix}
$$

There is a 0 where $A$ has a 1. Every system you solve with these factors is the wrong system.

Yet nothing is wrong with $A$. Exchange its two rows first: the multiplier is $10^{-20}$, the last entry $1 - 10^{-20} \cdot 1$ rounds to 1, and $L\,U$ is $A$ with its rows exchanged, as exactly as `float64` can hold it.

## Partial pivoting

**Before you clear column $j$**, look at the entries of column $j$ on and below the diagonal, in the matrix as it is at that moment. Exchange row $j$ with the row that holds the one **largest in absolute value**. Then clear the column as before.

Do this at every step, not only when the pivot looks small. Now the pivot is at least as large in size as every entry it clears, so every multiplier has $|\ell_{ij}| \le 1$. No row is multiplied by a large number before it is subtracted, and that keeps the rounding errors small. Rows and columns are counted from 0.

![The matrix of the Example below. Blue: the pivot, the largest in size of the entries searched (pale blue). Orange: the multipliers, written where they cleared an entry; they move with their row.](figure:example_steps)

Three things come out:

- `perm`, the order of the rows: row $i$ of the reordered matrix is row `perm[i]` of $A$. In numpy, the reordered matrix is `A[perm]`. The gray tags in the figure say which row of $A$ each row was; at the end they read `perm`.
- $U$, upper triangular: what the elimination leaves.
- $L$, with ones on its diagonal and zeros above it. Below the diagonal, $L_{ij}$ is the multiplier with which the row that **ends** in place $i$ was cleared in column $j$. When a row is exchanged at a later step, it takes the multipliers it has collected so far with it.

Together they satisfy

$$
A[\texttt{perm}] = L\,U
$$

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

The figure above follows this matrix.

**Step 0.** Column 0 holds $0$, $2$ and $-4$. The largest in size is $-4$, so rows 0 and 2 change places. The multipliers are $2 / (-4) = -\tfrac{1}{2}$ for the row $(2, 1, 3)$ and $0$ for the row $(0, 4, 1)$.

**Step 1.** Column 1 now holds $2$ and $4$ on and below the diagonal, so rows 1 and 2 change places, and each takes its multiplier along. The last multiplier is $2 / 4 = \tfrac{1}{2}$, and the last entry becomes $4 - \tfrac{1}{2} \cdot 1 = 3.5$.

Check the last row of the product: $-\tfrac{1}{2} \cdot (-4, 2, 2) + \tfrac{1}{2} \cdot (0, 4, 1) + (0, 0, 3.5) = (2, 1, 3)$. That is row 1 of $A$, as `perm[2] = 1` says.

The second sample is the matrix with $10^{-20}$. The third is the system `cv2.getPerspectiveTransform` writes for the four corners of a 640×480 image. Two entries of its first column tie, so your factors may differ from the ones shown and still be right.

## Note

- **Speed.** In one step, every row below the pivot row changes by its own multiple of the pivot row, and numpy can change them all in one operation. A Python loop over these rows is a few times slower and still passes. Another loop inside it, over the entries, is too slow for the largest tests.
- **Exchanging two rows of an array.** `W[j], W[p] = W[p], W[j]` exchanges two rows of a list of lists, but not of a numpy array. There `W[j]` and `W[p]` are views into the array, not copies: once the first one is overwritten, the old row is gone.
- **What the factors are for.** To solve $Ax = b$, reorder $b$ as the rows were: $L\,U x = b[\texttt{perm}]$. Then do the two triangular solves of *Three Matches, One Affine Map*. The determinant of *Undoing a Warp* is the product of the diagonal of $U$, with its sign changed once for every exchange of two rows.
- **Why "partial".** Only one column is searched, and only rows move. *Complete* pivoting searches the whole block that is left and moves columns too. It is slower and rarely needed.

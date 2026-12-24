---
title: A Fit That Must Not Square
subject: linalg
rating: 1500
tags: [linear-algebra, least-squares, vectorization]
similar: [what-a-fit-can-reach, best-fit-by-hand, straighten-a-frame, lu-partial-pivoting, homography-dlt, lucas-kanade]
skills: [qr-least-squares]
gist: "Least-squares polynomial fit of a camera's response curve, degree up to 10 and up to 200 000 samples, through QR: the triangular factor R of the matrix of powers with a positive diagonal, and the fitted curve at query points, on data where the normal equations have lost the answer to rounding."
composer: Fable 5.2
reviewer: Opus 5.5
samples: [0, 1, 2]
tl_factor: 3
---
A camera does not store how much light reached a pixel. It stores a pixel value, and between the two stands a curve, the camera's **response**. To find it, you photograph a gray chart at several shutter times and fit a polynomial to the samples. The [normal equations](concept:least-squares) do that in two lines of code. But they multiply the columns of the system with each other, and at degree 10 that loses about half of the digits a computer keeps: the curve comes out wrong, without a warning. Here you see why, and you write the fit that keeps those digits.

Any method that adds up light needs this curve, because it has to undo it first. The best-known one is HDR merging, which combines a short and a long exposure of a scene.

## The fit as a system

Every patch of the chart in every photo gives one **sample**: the pixel value $x$ that the camera stored, between 0 and 1, and the exposure $y$ that the patch really received. The model is a polynomial of degree $d$, in practice up to about 10 (Mitsunaga and Nayar, 1999):

$$
y \approx c_0 + c_1 x + c_2 x^2 + \dots + c_d x^d
$$

This is least squares, as in *The Line Nobody Is On*, with up to eleven unknowns in place of two. The system is $A\,c \approx y$, with one row per sample:

$$
A = \begin{bmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^d \\ 1 & x_2 & x_2^2 & \cdots & x_2^d \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_N & x_N^2 & \cdots & x_N^d \end{bmatrix}
$$

$A$ has $N$ rows and $n = d + 1$ columns. Count the columns from 0: column $k$, called $a_k$, holds $x^k$ for every sample.

Between 0 and 1 the high powers all look alike: flat near 0, then a steep rise to 1. So the last columns of $A$ are nearly parallel: with samples spread evenly, the angle between $a_9$ and $a_{10}$ is under $3^\circ$. The best curve still exists, and there is only one. But what separates these columns is small, and a solver has to keep it.

## What squaring does

The normal equations are $A^\top A\,c = A^\top y$, and $A^\top A$ holds the dot product of every pair of columns. To see what that does to columns that nearly agree, take the smallest example there is:

$$
A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} \qquad \varepsilon = 10^{-8}
$$

Only the $\varepsilon$ tells the two columns apart. float64 keeps [about 16 digits](concept:float-precision) of every number, so it stores this $A$ without trouble. Now form the dot products:

$$
A^\top A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}
$$

The difference was $\varepsilon = 10^{-8}$. Now it is $\varepsilon^2 = 10^{-16}$, and it stands next to a 1. That is one digit more than float64 has: it stores $1 + 10^{-16}$ as $1$. All four entries are then equal, and such a matrix has no inverse. The difference is lost before you solve anything, and no error was raised.

**When two columns differ in direction by about $\varepsilon$, what tells them apart in $A^\top A$ has only the size $\varepsilon^2$.** A difference in the 8th digit moves to the 16th. So with $A^\top A$ you can use only about half of the digits you have.

## Orthogonalise instead

[Gram–Schmidt](concept:gram-schmidt) does not form that product. It subtracts. Run it on the same $A$:

- $a_0$ has the length $\sqrt{1 + \varepsilon^2}$, which float64 stores as 1. So $q_0 = a_0 = (1, \varepsilon, 0)$.
- $q_0 \cdot a_1 = 1$, so $u_1 = a_1 - 1 \cdot q_0 = (0, -\varepsilon, \varepsilon)$.

The large part that the two columns share cancels. The difference is left alone, at its own size $\varepsilon$, and nothing larger stands next to it. Its length $\sqrt{2}\,\varepsilon$ goes into the corner of $R$.

![Left: $A$, whose columns differ only by $\varepsilon = 10^{-8}$ (orange). Top: in $A^\top A$ the difference is gone (red). Bottom: in $R$ it is still there (orange).](figure:squared)

For any $A$ with independent columns this gives $A = QR$, as in *What a Fit Can Reach*. $Q$ has $N$ rows and $n$ columns, and its columns are orthonormal: $Q^\top Q = I$. $R$ is $n \times n$, with zeros below its diagonal. The fit comes from a triangular system:

$$
R\,c = Q^\top y
$$

On paper it has the same solution as the normal equations. In float64 it keeps more digits, because $A^\top A$ is never formed:

![The samples of the third sample test, fitted with every degree from 1 to 10. Each grid line is a hundred times worse than the one below it. Dashed: what the judge allows.](figure:kept)

At the lowest degrees you could not tell the two ways apart. From degree 4 to degree 10 the normal equations lose nine digits, and $R\,c = Q^\top y$ loses three.

An error of $0.00003$ at degree 10, on a scale from 0 to 1, looks harmless. But much GPU code runs in float32, which keeps about 7 digits. There, for the same samples, the normal equations are already off by about $0.02$ at degree 6.

## Task

```python
def solve(x: np.ndarray, y: np.ndarray, degree: int, query: np.ndarray) -> np.ndarray
```

- `x` and `y` are float64 arrays of shape `(N,)`, the samples. `x[i]` is a pixel value, $0 \le x_i \le 1$. `y[i]` is its exposure, between about 0 and about 1 (noise puts a few slightly outside).
- `degree` is the degree $d$ of the polynomial, an integer with $0 \le d \le 10$. Write $n = d + 1$.
- $n \le N \le 2 \cdot 10^5$. `x` holds at least $n$ different values, so the columns of $A$ are independent. The darkest sample is at most $0.005$ and the brightest at least $0.995$.
- `query` is a float64 array of shape `(M,)`, $1 \le M \le 4096$: pixel values between 0 and 1, in any order. Often they are all the levels of an image, $0, \tfrac{1}{255}, \dots, 1$.
- Return a float64 array of shape `(n * n + M,)`, that is `np.concatenate([R.ravel(), values])`:
  - first the $n^2$ entries of $R$, row by row, with the zeros below the diagonal. $R$ is the triangular factor of $A = QR$, for the $A$ of this statement, with a positive diagonal;
  - then `values`: the fitted polynomial $c_0 + c_1 q + \dots + c_d q^d$ at every $q$ of `query`, in the order of `query`.
- Solutions run with numpy alone. You may call its QR factorisation, `np.linalg.qr`, or write Gram–Schmidt yourself. Read the Note first: the formula, coded word for word, loses digits too.
- The largest tests have $N = 2 \cdot 10^5$. A solution that works on whole columns is fast enough there. A Python loop over the samples is too slow.

## Judging

Your $R$ is not compared with the reference's, number by number. The judge uses what $R$ is for: with the right $R$, the matrix $A\,R^{-1}$ is $Q$, and its columns are orthonormal. An answer is accepted when all of these hold:

- $R$ is zero below its diagonal, each entry within $10^{-9}$ times the largest entry of $R$, and every number on its diagonal is positive.
- The columns of $Q = A\,R^{-1}$ are orthonormal: every entry of $Q^\top Q - I$ is at most $10^{-7}$ in size. Only the triangular factor of $A$ passes this.
- Every entry of `values` is within $10^{-7}$ of the reference's.

A solution that keeps the digits is right to about $10^{-9}$ in both checks, so the limits leave it room. A solution that goes through $A^\top A$ passes the tests of low degree and fails most of those of high degree.

## Example

```python
x = np.array([0.0, 0.0, 1.0, 1.0])
y = np.array([0.1, 0.3, 0.8, 1.0])
solve(x, y, 1, np.array([0.0, 0.5, 1.0]))
# [2.   1.   0.   1.   0.2  0.55 0.9 ]
#  R, row by row       values
```

These are two patches, a dark one and a bright one, each measured twice. The degree is 1, so $A$ has the two columns $a_0 = (1, 1, 1, 1)$ and $a_1 = (0, 0, 1, 1)$. Gram–Schmidt gives $q_0 = \left(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$ and $q_1 = \left(-\tfrac{1}{2}, -\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$, so

$$
R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix} \qquad Q^\top y = \begin{bmatrix} q_0 \cdot y \\ q_1 \cdot y \end{bmatrix} = \begin{bmatrix} 1.1 \\ 0.7 \end{bmatrix}
$$

The bottom row of $R\,c = Q^\top y$ says $c_1 = 0.7$. The top row says $2\,c_0 + 0.7 = 1.1$, so $c_0 = 0.2$. The fitted line is $0.2 + 0.7\,x$, and at the three queries it gives $0.2$, $0.55$ and $0.9$.

The second sample is a gamma curve fitted with degree 3, where the normal equations are still right to 14 digits. The third is a camera whose curve is steep at both ends, fitted with degree 9. There the normal equations are wrong by a few millionths, too little to see, so the difference is drawn once more, magnified.

## Note

- **Signs.** `np.linalg.qr(A)` returns a $Q$ and an $R$ with $QR = A$, but the diagonal of its $R$ may hold negative numbers. To make one of them positive, change the sign of that row of $R$ **and** of the same column of $Q$. Change only one of the two, and $Q$ no longer goes with $R$.
- **The size of $Q$.** By default `np.linalg.qr` returns the $Q$ you want, with $N$ rows and $n$ columns. With `mode="complete"` it has $N$ rows and $N$ columns: 320 GB at the largest $N$.
- **Gram–Schmidt with rounding.** The formula of *Six Numbers, One Rotation* takes every dot product with the column $a_k$ itself. On paper that is right. In float64 the computed $q$'s are not exactly at right angles, the errors add up, and at degree 10 the curve is off by $0.01$, worse than with the normal equations. Subtract the part along $q_0$ first, take the next dot product with **what is left**, and go on like that: each step then also takes off errors of the steps before.
- **Scaling the columns does not help here.** Dividing every column by its length cures columns of very different sizes. Nearly parallel columns stay nearly parallel.
- **What libraries do.** `np.polyfit`, `np.linalg.lstsq` and OpenCV's `cv2.createCalibrateDebevec`, which recovers a response curve from several exposures, use the SVD, another factorisation, on $A$ itself. They never form $A^\top A$ either.

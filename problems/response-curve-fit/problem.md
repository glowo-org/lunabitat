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
A camera does not store how much light reached a pixel. It stores a pixel value, and between the two stands a curve, the camera's **response**. The curve is not a straight line. Many cameras give the dark tones more pixel values than their share and squeeze the highlights. Some, like film, squeeze both ends. Every model has its own curve.

Any method that adds up light has to undo that curve first. HDR merging is the best-known one: it combines a short and a long exposure of a scene, and the sum only makes sense for values that are proportional to light.

So the curve is measured. You photograph a gray chart at several shutter times. Every patch in every frame gives one **sample**: the pixel value $x$ that the camera stored, and the exposure $y$ that the patch really received, which you know from the chart and the shutter time. Then you fit a curve through the samples. A common model is a polynomial of degree up to about 10 (Mitsunaga and Nayar, 1999).

![Samples of one camera (dots) and the polynomial of degree 9 fitted to them (green). The curve is steep at both ends, because this camera squeezes its shadows and its highlights.](figure:samples)

This is least squares, as in *The Line Nobody Is On*, with up to eleven unknowns in place of two. By hand you solved it with the normal equations. In code they take two lines, and at degree 10 those two lines return a curve that is wrong, without a warning. *What a Fit Can Reach* showed the other way, through $Q$ and $R$, and said that code prefers it. Here you see why, on numbers that a computer rounds, and you write that way in code.

## The fit as a system

The model is a polynomial of degree $d$ in the pixel value:

$$
y \approx c_0 + c_1 x + c_2 x^2 + \dots + c_d x^d
$$

The curve bends, but the unknowns are the coefficients $c_0, \dots, c_d$, and the model is a plain sum in them. That is all least squares asks for. Each sample gives one equation, and together they are a system $A\,c \approx y$ with one row per sample:

$$
A = \begin{bmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^d \\ 1 & x_2 & x_2^2 & \cdots & x_2^d \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_N & x_N^2 & \cdots & x_N^d \end{bmatrix}
$$

$A$ has $N$ rows and $n = d + 1$ columns. Count the columns from 0, as numpy does: column $k$ holds $x^k$ for every sample. Call it $a_k$.

Now look at these columns as curves.

![The powers $1, x, x^2, \dots, x^{10}$ for a pixel value $x$ between 0 and 1. The six lowest, from $1$ to $x^5$ (blue), are easy to tell apart. From $x^6$ on (orange) the curves nearly lie on each other.](figure:powers)

A pixel value lies between 0 and 1. There the high powers all look alike: flat near 0, then a steep rise to 1. Each column of $A$ is one of these curves, read at the samples. So the last columns of $A$ are nearly the same list of numbers. As arrows in space they point in nearly the same direction: with samples spread evenly, the angle between $a_9$ and $a_{10}$ is under $3^\circ$, and $a_{10}$ is even closer to a mix of all the columns before it.

That does not make the fit wrong. The best curve exists, and there is only one. But what separates $x^{10}$ from the lower powers is small, and it sits far down in the digits of $A$. A solver has to keep those digits.

## What squaring does

The normal equations are $A^\top A\,c = A^\top y$. The matrix $A^\top A$ holds the dot product of every pair of columns. To see what that does to columns that nearly agree, take the smallest example there is:

$$
A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} \qquad \varepsilon = 10^{-8}
$$

The two columns agree in their first entry. Below it they differ, by $\varepsilon$. That small number is all that tells them apart. float64 keeps about 16 digits of every number, so this $A$ is no trouble for it: each entry is stored on its own, the $1$ and the $\varepsilon$ alike.

Now form the dot products:

$$
A^\top A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}
$$

In $A$ the difference was $\varepsilon = 10^{-8}$. In $A^\top A$ it is $\varepsilon^2 = 10^{-16}$, and it stands next to a 1. That is one digit more than float64 has: it stores $1 + 10^{-16}$ as $1$.

![Left: $A$, whose columns differ only by $\varepsilon = 10^{-8}$ (orange). Top: $A^\top A$ as float64 stores it. The $\varepsilon^2$ is gone (red), and all four entries are equal. Bottom: the triangular factor $R$ of the same $A$, as float64 stores it. The difference is still there, in the corner (orange).](figure:squared)

The two stored columns are now the same column, and such a matrix has no inverse. Whatever solves the normal equations next starts from a matrix that has already lost the difference, and no error was raised.

This is the rule to take away. **When two columns differ in direction by about $\varepsilon$, what tells them apart in $A^\top A$ has only the size $\varepsilon^2$.** A difference in the 8th digit moves to the 16th. So with $A^\top A$ you can use only about half of the digits you have. (A later block measures this with the **condition number** of a matrix: about $2 \cdot 10^7$ for the powers at degree 10, and the square of that for $A^\top A$.)

## Orthogonalise instead

Gram–Schmidt, from *Six Numbers, One Rotation* and *What a Fit Can Reach*, does not multiply the columns of $A$ with each other and keep the products. It subtracts. Run it on the same $A$:

- $a_0$ has the length $\sqrt{1 + \varepsilon^2}$, which float64 stores as 1. So $q_0 = a_0 = (1, \varepsilon, 0)$.
- $q_0 \cdot a_1 = 1$, so $u_1 = a_1 - 1 \cdot q_0 = (0, -\varepsilon, \varepsilon)$.

The large part that the two columns share cancels. The difference is left alone, at its own size $\varepsilon$, and nothing larger stands next to it. Its length $\sqrt{2}\,\varepsilon$ goes into the corner of $R$, as the bottom of the figure shows.

For any $A$ with independent columns, Gram–Schmidt gives the factorisation of *What a Fit Can Reach*:

$$
A = QR
$$

$Q$ has $N$ rows and $n$ columns, and its columns are orthonormal: $Q^\top Q = I$. $R$ is an $n \times n$ matrix with zeros below its diagonal, and it keeps the dot products and the lengths that Gram–Schmidt finds on the way. The fit then comes from a triangular system, solved from the bottom row up:

$$
R\,c = Q^\top y
$$

On paper it has the same solution as the normal equations. In float64 it does not, because $A^\top A$ is never formed.

Look at the diagonal of $R$. $R_{jj}$ is the length of $u_j$, the part of column $j$ that the columns before it cannot reach. It says how much is new in column $j$. For the powers this shrinks fast: at degree 10, with samples spread evenly, the new part of the last column is about 200 000 times shorter than the column itself. That small part is what the fit depends on, and $R$ holds it as a plain number.

Two choices make $R$ unique, and this problem fixes both: the columns of $A$ stand in the order $1, x, \dots, x^d$, and every number on the diagonal of $R$ is positive.

How much does the way of solving matter in the end? Here is one set of samples, fitted with every degree from 1 to 10, in four ways:

![The samples of the third sample test, fitted with every degree from 1 to 10 on one machine. Each point is the largest error of the fitted curve. Each grid line is a hundred times worse than the one below it. Orange: the normal equations. Blue: $R\,c = Q^\top y$ with `np.linalg.qr`. Green and purple: $R\,c = Q^\top y$ with two ways of writing Gram–Schmidt, which the Note explains. Dashed: what the judge allows.](figure:kept)

Read the figure from the left. At the lowest degrees all four ways are right to 13 digits or more, and you could not tell them apart. Then the orange line climbs about twice as steeply as the green one: squaring doubles the digits that are lost. It crosses the dashed line after degree 8. The blue and the green line stay far below it up to degree 10.

The purple line is a surprise: it is Gram–Schmidt too, and it ends worse than the normal equations. It loses the right angles between the $q$'s. If you write Gram–Schmidt yourself, read the Note first.

In float64 the damage from the normal equations is small here: a few millionths at degree 9. But much GPU code runs in float32, which keeps about 7 digits. There the normal equations for these same samples are already off by about $0.02$ at degree 6, on a scale from 0 to 1, and at degree 10 no method has enough digits.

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
- Solutions run with numpy alone. You may call its QR factorisation, `np.linalg.qr`, or write Gram–Schmidt yourself. The Note says what to watch for in each case.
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

These are two patches, a dark one and a bright one, each measured twice. The degree is 1, so $A$ has the two columns $a_0 = (1, 1, 1, 1)$ and $a_1 = (0, 0, 1, 1)$.

Gram–Schmidt: $\lVert a_0 \rVert = 2$, so $q_0 = \left(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$. Then $q_0 \cdot a_1 = 1$ and $u_1 = a_1 - q_0 = \left(-\tfrac{1}{2}, -\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}\right)$. Its length is 1, so $q_1 = u_1$.

$$
R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix} \qquad Q^\top y = \begin{bmatrix} q_0 \cdot y \\ q_1 \cdot y \end{bmatrix} = \begin{bmatrix} 1.1 \\ 0.7 \end{bmatrix}
$$

The bottom row of $R\,c = Q^\top y$ says $c_1 = 0.7$. The top row says $2\,c_0 + 0.7 = 1.1$, so $c_0 = 0.2$. The fitted line is $0.2 + 0.7\,x$. It passes through the mean of each pair of samples, $0.2$ at $x = 0$ and $0.9$ at $x = 1$, and at the three queries it gives $0.2$, $0.55$ and $0.9$.

The second sample is a gamma curve fitted with degree 3, where the normal equations are still right to 14 digits. The third is a camera whose curve is steep at both ends, fitted with degree 9: a curve that fails there is wrong by a few millionths, less than a pixel of the picture, so the difference is drawn once more, magnified.

## Note

- **Signs.** `np.linalg.qr(A)` returns a $Q$ and an $R$ with $QR = A$, but the diagonal of its $R$ may hold negative numbers, as *What a Fit Can Reach* warned. To make one of them positive, change the sign of that row of $R$ **and** of the same column of $Q$. The product stays $A$. Change only one of the two, and $Q$ no longer goes with $R$.
- **The size of $Q$.** By default `np.linalg.qr` returns the $Q$ you want, with $N$ rows and $n$ columns. With `mode="complete"` it has $N$ rows and $N$ columns: 320 GB at the largest $N$.
- **Gram–Schmidt with rounding.** In *Six Numbers, One Rotation* you made $u_3$ by taking both dot products with $a_3$ itself. On paper that is right. In float64 the computed $q$'s are not exactly at right angles, and the errors add up: this is the purple line. It is better to subtract the part along $q_0$ first, take the next dot product with **what is left**, subtract again, and go on like that. Each step then also takes off errors of the steps before: this is the green line.
- **Do not judge a fit by its coefficients.** For the third sample test they run into the thousands and change sign from one to the next: $\dots, 4032, -6293, 5941, \dots$ Rounding changes them far more than it changes the curve, so the judge compares the curve and not $c$.
- **What libraries do.** `np.polyfit` and `np.linalg.lstsq` use the SVD, a factorisation of a later block, on $A$ itself and never form $A^\top A$. OpenCV's `cv2.createCalibrateDebevec`, which recovers a response curve from several exposures, does the same.
- **Scaling the columns does not help here.** Columns of very different sizes can make $A^\top A$ look just as bad, and dividing every column by its length cures that. Nearly parallel columns stay nearly parallel however you scale them.

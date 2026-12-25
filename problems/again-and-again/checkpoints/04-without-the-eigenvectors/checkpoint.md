---
title: Without the eigenvectors
kind: answer
fields: [x3, rq]
up_to_x3: scale
label_x3: "$x_3 = M^3 x_0$ for $M = {{ pw.M | tex }}$ and $x_0 = ({{ power.x0 | join(', ') }})$, or any multiple of it: pixel 1 in the top box, pixel 2 in the bottom box"
label_rq: "The Rayleigh quotient $\dfrac{x_3 \cdot M x_3}{x_3 \cdot x_3}$ of that vector: one number; it may be an expression, such as (3*13 + 1*4)/(3^2 + 1^2)"
---
So far you found the eigenvectors first, and they gave you the powers. For a matrix with two rows that is easy. A filter over a whole image is a matrix with millions of rows: nobody solves $\det(A - \lambda I) = 0$ for it, but one multiplication by it is cheap. So go the other way round: multiply a few times, and read an eigenvector and its eigenvalue off the result.

## A filter that is not a blur

Take two pixels, and a filter whose weights do not add up to 1:

$$
M = {{ pw.M | tex }}
$$

The weights are larger than in a real filter, so that you can work with whole numbers, and a pixel may be negative.

One pass turns the pixels $(u, v)$ into $({{ pw.row1 }},\ {{ pw.row2 }})$. Nothing comes to rest here: the numbers grow with every pass. What settles is the **pattern**, the ratio between the two pixels. Start from

$$
x_0 = {{ power.x0 | tex }}
$$

![The start $x_0$ and the pixels after one pass, $M x_0$, as arrows: pixel 1 ($u$) to the right and pixel 2 ($v$) upwards.](figure:first_pass)

## The Rayleigh quotient

After three passes the pattern has nearly settled, so $x_3$ is close to an eigenvector. How do you read its eigenvalue? For an eigenvector, both entries of $Mx$ are $\lambda$ times those of $x$. For a vector that is only close, the two entries give two different numbers. The **Rayleigh quotient** makes one number of them:

$$
r(x) = \frac{x \cdot Mx}{x \cdot x}
$$

If $x$ is an eigenvector, then $Mx = \lambda x$, and $r(x)$ is exactly $\lambda$. For example, with the matrix $\begin{bmatrix} 4 & 1 \\ 1 & 1 \end{bmatrix}$ and $x = (3, 1)$ you get $Mx = (13, 4)$ and

$$
r(x) = \frac{3 \cdot 13 + 1 \cdot 4}{3^2 + 1^2} = \frac{43}{10}
$$

## Task

1. Apply your filter three times: find $x_3 = M^3 x_0$.
2. Find the Rayleigh quotient $r(x_3)$, with your $M$.

## What to submit

- $x_3$: pixel 1 in the top box, pixel 2 in the bottom box. Only its direction counts, so any multiple of it passes. You may divide the two numbers by a common factor whenever they have one.
- $r(x_3)$: one number. You may leave the arithmetic to the form: `(3*13 + 1*4)/(3^2 + 1^2)`.

The quotient must be exact. The eigenvalue itself is close to it, and does not pass.

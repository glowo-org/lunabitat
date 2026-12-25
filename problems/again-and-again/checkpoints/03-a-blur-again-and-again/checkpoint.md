---
title: A blur, again and again
kind: answer
fields: [xk, detail]
label_xk: "The three pixels after {{ bl.k }} passes of the kernel $({{ bl.kernel | join(',\\ ') }})$ on the ring, starting from $x_0 = ({{ bl.x | join(', ') }})$: pixel 1 in the top box, then pixel 2 and pixel 3; an entry may be an expression, such as 5*(3/7)^4"
label_detail: "The number $f$ for which every pixel's detail after {{ bl.k }} passes is $f$ times its detail at the start (the detail of a pixel is its value minus the mean of the three pixels)"
---
One pass of a small blur changes an image only a little. For a stronger blur, a program runs the same pass again and again. Each pass is the same matrix, so this is a power of a matrix once more.

## A ring of three pixels

Take a very small image: three pixels in a ring, so that each pixel has the other two as its neighbours. One pass replaces every pixel by $1 - 2a$ times itself plus $a$ times each neighbour. That is the kernel $(a,\ 1 - 2a,\ a)$. On the column $x$ of the three pixels it is the matrix

$$
B = \begin{bmatrix} 1 - 2a & a & a \\ a & 1 - 2a & a \\ a & a & 1 - 2a \end{bmatrix}
$$

## Your image

Your kernel is $({{ bl.kernel | join(",\\ ") }})$, so

$$
B = {{ bl.B | tex }} \qquad x_0 = {{ bl.x | tex }}
$$

![The three pixels of $x_0$ with their brightness. On the ring, pixel 1 and pixel 3 are neighbours too.](figure:three_pixels)

A blur removes detail. The **detail** of a pixel is its value minus the mean of the three pixels: the pixels $(5, 2, 2)$ have the mean 3 and the details $(2, -1, -1)$. After $k$ passes of your blur, the detail of every pixel is one and the same number $f$ times its detail at the start.

## Task

1. Find the pixels $x_{ {{ bl.k }} } = B^{ {{ bl.k }} } x_0$ after {{ bl.k }} passes.
2. Find the number $f$ for those {{ bl.k }} passes.

## What to submit

- $x_{ {{ bl.k }} }$: pixel 1 in the top box, then pixel 2 and pixel 3. An entry may be an expression, such as `5*(3/7)^4`.
- $f$: one number. It is negative if the details have changed their signs.

Both must be exact.

<!-- hints -->
What does one pass do to three equal pixels?

<!-- hint -->
And what does it do to the details alone?
<!-- /hints -->

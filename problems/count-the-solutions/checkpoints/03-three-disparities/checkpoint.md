---
title: Three disparities
kind: answer
fields: [k, plane]
label_k: "The disparity $k$ for which $Sq = b$ has a solution, where $S = {{ S | tex }}$ and $b = {{ [dis[0], dis[1], 'k'] | tex }}$"
label_plane: "With that $k$, the solution whose $h$ is ${{ h0 }}$: $u$ in the top box, $v$ in the middle, $h$ in the bottom"
---
## Disparity as a function of the pixel

A stereo camera has two lenses side by side. A point of the scene shows up a little further left in the right image than in the left one. That shift, in pixels, is the **disparity** of its pixel. Near things shift a lot, and far things hardly at all. *Depth from Two Cameras* measures the shift for every pixel and works out the depth from it.

Checkpoint 2 wrote a plane of space as four numbers with a free scale. To a stereo camera a plane looks simpler. Over a flat surface, such as a table top, a wall or the road, the disparity $d$ of the pixel $(x, y)$ is

$$
d = u\,x + v\,y + h
$$

This is exact for the disparity, though not for the depth; that is one reason why stereo code works with disparities. The three numbers have a simple meaning:

- $u$ is how much the disparity grows from one pixel to the next one on its right;
- $v$ is how much it grows from one pixel to the next one below;
- $h$ is the disparity at the pixel $(0, 0)$.

The vector $q = (u, v, h)$ is the plane as the camera sees it, and this time there is no scale to choose. For example, $q = (1, 2, 3)$ gives the pixel $(4, 5)$ the disparity $4 + 10 + 3 = 17$.

## Three samples, three equations

Each sample, a pixel with its disparity, is one equation for $u$, $v$ and $h$. The camera looks at three pixels of one surface:

- the pixel $({{ pix[0] | join(', ') }})$, with disparity ${{ dis[0] }}$;
- the pixel $({{ pix[1] | join(', ') }})$, with disparity ${{ dis[1] }}$;
- the pixel $({{ pix[2] | join(', ') }})$, where the matcher found nothing. Call the missing disparity $k$.

![Your three pixels in the image, $y$ down, each with its disparity.](figure:three_samples)

As a matrix equation, the three equations are

$$
S q = b \qquad S = {{ S | tex }} \qquad q = \begin{bmatrix} u \\ v \\ h \end{bmatrix} \qquad b = {{ [dis[0], dis[1], 'k'] | tex }}
$$

Row $i$ of $S$ is $(x_i, y_i, 1)$, as in the matrix of *Three Matches, One Affine Map*. What is new since checkpoint 2 is the right-hand side: it is not zero.

## A right-hand side in the elimination

A row operation works on whole equations. So the right-hand side goes through every operation together with its row, as it did in *Three Matches, One Affine Map*. Here is a small system with other numbers, to show what can happen:

$$
\begin{aligned} x + 2y &= 3 \\ 2x + 4y &= k \end{aligned}
$$

Subtract 2 times the first equation from the second:

$$
\begin{aligned} x + 2y &= 3 \\ 0 &= k - 6 \end{aligned}
$$

The left side of the second equation is gone, but its right side is not. The equation $0 = k - 6$ is false for every $x$ and $y$, unless $k = 6$. So the system has a solution for $k = 6$, and for no other $k$.

With $k = 6$ the second equation reads $0 = 0$, and you can drop it. What is left, $x + 2y = 3$, has a free variable, $y$, and each value of $y$ gives one solution: $y = 1$ gives $x = 1$, and $y = 0$ gives $x = 3$.

## Task

Eliminate in $Sq = b$, and carry $k$ along as a letter.

1. Find the value of $k$ for which the system has a solution.
2. With that $k$, find the solution whose $h$ is ${{ h0 }}$: the plane through the three samples that has disparity ${{ h0 }}$ at the pixel $(0, 0)$.

## What to submit

- $k$.
- The plane of the second question: $u$ in the top box, $v$ in the middle, $h$ in the bottom. Type $h$ too, although it is given.

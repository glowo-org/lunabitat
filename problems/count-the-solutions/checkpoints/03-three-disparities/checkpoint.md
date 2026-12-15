---
title: Three disparities
kind: answer
fields: [k, plane]
label_k: "The disparity $k$ for which $Sq = b$ has a solution, where $S = {{ S | tex }}$ and $b = {{ [dis[0], dis[1], 'k'] | tex }}$"
label_plane: "With that $k$, the solution whose $h$ is ${{ h0 }}$: $u$ in the top box, $v$ in the middle, $h$ in the bottom"
---
## Disparity as a function of the pixel

A stereo camera has two lenses side by side. A point of the scene shows a little further left in the right image than in the left one, and that shift, in pixels, is the **disparity** of its pixel. Near things shift a lot and far things hardly at all: *Depth from Two Cameras* measures the shift for every pixel, and depth is worked out from it.

Checkpoint 2 wrote a plane of space as four numbers with a free scale. To a stereo camera a plane looks simpler. Over a flat surface, such as a table top, a wall or the road, the disparity $d$ of the pixel $(x, y)$ is

$$
d = u\,x + v\,y + h
$$

This holds exactly for the disparity. It does not hold for the depth, which is one reason why stereo code works with disparities. Here $u$ is what the disparity gains from one pixel to the next on its right, $v$ what it gains from one pixel to the next below, and $h$ is the disparity at the pixel $(0, 0)$. The three numbers $q = (u, v, h)$ are the plane as the camera sees it, and this time there is no scale to choose.

## Three samples, three equations

Each sample, a pixel with its disparity, is one equation for $u$, $v$ and $h$. The camera looks at three pixels of one surface:

- the pixel $({{ pix[0] | join(', ') }})$, with disparity ${{ dis[0] }}$;
- the pixel $({{ pix[1] | join(', ') }})$, with disparity ${{ dis[1] }}$;
- the pixel $({{ pix[2] | join(', ') }})$, where the matcher found nothing. Call the missing disparity $k$.

With a matrix, the three equations are

$$
S q = b \qquad S = {{ S | tex }} \qquad q = \begin{bmatrix} u \\ v \\ h \end{bmatrix} \qquad b = {{ [dis[0], dis[1], 'k'] | tex }}
$$

Row $i$ of $S$ is $(x_i, y_i, 1)$, as in the matrix of *Three Matches, One Affine Map*. What is new since checkpoint 2 is the right-hand side: it is not zero.

## A right-hand side in the elimination

A row operation works on whole equations, so the right-hand side goes through every operation along with its row, as it did in *Three Matches, One Affine Map*. A small system with other numbers shows what can happen to it:

$$
\begin{aligned} x + 2y &= 3 \\ 2x + 4y &= k \end{aligned}
$$

Subtract 2 times the first equation from the second:

$$
\begin{aligned} x + 2y &= 3 \\ 0 &= k - 6 \end{aligned}
$$

The left side of the second equation is gone, and its right side is not. An equation $0 = k - 6$ holds for no $x$ and $y$ at all, unless $k = 6$. So the system has a solution for $k = 6$ and for no other $k$.

With $k = 6$ the second equation reads $0 = 0$ and can be dropped. What is left, $x + 2y = 3$, has a free variable, $y$, and each value of $y$ gives one solution: $y = 1$ gives $x = 1$, and $y = 0$ gives $x = 3$.

## Task

Eliminate in $Sq = b$, with $k$ carried along as a letter.

1. Find the value of $k$ for which the system has a solution.
2. With that $k$, find the solution whose $h$ is ${{ h0 }}$: the plane through the three samples that has disparity ${{ h0 }}$ at the pixel $(0, 0)$.

## What to submit

- $k$.
- The plane of the second question: $u$ in the top box, $v$ in the middle, $h$ in the bottom. Type $h$ too, although it is given.

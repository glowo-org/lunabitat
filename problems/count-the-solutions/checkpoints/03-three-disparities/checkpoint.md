---
title: Three disparities
kind: answer
fields: [k, plane]
label_k: "The disparity $k$ for which $Sq = b$ has a solution, where $S = {{ S | tex }}$ and $b = {{ [dis[0], dis[1], 'k'] | tex }}$"
label_plane: "With that $k$, the solution whose $h$ is ${{ h0 }}$: $u$ in the top box, $v$ in the middle, $h$ in the bottom"
---
A stereo camera has two lenses side by side. A point of the scene shows up a little further left in the right image than in the left one. That shift, in pixels, is the **disparity** of its pixel.

Over a flat surface, such as a table top, a wall or the road, the disparity $d$ of the pixel $(x, y)$ is

$$
d = u\,x + v\,y + h
$$

So the vector $q = (u, v, h)$ is the plane as the camera sees it, and $h$ is the disparity at the pixel $(0, 0)$. Every multiple of $\pi$ in checkpoint 2 was the same plane. Here another $q$ is another plane.

## Three samples, three equations

The camera looks at three pixels of one surface:

- the pixel $({{ pix[0] | join(', ') }})$, with disparity ${{ dis[0] }}$;
- the pixel $({{ pix[1] | join(', ') }})$, with disparity ${{ dis[1] }}$;
- the pixel $({{ pix[2] | join(', ') }})$, where the matcher found nothing. Call the missing disparity $k$.

![Your three pixels in the image, $y$ down, each with its disparity.](figure:three_samples)

Each sample is one equation for $u$, $v$ and $h$. Together they are

$$
S q = b \qquad S = {{ S | tex }} \qquad q = \begin{bmatrix} u \\ v \\ h \end{bmatrix} \qquad b = {{ [dis[0], dis[1], 'k'] | tex }}
$$

What is new since checkpoint 2 is the right-hand side: it is not zero. A row operation works on whole equations, so $b$ goes through every operation together with $S$, and $k$ comes along as a letter.

## Task

1. Find the value of $k$ for which the system has a solution.
2. With that $k$, find the solution whose $h$ is ${{ h0 }}$: the plane through the three samples that has disparity ${{ h0 }}$ at the pixel $(0, 0)$.

## What to submit

- $k$.
- The plane of the second question: $u$ in the top box, $v$ in the middle, $h$ in the bottom. Type $h$ too, although it is given.

<!-- hints -->
After elimination, what is left of row 3?

<!-- hint -->
Zero on the left: what about the right side?
<!-- /hints -->

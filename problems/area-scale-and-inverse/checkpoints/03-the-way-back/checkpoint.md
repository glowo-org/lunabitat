---
title: The way back
kind: answer
fields: [inverse, point]
label_inverse: "{% if affine.mode == 'forward' %}The matrix $N$, two rows and three columns, of the map that takes every pixel of the output back to its place in the source, for the warp $M = {{ affine.G | tex }}${% else %}The matrix $M$, two rows and three columns, of the map that takes every point of the source to its place in the output, for the loop's matrix $N = {{ affine.G | tex }}${% endif %}: entry by entry as you would write it on paper"
label_point: "{% if affine.mode == 'forward' %}The point of the source that the warp sends to the output pixel $({{ affine.w | join(', ') }})${% else %}The place in the output of the keypoint that sits at $({{ affine.w | join(', ') }})$ in the source{% endif %}: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
A warp is described by one map and computed with another, the one that **undoes** it. Here you write that second map.

## The inverse of a matrix

The **inverse** of a square matrix $A$ is the matrix $A^{-1}$ that undoes it: $A^{-1} A = I$, the identity matrix, so ${A^{-1}(Ax) = x}$ for every vector $x$. For two rows and two columns there is a formula. Swap the two entries on the diagonal, change the sign of the other two, and multiply the result by $A$:

$$
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} ad - bc & 0 \\ 0 & ad - bc \end{bmatrix}
$$

That is the identity times the determinant of $A$. Divide by it, and you have the inverse:

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

The division makes sense: $A$ multiplies every area by $\det A$, so the map that undoes it must divide every area by $\det A$. When the determinant is 0, the formula would divide by 0, and $A$ has no inverse.

## A map with a shift

A warp also **shifts**, so its matrix has a third column:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} \quad \text{sends the point } z \text{ to } A z + t, \qquad A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad t = \begin{bmatrix} t_x \\ t_y \end{bmatrix}
$$

The map that undoes this is of the same kind, so it is a matrix with two rows and three columns too.

{% if affine.mode == "forward" -%}
## Your warp

A warp sends each point of the source image to its place in the output with the matrix

$$
M = {{ affine.G | tex }}
$$

The loop that fills the output needs the other direction: the matrix $N$ that takes every pixel of the output back to the point of the source it came from.

![Left: a square of 16 by 16 pixels in the source; its edges from the origin are blue and orange. Right: where $M$ puts it in the output, and the pixel $w$ of the task. Both are screens, with $y$ down.](figure:your_warp)

## Task

1. Write $N$.
2. The loop arrives at the output pixel $w = ({{ affine.w | join(", ") }})$. At which point of the source does it read the colour?
{%- else -%}
## Your warp

A library hands you the matrix that its warp loop works with:

$$
N = {{ affine.G | tex }}
$$

For each pixel of the output, $N$ gives the point of the source where the loop reads the colour. Your source image comes with labels, keypoints marked on it by hand, and they have to move with the picture. That takes the other direction: the matrix $M$ that takes every point of the source to its place in the output.

![Left: a square of 16 by 16 pixels in the output; its edges from the origin are blue and orange. Right: the points of the source that $N$ reads for it, and the keypoint $w$ of the task. Both are screens, with $y$ down.](figure:your_warp)

## Task

1. Write $M$.
2. A keypoint sits at $w = ({{ affine.w | join(", ") }})$ in the source. Where is it in the output?
{%- endif %}

## What to submit

- ${{ "N" if affine.mode == "forward" else "M" }}$, entry by entry as you would write it on paper: the form shows two rows of three boxes.
- The point: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

Nothing here depends on which way the $y$ axis points.

<!-- hints -->
$w = Az + t$: how do you get $z$ alone?

<!-- hint -->
Open the bracket: what is the third column?
<!-- /hints -->

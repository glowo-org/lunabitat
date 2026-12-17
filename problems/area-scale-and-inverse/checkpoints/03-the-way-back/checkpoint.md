---
title: The way back
kind: answer
fields: [inverse, point]
label_inverse: "{% if affine.mode == 'forward' %}The matrix $N$, two rows and three columns, of the map that takes every pixel of the output back to its place in the source, for the warp $M = {{ affine.G | tex }}${% else %}The matrix $M$, two rows and three columns, of the map that takes every point of the source to its place in the output, for the loop's matrix $N = {{ affine.G | tex }}${% endif %}: entry by entry as you would write it on paper"
label_point: "{% if affine.mode == 'forward' %}The point of the source that the warp sends to the output pixel $({{ affine.w | join(', ') }})${% else %}The place in the output of the keypoint that sits at $({{ affine.w | join(', ') }})$ in the source{% endif %}: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
## A warp runs backwards

*Affine Warp* fills its output image pixel by pixel. For each pixel of the output it asks where that pixel **came from** in the source image, and reads the colour there. Why not push each pixel of the source forward to its new place? Look at what happens:

![An example warp that enlarges a little. Left: the pixels of the source pushed forward onto the output (dots). The white pixels of the output got none: they are holes. Right: every pixel of the output pulled back into the source (green dots). Each one lands somewhere between the pixels of the source, and its colour is read there.](figure:push_or_pull)

So a warp is described by one map, from the source to the output, and computed with another, from the output back to the source. Each of the two **undoes** the other.

## The inverse of a matrix

The **inverse** of a square matrix $A$ is the matrix $A^{-1}$ that undoes it: $A^{-1}(Ax) = x$ for every vector $x$. In one line,

$$
A^{-1} A = I
$$

where $I$ is the identity matrix, with ones on its diagonal and zeros elsewhere. For two rows and two columns there is a formula. Swap the two entries on the diagonal, change the sign of the other two, and multiply the result by $A$:

$$
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} ad - bc & 0 \\ 0 & ad - bc \end{bmatrix}
$$

That is the identity times the determinant of $A$. Divide by it, and you have the inverse:

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

The division makes sense. $A$ multiplies every area by $\det A$, so the map that undoes it must divide every area by $\det A$. A matrix whose determinant is 0 leaves nothing to divide by, and it has no inverse. A later checkpoint is about such a matrix.

## A map with a shift

A warp turns and stretches, and it also **shifts**. As in *Three Matches, One Affine Map* and *Order of Composition*, a matrix with two rows and three columns holds both parts:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} \qquad \text{sends the point } z \text{ to } \quad A z + t \qquad \text{with} \quad A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad t = \begin{bmatrix} t_x \\ t_y \end{bmatrix}
$$

First the block $A$ acts on the point. Then the last column $t$ is added.

![An example on the letter F (dashed): first the block $A$ turns and enlarges it (light purple), then the shift $t$ moves the result (purple).](figure:block_then_shift)

The map that undoes this is of the same kind: a block and a shift of its own. So it is a matrix with two rows and three columns too.

{% if affine.mode == "forward" -%}
## Your warp

A warp sends each point of the source image to its place in the output with the matrix

$$
M = {{ affine.G | tex }}
$$

The loop that fills the output needs the other direction: the matrix $N$, with two rows and three columns, that takes every pixel of the output back to the point of the source it came from.

![Left: a square of 16 by 16 pixels in the source; its edges from the origin are blue and orange. Right: where $M$ puts it in the output, and the output pixel $w = ({{ affine.w | join(", ") }})$ of the task. Both are screens, with $y$ down.](figure:your_warp)

## Task

1. Write $N$.
2. The loop arrives at the output pixel $({{ affine.w | join(", ") }})$. At which point of the source does it read the colour?
{%- else -%}
## Your warp

A library hands you the matrix that its warp loop works with:

$$
N = {{ affine.G | tex }}
$$

For each pixel of the output, $N$ gives the point of the source where the loop reads the colour. Your source image comes with labels, keypoints marked on it by hand, and they have to move with the picture. That takes the other direction: the matrix $M$, with two rows and three columns, that takes every point of the source to its place in the output.

![Left: a square of 16 by 16 pixels in the output; its edges from the origin are blue and orange. Right: the points of the source that $N$ reads for it, and the keypoint $w = ({{ affine.w | join(", ") }})$ of the task. Both are screens, with $y$ down.](figure:your_warp)

## Task

1. Write $M$.
2. A keypoint sits at $({{ affine.w | join(", ") }})$ in the source. Where is it in the output?
{%- endif %}

## What to submit

- ${{ "N" if affine.mode == "forward" else "M" }}$, entry by entry as you would write it on paper: the form shows two rows of three boxes.
- The point: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

Nothing here depends on which way the $y$ axis points.

## Note

A map made of two steps is undone step by step. Think about which of the two steps you undo first.

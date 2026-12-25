---
title: Same Map, Other Axes
subject: linalg
rating: 1200
tags: [linear-algebra, color, camera]
similar: [coordinates-in-a-basis, rotate-about-centre, area-scale-and-inverse, build-a-transform, columns-of-a-matrix]
skills: [change-of-basis, basis-and-dimension]
assumes: [basis-and-dimension]
gist: "Change of basis by hand: the matrix that turns RGB numbers into luma and chroma, the RGB matrix of a saturation change as P D P^-1, the motion of a camera rewritten for another axis convention as S R S^-1, and a 2x2 map moved between the usual basis and its own."
composer: Fable 5.2
reviewer: Opus 5.5
---
A camera stores a pixel as three numbers: red, green and blue. A video codec stores the same pixel as three other numbers: one for brightness and two for colour. OpenCV says that the $y$ axis of a camera points down. OpenGL says that it points up. Nobody here is wrong. Each has chosen a **basis**, a set of axes, and writes its numbers along those axes.

In another basis a vector gets other coordinates. A **map** gets another matrix:

![One map, drawn on two kinds of paper. The dashed shape goes in, and the purple shape comes out. Only the lines on the paper differ.](figure:two_grids)

$$
\text{on squared paper:} \ \begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix} \qquad\qquad \text{along } u \text{ and } v\text{:} \ \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

The first matrix does not tell you much. The second one you can read: nothing changes along $u$, and everything along $v$ becomes 4 times as long.

In vision you often know a map in one set of axes, and have your numbers in another. The goal of this problem is to find the matrix of the same map in the axes you need. The way is always the same: convert into the basis where the map is known, apply the map there, and convert back.

You need [coordinates in a basis](concept:basis-and-dimension), as in *A Grid of Your Own*, the [inverse of a matrix](concept:matrix-inverse), as in *Undoing a Warp*, and the [product of matrices](concept:matrix-multiplication) with its order, as in *Order of Composition*. You work by hand: you type vectors and matrices into a form, and every attempt gets other numbers.

Vectors are columns, and a matrix acts on the vector to its right. The vectors of a basis are always written as the **columns** of a matrix, which is called $P$. The answers are whole numbers and small fractions; type a fraction as `2/3`.

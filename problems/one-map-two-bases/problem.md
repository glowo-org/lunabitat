---
title: Same Map, Other Axes
subject: linalg
rating: 1200
tags: [linear-algebra, color, camera]
similar: [coordinates-in-a-basis, rotate-about-centre, area-scale-and-inverse, build-a-transform, columns-of-a-matrix]
skills: [change-of-basis, basis]
gist: "Change of basis by hand: the matrix that turns RGB numbers into luma and chroma, the RGB matrix of a saturation change as P D P^-1, the motion of a camera rewritten for another axis convention as S R S^-1, and a 2x2 map moved between the usual basis and its own."
composer: Fable 5.2
reviewer: Opus 5.5
---
A camera stores a pixel as three numbers: red, green and blue. A video codec stores the same pixel as three other numbers: one for brightness and two for colour. OpenCV says that the $y$ axis of a camera points down. OpenGL says that it points up. Nobody here is wrong. Each has chosen a **basis**, a set of axes, and writes its numbers along those axes.

*A Grid of Your Own* showed what a change of basis does to a vector: the vector stays where it is, and its coordinates change. This problem is about what it does to a **map**.

![One map, drawn on two kinds of paper. The dashed shape is what goes into the map, and the purple shape is what comes out. Left: squared paper. Right: paper ruled along the arrows $u$ and $v$. Both pictures show the same two shapes at the same places.](figure:two_grids)

Look at the left picture. On squared paper the matrix of this map is

$$
\begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix}
$$

and these four numbers do not tell you much. Now look at the right picture. It shows the same map, and only the lines on the paper are different. The dashed shape is one cell of this paper. The purple shape is as wide as before in the direction of $u$, and 4 cells long in the direction of $v$. On this paper the matrix of the map is

$$
\begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

So a map does not have one matrix. It has one matrix for every basis, and in a well-chosen basis the matrix is simple.

Vision code uses this all the time. Sometimes you know what you want in a basis where it is easy to say, and you need the matrix that does it to the numbers you really have. Sometimes a matrix comes from a program that uses other axes than yours, and you need the same map in your axes. Both are done in the same way: convert into the basis where the map is known, apply the map there, and convert back.

You need coordinates in a basis (*A Grid of Your Own*), the inverse of a matrix (*Undoing a Warp*), and the product of matrices with its order and the rigid motions $RX + t$ (*Order of Composition*). You work by hand: you type vectors and matrices into a form, and every attempt gets other numbers.

Three conventions hold everywhere. Vectors are columns. A matrix acts on the vector to its right. And the vectors of a basis are always written as the **columns** of a matrix, which is called $P$. The answers are whole numbers and small fractions; type a fraction as `2/3`.

---
title: From space to paper
kind: answer
fields: [P, c]
shape_P: free
label_P: "The matrix $P$ of the drawing that puts $e_1$ at $({{ p1 | join(', ') }})$, $e_2$ at $({{ p2 | join(', ') }})$ and $e_3$ at $({{ p3 | join(', ') }})$: one row per line, entries separated by spaces"
label_c: "The point of the paper where the corner $({{ corner | join(', ') }})$ is drawn: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
To draw a box on squared paper, you need a map from space to the paper. A point of space has three coordinates, and a point of the paper has two. The simplest such map is the one you use every time you sketch a cube: choose where one step along each of the three axes goes on the paper. After that, the place of every other point is fixed. This map is linear.

Space has three basis vectors, one step along each axis:

$$
e_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} \qquad e_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} \qquad e_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
$$

Every point of space is a walk along them: $(x, y, z) = x\,e_1 + y\,e_2 + z\,e_3$.

## Your drawing

The origin of space is drawn at the origin of the paper, and

- $e_1$ is drawn at the point $({{ p1 | join(", ") }})$ of the paper;
- $e_2$ is drawn at $({{ p2 | join(", ") }})$;
- $e_3$ is drawn at $({{ p3 | join(", ") }})$.

![Left: the box of the task in space, with the three basis vectors at the origin. Right: the paper, with the three arrows that your drawing makes of them.](figure:box_and_paper)

The drawing is linear: a combination of points of space is drawn at the same combination of their points on the paper.

## Task

1. Write the matrix $P$ of the drawing: the matrix for which $PX$ is the point of the paper where $X$ is drawn, for every point $X$ of space. You have to find out yourself how many rows and columns it has.
2. A box has one corner at the origin, and its edges lie along the three axes. The opposite corner is at $({{ corner | join(", ") }})$. Where on the paper is that opposite corner drawn?

## What to submit

- $P$, typed as you would write it on paper: one row per line, entries separated by spaces. The form does not show how many rows and columns it expects.
- The point of the paper: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

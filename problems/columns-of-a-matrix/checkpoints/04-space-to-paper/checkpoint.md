---
title: From space to paper
kind: answer
fields: [P, c]
shape_P: free
label_P: "The matrix $P$ of the drawing that puts $e_1$ at $({{ p1 | join(', ') }})$, $e_2$ at $({{ p2 | join(', ') }})$ and $e_3$ at $({{ p3 | join(', ') }})$: one row per line, entries separated by spaces"
label_c: "The point of the paper where the corner $({{ corner | join(', ') }})$ is drawn: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
To draw a box on squared paper, you need a map from space to the paper. You use one every time you sketch a cube: you choose where one step along each of the three axes goes on the paper, and the place of every other point follows. This map is linear: a combination of points of space is drawn at the same combination of their points on the paper.

The three steps are the basis vectors of space: $e_1 = (1, 0, 0)$, $e_2 = (0, 1, 0)$ and $e_3 = (0, 0, 1)$.

## Your drawing

The origin of space is drawn at the origin of the paper, and

- $e_1$ is drawn at the point $({{ p1 | join(", ") }})$ of the paper;
- $e_2$ is drawn at $({{ p2 | join(", ") }})$;
- $e_3$ is drawn at $({{ p3 | join(", ") }})$.

![Left: the box of the task in space, with the three basis vectors at the origin. Right: the paper, with the three arrows that your drawing makes of them.](figure:box_and_paper)

## Task

1. Write the matrix $P$ of the drawing: the matrix for which $PX$ is the point of the paper where $X$ is drawn, for every point $X$ of space. How many rows and columns it has is for you to work out.
2. A box has one corner at the origin, and its edges lie along the three axes. The opposite corner is at $({{ corner | join(", ") }})$. Where on the paper is that opposite corner drawn?

## What to submit

- $P$, typed as you would write it on paper: one row per line, entries separated by spaces. The form does not show how many rows and columns it expects.
- The point of the paper: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

<!-- hints -->
Which column of $P$ is $P e_1$?

<!-- hint -->
How many numbers does one column of $P$ hold?
<!-- /hints -->

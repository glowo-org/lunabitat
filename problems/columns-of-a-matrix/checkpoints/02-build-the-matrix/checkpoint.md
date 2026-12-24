---
title: Building the matrix
kind: answer
fields: [B, q]
label_B: "The matrix $B$ of the linear map that sends $(1, 0)$ to $({{ b1 | join(', ') }})$ and $(1, 1)$ to $({{ corner_far | join(', ') }})$, entry by entry as you would write it on paper"
label_q: "The point where $Q = ({{ Q | join(', ') }})$ lands: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
Imagine a sheet of squared paper made of rubber, pinned down at the origin. Stretch it, turn it, slant it or flip it over: you may do anything, as long as the grid lines stay straight, parallel and evenly spaced. A map of the plane that works like this is called **linear**.

A linear map keeps linear combinations. If $u$ lands on $u'$ and $v$ lands on $v'$, then $a\,u + b\,v$ lands on $a\,u' + b\,v'$: the same walk, on the moved arrows.

![The sheet before and after a linear map. $u$ lands on $u'$ and $v$ lands on $v'$, so $u + 2v$ must land on $u' + 2v'$.](figure:rubber_sheet)

Multiplying by a matrix is a map of this kind. Here you go in the opposite direction, from the map to its matrix.

## Your map

- The point $(1, 0)$, the tip of $e_1$, lands on $({{ b1 | join(", ") }})$.
- The point $(1, 1)$ lands on $({{ corner_far | join(", ") }})$.

![Left: the sheet before the map, with the unit square, the point $(1, 1)$ and your point $Q$. Right: the two landing points that you know.](figure:your_map)

## Task

1. Write the matrix $B$ of this map: the matrix for which $Bx$ is the landing point of $x$, for every point $x$.
2. Where does the point $Q = ({{ Q | join(", ") }})$ land?

## What to submit

- $B$, entry by entry as you would write it on paper: the form shows two rows of two boxes.
- The landing point of $Q$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

<!-- hints -->
What do the columns of $B$ tell you?

<!-- hint -->
From $(1, 0)$ and $(1, 1)$, how do you reach $(0, 1)$?
<!-- /hints -->

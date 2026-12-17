---
title: Two transposes
kind: answer
fields: [C]
label_C: "$(AB)^\top$ for the matrices $A$ and $B$ with $A^\top = {{ At | tex }}$ and $B^\top = {{ Bt | tex }}$, entry by entry as you would write it on paper"
---
A library that keeps its points as rows multiplies a table by the map's matrix on the right, transposed: $P\,A^\top$, as in checkpoint 1. So it has little use for $A$ itself. It stores $A^\top$, and $A^\top$ is what it gives you when you ask for the map.

The stored form is easy to read. Row 1 of $A^\top$ is column 1 of $A$: the place where the map sends $e_1 = (1, 0)$. Row 2 is the place where it sends $e_2 = (0, 1)$.

## Your matrices

You get two maps of the plane, with the matrices $A$ and $B$, in that stored form:

$$
A^\top = {{ At | tex }} \qquad B^\top = {{ Bt | tex }}
$$

![Each stored matrix next to its map. Row 1 (blue) is where the map sends $e_1$, and row 2 (orange) is where it sends $e_2$. The letter F shows what the map does to the unit square; it can be squeezed almost flat, but the arrows still show where $e_1$ and $e_2$ go.](figure:stored_maps)

## Task

The map "first $B$, then $A$" has the matrix $AB$, because $(AB)x = A(Bx)$. Compute the form in which the library stores it:

$$
(AB)^\top
$$

## What to submit

$(AB)^\top$, two rows of two boxes, entry by entry as you would write it on paper.

## Note

There is a long way: undo the two transposes, multiply, and transpose the result. It works, but it writes down three matrices that nobody asked for. One product of the two matrices above, just as they are given, gives the same answer. Find out which one, and why.

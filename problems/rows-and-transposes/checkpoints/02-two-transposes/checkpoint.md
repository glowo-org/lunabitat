---
title: Two transposes
kind: answer
fields: [C]
label_C: "$(AB)^\top$ for the matrices $A$ and $B$ with $A^\top = {{ At | tex }}$ and $B^\top = {{ Bt | tex }}$, entry by entry as you would write it on paper"
---
A library that keeps its points as rows has little use for the matrix $A$ of a map as mathematics writes it. What it multiplies a table by, on the right, is $A^\top$. So $A^\top$ is what it stores, and what it hands you when you ask for the map.

## Your matrices

Two maps of the plane, with the matrices $A$ and $B$, reach you in that form:

$$
A^\top = {{ At | tex }} \qquad B^\top = {{ Bt | tex }}
$$

## Task

The map "$B$, then $A$" has the matrix $AB$, since $(AB)x = A(Bx)$. Compute the form in which the library would store it:

$$
(AB)^\top
$$

## What to submit

$(AB)^\top$, two rows of two boxes, entry by entry as you would write it on paper.

## Note

There is a long way: undo the two transposes, multiply, transpose the result. It works, and it writes down three matrices that nobody asked for. A single product of the two matrices above, as they stand, gives the same answer. Find out which one, and why.

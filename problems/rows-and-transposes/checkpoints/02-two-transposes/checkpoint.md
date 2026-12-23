---
title: Two transposes
kind: answer
fields: [C]
label_C: "$(AB)^\top$ for the matrices $A$ and $B$ with $A^\top = {{ At | tex }}$ and $B^\top = {{ Bt | tex }}$, entry by entry as you would write it on paper"
---
A library that keeps its points as rows only ever multiplies by the transposed matrix, $P\,A^\top$. So it stores $A^\top$, and $A^\top$ is what it gives you when you ask for the map.

## Your matrices

You get two maps of the plane, with the matrices $A$ and $B$, in that stored form:

$$
A^\top = {{ At | tex }} \qquad B^\top = {{ Bt | tex }}
$$

![Each stored matrix, and what its map does to the letter F. Row 1 (blue) is where the map sends $e_1 = (1, 0)$, and row 2 (orange) is where it sends $e_2 = (0, 1)$.{% if flat_brief %} A map can squeeze the letter almost flat.{% endif %}](figure:stored_maps)

## Task

The product $AB$ is the matrix of the map "first $B$, then $A$": $(AB)x = A(Bx)$ for every vector $x$. You can see it in the columns: column $j$ of $AB$ is $A$ times column $j$ of $B$, the place where $B$ sends $e_j$. You cannot swap its factors: $BA$ is "first $A$, then $B$", in general a different map.

Compute the form in which the library stores the map "first $B$, then $A$":

$$
(AB)^\top
$$

## What to submit

$(AB)^\top$, two rows of two boxes, entry by entry as you would write it on paper.

<!-- hints -->
You need not undo the transposes. Take one entry of $(AB)^\top$, say row 1, column 2. Which entry of $AB$ is it? That is a row of $A$ dotted with a column of $B$. Where do these two stand in the stored matrices?
<!-- /hints -->

## Note

There is a long way: undo the two transposes, multiply, and transpose the result. One product of the two matrices above, just as they are given, gives the same answer. Find out which one, and why.
